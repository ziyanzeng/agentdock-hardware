"""Import the recorded routing attempt once; native DRC remains authoritative."""
from pathlib import Path
import json, sys, shutil
import pcbnew as k
H=Path(__file__).resolve().parent.parent
o=sys.argv[1]
assert o in ['option-a-buck','option-b-ldo']
p=H/o/'pcb/agentslot_g431.kicad_pcb'
marker=H/o/'review/imported-routing.json'
assert not marker.exists(), 'Routing already imported; do not duplicate copper.'
b=k.LoadBoard(str(p)); nets={n.GetNetname():n for n in b.GetNetsByNetcode().values()}
layers={b.GetLayerName(i):i for i in range(k.PCB_LAYER_ID_COUNT)}
def v(a):return k.VECTOR2I(k.FromMM(a[0]),k.FromMM(a[1]))
d=json.loads((H/o/'review/routing-progress.json').read_text()); ids=[]
for z in d['routes']:
 t=k.PCB_TRACK(b);t.SetStart(v(z['a']));t.SetEnd(v(z['z']));t.SetWidth(k.FromMM(z['w']));t.SetLayer(layers[z['layer']]);t.SetNet(nets[z['net']]);b.Add(t);ids.append(t.m_Uuid.AsString())
for z in d['vias']:
 t=k.PCB_VIA(b);t.SetPosition(v(z['a']));t.SetWidth(k.FromMM(z['w']));t.SetDrill(k.FromMM(z['drill']));t.SetViaType(k.VIATYPE_THROUGH);t.SetLayerPair(k.F_Cu,k.B_Cu);t.SetNet(nets[z['net']]);b.Add(t);ids.append(t.m_Uuid.AsString())
for f in b.GetFootprints():
 if f.GetReference()=='R45':f.SetValue('47k 1%')
k.ZONE_FILLER(b).Fill(b.Zones());k.SaveBoard(str(p),b)
marker.write_text(json.dumps(dict(added_copper_uuids=ids,source='routing-progress.json'),indent=2)+'\n')
print(o,len(d['routes']),'segments',len(d['vias']),'vias imported')
