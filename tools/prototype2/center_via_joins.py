"""Centre reported same-net trace joins only when native clearance stays valid."""
import pcbnew as k,json,copy
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
for name in ['mainboard','voice-a','voice-c']:
 p=ROOT/'pcb/prototype2'/name/(name+'.kicad_pcb');b=k.LoadBoard(str(p));d=json.loads((ROOT/'.local/prototype2/checks'/name/'drc.json').read_text());items=list(b.GetTracks())+[p for f in b.GetFootprints() for p in f.Pads()];byid={i.m_Uuid.AsString():i for i in items};changed=0;skip=[]
 for w in d['violations']:
  if w['type']!='track_not_centered_on_via':continue
  a,z=[byid[x['uuid']] for x in w['items']];t,v=(z,a) if isinstance(a,k.PCB_VIA) else (a,z)
  old=min([t.GetStart(),t.GetEnd()],key=lambda q:(q-v.GetPosition()).EuclideanNorm());new=k.VECTOR2I(v.GetPosition());old=k.VECTOR2I(old)
  if old==new:continue
  if (old-new).EuclideanNorm()>k.FromMM(.65):skip.append(t.m_Uuid.AsString());continue
  touching=[q for q in b.GetTracks() if not isinstance(q,k.PCB_VIA) and q.GetNetCode()==t.GetNetCode() and (q.GetStart()==old or q.GetEnd()==old)]
  saved=[(q,k.VECTOR2I(q.GetStart()),k.VECTOR2I(q.GetEnd())) for q in touching]
  for q in touching:
   if q.GetStart()==old:q.SetStart(new)
   if q.GetEnd()==old:q.SetEnd(new)
  bad=False
  for q in touching:
   for other in items:
    if q.GetNetCode()==other.GetNetCode() or not other.IsOnLayer(q.GetLayer()):continue
    if q.GetEffectiveShape(q.GetLayer()).Collide(other.GetEffectiveShape(q.GetLayer()),k.FromMM(.1999)):bad=True;break
   if bad:break
  if bad:
   for q,a,z in saved:q.SetStart(a);q.SetEnd(z)
   skip.append(t.m_Uuid.AsString())
  else:changed+=len(touching)
 for t in list(b.GetTracks()):
  if not isinstance(t,k.PCB_VIA) and t.GetLength()==0:b.RemoveNative(t)
 k.ZONE_FILLER(b).Fill(b.Zones());k.SaveBoard(str(p),b);print(name,'centred',changed,'retained',skip)
