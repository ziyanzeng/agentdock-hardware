"""Orient and pack the compact full assembly into X1C plates; never dispatch a job."""
from pathlib import Path
import json,random,shutil,hashlib,argparse,zipfile,subprocess
from check_p02_print import inspect
from check_s01_toolpaths import paths
import xml.etree.ElementTree as ET
import package_r29 as mesh
import prepare_r31_a10_print as previous
from review_r31_print import transform,assess,basis,write_stl
CAD=Path(__file__).resolve().parents[1]
OUT=CAD/'assemblies/R31-simple/manufacturing/A19-twelve-home'
SOURCE=CAD/'assemblies/R31-simple/evidence/A19'

def put(n,v):(OUT/'evidence'/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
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
   b={'free':split_free([(1.5,15,253,237.5)],(0,0,20,30)),'parts':[]};plates.append(b)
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
 for d in ('stl','plates','projects','print','profiles','images','evidence'):(OUT/d).mkdir(parents=True,exist_ok=True)
 source=json.loads((SOURCE/'parts.json').read_text())['parts'];parts=[];meshes={};qa=[]
 colors={r['id']:r for r in json.loads((SOURCE/'appearance-inventory.json').read_text())}
 for row in source:
  if 'blue' in colors[row['id']]['appearance'].lower():continue
  row=dict(row);path=CAD/row['source_stl'];assert hashlib.sha256(path.read_bytes()).hexdigest()==row['source_sha256']
  vs,ts,check=mesh.read_stl(path);is_leaf='Compact_leaf' in row['name'];choices=[assess(vs,ts,row['orientation']['matrix'])]
  if not is_leaf:
   choices += [assess(vs,ts,basis(up)) for up in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]
  allowed=[c for c in choices if max(c['dimensions_mm'][:2])<=246.01 and c['bed_contact_mm2']>1]
  ori=min(allowed,key=lambda c:(round(c['steep_downward_area_above_first_layer_mm2'],1),-round(c['bed_contact_mm2'],1),c['height_mm']))
  code=row.get('assembly_code','')
  if code.startswith('F-'):ori=assess(vs,ts,basis((0,0,1)))
  if code.startswith('L-'):ori=assess(vs,ts,basis((0,0,1)))
  if code.startswith('P-'):ori=assess(vs,ts,basis((1,0,0)))
  if code=='R-1':ori=assess(vs,ts,basis((0,-1,0)))
  # A and B card exteriors must lie on the bed, so their internal recesses face up.
  if 'NFC_CARD' in row['path']:ori=choices[0]
  vertices,_=transform(vs,ori['matrix']);dest=OUT/'stl'/(row['id']+'.stl');write_stl(dest,vertices,ts);data=mesh.read_stl(dest);meshes[row['id']]=data;qa.append(data[2])
  row.update(stl=str(dest.relative_to(CAD)),sha256=data[2]['sha256'],orientation=ori,dimensions_mm=data[2]['max_mm'],brim_mm=0 if is_leaf else 3,padding_mm=1.1 if is_leaf else 5.8 if code.startswith(('C-','H-','L-','N-','P-','R-')) else 3.5)
  appearance=colors[row['id']]['appearance'].lower()
  group='Orange' if is_leaf or 'NFC_CARD' in row['path'] or 'orange' in appearance else 'Blue' if 'blue' in appearance else None
  assert group,(row['id'],appearance)
  row.update(print_color=group,fusion_appearance=colors[row['id']]['appearance']);parts.append(row)
 assert len(parts)==63 and sum(p['brim_mm']==0 for p in parts)==36
 rng=random.Random(18018);trials=[];plates=[];lookup={p['id']:p for p in parts}
 for group in ('Orange',):
  subset=[p for p in parts if p['print_color']==group];winner=None
  for trial in range(600):
   weights={p['id']:1 if trial<4 else rng.uniform(.7,1.3) for p in subset}
   keys=[lambda p:p['dimensions_mm'][0]*p['dimensions_mm'][1],lambda p:max(p['dimensions_mm'][:2]),lambda p:sum(p['dimensions_mm'][:2]),lambda p:min(p['dimensions_mm'][:2])]
   order=sorted(subset,key=keys[trial] if trial<4 else lambda p:(p['dimensions_mm'][0]+2*p['padding_mm'])*(p['dimensions_mm'][1]+2*p['padding_mm'])*weights[p['id']],reverse=True)
   candidates=pack(order,trial%2);score=(len(candidates),sum(max(lookup[r['id']]['dimensions_mm'][2] for r in b['parts']) for b in candidates))
   trials.append(dict(color=group,trial=trial,plate_count=len(candidates),sum_max_heights_mm=score[1]))
   if winner is None or score<winner[0]:winner=(score,candidates,trial)
  _,candidates,trial=winner;candidates.sort(key=lambda b:(not any('BASE_' in lookup[r['id']]['path'] for r in b['parts']),-max(lookup[r['id']]['dimensions_mm'][2] for r in b['parts'])))
  for b in candidates:b['print_color']=group;b['winning_trial']=trial
  plates+=candidates
 mesh.OUT=OUT
 for i,b in enumerate(plates,4):
  b.pop('free');b['code']=f"Team17_R31-A19_Plate{i:02d}_{b['print_color']}_QTY1_X1C_PLA_04";pm={};locations=[]
  for r in b['parts']:
   vs,ts,q=meshes[r['id']]
   if r['rotate_90']:vs=[(q['max_mm'][1]-y,x,z) for x,y,z in vs]
   pm[r['id']]=(vs,ts,q);locations.append(dict(name=r['id'],xy_mm=r['xy_mm']))
  mesh.three_mf(b['code'],locations,pm)
  for j,r in enumerate(b['parts']):
   x,y,w,h=r['reserved_rectangle_mm'];assert x>=1.5-1e-5 and y>=15-1e-5 and x+w<=254.5+1e-5 and y+h<=252.5+1e-5
   assert x>=20-1e-5 or y>=30-1e-5
   for t in b['parts'][j+1:]:
    a,c,d,e=t['reserved_rectangle_mm'];assert x+w<=a+1e-5 or a+d<=x+1e-5 or y+h<=c+1e-5 or c+e<=y+1e-5
 assert sorted(r['id'] for b in plates for r in b['parts'])==sorted(lookup)
 from uniform_r31_speed import PROCESS_CHANGES
 for name,source_name in (('machine','machine'),('filament','filament'),('faster','process')):
  data=json.loads((CAD/'assemblies/R31-simple/manufacturing/A14-S02-speed/profiles'/(source_name+'.json')).read_text())
  if name=='faster':data.update(PROCESS_CHANGES);data['name']='Team17 A19 uniform travel and extrusion'
  (OUT/'profiles'/(name+'.json')).write_text(json.dumps(data,indent=2)+'\n')
 put('mesh-qa.json',dict(pass_all=True,files=qa,physical_validation=False))
 put('packing.json',dict(revision='R31-A19',part_count=len(parts),plate_count=len(plates),parts=parts,plates=plates,trials=trials,packing='Only the remaining orange batch is repacked; original A18 Blue plates 01/02/03 are frozen. Maximal free rectangles, 600 deterministic trials; no global optimum claimed.',bounds_policy='X1.5..254.5 Y15..252.5 excluding X<20,Y<30. Non-leaf 3.5mm margin includes 3mm brim; support-bearing C/H/L/N/P/R use 5.8mm to contain support brims. Leaf margin 1.1mm, no brim.',physical_validation=False))
 print('PACKED',len(plates),[len(b['parts']) for b in plates],flush=True)
 print('Unsupported-area screening:',[(p['id'],round(p['orientation']['steep_downward_area_above_first_layer_mm2'],1)) for p in parts if p['orientation']['steep_downward_area_above_first_layer_mm2']>2],flush=True)

def slice_all(kinds=('project','faster','baseline')):
 packing=json.loads((OUT/'evidence/packing.json').read_text());leaves={p['id'] for p in packing['parts'] if p['brim_mm']==0}
 commands=[];results=[]
 for color,hexcode in [('Blue','#315D7C'),('Orange','#ED7B24')]:
  filament=json.loads((OUT/'profiles/filament.json').read_text());filament['filament_colour']=[hexcode];(OUT/'profiles'/('filament-'+color+'.json')).write_text(json.dumps(filament,indent=2)+'\n')
 for b in packing['plates']:
  code=b['code']
  for kind in kinds:
   folder=OUT/'evidence/cli-output'/kind/code;folder.mkdir(parents=True,exist_ok=True)
   profile='baseline' if kind=='baseline' else 'faster';filename=code+('.3mf' if kind=='project' else '.gcode.3mf')
   source=OUT/'plates'/(code+'.3mf') if kind=='project' else OUT/'projects'/(code+'.3mf')
   command=['/Applications/BambuStudio.app/Contents/MacOS/BambuStudio','--datadir','/tmp/agentdock-a10-print-config','--debug','2','--load-settings',str(OUT/'profiles/machine.json')+';'+str(OUT/'profiles'/(profile+'.json')),'--load-filaments',str(OUT/'profiles'/('filament-'+b['print_color']+'.json')),'--curr-bed-type','Textured PEI Plate','--arrange','0','--orient','0']
   if kind!='project':command+=['--slice','0']
   command+=['--outputdir',str(folder),'--export-3mf',filename,str(source)]
   with (OUT/'evidence'/(code+'-'+kind+'.log')).open('w') as log:r=subprocess.run(command,stdout=log,stderr=subprocess.STDOUT)
   commands.append({'command':command,'returncode':r.returncode});put('slice-commands.json',commands)
   assert r.returncode==0,(code,kind,r.returncode)
   dest=OUT/('projects' if kind=='project' else 'print' if kind=='faster' else 'baseline')/filename;shutil.move(folder/filename,dest)
   if kind=='project':patch_project(dest,leaves,b['print_color']);continue
   review=inspect(OUT,dest,len(b['parts']),code+'-'+kind,'Bambu Lab X1 Carbon')
   # The stock machine profile applies a 2 mm Y extruder offset; audit actual G-code space too.
   assert review['extrusion_width_bounds_mm'][0][1]>=13.5
   review['front_purge_strip_clear']=True
   report=json.loads((folder/'result.json').read_text())['sliced_plates'][0]
   review.update(code=code,kind=kind,warnings=report['warning_message'],feature_type_times=report['feature_type_times'],support_path_count=sum(v for k,v in review['role_path_counts'].items() if k.startswith('Support')))
   assert not review['warnings'],review['warnings']
   if review['support_path_count']:
    review['support_scope']='Accessible printed-frame overhangs; per-plate support preview required'
   else:review['support_scope']='none'
   results.append(review);put('toolpath-qa.json',{'plates':results,'physical_validation':False})
   print(code,kind,review['grams'],'g',review['print_seconds'],'s',flush=True)
 assert len(results)==sum(kind!='project' for kind in kinds)*len(packing['plates'])
 put('toolpath-qa.json',{'pass':True,'plates':results,'physical_validation':False,'print_job_sent':False})


if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--slice',action='store_true');args=a.parse_args()
 if args.slice:
  original_patch=previous.patch_project
  def patch(path,leaves,color):
   original_patch(path,leaves)
   with zipfile.ZipFile(path) as z:files={n:z.read(n) for n in z.namelist()}
   settings=json.loads(files['Metadata/project_settings.config']);settings['filament_colour']=['#ED7B24' if color=='Orange' else '#315D7C'];files['Metadata/project_settings.config']=json.dumps(settings,indent=2).encode()
   root=ET.fromstring(files['Metadata/model_settings.config'])
   for obj in root.findall('object'):
    name=next(m.attrib.get('value') for m in obj.findall('metadata') if m.attrib.get('key')=='name')
    if name in ('R31-P105','R31-P091','R31-P092'):
     # Base opening roofs bridge; cover hooks have only 0.8 mm horizontal lips.
     ET.SubElement(obj,'metadata',{'key':'enable_support','value':'0'})
   files['Metadata/model_settings.config']=ET.tostring(root,encoding='utf-8',xml_declaration=True)
   with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
    for n,v in files.items():z.writestr(n,v)
  previous.patch_project=patch
  patch_project=patch;slice_all(('project','faster'))
  for log in (OUT/'evidence').glob('*.log'):log.write_text('\n'.join(line.rstrip() for line in log.read_text().splitlines())+'\n')
 else:prepare()
