"""Resolve courtyard conflicts of new parts while retaining all baseline placement.

This is a placement study; later DRC and visual review remain authoritative.
"""
import pcbnew as k,sys,json,math
from pathlib import Path
H=Path(__file__).resolve().parent.parent;p=H/sys.argv[1]/'pcb';b=k.LoadBoard(str(p/'agentslot_g431.kicad_pcb'))
parts=json.loads((p.parent/'new-parts.json').read_text());newrefs={z['ref'] for z in parts};fps={f.GetReference():f for f in b.GetFootprints()}
def mm(i):return k.ToMM(i)
def vec(x,y):return k.VECTOR2I(k.FromMM(x),k.FromMM(y))
def bbox(f):
 a=f.GetBoundingBox(False,False);return [mm(a.GetX()),mm(a.GetY()),mm(a.GetRight()),mm(a.GetBottom())]
def overlap(a,z,g=.08):return min(a[2],z[2])-max(a[0],z[0])>-g and min(a[3],z[3])-max(a[1],z[1])>-g
occupied=[bbox(f) for r,f in fps.items() if r not in newrefs]
# Place the high-frequency conversion parts first in the same local neighborhood.
order=['U6','L1','C19','C20','C21','C22','U5','C17','C18','D5','U9','U10','U13','C29','C24','U7','C23','C25','U8','C27','C28','U11','U12']
order+=[r for r in sorted(newrefs) if r not in order]
placements={}
for ref in order:
 if ref not in newrefs:continue
 f=fps[ref];x0,y0=[mm(i) for i in f.GetPosition()];bb=bbox(f);off=[bb[0]-x0,bb[1]-y0,bb[2]-x0,bb[3]-y0]
 if y0<73:bounds=[58.3,51.5,98.3,68]
 elif y0<115:bounds=[60.5,93,86,113.5]
 elif y0<136:bounds=[64,124,85,134.8]
 else:bounds=[58.3,134.2,92,148.8]
 best=None
 for ix in range(round(bounds[0]*4),round(bounds[2]*4)+1):
  for iy in range(round(bounds[1]*4),round(bounds[3]*4)+1):
   x=ix/4;y=iy/4;a=[x+off[0],y+off[1],x+off[2],y+off[3]]
   if a[0]<50.5 or a[1]<50.5 or a[2]>99.5 or a[3]>149.5:continue
   if any(overlap(a,z) for z in occupied):continue
   score=(x-x0)**2+(y-y0)**2
   if best is None or score<best[0]:best=(score,x,y,a)
 assert best,ref
 _,x,y,a=best;f.SetPosition(vec(x,y));f.Reference().SetPosition(vec(x,y-2));f.Reference().SetTextSize(vec(.8,.8));occupied.append(a)
 placements[ref]=[x,y,f.GetOrientationDegrees()]
 for pad in f.Pads():
  if ref=='U5':pad.SetLocalSolderMaskMargin(0)
# Give intentionally unconnected pads the actual netlist names for exact schematic parity.
from sexp import parse,field,fields
root=parse((p.parent/'review/netlist.net').read_text())
for net in fields(field(root,'nets'),'net'):
 nn=field(net,'name')[1]
 if not nn.startswith('unconnected-'):continue
 for node in fields(net,'node'):
  r=field(node,'ref')[1];num=field(node,'pin')[1]
  if r not in newrefs:continue
  ni=b.FindNet(nn)
  if not ni or ni.GetNetCode()<0:ni=k.NETINFO_ITEM(b,nn);b.Add(ni)
  for pad in fps[r].Pads():
   if pad.GetNumber()==num:pad.SetNet(ni)
k.ZONE_FILLER(b).Fill(b.Zones());k.SaveBoard(str(p/'agentslot_g431.kicad_pcb'),b)
(p.parent/'placement.json').write_text(json.dumps(placements,indent=2)+'\n')
print(sys.argv[1],placements)
