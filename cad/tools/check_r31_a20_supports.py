"""Check actual support extrusion against the unchanged cylindrical bores and pins."""
from pathlib import Path
import json,math,zipfile,xml.etree.ElementTree as ET
from check_s01_toolpaths import paths
P=Path(__file__).resolve().parents[1]/'assemblies/R31-simple/manufacturing/A20-plate02-repair'
packing=json.loads((P/'evidence/packing.json').read_text());parts={p['assembly_code']:p for p in packing['parts']};locs={p['id']:p for b in packing['plates'] for p in b['parts']}
file=next((P/'print').glob('*.gcode.3mf'))
with zipfile.ZipFile(file) as z:
 settings=json.loads(z.read('Metadata/project_settings.config'));cfg=ET.fromstring(z.read('Metadata/model_settings.config'));gcode=z.read('Metadata/plate_1.gcode').decode();blocks=[p for o in cfg.findall('object') for p in o.findall('part') if p.attrib.get('subtype')=='support_blocker'];assert len(blocks)==36
ox,oy=map(float,settings['extruder_offset'][0].split('x'))
def mapped(code,v):
 p=parts[code];t=p['assembly_to_source_cm'];v=[sum(t[4*k+j]*v[j] for j in range(3))+10*t[4*k+3] for k in range(3)];m=p['orientation']['matrix'];sh=p['orientation']['translation_after_rotation_mm'];q=[sum(v[j]*m[k][j] for j in range(3))+sh[k] for k in range(3)];loc=locs[p['id']]
 if loc['rotate_90']:q=[p['dimensions_mm'][1]-q[1],q[0],q[2]]
 return [q[0]+loc['xy_mm'][0]-ox,q[1]+loc['xy_mm'][1]-oy,q[2]]
bores=[]
def add(code,a,b,r,reason):
 aa,bb=mapped(code,a),mapped(code,b);axis=max(range(3),key=lambda k:abs(aa[k]-bb[k]));bores.append(dict(code=code,a=aa,b=bb,axis=axis,radius=r,reason=reason))
for n,x in enumerate((41,123,205)):
 i=n+1;middle=i==2;sign=-1 if middle else 1;front=79 if middle else 93.28;back=82.48 if middle else 87.8;left=x-20 if n<2 else x-40;hx=left+45 if n<2 else left+15;gy=back+6 if middle else back-4;fy=front+sign*7.8
 for xx in (x-13,x+13):add(f'H-{i}',[xx,gy,6],[xx,gy,9],1.45,'M2.5 foot bore')
 for xx in ((x-11,x+9) if middle else(left+20,left+49)):add(f'L-{i}',[xx,fy,6],[xx,fy,9],1.45,'M2.5 foot bore')
 for zz in (13,47):
  add(f'L-{i}',[hx,front+sign*1.6,zz],[hx,front+sign*4.8,zz],1.5,'locating socket')
  add(f'H-{i}',[hx,front-sign*.1,zz],[hx,front+sign*4.4,zz],1.2,'vertical locating pin')
 dx=82*n
 for yy in (130,154):
  add(f'P-{i}',[70.94+dx,yy,96],[76.94+dx,yy,96],.8,'M2 pilot bore')
  add(f'N-{i}',[78.49+dx,yy,96],[80.99+dx,yy,96],1.15,'M2 clamp bore')
 for yy in (117,134):add(f'P-{i}',[68.55+dx,yy,100],[74.55+dx,yy,100],1.15,'M2 shelf bore')
def d2seg(p,a,b):
 d=[b[k]-a[k] for k in range(2)];l=sum(v*v for v in d);t=max(0,min(1,sum((p[k]-a[k])*d[k] for k in range(2))/l)) if l else 0
 return sum((a[k]+t*d[k]-p[k])**2 for k in range(2))
def boxhit(a,b,lo,hi):
 u,v=0,1
 for k in range(2):
  d=b[k]-a[k]
  if abs(d)<1e-9:
   if a[k]<lo[k] or a[k]>hi[k]:return False
  else:
   aa,bb=(lo[k]-a[k])/d,(hi[k]-a[k])/d;u=max(u,min(aa,bb));v=min(v,max(aa,bb))
   if u>v:return False
 return True
segs=[s for s in paths(gcode) if s['role'].startswith('Support')];hits=[]
for r in bores:
 a,b,k=r['a'],r['b'],r['axis']
 for s in segs:
  # Include half the extrusion width, allowing only 0.05mm numerical edge tolerance.
  radius=r['radius']+s['width']/2-.05
  if k==2:
   if not min(a[2],b[2])+.01<=s['z']<=max(a[2],b[2])-.01:continue
   hit=any(d2seg(a[:2],u,v)<radius**2 for u,v in zip(s['points'],s['points'][1:]))
  else:
   dz=s['z']-a[2]
   if abs(dz)>=radius:continue
   half=math.sqrt(radius**2-dz**2);j=1-k;lo=[0,0];hi=[0,0];lo[k]=min(a[k],b[k])+.01;hi[k]=max(a[k],b[k])-.01;lo[j]=a[j]-half;hi[j]=a[j]+half;hit=any(boxhit(u,v,lo,hi) for u,v in zip(s['points'],s['points'][1:]))
  if hit:hits.append(dict(code=r['code'],reason=r['reason'],z=s['z'],role=s['role'],points=s['points']));break
result=dict(pass_all=not hits,retained_native_blocker_count=len(blocks),screw_bores_checked=30,locating_sockets_checked=6,locating_pins_checked=6,support_path_count=len(segs),hole_or_pin_support_hits=hits,method='Actual support segments and half-line-width envelope against cylindrical bores inside the actual material depth, plus vertical pins; machine XY offset applied.',physical_validation=False)
(P/'evidence/hole-support-qa.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2));assert not hits
