"""Remove only native-DRC-identified stubs after all intended nets connect.

Rerun native DRC after every invocation; do not infer that removal is harmless.
"""
from pathlib import Path
import json,sys
from sexp import parse,dump,field
H=Path(__file__).resolve().parent.parent;o,round_name=sys.argv[1:3];h=H/o;p=h/'pcb/agentslot_g431.kicad_pcb';d=json.loads((h/'review/drc.json').read_text());assert not d['unconnected_items'];assert not [f for f in d['violations'] if f['severity']=='error']
ids={i['uuid'] for f in d['violations'] if f['type'] in ['track_dangling','via_dangling'] for i in f['items']};s=parse(p.read_text());removed=[]
for t in s[:]:
 if isinstance(t,list) and t[0] in ['segment','via'] and field(t,'uuid')[1] in ids:removed.append(field(t,'uuid')[1]);s.remove(t)
assert set(removed)==ids
p.write_text(dump(s)+'\n');(h/'review'/('trim-'+round_name+'-60.json')).write_text(json.dumps({'removed_drc_dangling_uuids':removed},indent=2)+'\n');print(o,len(removed),'identified stubs removed; native recheck required')
