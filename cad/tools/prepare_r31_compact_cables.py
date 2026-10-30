from pathlib import Path
import json,math
import numpy as np
import design_ffc_route as R
CAD=Path(__file__).resolve().parents[1];OUT=CAD/'assemblies/R31-simple/evidence/A12'
rows=[]
for kind in ('main','mic'):
 candidates=json.loads((OUT/f'{kind}-search-5.json').read_text())
 candidates=[r for r in candidates if r['length']==(147 if kind=='main' else 119)][:4]
 for k,row in enumerate(candidates):
  p0=np.array(row['p0']);d0=np.array(row['d0']);w0=np.array(row['w0']);width=row['width_mm'];L=row['length'];f=R.make(row,p0,d0,w0,width);h=1e-4;boxes=[];errs=[]
  ss=np.linspace(0,L,math.ceil(L/.65)+1);us=np.linspace(-width/2,width/2,math.ceil(width/.65)+1)
  for s1,s2 in zip(ss,ss[1:]):
   for u1,u2 in zip(us,us[1:]):
    s=(s1+s2)/2;u=(u1+u2)/2;c=f(s,u);d=(f(s+h,u)-f(s-h,u))/(2*h);w=(f(s,u+h)-f(s,u-h))/(2*h);errs.extend([np.dot(d,d)-1,np.dot(w,w)-1,np.dot(d,w)])
    d/=np.linalg.norm(d);w-=np.dot(w,d)*d;w/=np.linalg.norm(w);basis=np.array([d,w,np.cross(d,w)]);pts=np.array([f(st,ut) for st in (s1,s,s2) for ut in (u1,u,u2)]);loc=(pts-c)@basis.T;pad=.175+.1+((s2-s1)**2+(u2-u1)**2)/(8*min(row['radii']));lo=loc.min(0)-pad;hi=loc.max(0)+pad
    boxes.append(dict(center=(c+((lo+hi)/2)@basis).tolist(),d=d.tolist(),w=w.tolist(),size=(hi-lo).tolist(),s_range=[float(s1),float(s2)],u_range=[float(u1),float(u2)]))
  row.update(id=f'{kind}-{k}',kind=kind,boxes=boxes,metric_max_error=max(abs(v) for v in errs));assert row['metric_max_error']<1e-5
  ss=np.linspace(0,L,math.ceil(L/.75)+1);us=np.linspace(-width/2,width/2,math.ceil(width)+1);verts=[];tris=[];cols=len(us);layers=len(ss)*cols
  for side in (-1,1):
   for s in ss:
    for u in us:
     d=(f(s+h,u)-f(s-h,u))/(2*h);w=(f(s,u+h)-f(s,u-h))/(2*h);normal=np.cross(d,w);normal/=np.linalg.norm(normal);verts.append((f(s,u)+side*.135*normal).tolist())
  for i in range(len(ss)-1):
   for j in range(cols-1):
    a=i*cols+j;b=a+cols;c=b+1;d=a+1;tris.extend([[a,d,c],[a,c,b],[a+layers,b+layers,c+layers],[a+layers,c+layers,d+layers]])
  boundary=list(range(cols))+[i*cols+cols-1 for i in range(1,len(ss))]+list(range(layers-2,layers-cols-1,-1))+[i*cols for i in range(len(ss)-2,0,-1)]
  for a,b in zip(boundary,boundary[1:]+boundary[:1]):tris.extend([[a,a+layers,b],[b,a+layers,b+layers]])
  row['mesh']={'vertices_mm':verts,'triangles':tris};rows.append(row)
(OUT/'cable-candidates.json').write_text(json.dumps({'routes':rows,'physical_validation':False},separators=(',',':'))+'\n')
print([(r['id'],len(r['boxes']),r['metric_max_error']) for r in rows])
