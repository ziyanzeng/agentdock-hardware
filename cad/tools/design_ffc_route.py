"""Developable finite-radius FFC route study; NumPy runs outside Fusion.

A strip is bent onto cylinders around oblique material axes. Each cylinder and
its tangent planes preserve the flat-sheet metric; an edgewise centerline sweep
would not. Only this finite family is searched, not every possible cable shape.
Radius >= 4 mm is a provisional design constraint, not manufacturer acceptance.
"""
import numpy as np, math,itertools,json
PI=math.pi
OPS=[(g,PI,k) for g in (PI/4,3*PI/4) for k in (-1,1)]+[(PI/2,t,k) for t in (PI/2,PI) for k in (-1,1)]
def bend(d,w,op):
 g,t,k=op;n=np.cross(d,w);a=math.cos(g)*d+math.sin(g)*w;b=math.sin(g)*d-math.cos(g)*w
 v=b*math.sin(t)+k*n*(1-math.cos(t))+a*t*math.cos(g)/math.sin(g)
 b2=math.cos(t)*b+k*math.sin(t)*n
 return v,math.cos(g)*a+math.sin(g)*b2,math.sin(g)*a-math.cos(g)*b2

def candidates(p0,p1,d0,w0,d1,w1,width,nfold):
 count=0;ans=[]
 for ids in itertools.product(range(len(OPS)),repeat=nfold):
  ds=[d0];ws=[w0];vs=[];hs=[];coef=[]
  for i in ids:
   op=OPS[i];v,d,w=bend(ds[-1],ws[-1],op);vs.append(v);ds.append(d);ws.append(w);hs.append(width/2*abs(1/math.tan(op[0])));coef.append(op[1]/math.sin(op[0]))
  if not np.allclose(ds[-1],d1,atol=1e-7) or not np.allclose(ws[-1],w1,atol=1e-7):continue
  count+=1
  lmin=np.array([8+hs[0]]+[hs[j-1]+hs[j]+1 for j in range(1,nfold)]+[8+hs[-1]])
  A=np.array(ds+vs).T;lower=np.r_[lmin,np.full(nfold,4.)];target=p1-p0-A@lower
  rank=np.linalg.matrix_rank(A)
  for free in itertools.combinations(range(2*nfold+1),rank):
   xx=np.linalg.lstsq(A[:,free],target,rcond=None)[0]
   if min(xx)<-1e-6 or np.linalg.norm(A[:,free]@xx-target)>1e-5:continue
   value=lower.copy();value[list(free)]+=np.maximum(xx,0);length=np.dot(value,np.r_[np.ones(nfold+1),coef])
   if length>180:continue
   ans.append(dict(ids=ids,length=length,straight=value[:nfold+1].tolist(),radii=value[nfold+1:].tolist()))
 return sorted(ans,key=lambda x:x['length']),count

def make(route,p0,d0,w0,width):
 ds=[d0];ws=[w0];origins=[];starts=[];ss=0.;p=p0.copy()
 for i,r,l in zip(route['ids'],route['radii'],route['straight']):
  ss+=l;p=p+l*ds[-1];origins.append(p.copy());starts.append(ss);v,d,w=bend(ds[-1],ws[-1],OPS[i]);p=p+r*v;ss+=r*OPS[i][1]/math.sin(OPS[i][0]);ds.append(d);ws.append(w)
 def point(s,u):
  for j,(i,r,o,si) in enumerate(zip(route['ids'],route['radii'],origins,starts)):
   g,t,k=OPS[i];a=math.cos(g)*ds[j]+math.sin(g)*ws[j];b=math.sin(g)*ds[j]-math.cos(g)*ws[j];n=np.cross(ds[j],ws[j]);z=s-si;q=z*math.sin(g)-u*math.cos(g);ax=z*math.cos(g)+u*math.sin(g)
   if q<0:return o+z*ds[j]+u*ws[j]
   if q<=r*t:return o+ax*a+r*math.sin(q/r)*b+k*r*(1-math.cos(q/r))*n
  return p+(s-ss)*ds[-1]+u*ws[-1]
 return point

P0=np.array([196.4,38.,14.7])
P1=np.array([228.9,5.6,21.5])
D0=np.array([1.,0,0])
W0=np.array([0.,1,0])


def patch_boxes(route, ds_max=2., du_max=1.5):
    f=make(route,P0,D0,W0,6.);h=1e-4;boxes=[]
    ss=np.linspace(0,route['length'],math.ceil(route['length']/ds_max)+1)
    us=np.linspace(-3.,3.,math.ceil(6/du_max)+1)
    for s1,s2 in zip(ss,ss[1:]):
        for u1,u2 in zip(us,us[1:]):
            s,u=(s1+s2)/2,(u1+u2)/2;center=f(s,u)
            d=(f(s+h,u)-f(s-h,u))/(2*h);d/=np.linalg.norm(d)
            w=(f(s,u+h)-f(s,u-h))/(2*h);w-=np.dot(w,d)*d;w/=np.linalg.norm(w)
            basis=np.array([d,w,np.cross(d,w)])
            points=np.array([f(st,ut) for st in (s1,s,s2) for ut in (u1,u,u2)])
            local=(points-center)@basis.T
            # Cylinder Hessian norm <= 1 / min(radius); tangent joins are C1.
            error=((s2-s1)**2+(u2-u1)**2)/(8*min(route['radii']))
            margin=error+.175+.1
            lo=local.min(0)-margin;hi=local.max(0)+margin
            boxes.append({'center':(center+((lo+hi)/2)@basis).tolist(),
                          'd':d.tolist(),'w':w.tolist(),'size':(hi-lo).tolist(),
                          's_range':[s1,s2],'u_range':[u1,u2]})
    return boxes


def selected_route(length):
    # Normal +90, normal -180, oblique -180, normal -90.
    # Equal increases in the two vertical legs absorb length without moving ends.
    r={'ids':[5,6,2,4], 'radii':[4.,6.,4.,8.5],
       'straight':[8.,15.68576587631672,4.,15.014234123683266,8.]}
    baseline=sum(r['straight'])+sum(rad*OPS[i][1]/math.sin(OPS[i][0]) for i,rad in zip(r['ids'],r['radii']))
    extra=(length-baseline)/2
    assert extra>=0
    r['straight'][1]+=extra;r['straight'][2]+=extra
    r['length']=float(length);r['id']='MIC-EXT-'+str(length)
    f=make(r,P0,D0,W0,6.)
    assert np.linalg.norm(f(length,0)-P1)<1e-7
    h=1e-4;errors=[]
    for s in np.linspace(.001,length-.001,501):
        for u in (-2.9,0,2.9):
            d=(f(s+h,u)-f(s-h,u))/(2*h);w=(f(s,u+h)-f(s,u-h))/(2*h)
            errors.append([np.dot(d,d)-1,np.dot(w,w)-1,np.dot(d,w)])
    r['metric_max_abs_error']=float(np.max(np.abs(errors)))
    assert r['metric_max_abs_error']<1e-5
    r['boxes']=patch_boxes(r)
    return r


def mesh(route, thickness=.27):
    f=make(route,P0,D0,W0,6.);h=1e-4
    ss=np.linspace(0,route['length'],math.ceil(route['length']/.75)+1)
    us=np.linspace(-3,3,9);verts=[];tri=[];cols=len(us);rows=len(ss);layer=rows*cols
    for side in (-1,1):
        for s in ss:
            for u in us:
                d=(f(s+h,u)-f(s-h,u))/(2*h);w=(f(s,u+h)-f(s,u-h))/(2*h)
                n=np.cross(d,w);n/=np.linalg.norm(n)
                verts.append((f(s,u)+side*thickness/2*n).tolist())
    for i in range(rows-1):
        for j in range(cols-1):
            a=i*cols+j;b=a+cols;c=b+1;d=a+1
            tri.extend([[a,d,c],[a,c,b],[a+layer,b+layer,c+layer],[a+layer,c+layer,d+layer]])
    boundary=list(range(cols))+[i*cols+cols-1 for i in range(1,rows)]+list(range(layer-2,layer-cols-1,-1))+[i*cols for i in range(rows-2,0,-1)]
    for a,b in zip(boundary,boundary[1:]+boundary[:1]):tri.extend([[a,a+layer,b],[b,a+layer,b+layer]])
    return {'vertices_mm':verts,'triangles':tri,'thickness_mm':thickness,'width_reserve_mm':6,'printable_part':False}


def write_selected():
    from pathlib import Path
    out=Path(__file__).resolve().parents[1]/'assemblies/R30-serviceable/evidence/H02'
    data=json.loads((out/'mic-candidates.json').read_text())
    data['candidates']=[selected_route(L) for L in (115,119,123,127,131)]
    data['family']='External developed length 115..131 mm through equal vertical-leg extension; each sampled length checked independently.'
    data['engagement_budget']='0..8 mm combined is a sensitivity interval only; neither zero nor 4 mm per end is an accepted insertion depth.'
    data['candidate_mpn']='0150200104';data['nominal_total_mm']=127;data['total_tolerance_mm']=4
    (out/'mic-selected-family.json').write_text(json.dumps(data,indent=2)+'\n')
    (out/'mic-selected-mesh.json').write_text(json.dumps(mesh(selected_route(119)),separators=(',',':'))+'\n')
    print('Prepared five length sensitivity shapes and one nonprintable mesh')


if __name__=='__main__':
    write_selected()
