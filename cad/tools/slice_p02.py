"""Prepare and slice the actual-scale A37 mount coupon, without printer access."""
from pathlib import Path
import hashlib,json,shutil,subprocess,zipfile
import xml.etree.ElementTree as ET
from study_r30_frame_print import load_helper,SLICER,S01,NS

CAD=Path(__file__).resolve().parents[1]
OUT=CAD/'prototypes/P02-flip-mount'


def main():
    for folder in ('profiles','inputs','projects','print','evidence'):(OUT/folder).mkdir(parents=True,exist_ok=True)
    design=json.loads((OUT/'evidence/design.json').read_text());assert design['reopen_pass'] and design['scale']==1
    helper=load_helper('package_r29');helper.OUT=OUT
    meshes={p.stem:helper.read_stl(p) for p in (OUT/'stl').glob('*.stl')}
    placements=[]
    for row in design['placements']:
        mesh=meshes[row['name']][2]
        expected=[b-a for a,b in zip(row['print_bounds_mm']['min'],row['print_bounds_mm']['max'])]
        assert max(abs(a-b) for a,b in zip(expected,mesh['max_mm']))<.01
        assert max(abs(v) for v in mesh['min_mm'])<.01
        placements.append({'name':row['name'],'xy_mm':row['xy_mm']})
    helper.three_mf('P02',placements,meshes)
    src=OUT/'plates/P02.3mf'
    with zipfile.ZipFile(src) as z:members={n:z.read(n) for n in z.namelist()}
    model=ET.fromstring(members['3D/3dmodel.model']);model.find('{'+NS+'}metadata').text='AgentDock P02 A37 mount-fit trial'
    members['3D/3dmodel.model']=ET.tostring(model,encoding='utf-8',xml_declaration=True)
    input_path=OUT/'inputs/P02.3mf'
    with zipfile.ZipFile(input_path,'w',zipfile.ZIP_DEFLATED) as z:
        for n,data in members.items():z.writestr(n,data)
    src.unlink();src.parent.rmdir()
    for name in ('machine.json','filament.json','process-supported.json'):shutil.copy2(S01/'profiles'/name,OUT/'profiles'/name)
    (OUT/'evidence/mesh-qa.json').write_text(json.dumps({'pass':True,'parts':[x[2] for x in meshes.values()],'units':'mm','scale':1,'physical_validation':False},indent=2)+'\n')
    records=[]
    for sliced in (False,True):
        folder='print' if sliced else 'projects';suffix='.gcode.3mf' if sliced else '.3mf'
        job=OUT/'evidence/cli-output'/folder;job.mkdir(parents=True,exist_ok=True)
        name='P02_P1S_PLA_04'+suffix
        cmd=[str(SLICER),'--datadir','/tmp/agentdock-frame-study-config','--debug','2',
             '--load-settings',str(OUT/'profiles/machine.json')+';'+str(OUT/'profiles/process-supported.json'),
             '--load-filaments',str(OUT/'profiles/filament.json'),'--curr-bed-type','Textured PEI Plate',
             '--arrange','0','--orient','0']+(['--slice','0'] if sliced else [])+[
             '--outputdir',str(job),'--export-3mf',name,str(input_path)]
        with (OUT/'evidence'/(folder+'.log')).open('w') as stream:result=subprocess.run(cmd,stdout=stream,stderr=subprocess.STDOUT)
        records.append({'sliced':sliced,'returncode':result.returncode,'command':cmd})
        (OUT/'evidence/slice-commands.json').write_text(json.dumps(records,indent=2)+'\n')
        print(folder,result.returncode,flush=True)
        if result.returncode:raise SystemExit(result.returncode)
        shutil.move(str(job/name),str(OUT/folder/name))


if __name__=='__main__':main()
