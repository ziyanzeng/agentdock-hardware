"""Carry reviewed A06 orientations forward and replace the six affected gear orientations."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import argparse
import package_r29 as mesh
from review_r31_print import CAD,OUT as BASE,basis,transform,assess,write_stl

OUT=CAD/'assemblies/R31-simple/manufacturing/A07-candidate'


def prepare():
    for folder in ('oriented-stl','profiles','inputs','sliced-study','images','evidence/cli-output/drum-flat'):
        (OUT/folder).mkdir(parents=True,exist_ok=True)
    source=json.loads((BASE/'evidence/native-bodies.json').read_text())
    screen={r['id']:r for r in json.loads((BASE/'evidence/orientation-screen.json').read_text())['bodies']}
    plan=json.loads((BASE/'evidence/slice-plan.json').read_text())
    sliced={r['code']:r for r in json.loads((BASE/'evidence/toolpath-review.json').read_text())['jobs']}
    job_of={m:j['code'] for j in plan['jobs'] if not j['code'].endswith('_face_up') for m in j['members']}
    changes=json.loads((CAD/'assemblies/R31-simple/evidence/A07/geometry-change.json').read_text())
    drum={r['path']:r for r in changes['changed']}
    export=json.loads((CAD/'assemblies/R31-simple/evidence/A07/export.json').read_text())
    records=[]
    for body in source['bodies']:
        code=body['id'];r=screen[code];selected=r['selected'];path=BASE/r['oriented_stl'];digest=r['oriented_stl_sha256']
        job=job_of[code];q=sliced[job];origin='A06 unchanged geometry and reviewed orientation'
        if body['path'] in drum or job=='R31-P085':
            if body['path'] in drum:
                native=drum[body['path']];src=CAD/native['stl'];expected=native['stl_sha256']
                job='drum-flat';q=None;origin='A07 outboard hub removal; broad negative-X face on bed'
            else:
                src=BASE/body['stl'];expected=body['stl_sha256'];job='R31-P085_face_up';q=sliced[job]
                origin='A06 geometry unchanged; flat orientation selected by actual slice instead of downward-area heuristic'
            assert hashlib.sha256(src.read_bytes()).hexdigest()==expected
            vertices,triangles,qa=mesh.read_stl(src);selected=assess(vertices,triangles,basis((1,0,0)))
            points,_=transform(vertices,selected['matrix']);path=OUT/'oriented-stl'/(code+'.stl')
            write_stl(path,points,triangles)
            _,_,qa2=mesh.read_stl(path);assert abs(qa2['volume_mm3']/qa['volume_mm3']-1)<1e-4
            digest=qa2['sha256']
        records.append({'id':code,'path':body['path'],'name':body['name'],'origin':origin,
            'stl':str(path.relative_to(CAD)),'sha256':digest,'orientation':selected,
            'slice_representative':job,'slice_file':q['file'] if q else None,
            'support_feature_seconds':q['support_feature_seconds'] if q else None,
            'support_path_count':sum(v for k,v in q['role_path_counts'].items() if k.startswith('Support')) if q else None,
            'bridge_path_count':q['role_path_counts'].get('Bridge',0) if q else None,
            'physical_validation':False})
    for name in ('machine.json','filament.json','process-supported.json'):
        shutil.copy2(BASE/'profiles'/name,OUT/'profiles'/name)
    p=OUT/'profiles/process-supported.json';settings=json.loads(p.read_text());settings['name']='AgentDock A07 flat drum review';p.write_text(json.dumps(settings,indent=2)+'\n')
    row=next(r for r in records if r['slice_representative']=='drum-flat')
    data=mesh.read_stl(CAD/row['stl']);dims=data[2]['max_mm'];mesh.OUT=OUT
    mesh.three_mf('drum-flat',[{'name':'drum-flat','xy_mm':[(256-d)/2 for d in dims[:2]]}],{'drum-flat':data})
    shutil.move(OUT/'plates/drum-flat.3mf',OUT/'inputs/drum-flat.3mf');(OUT/'plates').rmdir()
    result={'revision':'R31-A07','native':export['target'],'native_sha256':export['sha256'],
        'inherited_review':str((BASE/'evidence/toolpath-review.json').relative_to(CAD)),
        'print_release':False,'physical_validation':False,'parts':records}
    (OUT/'evidence/part-orientations.json').write_text(json.dumps(result,indent=2)+'\n')
    print('143 orientations prepared: flat idlers and revised drum gears.',flush=True)


def run_slice():
    folder=OUT/'evidence/cli-output/drum-flat'
    command=['/Applications/BambuStudio.app/Contents/MacOS/BambuStudio','--datadir','/tmp/agentdock-r31-a07-review-config','--debug','2',
        '--load-settings',str(OUT/'profiles/machine.json')+';'+str(OUT/'profiles/process-supported.json'),
        '--load-filaments',str(OUT/'profiles/filament.json'),'--curr-bed-type','Textured PEI Plate',
        '--arrange','0','--orient','0','--slice','0','--outputdir',str(folder),'--export-3mf','drum-flat_review.gcode.3mf',str(OUT/'inputs/drum-flat.3mf')]
    with (OUT/'evidence/drum-flat-slice.log').open('w') as f:r=subprocess.run(command,stdout=f,stderr=subprocess.STDOUT)
    (OUT/'evidence/slice-command.json').write_text(json.dumps({'command':command,'returncode':r.returncode},indent=2)+'\n')
    assert r.returncode==0,r.returncode
    shutil.move(folder/'drum-flat_review.gcode.3mf',OUT/'sliced-study/drum-flat_review.gcode.3mf')
    from check_p02_print import inspect
    result=inspect(OUT,OUT/'sliced-study/drum-flat_review.gcode.3mf',1,'drum-flat','Bambu Lab X1 Carbon')
    plate=json.loads((folder/'result.json').read_text())['sliced_plates'][0]
    result['support_feature_seconds']=sum(v for k,v in plate['feature_type_times'].items() if k.startswith('Support'))
    result['support_path_count']=sum(v for k,v in result['role_path_counts'].items() if k.startswith('Support'))
    result['warnings']=plate['warning_message']
    (OUT/'evidence/drum-slice-review.json').write_text(json.dumps(result,indent=2)+'\n')
    path=OUT/'evidence/part-orientations.json';report=json.loads(path.read_text())
    for row in report['parts']:
        if row['slice_representative']=='drum-flat':
            row.update(slice_file=result['file'],support_feature_seconds=result['support_feature_seconds'],
                support_path_count=result['support_path_count'],bridge_path_count=result['role_path_counts'].get('Bridge',0))
    report['parts_without_generated_support']=sum(r['support_path_count']==0 for r in report['parts'])
    report['slicing_complete']=True
    path.write_text(json.dumps(report,indent=2)+'\n')
    print('Drum:',result['support_feature_seconds'],'support seconds;',result['grams'],'g;',result['warnings'],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--slice-only',action='store_true');a=p.parse_args()
    if a.slice_only:run_slice()
    else:prepare()
