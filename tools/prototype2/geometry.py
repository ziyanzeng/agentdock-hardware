"""Export native copper geometry for a local routing experiment; not a DRC substitute."""
import pcbnew as k,sys,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];name=sys.argv[1];out=ROOT/'.local/prototype2/gaps'/name;out.mkdir(parents=True,exist_ok=True)
b=k.LoadBoard(str(ROOT/'pcb/prototype2'/name/(name+'.kicad_pcb')))
def xy(v):return [k.ToMM(v.x),k.ToMM(v.y)]
pads=[];tracks=[]
for f in b.GetFootprints():
 for p in f.Pads():
  bb=p.GetBoundingBox();pads.append(dict(ref=f.GetReference(),pin=p.GetNumber(),net=p.GetNetname(),xy=xy(p.GetPosition()),box=[k.ToMM(bb.GetX()),k.ToMM(bb.GetY()),k.ToMM(bb.GetRight()),k.ToMM(bb.GetBottom())],shape=int(p.GetShape()),through=p.GetAttribute()!=k.PAD_ATTRIB_SMD,uuid=p.m_Uuid.AsString()))
for t in b.GetTracks():
 vi=isinstance(t,k.PCB_VIA)
 tracks.append(dict(a=xy(t.GetStart()),z=xy(t.GetEnd()),w=k.ToMM(t.GetWidth(k.F_Cu) if vi else t.GetWidth()),net=t.GetNetname(),layer=b.GetLayerName(t.GetLayer()),via=vi,drill=k.ToMM(t.GetDrill()) if vi else 0,uuid=t.m_Uuid.AsString()))
(out/'geometry.json').write_text(json.dumps(dict(pads=pads,tracks=tracks),indent=2)+'\n')
