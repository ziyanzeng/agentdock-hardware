"""Prepare and slice seven small specimens locally; no printer connection."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
import package_r29 as mesh
from study_r30_frame_print import load_helper

CAD = Path(__file__).resolve().parents[1]
OUT = CAD/'prototypes/P06-simple'
NAME = 'P06_V1_X1C_PLA_04_NO_SUPPORT'


def put(name, value):
    (OUT/'evidence'/name).write_text(json.dumps(value, indent=2)+'\n')


def prepare():
    for directory in ('plates', 'projects', 'print', 'profiles', 'evidence', 'images'):
        (OUT/directory).mkdir(exist_ok=True)
    design = json.loads((OUT/'evidence/design.json').read_text())
    meshes = {p.stem: mesh.read_stl(p) for p in sorted((OUT/'stl').glob('*.stl'))}
    assert len(meshes) == 7
    rows = []
    screening = []
    for part in design['parts']:
        name = part['name']
        vertices, triangles, record = meshes[name]
        expected = part['bounds_mm']
        assert max(abs(v-w) for v,w in zip(record['min_mm'], expected['min'])) < .01
        assert max(abs(v-w) for v,w in zip(record['max_mm'], expected['max'])) < .01
        elevated_down = 0
        for ia, ib, ic in triangles:
            a, b, c = (vertices[i] for i in (ia, ib, ic))
            u = [b[i]-a[i] for i in range(3)]
            v = [c[i]-a[i] for i in range(3)]
            nz = u[0]*v[1]-u[1]*v[0]
            if nz < -1e-8 and min(a[2], b[2], c[2]) > .01:
                elevated_down += 1
        assert elevated_down == 0, (name, elevated_down)
        screening.append({'name': name, 'elevated_downward_triangles': elevated_down})
        rows.append({'name': name, 'xy_mm': [x+30 for x in part['print_xy_mm']]})
    mesh.OUT = OUT
    mesh.three_mf(NAME, rows, meshes)
    # Use only the mesh packaging routine from R29; label this distinct sample correctly.
    path = OUT/'plates'/(NAME+'.3mf')
    with zipfile.ZipFile(path) as z:
        members = {n:z.read(n) for n in z.namelist()}
    root = ET.fromstring(members['3D/3dmodel.model'])
    root.find('{'+mesh.NS+'}metadata').text = 'AgentDock P06 V1 seven unvalidated specimens'
    members['3D/3dmodel.model'] = ET.tostring(root, encoding='utf-8', xml_declaration=True)
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        for name, raw in members.items():
            z.writestr(name, raw)
    source = CAD/'prototypes/P05-cleanup/profiles'
    provenance = []
    for name in ('machine.json', 'filament.json', 'process-supported.json'):
        src = source/name
        data = json.loads(src.read_text())
        if name.startswith('process'):
            data.update(name='AgentDock P06 no support', print_settings_id='AgentDock P06 no support',
                        enable_support='0', brim_type='no_brim', brim_width='0', initial_layer_print_height='0.16',
                        bottom_shell_layers='60', bottom_shell_thickness='9.6')
            name = 'process.json'
        (OUT/'profiles'/name).write_text(json.dumps(data, indent=2)+'\n')
        provenance.append({'source': str(src.relative_to(CAD)), 'source_sha256': hashlib.sha256(src.read_bytes()).hexdigest(), 'target': name})
    put('mesh-qa.json', {'all_closed_single_shell': True, 'native_bounds_equal': True,
                        'files': [v[2] for v in meshes.values()], 'orientation_screening': screening,
                        'limit': 'No elevated downward triangles in these simple solids; not a print adhesion or dimensional-accuracy test.'})
    put('plate-layout.json', rows)
    put('profile-provenance.json', {'sources': provenance, 'changes': 'support off; no brim; first and later layers 0.16 mm; 9.6 mm bottom shell makes every specimen (max 8.4 mm) solid; printer and filament unchanged', 'physical_setup_confirmed': False})
    print('Seven closed meshes and vertical-wall orientations checked.')


def slice_plate():
    records = []
    for sliced in (False, True):
        kind = 'print' if sliced else 'projects'
        name = NAME+('.gcode.3mf' if sliced else '.3mf')
        job = OUT/'evidence/cli-output'/kind
        job.mkdir(parents=True, exist_ok=True)
        command = ['/Applications/BambuStudio.app/Contents/MacOS/BambuStudio', '--datadir', '/tmp/agentdock-p06-config', '--debug', '2',
                   '--load-settings', str(OUT/'profiles/machine.json')+';'+str(OUT/'profiles/process.json'),
                   '--load-filaments', str(OUT/'profiles/filament.json'), '--curr-bed-type', 'Textured PEI Plate', '--arrange', '0', '--orient', '0']
        if sliced:
            command += ['--slice', '0']
        command += ['--outputdir', str(job), '--export-3mf', name, str(OUT/'plates'/(NAME+'.3mf'))]
        with (OUT/'evidence'/(kind+'.log')).open('w') as log:
            result = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT)
        records.append({'command': command, 'returncode': result.returncode})
        put('slice-commands.json', records)
        assert result.returncode == 0, result.returncode
        shutil.move(str(job/name), str(OUT/kind/name))
        print(kind, 'complete', flush=True)


def verify():
    path = OUT/'print'/(NAME+'.gcode.3mf')
    helper = load_helper('check_s01_toolpaths')
    helper.OUT = OUT
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        raw = z.read('Metadata/plate_1.gcode')
        assert hashlib.md5(raw).hexdigest() == z.read('Metadata/plate_1.gcode.md5').decode().strip().lower()
        settings = json.loads(z.read('Metadata/project_settings.config'))
        bbox = json.loads(z.read('Metadata/plate_1.json'))
        xml = ET.fromstring(z.read('Metadata/slice_info.config'))
        metadata = {m.attrib['key']:m.attrib['value'] for m in xml.find('plate').findall('metadata')}
        for name in ('plate_1.png', 'top_1.png'):
            (OUT/'images'/('P06-'+name)).write_bytes(z.read('Metadata/'+name))
    expected = {'printer_model': 'Bambu Lab X1 Carbon', 'nozzle_diameter': ['0.4'], 'filament_type': ['PLA'],
                'curr_bed_type': 'Textured PEI Plate', 'layer_height': '0.16', 'enable_support': '0',
                'brim_type': 'no_brim', 'print_sequence': 'by layer'}
    for key, value in expected.items():
        assert settings[key] == value, (key, settings[key])
    assert metadata['outside'] == 'false' and len(bbox['bbox_objects']) == 7
    segments = helper.paths(raw.decode())
    roles = Counter(s['role'] for s in segments)
    assert all('support' not in r.lower() and 'bridge' not in r.lower() for r in roles), roles
    lo = [min(v[i]-(s['width']/2 if i<2 else 0) for s in segments for p in s['points'] for v in [(*p, s['z'])]) for i in range(3)]
    hi = [max(v[i]+(s['width']/2 if i<2 else 0) for s in segments for p in s['points'] for v in [(*p, s['z'])]) for i in range(3)]
    assert min(lo)>=0 and max(hi)<=256
    assert all(x>=18 or y>=28 for s in segments for x,y in s['points'])
    report = json.loads((OUT/'evidence/cli-output/print/result.json').read_text())
    assert report['return_code'] == 0
    warnings = report['sliced_plates'][0]['warning_message']
    assert warnings == '', warnings
    for height in (.16, 2.4, 2.56, 6.24, 8.32):
        nearest = min({s['z'] for s in segments}, key=lambda z: abs(z-height))
        helper.svg('P06', segments, nearest, bbox['bbox_all'], f'P06-layer-{nearest:.2f}.svg')
    (OUT/'print'/(NAME+'.gcode')).write_bytes(raw)
    qa = {'pass': True, 'file': str(path.relative_to(CAD)), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
          'gcode_sha256': hashlib.sha256(raw).hexdigest(), 'md5_verified': True, 'profiles': expected,
          'object_count': 7, 'print_seconds': int(metadata['prediction']), 'grams': float(metadata['weight']),
          'support_used': metadata['support_used'], 'role_path_counts': dict(roles),
          'extrusion_width_bounds_mm': [lo, hi], 'warnings': warnings, 'physical_validation': False}
    put('toolpath-qa.json', qa)
    print(json.dumps(qa, indent=2))


if __name__ == '__main__':
    {'prepare': prepare, 'slice': slice_plate, 'verify': verify}[sys.argv[1]]()
