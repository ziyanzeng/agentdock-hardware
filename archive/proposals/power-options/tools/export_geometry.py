import pcbnew as k,sys,json
from pathlib import Path
H=Path(__file__).resolve().parent.parent;o=sys.argv[1];b=k.LoadBoard(str(H/o/'pcb/agentslot_g431.kicad_pcb'))
def xy(v):return [k.ToMM(v.x),k.ToMM(v.y)]
pads=[];tracks=[]
for f in b.GetFootprints():
 for p in f.Pads():
  bb=p.GetBoundingBox();pads.append(dict(ref=f.GetReference(),pin=p.GetNumber(),net=p.GetNetname(),xy=xy(p.GetPosition()),box=[k.ToMM(bb.GetX()),k.ToMM(bb.GetY()),k.ToMM(bb.GetRight()),k.ToMM(bb.GetBottom())],shape=int(p.GetShape()),through=p.GetAttribute()!=k.PAD_ATTRIB_SMD,uuid=p.m_Uuid.AsString()))
for t in b.GetTracks():
 vi=isinstance(t,k.PCB_VIA)
 tracks.append(dict(a=xy(t.GetStart()),z=xy(t.GetEnd()),w=k.ToMM(t.GetWidth(k.F_Cu) if vi else t.GetWidth()),net=t.GetNetname(),layer=b.GetLayerName(t.GetLayer()),via=vi,drill=k.ToMM(t.GetDrill()) if vi else 0,uuid=t.m_Uuid.AsString()))
(H/o/'review/geometry.json').write_text(json.dumps(dict(pads=pads,tracks=tracks),indent=2)+'\n')
