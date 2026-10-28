"""Check remote strip patches and mesh topology; physical bending remains open."""
import json,math,sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
from design_ffc_route import mesh,selected_route
out=Path(__file__).resolve().parents[1]/'assemblies/R30-serviceable/evidence/H02'
data=json.loads((out/'mic-selected-family.json').read_text());results=[]
for r in data['candidates']:
 bs=[]
 for b in r['boxes']:
  d=np.array(b['d']);w=np.array(b['w']);axes=np.array([d,w,np.cross(d,w)])
  h=np.array(b['size'])/2;c=np.array(b['center']);extent=h@np.abs(axes)
  bs.append((c,axes,h,c-extent,c+extent,b))
 tested=0;hits=[]
 for i,(c,A,h,lo,hi,b) in enumerate(bs):
  for j in range(i+1,len(bs)):
   cc,B,hh,llo,hhi,bb=bs[j]
   ds=max(0,b['s_range'][0]-bb['s_range'][1],bb['s_range'][0]-b['s_range'][1])
   du=max(0,b['u_range'][0]-bb['u_range'][1],bb['u_range'][0]-b['u_range'][1])
   if math.hypot(ds,du)<=3:continue
   tested+=1
   if np.any(hi<llo) or np.any(hhi<lo):continue
   delta=cc-c;axes=list(A)+list(B)+[np.cross(a,bb) for a in A for bb in B]
   apart=any(abs(np.dot(delta,v))>np.dot(h,np.abs(A@v))+np.dot(hh,np.abs(B@v))+1e-8 for v in axes if np.linalg.norm(v)>1e-7)
   if not apart:hits.append([i,j])
 results.append({'id':r['id'],'nonlocal_pairs_tested':tested,'overlapping_nonlocal_boxes':hits,'pass':not hits})
 print(r['id'],tested,'hits',len(hits))
m=mesh(selected_route(119));edges={}
for tr in m['triangles']:
 for a,b in zip(tr,tr[1:]+tr[:1]):edges.setdefault(tuple(sorted((a,b))),[]).append((a,b))
bad=[e for e,v in edges.items() if len(v)!=2 or v[0]!=v[1][::-1]]
assert not bad,bad[:10]
vs=np.array(m['vertices_mm']);ts=np.array(m['triangles']);v=float(np.sum(np.einsum('ij,ij->i',vs[ts[:,0]],np.cross(vs[ts[:,1]],vs[ts[:,2]])))/6)
assert v>0
(out/'mic-selected-mesh.json').write_text(json.dumps(m,separators=(',',':'))+'\n')
(out/'self-and-mesh-qa.json').write_text(json.dumps({'routes':results,'self_check_scope':'SAT of conservative strip patch boxes for material-domain separation >3 mm. Neighboring material excluded; local radius >=4 mm and half-thickness .175 mm. This is not a general mesh triangle self-intersection test.','mesh':{'vertices':len(vs),'triangles':len(ts),'edge_count':len(edges),'closed_oriented_edges':True,'volume_mm3':v,'analytical_strip_volume_mm3':119*6*.27,'printable_part':False}},indent=2)+'\n')
