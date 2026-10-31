"""Reslice all A14 plates with speed-only changes; preserve geometry and structure."""
from pathlib import Path
import hashlib, json, shutil, subprocess, zipfile
from check_p02_print import inspect

CAD = Path(__file__).resolve().parents[1]
BASE = CAD / 'assemblies/R31-simple/manufacturing/A14-quick-release'
OUT = CAD / 'assemblies/R31-simple/manufacturing/A14-S02-speed'
PURPOSES = ['Base', 'Covers-Controls', 'Leaves-SmallParts', 'Frames-Cards-Gears', 'Leaves-Card']
SPEEDS = {
    'outer_wall_speed': ['100', '100'],
    'inner_wall_speed': ['200', '200'],
    'internal_solid_infill_speed': ['200', '200'],
    'sparse_infill_speed': ['200', '200'],
    'top_surface_speed': ['80', '80'],
    # Keep the original 50% of 40 mm/s at small perimeters after raising outer walls.
    'small_perimeter_speed': ['20', '20'],
    'default_acceleration': ['6000', '6000'],
    'inner_wall_acceleration': ['5000', '5000'],
    'outer_wall_acceleration': ['2500', '2500'],
    'sparse_infill_acceleration': ['6000', '6000'],
}

def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')

def slice_plate(index):
    code = f'Team17_R31-A14-S02_Plate{index:02d}_{PURPOSES[index-1]}_QTY1_X1C_PLA_04'
    old_code = f'Team17_R31-A14_Plate{index:02d}_QTY1_X1C_PLA_04'
    evidence_prefix = f'Plate{index:02d}-'
    packing = json.loads((BASE / 'evidence/packing.json').read_text())
    count = len(packing['plates'][index-1]['parts'])
    for name in ('profiles', 'projects', 'print', 'images', 'evidence'):
        (OUT / name).mkdir(parents=True, exist_ok=True)
    process = json.loads((BASE / 'profiles/faster.json').read_text())
    before = {k: process[k] for k in SPEEDS}
    process.update(SPEEDS)
    process['name'] = 'Team17 A14 S02 normal PLA speed'
    filament = json.loads((BASE / 'profiles/filament.json').read_text())
    filament['filament_max_volumetric_speed'] = ['12']
    write_json(OUT / 'profiles/process.json', process)
    write_json(OUT / 'profiles/filament.json', filament)
    shutil.copyfile(BASE / 'profiles/machine.json', OUT / 'profiles/machine.json')
    with zipfile.ZipFile(BASE / 'projects' / (old_code + '.3mf')) as z:
        files = {name: z.read(name) for name in z.namelist()}
    original = json.loads(files['Metadata/project_settings.config'])
    updated = dict(original)
    updated.update(SPEEDS)
    updated['filament_max_volumetric_speed'] = ['12']
    files['Metadata/project_settings.config'] = json.dumps(updated, indent=2).encode()
    project = OUT / 'projects' / (code + '.3mf')
    with zipfile.ZipFile(project, 'w', zipfile.ZIP_DEFLATED) as z:
        for name, data in files.items():
            z.writestr(name, data)
    folder = OUT / 'evidence' / (evidence_prefix + 'cli-output')
    folder.mkdir(exist_ok=True)
    command = ['/Applications/BambuStudio.app/Contents/MacOS/BambuStudio',
               '--datadir', '/tmp/agentdock-a10-print-config', '--debug', '2',
               '--load-settings', str(OUT / 'profiles/machine.json') + ';' + str(OUT / 'profiles/process.json'),
               '--load-filaments', str(OUT / 'profiles/filament.json'),
               '--curr-bed-type', 'Textured PEI Plate', '--arrange', '0', '--orient', '0',
               '--slice', '0', '--outputdir', str(folder), '--export-3mf', code + '.gcode.3mf', str(project)]
    dest = OUT / 'print' / (code + '.gcode.3mf')
    if not dest.exists():
        with (OUT / 'evidence' / (evidence_prefix + 'slice.log')).open('w') as log:
            result = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT)
        write_json(OUT / 'evidence' / (evidence_prefix + 'command.json'), {'command': command, 'returncode': result.returncode})
        assert result.returncode == 0
        shutil.move(folder / dest.name, dest)
    review = inspect(OUT, dest, count, code, 'Bambu Lab X1 Carbon')
    sliced = json.loads((folder / 'result.json').read_text())['sliced_plates'][0]
    assert not sliced['warning_message']
    support_count = sum(v for n,v in review['role_path_counts'].items() if n.startswith('Support'))
    assert index == 2 or support_count == 0
    if support_count:
        from check_s01_toolpaths import paths
        with zipfile.ZipFile(dest) as z:
            supports = [r for r in paths(z.read('Metadata/plate_1.gcode').decode()) if r['role'].startswith('Support')]
        assert all(1.5 <= x <= 242.5 and 201.8 <= y <= 232.0 and r['z'] < 9 for r in supports for x,y in r['points'])
    review['support_path_count'] = support_count
    with zipfile.ZipFile(dest) as z:
        settings = json.loads(z.read('Metadata/project_settings.config'))
        for k, v in SPEEDS.items():
            assert settings[k] == v, (k, settings[k])
        assert settings['filament_max_volumetric_speed'] == ['12']
        for k in ('layer_height', 'initial_layer_print_height', 'wall_loops', 'sparse_infill_density',
                  'top_shell_layers', 'bottom_shell_layers', 'bridge_speed', 'initial_layer_speed',
                  'initial_layer_infill_speed', 'overhang_1_4_speed', 'overhang_2_4_speed',
                  'overhang_3_4_speed', 'overhang_4_4_speed', 'slow_down_layer_time', 'travel_speed'):
            assert settings[k] == original[k], (k, settings[k], original[k])
    # Compare native mesh XML and object placement, including object-specific support overrides.
    with zipfile.ZipFile(BASE / 'projects' / (old_code + '.3mf')) as old, zipfile.ZipFile(project) as new:
        unchanged = [n for n in old.namelist() if n.startswith('3D/') or n == 'Metadata/model_settings.config']
        assert all(old.read(n) == new.read(n) for n in unchanged)
    baseline = json.loads((BASE / 'evidence/toolpath-qa.json').read_text())['plates'][index-1]
    review.update(pass_all=True, warnings=sliced['warning_message'],
                  feature_type_times=sliced['feature_type_times'], source=baseline['file'],
                  original_seconds=baseline['print_seconds'], original_grams=baseline['grams'],
                  savings_seconds=baseline['print_seconds'] - review['print_seconds'],
                  settings_before=before, settings_after=SPEEDS,
                  flow_before_mm3_s=8, flow_after_mm3_s=12,
                  geometry_and_placement_unchanged=True, structure_settings_unchanged=True,
                  print_job_sent=False)
    write_json(OUT / 'evidence' / (evidence_prefix + 'comparison.json'), review)
    log = OUT / 'evidence' / (evidence_prefix + 'slice.log')
    log.write_text('\n'.join(line.rstrip() for line in log.read_text().splitlines()) + '\n')
    print(json.dumps({'plate': index, **{k: review[k] for k in ('print_seconds', 'grams', 'savings_seconds', 'warnings')}}), flush=True)
    return review

if __name__ == '__main__':
    reviews = [slice_plate(i) for i in range(1,6)]
    write_json(OUT / 'evidence/comparison.json', {'pass_all': True, 'plates': reviews, 'physical_validation': False, 'print_job_sent': False})
