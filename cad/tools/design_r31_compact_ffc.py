"""Search finite-radius developable routes for the compact assembly, with rigid endpoints."""
from pathlib import Path
import itertools,json,math,sys
import numpy as np
from scipy.spatial import cKDTree
import design_ffc_route as R
CAD=Path(__file__).resolve().parents[1];OUT=CAD/'assemblies/R31-simple/evidence/A12'
inv=json.loads((OUT/'output-inventory.json').read_text())['bodies']
# Broad-phase ranking only. Exact native solids are used on selected routes.
lo=np.array([r['bounds']['min'] for r in inv]);hi=np.array([r['bounds']['max'] for r in inv])

def search(kind,n):
 if kind=='main':p0=np.array([107.4,39,12.7]);p1=np.array([167,10.6,14.7]);d1=np.array([0.,1,0]);w1=np.array([1.,0,0]);width=16.;rad=2.;lengths=[147.,127.,97.]
 else:p0=np.array([196.4,37,14.7]);p1=np.array([209.1,5.2,20]);d1=np.array([1.,0,0]);w1=np.array([0.,0,1]);width=6.;rad=4.;lengths=[119.]
 d0=np.array([1.,0,0]);w0=np.array([0.,1,0]);best=[];count=0
 for ids in itertools.product(range(8),repeat=n):
  ds=[d0];ws=[w0];vs=[];coef=[];hs=[]
  for i in ids:
   v,d,w=R.bend(ds[-1],ws[-1],R.OPS[i]);vs.append(v);ds.append(d);ws.append(w);coef.append(R.OPS[i][1]/math.sin(R.OPS[i][0]));hs.append(width/2*abs(1/math.tan(R.OPS[i][0])))
  if not np.allclose(ds[-1],d1,atol=1e-7) or not np.allclose(ws[-1],w1,atol=1e-7):continue
  lower=np.array([6+hs[0]]+[hs[j-1]+hs[j]+.6 for j in range(1,n)]+[6+hs[-1]])
  A=np.vstack((np.array(ds).T,np.ones(n+1)));radii=np.full(n,rad)
  if np.linalg.matrix_rank(A)<4:continue
  for L in lengths:
   target=np.r_[p1-p0-np.array(vs).T@radii,L-np.dot(radii,coef)]-A@lower
   for free in itertools.combinations(range(n+1),4):
    af=A[:,free]
    if abs(np.linalg.det(af))<1e-5:continue
    extra=np.linalg.solve(af,target)
    if min(extra)<-1e-6:continue
    straight=lower.copy();straight[list(free)]+=np.maximum(extra,0)
    row=dict(ids=list(ids),length=L,straight=straight.tolist(),radii=radii.tolist(),width_mm=width,p0=p0.tolist(),p1=p1.tolist(),d0=d0.tolist(),w0=w0.tolist())
    f=R.make(row,p0,d0,w0,width)
    # Discard paths leaving the enclosure before evaluating all obstacle boxes.
    ss=np.linspace(0,L,45);pts=np.array([f(s,u) for s in ss for u in (-width/2,0,width/2)])
    if np.any(pts.min(0)<[2.25,2.25,3.3]) or np.any(pts.max(0)>[243.7,121.7,56.5]):continue
    count+=1
    inside=(pts[:,None,:]>lo[None,:,:]+.001)&(pts[:,None,:]<hi[None,:,:]-.001);hit=inside.all(2)
    # Connector engagement is checked separately from cable free span.
    hit[:6,:]=False;hit[-6:,:]=False
    bad=np.any(hit,axis=0);score=(int(np.sum(hit)),int(np.sum(bad)),L)
    if len(best)<12 or score<best[-1][0]:
     if kind=='mic':
      uv=np.array([(s,u) for s in np.linspace(0,L,180) for u in np.linspace(-width/2,width/2,9)])
      dense=np.array([f(s,u) for s,u in uv]);pairs=cKDTree(dense).query_pairs(.9,output_type='ndarray')
      if len(pairs) and np.any(np.linalg.norm(uv[pairs[:,0]]-uv[pairs[:,1]],axis=1)>3):continue
     row['coarse_bbox_hit_paths']=[inv[i]['path']+'/'+inv[i]['name'] for i in np.where(bad)[0]];row['bounds_mm']=[pts.min(0).tolist(),pts.max(0).tolist()]
     best.append((score,row));best.sort(key=lambda x:x[0]);best=best[:12]
  if count and count%100==0:print(kind,n,'in-bounds',count,'best',best[0][0] if best else None,flush=True)
 print(kind,n,'complete',count,'best',[x[0] for x in best[:3]],flush=True)
 return [dict(row,score=score) for score,row in best]
if __name__=='__main__':
 kind=sys.argv[1];n=int(sys.argv[2]);rows=search(kind,n);(OUT/f'{kind}-search-{n}.json').write_text(json.dumps(rows,indent=2)+'\n')
