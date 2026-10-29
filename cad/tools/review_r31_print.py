"""Screen rigid print orientations from native meshes; do not release a print job."""
from pathlib import Path
import hashlib
import json
import math
import struct
from package_r29 import read_stl

CAD=Path(__file__).resolve().parents[1]
OUT=CAD/'assemblies/R31-simple/manufacturing/A06-orientation-review'

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def unit(a):
 length=math.sqrt(dot(a,a));return tuple(x/length for x in a)
def basis(up):
 w=unit(up);a=(1,0,0) if abs(w[0])<.9 else (0,1,0)
 u=unit(sub(a,tuple(dot(a,w)*x for x in w)));v=cross(w,u)
 return (u,v,w)
def transform(vertices,matrix):
 result=[tuple(dot(p,r) for r in matrix) for p in vertices]
 shift=[-min(p[i] for p in result) for i in range(3)]
 return [tuple(p[i]+shift[i] for i in range(3)) for p in result],shift

def assess(vertices,triangles,matrix):
 points,shift=transform(vertices,matrix);dimensions=[max(p[i] for p in points) for i in range(3)]
 down=contact=0.0
 for a,b,c in triangles:
  p,q,r=points[a],points[b],points[c];normal=cross(sub(q,p),sub(r,p));length=math.sqrt(dot(normal,normal))
  if length<1e-10:continue
  if normal[2]/length<-.7071068:
   if max(p[2],q[2],r[2])<.03:contact+=length/2
   elif max(p[2],q[2],r[2])>.21:down+=length/2
 return {'matrix':matrix,'translation_after_rotation_mm':shift,'dimensions_mm':dimensions,
         'bed_contact_mm2':contact,'steep_downward_area_above_first_layer_mm2':down,
         'within_240mm_square':max(dimensions[:2])<=240,'height_mm':dimensions[2]}

def write_stl(path,vertices,triangles):
 raw=bytearray(b'AgentDock rigid orientation only; not a print release'.ljust(80,b' '));raw.extend(struct.pack('<I',len(triangles)))
 for a,b,c in triangles:
  p,q,r=vertices[a],vertices[b],vertices[c];n=unit(cross(sub(q,p),sub(r,p)))
  raw.extend(struct.pack('<12fH',*n,*p,*q,*r,0))
 path.write_bytes(raw)

def main():
 source=json.loads((OUT/'evidence/native-bodies.json').read_text());report=[]
 (OUT/'oriented-stl').mkdir(exist_ok=True)
 for row in source['bodies']:
  path=OUT/row['stl'];assert hashlib.sha256(path.read_bytes()).hexdigest()==row['stl_sha256']
  vertices,triangles,qa=read_stl(path)
  assert abs(qa['volume_mm3']/row['volume_mm3']-1)<.003,(row['id'],'volume mismatch')
  directions=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
  for p in sorted(row['planes'],key=lambda p:-p['area_mm2'])[:16]:
   w=tuple(-x for x in p['normal'])
   if not any(dot(w,q)>.999999 for q in directions):directions.append(w)
  choices=[assess(vertices,triangles,basis(w)) for w in directions]
  usable=[x for x in choices if x['within_240mm_square'] and x['bed_contact_mm2']>1]
  assert usable,(row['id'],'no bed contact / no bed fit')
  # Minimize unsupported geometry first, then prefer a broad seating face and a low part.
  best=min(usable,key=lambda x:(round(x['steep_downward_area_above_first_layer_mm2'],2),-round(x['bed_contact_mm2'],1),round(x['height_mm'],2)))
  points,_=transform(vertices,best['matrix']);dest=OUT/'oriented-stl'/(row['id']+'.stl');write_stl(dest,points,triangles)
  _,_,oriented_qa=read_stl(dest)
  assert abs(oriented_qa['volume_mm3']/qa['volume_mm3']-1)<.0001
  assert max(abs(x) for x in oriented_qa['min_mm'])<.001
  report.append({k:row[k] for k in ('id','path','name','changed','old_family','faces','volume_mm3')}|{
    'source_stl_sha256':row['stl_sha256'],'mesh_qa':qa,'selected':best,'all_candidates':choices,
    'oriented_stl':str(dest.relative_to(OUT)),'oriented_stl_sha256':oriented_qa['sha256'],
    'support_free_proven':False,'physical_validation':False})
 result={'native_sha256':source['source_sha256'],'body_count':len(report),'source_unchanged':True,
   'method':'Mesh triangles above 0.21 mm with outward normal Z < -cos(45 deg); planar-face and six-axis candidate orientations. Bed contact threshold 0.03 mm. Rigid transforms only.',
   'limits':['Downward area is a screening metric, not a support, bridging, layer adhesion or printing pass.',
             '240 mm square is a conservative review footprint, not proof against every machine exclusion zone.',
             'Candidate orientation may need alteration for bore fit, seam placement, first-layer expansion or functional strength.'],
   'bodies':report}
 (OUT/'evidence/orientation-screen.json').write_text(json.dumps(result,indent=2)+'\n')
 print('Screened',len(report),'bodies; closed single shells; rigid volume preserved.')
 print('Changed members with steep downward area > 0.5 mm2:')
 for r in report:
  if r['changed'] and r['selected']['steep_downward_area_above_first_layer_mm2']>.5:
   print(r['id'],r['path'],round(r['selected']['steep_downward_area_above_first_layer_mm2'],3),'mm2')
 print('Retained candidates:',sum(not r['changed'] for r in report))

if __name__=='__main__':main()
