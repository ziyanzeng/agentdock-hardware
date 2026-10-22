"""Apply an identified proposal routing batch once, then refill copper zones."""
from pathlib import Path
import json, sys, hashlib
import pcbnew as k
ROOT=Path(__file__).resolve().parents[2]
o,filename=sys.argv[1:3]
assert o in ['mainboard','voice-a','voice-c']
p=ROOT/'pcb/prototype2'/o/(o+'.kicad_pcb')
r=ROOT/'.local/prototype2/gaps'/o/filename
marker = r.with_suffix('.import.json')
assert not marker.exists(), 'This batch was already applied.'
assert not p.with_name('~' + p.name + '.lck').exists(), 'Close the PCB editor.'
b = k.LoadBoard(str(p))
nets = {n.GetNetname(): n for n in b.GetNetsByNetcode().values()}
layers = {b.GetLayerName(i): i for i in range(k.PCB_LAYER_ID_COUNT)}
def v(a):
    return k.VECTOR2I(k.FromMM(a[0]), k.FromMM(a[1]))
d = json.loads(r.read_text()); ids = []
for z in d['routes']:
    t = k.PCB_TRACK(b)
    t.SetStart(v(z['a'])); t.SetEnd(v(z['z']))
    t.SetWidth(k.FromMM(z['w'])); t.SetLayer(layers[z['layer']])
    t.SetNet(nets[z['net']]); b.Add(t); ids.append(t.m_Uuid.AsString())
for z in d['vias']:
    t = k.PCB_VIA(b)
    t.SetPosition(v(z['a'])); t.SetWidth(k.FromMM(z['w']))
    t.SetDrill(k.FromMM(z['drill'])); t.SetViaType(k.VIATYPE_THROUGH)
    t.SetLayerPair(k.F_Cu, k.B_Cu); t.SetNet(nets[z['net']])
    b.Add(t); ids.append(t.m_Uuid.AsString())
project_bytes=p.with_suffix('.kicad_pro').read_bytes()
k.ZONE_FILLER(b).Fill(b.Zones()); k.SaveBoard(str(p), b)
p.with_suffix('.kicad_pro').write_bytes(project_bytes)
marker.write_text(json.dumps(dict(source_sha256=hashlib.sha256(r.read_bytes()).hexdigest(), added_copper_uuids=ids), indent=2)+'\n')
print(o, filename, len(d['routes']), 'segments;', len(d['vias']), 'vias applied')
