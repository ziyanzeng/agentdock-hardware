"""Check nonadjacent material patches of the current main FFC route family."""
import json,math,sys
from pathlib import Path
import numpy as np
p=Path(__file__).resolve().parents[1]/'assemblies/R31-simple/evidence/H04';rows=[]
for r in json.loads((p/'main-152mm-family.json').read_text())['candidates']:
 bs=r['boxes'];cs=np.array([b['center'] for b in bs]);ds=np.array([b['d'] for b in bs]);ws=np.array([b['w'] for b in bs]);axes=np.stack((ds,ws,np.cross(ds,ws)),axis=1);hs=np.array([b['size'] for b in bs])/2;ext=np.einsum('bi,bij->bj',hs,np.abs(axes));lo=cs-ext;hi=cs+ext;s=np.array([b['s_range'] for b in bs]);u=np.array([b['u_range'] for b in bs]);tested=0;hits=[]
 for i in range(len(bs)):
  sd=np.maximum(0,np.maximum(s[i,0]-s[:,1],s[:,0]-s[i,1]));ud=np.maximum(0,np.maximum(u[i,0]-u[:,1],u[:,0]-u[i,1]));mask=(np.arange(len(bs))>i)&(np.hypot(sd,ud)>3);tested+=int(mask.sum());mask &= np.all(hi>=lo[i],axis=1)&np.all(lo<=hi[i],axis=1)
  for j in np.flatnonzero(mask):
   A,B=axes[i],axes[j];v=np.vstack((A,B,np.cross(A[:,None,:],B[None,:,:]).reshape(-1,3)));v=v[np.linalg.norm(v,axis=1)>1e-7]
   apart=np.any(np.abs(v@(cs[j]-cs[i]))>np.abs(v@A.T)@hs[i]+np.abs(v@B.T)@hs[j]+1e-8)
   if not apart:hits.append([int(i),int(j)])
 rows.append({'external_mm':r['length'],'nonlocal_pairs_tested':tested,'overlap_count':len(hits),'overlaps':hits,'pass':not hits});print(r['length'],len(hits))
(p/'self-clearance.json').write_text(json.dumps({'scope':'SAT of inflated strip patch boxes separated by >3 mm in material coordinates; not physical bend/retention qualification.','routes':rows},indent=2)+'\n')
