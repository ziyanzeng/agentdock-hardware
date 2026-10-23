"""Local MCU breakout revision plus explicit eFuse power/RC paths.

Conflict removals are recorded by UUID. A subsequent DRC-driven routing pass
must restore every opened network; this script is not fabrication acceptance.
"""
from pathlib import Path
import json,sys
from shapely.geometry import Point,LineString,box
from sexp import parse,field,dump
H=Path(__file__).resolve().parent.parent;o=sys.argv[1];Q=H/o/'review';p=H/o/'pcb/agentslot_g431.kicad_pcb'
assert not (Q/'fanout-60.json').exists()
x=json.loads((Q/'geometry.json').read_text());routes=[];vias=[];removed=set()
def path(n,w,pts):
 for a,z in zip(pts,pts[1:]):routes.append(dict(net=n,w=w,a=a,z=z,layer='F.Cu'))
for pin,end in [('51',[69.9,77.25]),('58',[66.9,80.75]),('60',[66.9,81.75]),('62',[66.9,82.75])]:
 pad=next(p for p in x['pads'] if p['ref']=='U1' and p['pin']==pin);n=pad['net'];line=LineString([pad['xy'],end]).buffer(.125);via=Point(end).buffer(.25)
 for q in x['pads']:
  if q['net']!=n:assert line.distance(box(*q['box']))>=.2 and via.distance(box(*q['box']))>=.2,(pin,q['ref'],q['pin'])
 for t in x['tracks']:
  if t['net']==n:continue
  g=(Point(t['a']) if t['via'] else LineString([t['a'],t['z']])).buffer(t['w']/2)
  if ((t['via'] or t['layer']=='F.Cu') and line.distance(g)<.201) or via.distance(g)<.201:removed.add(t['uuid'])
 path(n,.25,[pad['xy'],end]);vias.append(dict(net=n,a=end,w=.5,drill=.3))
# The previous RC route blocked the eFuse's 1 mm output trunk. Route RC around
# the outside of the capacitor, keeping the load-current connection direct.
trunk=[(105.3,64.7),(104.55,65.45),(104.55,68.45),(104.05,68.95),(103,68.95)]
g=LineString(trunk).buffer(.5)
for t in x['tracks']:
 if t['net']=='/INPUT_DVDT' and t['layer']=='F.Cu' and g.distance(LineString([t['a'],t['z']]).buffer(t['w']/2))<.201:removed.add(t['uuid'])
path('/5V_PROTECTED',1.,trunk)
path('/INPUT_DVDT',.25,[(106.7,62.7),(108.5,64.5),(108.5,64.95),(107,66.45)])
path('/INPUT_ILM',.2,[(106.7,61.775),(107,61.475)])
path('/INPUT_ILM',.25,[(107,61.475),(107,60.4125)])
root=parse(p.read_text());root=[v for v in root if not(isinstance(v,list) and v[0] in ['segment','via'] and field(v,'uuid')[1] in removed)]
p.write_text('(kicad_pcb\n'+'\n'.join(dump(v) for v in root[1:])+'\n)\n')
(Q/'fanout-60-removed.json').write_text(json.dumps([t for t in x['tracks'] if t['uuid'] in removed],indent=2)+'\n')
(Q/'fanout-60.json').write_text(json.dumps(dict(routes=routes,vias=vias),indent=2)+'\n')
print(o,'local removals',len(removed),'new fanout and power segments',len(routes))
