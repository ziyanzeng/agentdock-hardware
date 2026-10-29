"""Carry forward unchanged orientations and slice only the one lowered control beam."""
import argparse
import hashlib
import json
import shutil
import subprocess
import package_r29 as mesh
from review_r31_print import CAD,basis,transform,assess,write_stl

BASE=CAD/'assemblies/R31-simple/manufacturing/A08-candidate'
OUT=CAD/'assemblies/R31-simple/manufacturing/A09-candidate'


def prepare():
    for name in ('oriented-stl','profiles','inputs','sliced-study','images','evidence'):(OUT/name).mkdir(parents=True,exist_ok=True)
    source=json.loads((BASE/'evidence/part-orientations.json').read_text())
    delta=json.loads((CAD/'assemblies/R31-simple/evidence/A09/level-controls.json').read_text())
    export=json.loads((CAD/'assemblies/R31-simple/evidence/A09/export.json').read_text())
    removed=set();halves={'AD-R31_CONTROL_BEAM_2:1':{'stl':delta['beam_stl'],'stl_sha256':delta['beam_stl_sha256'],'volume_mm3':delta['beam_volume_mm3'],'side':'control-beam-2'}}
    parts=[]
    for row in source['parts']:
        if row['path'] in removed:continue
        if row['path'] in halves:
            new=halves[row['path']];path=CAD/new['stl']
            assert hashlib.sha256(path.read_bytes()).hexdigest()==new['stl_sha256']
            vertices,triangles,qa=mesh.read_stl(path)
            assert abs(qa['volume_mm3']/new['volume_mm3']-1)<.003
            choice=assess(vertices,triangles,basis((0,0,1)));points,_=transform(vertices,choice['matrix'])
            code=new['side'];dest=OUT/'oriented-stl'/(code+'.stl');write_stl(dest,points,triangles)
            data=mesh.read_stl(dest);mesh.OUT=OUT
            mesh.three_mf(code,[{'name':code,'xy_mm':[(256-d)/2 for d in data[2]['max_mm'][:2]]}],{code:data})
            shutil.move(OUT/'plates'/(code+'.3mf'),OUT/'inputs'/(code+'.3mf'))
            row.update(origin='A09 common PCB seating plane; flat beam bottom on bed',stl=str(dest.relative_to(CAD)),
                sha256=data[2]['sha256'],orientation=choice,slice_representative=code,slice_file=None,
                support_feature_seconds=None,support_path_count=None,bridge_path_count=None)
        parts.append(row)
    assert len(parts)==133
    (OUT/'plates').rmdir()
    for name in ('machine.json','filament.json','process-supported.json'):shutil.copy2(BASE/'profiles'/name,OUT/'profiles'/name)
    p=OUT/'profiles/process-supported.json';j=json.loads(p.read_text());j['name']='AgentDock A09 level control beam review';p.write_text(json.dumps(j,indent=2)+'\n')
    (OUT/'evidence/part-orientations.json').write_text(json.dumps({'revision':'R31-A09','native':export['target'],
        'native_sha256':export['sha256'],'inherited_review':str((BASE/'evidence/part-orientations.json').relative_to(CAD)),
        'print_release':False,'physical_validation':False,'parts':parts},indent=2)+'\n')
    print('133 current part orientations; one lowered control beam to slice.',flush=True)


def run_slice():
    records=[]
    for code in ('control-beam-2',):
        folder=OUT/'evidence/cli-output'/code;folder.mkdir(parents=True,exist_ok=True)
        command=['/Applications/BambuStudio.app/Contents/MacOS/BambuStudio','--datadir','/tmp/agentdock-r31-a09-review-config','--debug','2',
            '--load-settings',str(OUT/'profiles/machine.json')+';'+str(OUT/'profiles/process-supported.json'),
            '--load-filaments',str(OUT/'profiles/filament.json'),'--curr-bed-type','Textured PEI Plate',
            '--arrange','0','--orient','0','--slice','0','--outputdir',str(folder),'--export-3mf',code+'_review.gcode.3mf',str(OUT/'inputs'/(code+'.3mf'))]
        with (OUT/'evidence'/(code+'-slice.log')).open('w') as f:r=subprocess.run(command,stdout=f,stderr=subprocess.STDOUT)
        records.append({'code':code,'command':command,'returncode':r.returncode})
        (OUT/'evidence/slice-commands.json').write_text(json.dumps(records,indent=2)+'\n')
        assert r.returncode==0,r.returncode
        shutil.move(folder/(code+'_review.gcode.3mf'),OUT/'sliced-study'/(code+'_review.gcode.3mf'))
        from check_p02_print import inspect
        result=inspect(OUT,OUT/'sliced-study'/(code+'_review.gcode.3mf'),1,code,'Bambu Lab X1 Carbon')
        plate=json.loads((folder/'result.json').read_text())['sliced_plates'][0]
        result.update(support_feature_seconds=sum(v for k,v in plate['feature_type_times'].items() if k.startswith('Support')),
            support_path_count=sum(v for k,v in result['role_path_counts'].items() if k.startswith('Support')),warnings=plate['warning_message'])
        (OUT/'evidence'/(code+'-slice-review.json')).write_text(json.dumps(result,indent=2)+'\n')
        p=OUT/'evidence/part-orientations.json';j=json.loads(p.read_text())
        for row in j['parts']:
            if row['slice_representative']==code:
                row.update(slice_file=result['file'],support_feature_seconds=result['support_feature_seconds'],
                    support_path_count=result['support_path_count'],bridge_path_count=result['role_path_counts'].get('Bridge',0))
        j['parts_without_generated_support']=sum(r['support_path_count']==0 for r in j['parts'])
        j['slicing_complete']=all(r['support_path_count'] is not None for r in j['parts'])
        p.write_text(json.dumps(j,indent=2)+'\n')
        print(code,result['grams'],'g;',result['support_feature_seconds'],'support seconds;',result['warnings'],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--slice-only',action='store_true');a=p.parse_args()
    if a.slice_only:run_slice()
    else:prepare()
