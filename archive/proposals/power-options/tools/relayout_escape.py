"""Generate short package escapes and direct ground-plane stitches.

Widths narrow only at IC lands; general rail routing starts outside the package.
Native DRC, not this geometric preflight, is the acceptance check.
"""
from pathlib import Path
import sys,json,math
from shapely.geometry import Point,LineString,box
from shapely.ops import unary_union
H=Path(__file__).resolve().parent.parent;o=sys.argv[1];Q=H/o/'review'
d=json.loads((Q/'geometry.json').read_text());pads=d['pads'];tracks=d['tracks'];routes=[];vias=[];fail=[];necks=[]
rails={'/VBUS_RAW','/VBUS_IDEAL','/5V_PROTECTED','/5V_MOTOR','/3V3_LOGIC','/3V3_NFC_RESERVED'}
def pg(p):return Point(p['xy']).buffer((p['box'][2]-p['box'][0])/2) if p['shape']==0 else box(*p['box'])
lands=unary_union([pg(p) for p in pads if not p['through']])
def obstacles(n,front=False):
    return unary_union([pg(p) for p in pads if p['net']!=n]+[(Point(t['a']) if t.get('via','z' not in t) else LineString([t['a'],t['z']])).buffer(t['w']/2) for t in tracks+routes+vias if t['net']!=n and (not front or t.get('via','z' not in t) or t['layer']=='F.Cu')])
def add(n,a,z,w):
    if math.dist(a,z)>1e-6:routes.append(dict(net=n,a=a,z=z,w=w,layer='F.Cu'))
for p in pads:
    n=p['net'];a=p['xy'];ref=p['ref']
    if p['through'] or n not in rails|{'/GND'}:continue
    # Existing MCU-local fanout stays intact where it actually touches a pad.
    if any(t['net']==n and (t['via'] or t['layer']=='F.Cu') and (Point(t['a']) if t['via'] else LineString([t['a'],t['z']])).distance(pg(p))<t['w']/2-.02 for t in tracks):continue
    ground=n=='/GND';w=.25 if ref.startswith('U') else .5 if ref=='Q1' else 1.
    if ref=='U5':w=.5
    if not ground and min(p['box'][2]-p['box'][0],p['box'][3]-p['box'][1])>=1.3:continue
    fg=obstacles(n,True);ag=obstacles(n);best=None
    # Prefer straight exits perpendicular to the long side of an SMD pad.
    dirs=[(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,1),(1,-1),(-1,-1)]
    for r in [.6,.8,1.,1.2,1.5,1.8,2.,2.5,3.]:
        for dx,dy in dirs:
            z=[a[0]+r*dx,a[1]+r*dy];pt=Point(z)
            if not(50.8<z[0]<109.2 and 50.8<z[1]<149.2):continue
            if LineString([a,z]).distance(fg)<w/2+.2001:continue
            if ground:
                if pt.distance(ag)<.501 or pt.distance(lands)<.351:continue
                if any(pt.distance(Point(t['a']))<.65 for t in tracks+vias if t.get('via','z' not in t)):continue
            elif pt.distance(fg)<.7001:continue
            score=math.dist(a,z)
            if best is None or score<best[0]:best=(score,z)
        if best:break
    if not best:fail.append(ref+'.'+p['pin']);continue
    length,z=best;add(n,a,z,w)
    if ground:vias.append(dict(net=n,a=z,w=.6,drill=.3))
    if w<1:necks.append(dict(ref=ref,pin=p['pin'],net=n,width=w,length=length,reason='short IC lead escape; wide rail begins beyond package'))
(Q/'relayout/escapes.json').write_text(json.dumps(dict(routes=routes,vias=vias,failed=fail,pad_necks=necks),indent=2)+'\n')
print(o,len(routes),'escapes',len(vias),'ground vias; unresolved',fail)
