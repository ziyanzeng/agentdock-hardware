"""Slice true-scale shell candidates; record process costs and bed limits, never start a printer."""
from pathlib import Path
import hashlib
import importlib.util
import json
import plistlib
import shutil
import subprocess
import xml.etree.ElementTree as ET
import zipfile

CAD = Path(__file__).resolve().parents[1]
OUT = CAD/'assemblies/R30-serviceable/manufacturing/P03-shell-study'
S01 = CAD/'prototypes/R29-integrable/slicing/S01-P1S-PLA-04'
SLICER = Path('/Applications/BambuStudio.app/Contents/MacOS/BambuStudio')
NS = 'http://schemas.microsoft.com/3dmanufacturing/core/2015/02'


def load_helper(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name+'.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def prepare():
    for name in ('profiles', 'inputs', 'sliced-study', 'evidence'):
        (OUT/name).mkdir(parents=True, exist_ok=True)
    for name in ('machine.json', 'filament.json', 'process-supported.json'):
        shutil.copy2(S01/'profiles'/name, OUT/'profiles'/name)
    info = plistlib.loads(SLICER.parent.parent.joinpath('Info.plist').read_bytes())
    records = []
    helper = load_helper('package_r29')
    helper.OUT = OUT
    report = json.loads((OUT/'evidence/orientations.json').read_text())
    for row in report['orientations']:
        name = row['name']
        path = OUT/'stl'/(name+'.stl')
        assert hashlib.sha256(path.read_bytes()).hexdigest() == row['stl_sha256']
        vertices, triangles, qa = helper.read_stl(path)
        dimensions = qa['max_mm']
        assert max(abs(a-b) for a,b in zip(dimensions,row['bounds_mm']['max'])) < .01
        assert max(abs(a) for a in qa['min_mm']) < .01
        assert abs(qa['volume_mm3']/row['source_volume_mm3']-1) < .001
        xy = [(256-d)/2 for d in dimensions[:2]]
        helper.three_mf(name, [{'name': name, 'xy_mm': xy}], {name: (vertices,triangles,qa)})
        temporary = OUT/'plates'/(name+'.3mf')
        with zipfile.ZipFile(temporary) as archive:
            members = {n: archive.read(n) for n in archive.namelist()}
        model = ET.fromstring(members['3D/3dmodel.model'])
        model.find('{'+NS+'}metadata').text = 'AgentDock A37 shell orientation study '+name
        members['3D/3dmodel.model'] = ET.tostring(model, encoding='utf-8', xml_declaration=True)
        destination = OUT/'inputs'/(name+'.3mf')
        with zipfile.ZipFile(destination,'w',zipfile.ZIP_DEFLATED) as archive:
            for n,data in members.items(): archive.writestr(n,data)
        temporary.unlink()
        records.append(dict(qa, orientation=name, plate_translation_xy_mm=xy))
    (OUT/'plates').rmdir()
    provenance = {'slicer_version': info.get('CFBundleShortVersionString'),
                  'slicer_build': info.get('CFBundleVersion'), 'slicer_path': str(SLICER),
                  'profiles_from': str(S01.relative_to(CAD)),
                  'profiles_sha256': {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (OUT/'profiles').iterdir()},
                  'conditions': 'P1S / Generic PLA / 0.4 mm / textured PEI assumed; 0.16 mm layers; actual school configuration unconfirmed',
                  'physical_print': False, 'print_release': False, 'meshes': records}
    (OUT/'evidence/mesh-and-profile-qa.json').write_text(json.dumps(provenance,indent=2)+'\n')


def main():
    prepare()
    records=[]
    for path in sorted((OUT/'inputs').glob('*.3mf')):
        name=path.stem
        assert not (OUT/'sliced-study'/(name+'_study.gcode.3mf')).exists(), 'Preserve prior slices'
        job=OUT/'evidence/cli-output'/name
        job.mkdir(parents=True,exist_ok=True)
        output=name+'_study.gcode.3mf'
        cmd=[str(SLICER),'--datadir','/tmp/agentdock-shell-study-config','--debug','2',
             '--load-settings',str(OUT/'profiles/machine.json')+';'+str(OUT/'profiles/process-supported.json'),
             '--load-filaments',str(OUT/'profiles/filament.json'),
             '--curr-bed-type','Textured PEI Plate','--arrange','0','--orient','0',
             '--slice','0','--outputdir',str(job),'--export-3mf',output,str(path)]
        log=OUT/'evidence'/(name+'-slice.log')
        with log.open('w') as stream:
            result=subprocess.run(cmd,stdout=stream,stderr=subprocess.STDOUT)
        record={'orientation':name,'command':cmd,'returncode':result.returncode,
                'log':str(log.relative_to(OUT))}
        records.append(record)
        (OUT/'evidence/slice-commands.json').write_text(json.dumps(records,indent=2)+'\n')
        print(name, result.returncode, flush=True)
        if result.returncode:raise SystemExit(result.returncode)
        shutil.move(str(job/output),str(OUT/'sliced-study'/output))


if __name__=='__main__':main()
