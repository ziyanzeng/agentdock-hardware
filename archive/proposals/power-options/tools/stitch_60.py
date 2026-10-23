"""Reconnect locally opened ground pads to the continuous inner GND plane."""
from pathlib import Path
import json,sys,math
from shapely.geometry import Point,LineString,box
from shapely.ops import unary_union
H=Path(__file__).resolve().parent.parent;o=sys.argv[1];Q=H/o/'review';d=json.loads((Q/'geometry.json').read_text());routes=[];vias=[];fail=[]
pads=d['pads'];tracks=d['tracks'];lands=unary_union([box(*p['box']) for p in pads if not p['through']]);n='/GND'
fg=unary_union([box(*p['box']) for p in pads if p['net']!=n]+[(Point(t['a']) if t['via'] else LineString([t['a'],t['z']])).buffer(t['w']/2) for t in tracks if t['net']!=n and (t['via'] or t['layer']=='F.Cu')]);allg=unary_union([box(*p['box']) for p in pads if p['net']!=n]+[(Point(t['a']) if t['via'] else LineString([t['a'],t['z']])).buffer(t['w']/2) for t in tracks if t['net']!=n]);holes=unary_union([Point(t['a']).buffer(t['drill']/2) for t in tracks if t['via']])
for ref,pin,w in [('U1','63',.25),('R2','2',.5)]:
 p=next(p for p in pads if p['ref']==ref and p['pin']==pin);a=p['xy'];best=None
 for dx in [i*.25 for i in range(-18,19)]:
  for dy in [i*.25 for i in range(-18,19)]:
   z=[a[0]+dx,a[1]+dy];pt=Point(z)
   if pt.distance(allg)<.501 or pt.distance(lands)<.351 or pt.distance(holes)<.251:continue
   for kick in [0,1.25,1.5,-1.25,-1.5]:
    aa=[a[0]+kick,a[1]];ddx=z[0]-aa[0];ddy=z[1]-aa[1];dd=min(abs(ddx),abs(ddy));sx=1 if ddx>=0 else -1;sy=1 if ddy>=0 else -1
    for mid in [[aa[0]+sx*dd,aa[1]+sy*dd],[z[0]-sx*dd,z[1]-sy*dd]]:
     pts=[a,aa,mid,z];g=LineString(pts)
     if g.distance(fg)<w/2+.201:continue
     length=g.length
     if best is None or length<best[0]:best=(length,pts)
 if best:
  pts=best[1]
  for a,z in zip(pts,pts[1:]):
   if math.dist(a,z)>1e-6:routes.append(dict(net=n,a=a,z=z,w=w,layer='F.Cu'))
  vias.append(dict(net=n,a=pts[-1],w=.6,drill=.3));print(ref,pin,pts,best[0])
 else:fail.append(ref+'.'+pin)
(Q/'stitch-60.json').write_text(json.dumps(dict(routes=routes,vias=vias,failed=fail),indent=2)+'\n')
