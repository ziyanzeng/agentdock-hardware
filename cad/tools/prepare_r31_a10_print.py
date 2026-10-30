"""Pack the complete A10 printed set and compare conservative/faster X1C slices."""
from pathlib import Path
import argparse,csv,hashlib,json,math,random,shutil,subprocess,zipfile
import xml.etree.ElementTree as ET
import package_r29 as mesh
from review_r31_print import basis,transform,assess,write_stl
from check_p02_print import inspect
CAD=Path(__file__).resolve().parents[1]
OUT=CAD/'assemblies/R31-simple/manufacturing/A10-full'
BASE=CAD/'assemblies/R31-simple/manufacturing/A09-candidate'

def put(n,d):(OUT/'evidence'/n).write_text(json.dumps(d,indent=2)+'\n')
def split_free(free,used):
 x,y,w,h=used;result=[]
 for a,b,c,d in free:
  if x>=a+c-.00001 or x+w<=a+.00001 or y>=b+d-.00001 or y+h<=b+.00001:result.append((a,b,c,d));continue
  if x>a:result.append((a,b,x-a,d))
  if x+w<a+c:result.append((x+w,b,a+c-x-w,d))
  if y>b:result.append((a,b,c,y-b))
  if y+h<b+d:result.append((a,y+h,c,b+d-y-h))
 return [r for i,r in enumerate(result) if r[2]>.01 and r[3]>.01 and not any(i!=j and s[0]<=r[0]+1e-7 and s[1]<=r[1]+1e-7 and s[0]+s[2]>=r[0]+r[2]-1e-7 and s[1]+s[3]>=r[1]+r[3]-1e-7 and (s!=r or j<i) for j,s in enumerate(result))]

def pack(order,mode):
 plates=[]
 for part in order:
  w,h=part['dimensions_mm'][:2];pad=part['padding_mm'];best=None
  for bi,b in enumerate(plates):
   for x,y,fw,fh in b['free']:
    for rot in (False,True):
     ww,hh=(h+2*pad,w+2*pad) if rot else (w+2*pad,h+2*pad)
     if ww>fw+1e-6 or hh>fh+1e-6:continue
     rem=(min(fw-ww,fh-hh),max(fw-ww,fh-hh))
     score=(bi,)+((fw*fh-ww*hh,*rem) if mode==1 else rem)+(y,x)
     if best is None or score<best[0]:best=(score,bi,(x,y,ww,hh),rot)
  if best is None:
   b={'free':split_free([(4,15,248,237)],(0,0,20,30)),'parts':[]};plates.append(b)
   bi=len(plates)-1
   for x,y,fw,fh in b['free']:
    for rot in (False,True):
     ww,hh=(h+2*pad,w+2*pad) if rot else (w+2*pad,h+2*pad)
     if ww<=fw+1e-6 and hh<=fh+1e-6:
      rem=(min(fw-ww,fh-hh),max(fw-ww,fh-hh));score=(bi,)+((fw*fh-ww*hh,*rem) if mode==1 else rem)+(y,x)
      if best is None or score<best[0]:best=(score,bi,(x,y,ww,hh),rot)
  assert best,part['id']
  _,bi,rect,rot=best;b=plates[bi];b['free']=split_free(b['free'],rect)
  b['parts'].append({'id':part['id'],'xy_mm':[rect[0]+pad,rect[1]+pad],'rotate_90':rot,'reserved_rectangle_mm':rect})
 return plates

def prepare():
 for d in ('stl','plates','inputs','projects','print','profiles','images','evidence','baseline'):(OUT/d).mkdir(parents=True,exist_ok=True)
 src=json.loads((BASE/'evidence/part-orientations.json').read_text());cards=json.loads((CAD/'assemblies/R31-simple/evidence/A10/cards.json').read_text())
 cardmap={r['path']:r for r in cards['cards']};parts=[];meshes={}
 for r in src['parts']:
  source=CAD/r['stl'];expected=r['sha256'];ori=r['orientation']
  if r['path'] in cardmap:
   c=cardmap[r['path']];source=CAD/c['stl'];expected=c['sha256']
  assert hashlib.sha256(source.read_bytes()).hexdigest()==expected
  vs,ts,qa=mesh.read_stl(source)
  if r['path'] in cardmap:
   ori=assess(vs,ts,basis((0,1,0)));vs,_=transform(vs,ori['matrix'])
  dest=OUT/'stl'/(r['id']+'.stl');write_stl(dest,vs,ts);data=mesh.read_stl(dest);meshes[r['id']]=data
  is_leaf='Tall_leaf' in r['name']
  parts.append({'id':r['id'],'path':r['path'],'name':r['name'],'dimensions_mm':data[2]['max_mm'],
    'stl':str(dest.relative_to(CAD)),'sha256':data[2]['sha256'],'source_stl':str(source.relative_to(CAD)),
    'source_sha256':expected,'orientation':ori,'brim_mm':0 if is_leaf else 3,'padding_mm':1.1 if is_leaf else 3.6,'quantity':1})
 assert len(parts)==133 and sum(p['brim_mm']==0 for p in parts)==72
 rng=random.Random(17010);trials=[];winner=None
 for trial in range(400):
  if trial<4:
   keys=[lambda p:p['dimensions_mm'][0]*p['dimensions_mm'][1],lambda p:max(p['dimensions_mm'][:2]),lambda p:sum(p['dimensions_mm'][:2]),lambda p:min(p['dimensions_mm'][:2])]
   order=sorted(parts,key=keys[trial],reverse=True)
  else:
   weights={p['id']:rng.uniform(.75,1.25) for p in parts}
   order=sorted(parts,key=lambda p:(p['dimensions_mm'][0]+2*p['padding_mm'])*(p['dimensions_mm'][1]+2*p['padding_mm'])*weights[p['id']],reverse=True)
  plates=pack(order,trial%2);score=(len(plates),sum(max(next(p['dimensions_mm'][2] for p in parts if p['id']==r['id']) for r in b['parts']) for b in plates))
  trials.append({'trial':trial,'plates':len(plates),'sum_max_heights_mm':score[1]})
  if winner is None or score<winner[0]:winner=(score,plates,trial)
 _,plates,trial=winner
 # Sort base plates first so assembly can start while the remaining plates print.
 lookup={p['id']:p for p in parts}
 plates.sort(key=lambda b:(not any('BASE_' in lookup[r['id']]['path'] for r in b['parts']),-max(lookup[r['id']]['dimensions_mm'][2] for r in b['parts'])))
 mesh.OUT=OUT
 for i,b in enumerate(plates,1):
  b.pop('free');code=f'Team17_R31-A10_Plate{i:02d}_QTY1_X1C_PLA_04';b['code']=code
  plate_meshes={};placements=[]
  for r in b['parts']:
   vs,ts,qa=meshes[r['id']]
   if r['rotate_90']:vs=[(qa['max_mm'][1]-y,x,z) for x,y,z in vs]
   plate_meshes[r['id']]=(vs,ts,qa);placements.append({'name':r['id'],'xy_mm':r['xy_mm']})
  mesh.three_mf(code,placements,plate_meshes)
  for a,r in enumerate(b['parts']):
   x,y,w,h=r['reserved_rectangle_mm'];assert x>=4-1e-5 and y>=15-1e-5 and x+w<=252+1e-5 and y+h<=252+1e-5
   assert x>=20-1e-5 or y>=30-1e-5
   for s in b['parts'][a+1:]:
    xx,yy,ww,hh=s['reserved_rectangle_mm'];assert x+w<=xx+1e-5 or xx+ww<=x+1e-5 or y+h<=yy+1e-5 or yy+hh<=y+1e-5
 assert sorted(r['id'] for b in plates for r in b['parts'])==sorted(lookup)
 for n in ('machine.json','filament.json'):shutil.copyfile(BASE/'profiles'/n,OUT/'profiles'/n)
 process=json.loads((BASE/'profiles/process-supported.json').read_text());process['name']='Team17 A10 baseline';(OUT/'profiles/baseline.json').write_text(json.dumps(process,indent=2)+'\n')
 changes={}
 for key,value in {'travel_speed':'400','travel_acceleration':'7000','inner_wall_speed':'100','internal_solid_infill_speed':'100','sparse_infill_speed':'120','default_acceleration':'4000','inner_wall_acceleration':'3000','sparse_infill_acceleration':'4000'}.items():
  changes[key]={'from':process[key],'to':[value]*len(process[key])};process[key]=changes[key]['to']
 process['name']='Team17 A10 Generic PLA balanced faster';(OUT/'profiles/faster.json').write_text(json.dumps(process,indent=2)+'\n')
 put('packing.json',{'revision':'R31-A10','plate_count':len(plates),'part_count':133,'parts':parts,'plates':plates,'trials':trials,'winning_trial':trial,
  'packing':'Maximal free rectangles, 0/90 degree in-plane rotations, 400 deterministic order trials; not a mathematical global optimum.',
  'bounds_policy':'Reserved rectangles within X4..252, Y15..252 (front calibration/purge strip reserved); excludes X<20,Y<30; leaf 1.1 mm margin, all other objects 3.6 mm margin including 3 mm brim.',
  'physical_validation':False})
 put('speed-settings.json',{'changes':changes,'preserved':['0.16 mm layers','4 walls','25% infill','outer wall 40 mm/s at 1000 mm/s2','top 35 mm/s','first layer 20 mm/s','small perimeter slowdown','overhang/bridge slowdown','8 mm3/s flow cap','8 second layer cooling'],'filament_owner_answer':'Generic PLA, brand unknown','physical_quality_verified':False})
 print('PACKED',len(plates),'plates:',[len(b['parts']) for b in plates],flush=True)

def patch_project(path,leaf_ids):
 with zipfile.ZipFile(path) as z:files={n:z.read(n) for n in z.namelist()}
 root=ET.fromstring(files['Metadata/model_settings.config'])
 for obj in root.findall('object'):
  name=next(m.attrib.get('value') for m in obj.findall('metadata') if m.attrib.get('key')=='name')
  if name in leaf_ids:
   ET.SubElement(obj,'metadata',{'key':'brim_type','value':'no_brim'})
   ET.SubElement(obj,'metadata',{'key':'brim_width','value':'0'})
 files['Metadata/model_settings.config']=ET.tostring(root,encoding='utf-8',xml_declaration=True)
 with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
  for n,v in files.items():z.writestr(n,v)

def slice_all(kinds=('project','faster','baseline')):
 packing=json.loads((OUT/'evidence/packing.json').read_text());leaves={p['id'] for p in packing['parts'] if p['brim_mm']==0}
 commands=[];results=[]
 for b in packing['plates']:
  code=b['code']
  for kind in kinds:
   folder=OUT/'evidence/cli-output'/kind/code;folder.mkdir(parents=True,exist_ok=True)
   profile='baseline' if kind=='baseline' else 'faster';filename=code+('.3mf' if kind=='project' else '.gcode.3mf')
   source=OUT/'plates'/(code+'.3mf') if kind=='project' else OUT/'projects'/(code+'.3mf')
   command=['/Applications/BambuStudio.app/Contents/MacOS/BambuStudio','--datadir','/tmp/agentdock-a10-print-config','--debug','2','--load-settings',str(OUT/'profiles/machine.json')+';'+str(OUT/'profiles'/(profile+'.json')),'--load-filaments',str(OUT/'profiles/filament.json'),'--curr-bed-type','Textured PEI Plate','--arrange','0','--orient','0']
   if kind!='project':command+=['--slice','0']
   command+=['--outputdir',str(folder),'--export-3mf',filename,str(source)]
   with (OUT/'evidence'/(code+'-'+kind+'.log')).open('w') as log:r=subprocess.run(command,stdout=log,stderr=subprocess.STDOUT)
   commands.append({'command':command,'returncode':r.returncode});put('slice-commands.json',commands)
   assert r.returncode==0,(code,kind,r.returncode)
   dest=OUT/('projects' if kind=='project' else 'print' if kind=='faster' else 'baseline')/filename;shutil.move(folder/filename,dest)
   if kind=='project':patch_project(dest,leaves);continue
   review=inspect(OUT,dest,len(b['parts']),code+'-'+kind,'Bambu Lab X1 Carbon')
   # The stock machine profile applies a 2 mm Y extruder offset; audit actual G-code space too.
   assert review['extrusion_width_bounds_mm'][0][1]>=13.5
   review['front_purge_strip_clear']=True
   report=json.loads((folder/'result.json').read_text())['sliced_plates'][0]
   review.update(code=code,kind=kind,warnings=report['warning_message'],feature_type_times=report['feature_type_times'],support_path_count=sum(v for k,v in review['role_path_counts'].items() if k.startswith('Support')))
   assert review['support_path_count']==0 and not review['warnings'],review['warnings']
   results.append(review);put('toolpath-qa.json',{'plates':results,'physical_validation':False})
   print(code,kind,review['grams'],'g',review['print_seconds'],'s',flush=True)
 assert len(results)==sum(kind!='project' for kind in kinds)*len(packing['plates'])
 put('toolpath-qa.json',{'pass':True,'plates':results,'physical_validation':False,'print_job_sent':False})

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--slice-only',action='store_true');a=p.parse_args()
 if a.slice_only:slice_all()
 else:prepare()
