"""Slice representative A06 meshes locally for support review, without printer access."""
from pathlib import Path
import argparse
import hashlib
import json
import shutil
import subprocess
import xml.etree.ElementTree as ET
import zipfile
import package_r29 as mesh
from review_r31_print import OUT,CAD,transform,write_stl

SLICER=Path('/Applications/BambuStudio.app/Contents/MacOS/BambuStudio')

def prepare():
 for folder in ('profiles','inputs','sliced-study','images','evidence/cli-output'):(OUT/folder).mkdir(parents=True,exist_ok=True)
 base=CAD/'prototypes/P05-cleanup/profiles'
 for name in ('machine.json','filament.json','process-supported.json'):shutil.copy2(base/name,OUT/'profiles'/name)
 p=OUT/'profiles/process-supported.json';s=json.loads(p.read_text());s['name']='AgentDock A06 orientation review';p.write_text(json.dumps(s,indent=2)+'\n')
 report=json.loads((OUT/'evidence/orientation-screen.json').read_text());groups={}
 for row in report['bodies']:
  vertices,triangles,qa=mesh.read_stl(OUT/row['oriented_stl'])
  # Shared slicing requires equal tessellated geometry after a 0.001 mm rounding grid.
  key=hashlib.sha256(repr(sorted(tuple(sorted(tuple(round(v,3) for v in vertices[i]) for i in t)) for t in triangles)).encode()).hexdigest()
  if key not in groups:groups[key]={'code':row['id'],'members':[],'path':row['oriented_stl'],'mesh':(vertices,triangles,qa),'sha256':qa['sha256']}
  groups[key]['members'].append(row['id'])
 jobs=list(groups.values())
 for name in ('R31-P076','R31-P085'):
  row=next(r for r in report['bodies'] if r['id']==name)
  source=next(r for r in json.loads((OUT/'evidence/native-bodies.json').read_text())['bodies'] if r['id']==name)
  vertices,triangles,_=mesh.read_stl(OUT/source['stl']);choice=next(c for c in row['all_candidates'] if c['matrix'][2]==[1.0,0.0,0.0])
  points,_=transform(vertices,choice['matrix']);p=OUT/'oriented-stl'/(name+'_face_up.stl');write_stl(p,points,triangles);data=mesh.read_stl(p)
  jobs.append({'code':name+'_face_up','members':[name],'path':str(p.relative_to(OUT)),'mesh':data,'sha256':data[2]['sha256']})
 mesh.OUT=OUT;records=[]
 for job in jobs:
  code=job['code'];dims=job['mesh'][2]['max_mm'];xy=[(256-d)/2 for d in dims[:2]]
  mesh.three_mf(code,[{'name':code,'xy_mm':xy}],{code:job['mesh']})
  p=OUT/'plates'/(code+'.3mf')
  with zipfile.ZipFile(p) as z:members={n:z.read(n) for n in z.namelist()}
  xml=ET.fromstring(members['3D/3dmodel.model']);xml.find('{'+mesh.NS+'}metadata').text='AgentDock A06 orientation review '+code+' — NOT A PRINT RELEASE'
  members['3D/3dmodel.model']=ET.tostring(xml,encoding='utf-8',xml_declaration=True)
  dest=OUT/'inputs'/(code+'.3mf')
  with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
   for n,data in members.items():z.writestr(n,data)
  p.unlink();records.append({k:v for k,v in job.items() if k!='mesh'}|{'input_sha256':hashlib.sha256(dest.read_bytes()).hexdigest()})
 (OUT/'plates').rmdir()
 (OUT/'evidence/slice-plan.json').write_text(json.dumps({'jobs':records,'mesh_rounding_grid_mm':.001,'profiles_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (OUT/'profiles').iterdir()},'print_release':False,'physical_print':False},indent=2)+'\n')
 print('Prepared',len(records),'representatives / orientation alternatives',flush=True)
 return records

def main():
 p=argparse.ArgumentParser();p.add_argument('--prepare-only',action='store_true');args=p.parse_args()
 jobs=prepare()
 if args.prepare_only:return
 records=[]
 for job in jobs:
  code=job['code'];folder=OUT/'evidence/cli-output'/code;folder.mkdir(parents=True,exist_ok=True)
  name=code+'_review.gcode.3mf'
  cmd=[str(SLICER),'--datadir','/tmp/agentdock-r31-a06-review-config','--debug','2',
       '--load-settings',str(OUT/'profiles/machine.json')+';'+str(OUT/'profiles/process-supported.json'),
       '--load-filaments',str(OUT/'profiles/filament.json'),'--curr-bed-type','Textured PEI Plate',
       '--arrange','0','--orient','0','--slice','0','--outputdir',str(folder),'--export-3mf',name,str(OUT/'inputs'/(code+'.3mf'))]
  with (OUT/'evidence'/(code+'-slice.log')).open('w') as f:result=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT)
  records.append({'code':code,'command':cmd,'returncode':result.returncode})
  (OUT/'evidence/slice-commands.json').write_text(json.dumps(records,indent=2)+'\n')
  print(code,result.returncode,flush=True)
  if result.returncode:raise SystemExit(result.returncode)
  shutil.move(folder/name,OUT/'sliced-study'/name)

if __name__=='__main__':main()
