"""Check finite-radius cable references for remote self-overlap and closed meshes."""
from pathlib import Path
import json,sys
import numpy as np
P=Path(__file__).resolve().parents[1]/'assemblies/R31-simple/evidence/A12'
chosen={r['id'] for r in json.loads((P/'selected-cables.json').read_text())['routes']}
routes=[r for r in json.loads((P/'cable-candidates.json').read_text())['routes'] if r['id'] in chosen or '--all' in sys.argv]
results=[];boxes=[]
for r in routes:
 bs=r['boxes'];cs=np.array([b['center'] for b in bs]);ds=np.array([b['d'] for b in bs]);ws=np.array([b['w'] for b in bs]);axes=np.stack((ds,ws,np.cross(ds,ws)),axis=1);hs=np.array([b['size'] for b in bs])/2;ext=np.einsum('bi,bij->bj',hs,np.abs(axes));lo=cs-ext;hi=cs+ext;s=np.array([b['s_range'] for b in bs]);u=np.array([b['u_range'] for b in bs]);tested=0;hits=[]
 for i in range(len(bs)):
  sd=np.maximum(0,np.maximum(s[i,0]-s[:,1],s[:,0]-s[i,1]));ud=np.maximum(0,np.maximum(u[i,0]-u[:,1],u[:,0]-u[i,1]));mask=(np.arange(len(bs))>i)&(np.hypot(sd,ud)>3);tested+=int(mask.sum());mask &= np.all(hi>=lo[i],axis=1)&np.all(lo<=hi[i],axis=1)
  for j in np.flatnonzero(mask):
   A,B=axes[i],axes[j];v=np.vstack((A,B,np.cross(A[:,None,:],B[None,:,:]).reshape(-1,3)));v=v[np.linalg.norm(v,axis=1)>1e-7]
   if not np.any(np.abs(v@(cs[j]-cs[i]))>np.abs(v@A.T)@hs[i]+np.abs(v@B.T)@hs[j]+1e-8):hits.append([int(i),int(j)])
 edges={};m=r['mesh']
 for t in m['triangles']:
  for a,b in zip(t,t[1:]+t[:1]):edges.setdefault(tuple(sorted((a,b))),[]).append((a,b))
 bad=[e for e,v in edges.items() if len(v)!=2 or v[0]!=v[1][::-1]]
 vs=np.array(m['vertices_mm']);ts=np.array(m['triangles']);volume=float(np.sum(np.einsum('ij,ij->i',vs[ts[:,0]],np.cross(vs[ts[:,1]],vs[ts[:,2]])))/6)
 results.append(dict(id=r['id'],pass_all=not hits and not bad and volume>0,remote_overlap_pairs=hits,nonlocal_pairs_tested=tested,mesh_bad_edges=len(bad),mesh_volume_mm3=volume,metric_error=r['metric_max_error'],min_radius_mm=min(r['radii'])))
 boxes.append((lo.min(0),hi.max(0)));print(r['id'],'remote overlaps',len(hits),'mesh bad edges',len(bad),flush=True)
separated=bool(len(boxes)==2 and np.any((boxes[0][1]<boxes[1][0])|(boxes[1][1]<boxes[0][0])))
report=dict(pass_all=all(r['pass_all'] for r in results) and separated and len(results)==2,routes=results,routes_mutually_disjoint_bounds=separated,scope='Conservative patch SAT beyond 3 mm in material coordinates; closed oriented mesh. Does not validate vendor bend radius, engagement, retention, or physical installation.',physical_validation=False)
(P/('all-cable-self-qa.json' if '--all' in sys.argv else 'self-and-mesh-qa.json')).write_text(json.dumps(report,indent=2)+'\n')
if '--all' not in sys.argv:assert report['pass_all']
