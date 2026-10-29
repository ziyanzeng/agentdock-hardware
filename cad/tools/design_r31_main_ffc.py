"""Prepare a 152 mm FFC route family; dimensions in mm, not physical acceptance."""
import sys,json,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
import design_ffc_route as R
p0=np.array([107.4,40,12.7]);p1=np.array([167,11.6,14.7]);d0=np.array([1.,0,0]);w0=np.array([0.,1,0]);ids=[5,2,5,0,4];ds=[d0];ws=[w0];vs=[];coef=[]
for i in ids:
 v,d,w=R.bend(ds[-1],ws[-1],R.OPS[i]);ds.append(d);ws.append(w);vs.append(v);coef.append(R.OPS[i][1]/math.sin(R.OPS[i][0]))
r=np.full(5,2.);A=np.vstack((np.array(ds).T,np.ones(6)))
rows=[]
for L in (141.,143.,147.,151.,155.):
 target=np.r_[p1-p0-np.array(vs).T@r,L-np.dot(r,coef)]-A[:,[0,5]]@np.array([6.,6.]);sol=np.linalg.lstsq(A[:,1:5],target,rcond=None)[0];assert np.linalg.norm(A[:,1:5]@sol-target)<1e-6
 row=dict(ids=ids,length=L,straight=np.r_[6.,sol,6.].tolist(),radii=r.tolist());f=R.make(row,p0,d0,w0,16)
 assert np.linalg.norm(f(L,0)-p1)<1e-7
 boxes=[];errors=[];h=1e-4
 ss=np.linspace(0,L,math.ceil(L/.75)+1);us=np.linspace(-8,8,17)
 for s1,s2 in zip(ss,ss[1:]):
  for u1,u2 in zip(us,us[1:]):
   s=(s1+s2)/2;u=(u1+u2)/2;c=f(s,u);d=(f(s+h,u)-f(s-h,u))/(2*h);w=(f(s,u+h)-f(s,u-h))/(2*h);errors.extend([np.dot(d,d)-1,np.dot(w,w)-1,np.dot(d,w)])
   d/=np.linalg.norm(d);w-=np.dot(w,d)*d;w/=np.linalg.norm(w);basis=np.array([d,w,np.cross(d,w)])
   pts=np.array([f(st,ut) for st in (s1,s,s2) for ut in (u1,u,u2)]);loc=(pts-c)@basis.T;pad=.175+.1+((s2-s1)**2+(u2-u1)**2)/(8*min(r));lo=loc.min(0)-pad;hi=loc.max(0)+pad
   boxes.append(dict(center=(c+((lo+hi)/2)@basis).tolist(),d=d.tolist(),w=w.tolist(),size=(hi-lo).tolist(),s_range=[float(s1),float(s2)],u_range=[float(u1),float(u2)]))
 row['metric_max_error']=max(abs(x) for x in errors);assert row['metric_max_error']<1e-5
 row['boxes']=boxes;row['width_reserve_mm']=16
 ss2=np.linspace(0,L,math.ceil(L/.75)+1);us2=np.linspace(-8,8,17)
 row['surface_grid']=[[f(s,u).tolist() for u in us2] for s in ss2]
 rows.append(row)
out=Path(__file__).resolve().parents[1]/'assemblies/R31-simple/evidence/H04';out.mkdir(exist_ok=True)
(out/'main-152mm-family.json').write_text(json.dumps({'source_native':'assemblies/R31-simple/native/AgentDock_R31_A09_LevelControls.f3d','candidate_mpn':'05-30-D-0152-A-4-06-4-G','total_mm':152,'tolerance_mm':3,'end_straight_mm':6,'radius_design_assumption_mm':2,'engagement_not_measured':True,'candidates':rows},separators=(',',':'))+'\n')
print('Prepared',len(rows),'developable routes')
