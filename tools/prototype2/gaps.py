"""Routing for the 60 mm placement with explicitly enabled local MCU bridges.

Short package escapes are explicit; wider trunks use user-selected widths.

Native DRC is the acceptance check. Failed paths stay explicitly unrouted.
"""
from pathlib import Path
import sys,json,math,time,heapq
import numpy as np,shapely
from shapely.geometry import Point,LineString,box
from shapely.ops import unary_union
ROOT=Path(__file__).resolve().parents[2];o=sys.argv[1];batch=sys.argv[2];Q=ROOT/'.local/prototype2/gaps'/o;d=json.loads((Q/'geometry.json').read_text())
bridge='--mcu-bridge' in sys.argv
assert not bridge or o=='mainboard'
layers=['F.Cu','B.Cu','Power_Signals']+(['GND'] if bridge else []);obs=[];routes=[];vias=[];escapes={};fail=[];neck=[]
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
 (Q/batch).write_text(json.dumps(dict(routes=routes,vias=vias,failed=fail,pad_necks=neck),indent=2)+'\n')
rails={'/VBUS_RAW','/VBUS_IDEAL','/5V_PROTECTED','/5V_MOTOR','/3V3_LOGIC','/3V3_NFC_RESERVED','/3V3_VOICE'}
lands=unary_union([geompad(p) for p in d['pads'] if not p['through']]);holes=[Point(t['a']) for t in d['tracks'] if t['via']]
def objects(n):
 out=[]
 for p in d['pads']:
  if p['net']==n:out.append(dict(g=geompad(p),ls=layers if p['through'] else ['F.Cu'],a=escapes.get((p['ref'],p['pin']),p['xy']),ref=p['ref'],pin=p['pin'],uuid=p['uuid']))
 for t in d['tracks']+routes+vias:
  if t['net']!=n:continue
  vi=t.get('via','z' not in t);g=(Point(t['a']) if vi else LineString([t['a'],t['z']])).buffer(t['w']/2)
  out.append(dict(g=g,ls=layers if vi else [t['layer']],a=t['a'],z=t.get('z',t['a']),ref='',pin='',uuid=t.get('uuid','new')))
 return out

def run(n,start,ls,target,w):
 step=.1;a=start;starttime=time.time()
 # Use a local window when possible, expanding with both endpoints and target bounds.
 bb=target.bounds;lo_x=max(50.7,min(a[0],bb[0])-20);hi_x=min(109.3,max(a[0],bb[2])+20);lo_y=max(50.7,min(a[1],bb[1])-20);hi_y=min(109.3 if o=='voice-a' else 149.3,max(a[1],bb[3])+20)
 ox=a[0]-math.floor((a[0]-lo_x)/step)*step;oy=a[1]-math.floor((a[1]-lo_y)/step)*step
 xs=np.arange(ox,hi_x,step);ys=np.arange(oy,hi_y,step);xx,yy=np.meshgrid(xs,ys);pts=shapely.points(xx,yy);ny,nx=xx.shape
 if nx==0 or ny==0:return False
 gs=[others(n,l) for l in layers];free=[~shapely.contains_xy(g.buffer(w/2+.201),xx,yy) for g in gs];ends=[]
 if bridge:free[-1]&=(xx>70)&(xx<91)&(yy>70)&(yy<94)
 for l in layers:
  # Put the trace centre inside the target, rather than merely overlapping
  # its copper edge. A small inset remains visible on the 0.1 mm grid.
  gg=unary_union([t['g'] for t in target_objects if l in t['ls']]);ends.append(shapely.distance(pts,gg.buffer(-.02))<.01 if not gg.is_empty else np.zeros(xx.shape,bool))
 viaw=.6 if w>=.5 else .5;dr=.3
 vf=(~shapely.contains_xy(others(n).buffer(viaw/2+.201),xx,yy))&(~shapely.contains_xy(lands.buffer(dr/2+.201),xx,yy))
 vh=unary_union(holes+[Point(v['a']) for v in vias]);vf&=~shapely.contains_xy(vh.buffer(dr/2+.3+.11),xx,yy)
 h=shapely.distance(pts,target)/step;sx=round((a[0]-ox)/step);sy=round((a[1]-oy)/step);heap=[];best={};parents={}
 if not(0<=sx<nx and 0<=sy<ny):return False
 def enc(x,y,l):return (l*ny+y)*nx+x
 for l in [layers.index(z) for z in ls]:
  if free[l][sy,sx]:i=enc(sx,sy,l);best[i]=0;heapq.heappush(heap,(h[sy,sx],0,i))
 last=None
 for count in range(1500000):
  if not heap or time.time()-starttime>16:break
  _,cost,i=heapq.heappop(heap)
  if best.get(i)!=cost:continue
  l,rem=divmod(i,nx*ny);y,x=divmod(rem,nx)
  if ends[l][y,x]:last=i;break
  opts=[]
  for dx,dy,c in [(1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,1,1.41422),(-1,1,1.41422),(1,-1,1.41422),(-1,-1,1.41422)]:
   u,v=x+dx,y+dy
   if not(0<=u<nx and 0<=v<ny) or not free[l][v,u]:continue
   if dx and dy and not(free[l][y,u] and free[l][v,x]):continue
   opts.append((u,v,l,c*(6 if bridge and l==len(layers)-1 else 1)))
  if vf[y,x] and n not in ['/BUCK_SW','/BUCK_BST']:
   for ll in range(len(layers)):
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
 # Remove grid stair-steps by replacing a layer run with clear 45-degree legs.
 compact=[];i=0
 while i<len(parts):
  pa=parts[i][0];j=i;layer=parts[i][2][2]
  while j+1<len(parts) and parts[j+1][2][2]==layer and math.dist(parts[j][1],parts[j+1][0])<1e-5:j+=1
  chain=[parts[q][0] for q in range(i,j+1)]+[parts[j][1]];at=0
  while at<len(chain)-1:
   chosen=None
   for end in range(len(chain)-1,at,-1):
    aa,zz=chain[at],chain[end];dx=zz[0]-aa[0];dy=zz[1]-aa[1];dd=min(abs(dx),abs(dy));sx=1 if dx>=0 else -1;sy=1 if dy>=0 else -1
    candidates=[[aa,[aa[0]+sx*dd,aa[1]+sy*dd],zz],[aa,[zz[0]-sx*dd,zz[1]-sy*dd],zz]]
    for pts2 in candidates:
     if all(LineString([pp,qq]).distance(gs[layer])>=w/2+.2001 for pp,qq in zip(pts2,pts2[1:])):chosen=(end,pts2);break
    if chosen:break
   if not chosen:chosen=(at+1,[chain[at],chain[at+1]])
   end,pts2=chosen
   for pp,qq in zip(pts2,pts2[1:]):
    if math.dist(pp,qq)>1e-5:compact.append([pp,qq,(0,0,layer)])
   at=end
  i=j+1
 parts=compact
 if not parts:
  for z in vv:
   if not any(math.dist(z,v['a'])<.01 for v in vias):addvia(n,z,viaw,dr)
  save();return bool(vv)
 parts[0][0]=a
 for pa,pz,(_,_,l) in parts:
  if LineString([pa,pz]).distance(gs[l])<w/2+.2001:return False
 for pa,pz,(_,_,l) in parts:addtrack(n,pa,pz,w,layers[l])
 for z in vv:
  if not any(math.dist(z,v['a'])<.01 for v in vias):addvia(n,z,viaw,dr)
 save();return True


drc=json.loads((ROOT/'.local/prototype2/checks'/o/'drc.json').read_text())
for no,finding in enumerate(drc['unconnected_items']):
 items=finding['items'];ids=[z['uuid'] for z in items]
 found=[p for p in d['pads']+d['tracks'] if p['uuid']==ids[0]]
 if not found:fail.append('unknown item '+ids[0]);continue
 n=found[0]['net'];oo=objects(n);par=list(range(len(oo)))
 def root(i):
  while par[i]!=i:i=par[i]
  return i
 for i,p in enumerate(oo):
  for j,q in enumerate(oo[:i]):
   if set(p['ls'])&set(q['ls']) and p['g'].distance(q['g'])<.002:par[root(i)]=root(j)
 ii=[next((i for i,p in enumerate(oo) if p['uuid']==z),None) for z in ids]
 if None in ii:fail.append('unknown pair '+n);continue
 if root(ii[0])==root(ii[1]):groups=[[oo[i]] for i in ii]
 else:groups=[[p for i,p in enumerate(oo) if root(i)==root(k)] for k in ii]
 w=.5 if n in ['/3V3_LOGIC','/3V3_VOICE'] else 1. if n in rails else .25
 if n=='/VBUS_RAW' and any(any(ref in t['description'] for ref in ['of U14 ', 'of C31 ', 'of R30 ']) for t in items):w=.25  # Sense, gate-driver supply, and indicator branches only.
 # R44 is the 100 ohm discharge branch, R45 a voltage-sense divider.
 # These branches do not carry the general 3.3 V / 5 V load current.
 if (n=='/3V3_NFC_RESERVED' and any('of R44 ' in t['description'] for t in items)) or (n=='/5V_PROTECTED' and any('of R45 ' in t['description'] for t in items)):w=.25
 success=False
 for side in [0,1]:
  target_objects=groups[1-side];rg=unary_union([p['g'] for p in target_objects]);opts=[]
  for p in groups[side]:
   for a in [p['a'],p.get('z',p['a'])]:opts.append((Point(a).distance(rg),a,p['ls']))
  opts.sort(key=lambda z:z[0]);seen=set()
  for _,a,ls in opts:
   key=tuple(a)+tuple(ls)
   if key in seen:continue
   seen.add(key)
   if len(seen)>14:break
   if run(n,a,ls,rg,w):success=True;break
  if success:break
 if not success:fail.append(n)
 print('GAP',no,n,'ROUTED' if success else 'OPEN',flush=True);save()
save();print('DONE',len(routes),len(vias),fail,flush=True)
