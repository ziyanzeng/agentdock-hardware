from pathlib import Path
import json,sys
from shapely.geometry import box,Point,LineString
from sexp import parse,field,dump
H=Path(__file__).resolve().parent.parent;o=sys.argv[1];q=H/o/'review';d=json.loads((q/'geometry.json').read_text());refs={z['ref'] for z in json.loads((H/o/'new-parts.json').read_text())}
pads=[p for p in d['pads'] if p['ref'] in refs];removed=[]
for t in d['tracks']:
 g=(Point(t['a']) if t['via'] else LineString([t['a'],t['z']])).buffer(t['w']/2)
 for p in pads:
  if not(t['via'] or t['layer']=='F.Cu'):continue
  pad=box(*p['box'])
  if (p['net']!=t['net'] and g.distance(pad)<.205) or (t['via'] and Point(t['a']).distance(pad)<t['drill']/2+.201):
   removed.append(t);break
remove={t['uuid'] for t in removed};p=H/o/'pcb/agentslot_g431.kicad_pcb';root=parse(p.read_text());root=[x for x in root if not(isinstance(x,list) and x[0] in ['segment','via'] and field(x,'uuid')[1] in remove)];p.write_text('(kicad_pcb\n'+'\n'.join(dump(x) for x in root[1:])+'\n)\n')
(q/'removed-baseline-copper.json').write_text(json.dumps(removed,indent=2)+'\n');d['tracks']=[t for t in d['tracks'] if t['uuid'] not in remove];(q/'geometry.json').write_text(json.dumps(d,indent=2)+'\n');print(o,'localized copper conflicts removed',len(remove))
