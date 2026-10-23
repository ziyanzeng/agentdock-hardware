"""Routing for the 60 mm placement, preserving the GND plane.

Short package escapes are explicit; wider trunks use user-selected widths.

Native DRC is the acceptance check. Failed paths stay explicitly unrouted.
"""
from pathlib import Path
import sys,json,math,time,heapq
import numpy as np,shapely
from shapely.geometry import Point,LineString,box
from shapely.ops import unary_union
H=Path(__file__).resolve().parent.parent;o=sys.argv[1];Q=H/o/'review';d=json.loads((Q/'geometry.json').read_text());refs={z['ref'] for z in json.loads((H/o/'new-parts.json').read_text())}
layers=['F.Cu','B.Cu','Power_Signals'];obs=[];routes=[];vias=[];escapes={};fail=[];neck=[]
def geompad(p):return Point(p['xy']).buffer((p['box'][2]-p['box'][0])/2) if p['shape']==0 else box(*p['box'])
def put(n,l,g):obs.append((n,l,g))
for p in d['pads']:
 for l in layers if p['through'] else ['F.Cu']:put(p['net'],l,geompad(p))
for t in d['tracks']:
 g=(Point(t['a']) if t['via'] else LineString([t['a'],t['z']])).buffer(t['w']/2)
 for l in layers if t['via'] else [t['layer']]:put(t['net'],l,g)
def addtrack(n,a,z,w,l='F.Cu'):
 if math.dist(a,z)<1e-6:return
 t=dict(net=n,a=list(a),z=list(z),w=w,layer=l);routes.append(t);put(n,l,LineString([a,z]).buffer(w/2))
def addvia(n,a,w=.8,drill=.4):
 v=dict(net=n,a=list(a),w=w,drill=drill);vias.append(v)
 for l in layers:put(n,l,Point(a).buffer(w/2))
def others(n,l=None):return unary_union([g for nn,ll,g in obs if nn!=n and (l is None or ll==l)])
def save():
 (Q/'routing-60-progress.json').write_text(json.dumps(dict(routes=routes,vias=vias,failed=fail,pad_necks=neck),indent=2)+'\n')
rails={'/VBUS_RAW','/5V_PROTECTED','/5V_MOTOR','/3V3_LOGIC','/3V3_NFC_RESERVED'}
lands=unary_union([geompad(p) for p in d['pads'] if not p['through']]);holes=[Point(t['a']) for t in d['tracks'] if t['via']]
# Escape the 0.45 mm-pitch eFuse without widening inside its land pattern.
# 0.20 mm signal necks and 0.30 mm IN/OUT necks end outside the package.
uf=next(p for p in d['pads'] if p['ref']=='U5' and p['pin']=='5')
ux,uy=uf['xy'][0]+.25,uf['xy'][1]
paths={
 '1':([(ux-.9,uy-.7),(ux-2.7,uy-.7)],.2),
 '2':([(ux-.9,uy-.225),(ux-2.7,uy-.225)],.2),
 '4':([(ux-.9,uy+.7),(ux-2.7,uy+.7)],.2),
 '5':([(ux-.25,uy-1.05),(ux-.25,uy-1.65),(ux-1.3,uy-2.7)],.3),
 '6':([(ux+.25,uy+1.05),(ux+.25,uy+1.65),(ux+1.3,uy+2.7)],.3),
 '7':([(ux+.9,uy+.7),(ux+2.7,uy+.7)],.2),
 '8':([(ux+.9,uy+.225),(ux+2.7,uy+.225)],.2),
 '9':([(ux+.9,uy-.225),(ux+2.7,uy-.225)],.2),
}
for pin,(pts,w) in paths.items():
 p=next(p for p in d['pads'] if p['ref']=='U5' and p['pin']==pin);n=p['net']
 for a,z in zip(pts,pts[1:]):addtrack(n,a,z,w)
 escapes[('U5',pin)]=pts[-1]
 neck.append(dict(ref='U5',pin=pin,net=n,width=w,length=sum(math.dist(a,z) for a,z in zip(pts,pts[1:])),reason='short RPW package breakout; 0.45 mm pitch/0.30 mm power lands'))
# Power and ground planes are genuine targets, so do not reroute their already
# connected baseline pads as separate islands.
for p in [p for p in d['pads'] if p['ref'] in refs and p['net'] in ['/GND','/3V3_LOGIC'] and not(p['ref']=='U6' and p['pin']=='1' and o=='option-a-buck')]:
 n=p['net'];a=escapes.get((p['ref'],p['pin']),p['xy']);fg=others(n,'F.Cu');allg=others(n);cand=[]
 width=.25 if p['ref']=='U5' else (.5 if p['ref'].startswith('U') else 1.)
 for r in [.8,1.,1.25,1.5,1.75,2.,2.5,3.]:
  for dx,dy in [(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,1),(1,-1),(-1,-1)]:
   z=[a[0]+r*dx,a[1]+r*dy];line=LineString([a,z]);pt=Point(z)
   if not(50.7<z[0]<109.3 and 50.7<z[1]<149.3):continue
   if line.distance(fg)<width/2+.2001 or pt.distance(allg)<.512 or pt.distance(lands)<.36:continue
   if any(pt.distance(h)<.56 for h in holes):continue
   cand.append((math.dist(a,z),z))
  if cand:break
 if cand:
  _,z=min(cand);addtrack(n,a,z,width);addvia(n,z,.6,.3);holes.append(Point(z))
  if width<1:neck.append(dict(ref=p['ref'],pin=p['pin'],net=n,width=width,length=math.dist(a,z),reason='local IC pad-to-plane escape'))
 else:fail.append(p['ref']+'.'+p['pin']+' plane escape')
# Small power pads leave the package on short 0.25 mm necks before 1 mm trunks.
for p in [p for p in d['pads'] if p['ref'] in refs and p['net'] in rails and p['net']!='/3V3_LOGIC' and p['ref']!='U5' and min(p['box'][2]-p['box'][0],p['box'][3]-p['box'][1])<1.0]:
 a=p['xy'];g=others(p['net'],'F.Cu');choices=[]
 for r in [1.0,1.25,1.5,1.75,2.0,2.5]:
  for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
   z=[a[0]+dx*r,a[1]+dy*r];line=LineString([a,z])
   if line.distance(g)>=.461 and Point(z).distance(g)>=.712:choices.append((r,z))
  if choices:break
 if choices:
  r,z=min(choices);addtrack(p['net'],a,z,.5);escapes[(p['ref'],p['pin'])]=z;neck.append(dict(ref=p['ref'],pin=p['pin'],net=p['net'],width=.5,length=r,reason='fine-pitch IC power escape to 1 mm trunk'))
 else:fail.append(p['ref']+'.'+p['pin']+' power escape')

def objects(n):
 out=[]
 for p in d['pads']:
  if p['net']==n:out.append(dict(g=geompad(p),ls=layers if p['through'] else ['F.Cu'],a=escapes.get((p['ref'],p['pin']),p['xy']),ref=p['ref'],pin=p['pin']))
 for t in d['tracks']+routes+vias:
  if t['net']!=n:continue
  vi=t.get('via','z' not in t);g=(Point(t['a']) if vi else LineString([t['a'],t['z']])).buffer(t['w']/2)
  out.append(dict(g=g,ls=layers if vi else [t['layer']],a=t['a'],z=t.get('z',t['a']),ref='',pin=''))
 return out

def run(n,start,ls,target,w):
 step=.2;a=start;starttime=time.time()
 # Use a local window when possible, expanding with both endpoints and target bounds.
 bb=target.bounds;lo_x=max(50.7,min(a[0],bb[0])-5);hi_x=min(109.3,max(a[0],bb[2])+5);lo_y=max(50.7,min(a[1],bb[1])-5);hi_y=min(149.3,max(a[1],bb[3])+5)
 ox=a[0]-math.floor((a[0]-lo_x)/step)*step;oy=a[1]-math.floor((a[1]-lo_y)/step)*step
 xs=np.arange(ox,hi_x,step);ys=np.arange(oy,hi_y,step);xx,yy=np.meshgrid(xs,ys);pts=shapely.points(xx,yy);ny,nx=xx.shape
 if nx==0 or ny==0:return False
 gs=[others(n,l) for l in layers];free=[shapely.distance(pts,g)>=w/2+.211 for g in gs];ends=[]
 for l in layers:
  gg=unary_union([t['g'] for t in target_objects if l in t['ls']]);ends.append(shapely.distance(pts,gg)<.045 if not gg.is_empty else np.zeros(xx.shape,bool))
 viaw=.8 if w>=.5 else .6;dr=.4 if w>=.5 else .3
 vf=(shapely.distance(pts,others(n))>=viaw/2+.212)&(shapely.distance(pts,lands)>=dr/2+.205)
 vh=unary_union(holes+[Point(v['a']) for v in vias]);vf&=shapely.distance(pts,vh)>=(dr/2+.4+.11)
 h=shapely.distance(pts,target)/step;sx=round((a[0]-ox)/step);sy=round((a[1]-oy)/step);heap=[];best={};parents={}
 if not(0<=sx<nx and 0<=sy<ny):return False
 def enc(x,y,l):return (l*ny+y)*nx+x
 for l in [layers.index(z) for z in ls]:
  if free[l][sy,sx]:i=enc(sx,sy,l);best[i]=0;heapq.heappush(heap,(h[sy,sx],0,i))
 last=None
 for count in range(600000):
  if not heap or time.time()-starttime>40:break
  _,cost,i=heapq.heappop(heap)
  if best.get(i)!=cost:continue
  l,rem=divmod(i,nx*ny);y,x=divmod(rem,nx)
  if ends[l][y,x]:last=i;break
  opts=[]
  for dx,dy,c in [(1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,1,1.41422),(-1,1,1.41422),(1,-1,1.41422),(-1,-1,1.41422)]:
   u,v=x+dx,y+dy
   if not(0<=u<nx and 0<=v<ny) or not free[l][v,u]:continue
   if dx and dy and not(free[l][y,u] and free[l][v,x]):continue
   opts.append((u,v,l,c))
  if vf[y,x] and n not in ['/BUCK_SW','/BUCK_BST']:
   for ll in range(3):
    if ll!=l and free[ll][y,x]:opts.append((x,y,ll,20))
  for u,v,ll,c in opts:
   j=enc(u,v,ll);nc=cost+c
   if nc<best.get(j,1e99):best[j]=nc;parents[j]=i;heapq.heappush(heap,(nc+h[v,u]*1.01,nc,j))
 if last is None:return False
 path=[last]
 while path[-1] in parents:path.append(parents[path[-1]])
 path.reverse();parts=[];vv=[]
 for i,j in zip(path,path[1:]):
  l,rem=divmod(i,nx*ny);y,x=divmod(rem,nx);ll,rem=divmod(j,nx*ny);v,u=divmod(rem,nx);pa=[float(xs[x]),float(ys[y])];pz=[float(xs[u]),float(ys[v])]
  if l!=ll:vv.append(pa);continue
  direction=(u-x,v-y,l)
  if parts and parts[-1][2]==direction and math.dist(parts[-1][1],pa)<1e-4:parts[-1][1]=pz
  else:parts.append([pa,pz,direction])
 if not parts:return True
 parts[0][0]=a
 for pa,pz,(_,_,l) in parts:
  if LineString([pa,pz]).distance(gs[l])<w/2+.2001:return False
 for pa,pz,(_,_,l) in parts:addtrack(n,pa,pz,w,layers[l])
 for z in vv:
  if not any(math.dist(z,v['a'])<.01 for v in vias):addvia(n,z,viaw,dr)
 save();return True

if o=='option-a-buck':
 p=next(p for p in d['pads'] if p['ref']=='U6' and p['pin']=='1')
 out=next(p for p in d['pads'] if p['ref']=='C21' and p['net']=='/3V3_LOGIC')
 target_objects=[dict(g=geompad(out),ls=['F.Cu'])]
 if not run('/3V3_LOGIC',p['xy'],['F.Cu'],geompad(out),.25):fail.append('buck Kelvin feedback')
 else:neck.append(dict(ref='U6',pin='1',net='/3V3_LOGIC',width=.25,reason='high-impedance feedback sense; not a power trunk'))
start=time.time()
ns={p['net'] for p in d['pads'] if p['net'] and not p['net'].startswith('unconnected') and p['net'] not in ['/GND','/3V3_LOGIC']}
priority=['/BUCK_SW','/BUCK_BST','/INPUT_ILM','/INPUT_DVDT','/INPUT_UVLO','/INPUT_OVLO','/MOTOR_ILIM','/NFC_CT','/NFC_QOD','/5V_PROTECTED','/VBUS_RAW','/3V3_LOGIC','/5V_MOTOR','/3V3_NFC_RESERVED']
for n in [n for n in priority if n in ns]+sorted(ns-set(priority)):
 for attempt in range(24):
  oo=objects(n);parent=list(range(len(oo)))
  def root(i):
   while parent[i]!=i:i=parent[i]
   return i
  for i,p in enumerate(oo):
   for j,q in enumerate(oo[:i]):
    if set(p['ls'])&set(q['ls']) and p['g'].distance(q['g'])<.002:parent[root(i)]=root(j)
  groups={}
  for i,p in enumerate(oo):groups.setdefault(root(i),[]).append(p)
  groups={k:v for k,v in groups.items() if any(p['ref'] for p in v)}
  if len(groups)<2:break
  rr=max(groups.values(),key=lambda ps:sum(bool(z['ref']) for z in ps));rg=unary_union([p['g'] for p in rr]);other=min([ps for ps in groups.values() if ps is not rr],key=lambda ps:unary_union([p['g'] for p in ps]).distance(rg))
  opts=sorted([(Point(a).distance(rg),a,p['ls'],p['ref']) for p in other for a in [p['a'],p.get('z',p['a'])]],key=lambda z:z[0]);target_objects=rr
  w=1. if n in rails else .25
  if n=='/BUCK_SW':w=.5  # Compact local SW connection; no board-wide SW routing.
  done=False
  for _,a,ls,ref in opts[:12]:
   if run(n,a,ls,rg,w):done=True;break
  if not done:
   fail.append(n);print('OPEN',n,'groups',len(groups),flush=True);break
  print('ROUTED',n,'remaining groups',len(groups)-1,flush=True)
 else:fail.append(n+' iteration limit')
 if time.time()-start>1800:fail.append('time-bound routing study; remaining paths need review');break
save();print('DONE',o,len(routes),'segments',len(vias),'vias','open',fail,flush=True)
