"""Move only reported reference-label collisions; never suppress a DRC rule."""
import sys,json,math
from pathlib import Path
import pcbnew as k
ROOT=Path(__file__).resolve().parents[2];name=sys.argv[1];p=ROOT/'pcb/prototype2'/name/(name+'.kicad_pcb');b=k.LoadBoard(str(p))
r=json.loads((ROOT/'.local/prototype2/checks'/name/'drc.json').read_text());bad={i['uuid'] for v in r['violations'] if v['type'] in ['silk_overlap','silk_over_copper','text_height','silk_edge_clearance'] for i in v['items']}
fps=list(b.GetFootprints());labels=[f.Reference() for f in fps];to_move=[f for f in fps if f.Reference().m_Uuid.AsString() in bad]
obstacles=[]
for f in fps:
 for pad in f.Pads():
  if pad.IsOnLayer(k.F_Mask):bb=pad.GetBoundingBox();bb.Inflate(k.FromMM(.22));obstacles.append(bb)
 for g in f.GraphicalItems():
  if g.GetLayer()==k.F_SilkS:bb=g.GetBoundingBox();bb.Inflate(k.FromMM(.12));obstacles.append(bb)
 if f not in to_move and f.Reference().IsVisible():bb=f.Reference().GetBoundingBox();bb.Inflate(k.FromMM(.12));obstacles.append(bb)
for g in b.GetDrawings():
 if g.GetLayer()==k.F_SilkS:bb=g.GetBoundingBox();bb.Inflate(k.FromMM(.12));obstacles.append(bb)
failed=[]
for f in sorted(to_move,key=lambda f:f.GetReference()):
 t=f.Reference();t.SetTextSize(k.VECTOR2I(k.FromMM(.8),k.FromMM(.8)));t.SetTextThickness(k.FromMM(.12));t.SetTextAngle(k.EDA_ANGLE(0,k.DEGREES_T));t.SetVisible(True)
 x,y=k.ToMM(f.GetPosition().x),k.ToMM(f.GetPosition().y);bb=f.GetBoundingBox(False,False);left,right,top,bottom=[k.ToMM(z) for z in [bb.GetX(),bb.GetRight(),bb.GetY(),bb.GetBottom()]]
 candidates=[]
 for extra in [0,.3,.6,.9,1.2,1.5,2.,2.5,3.,4.]:
  for shift in [0,-.5,.5,-1,1,-1.5,1.5]:
   for a,z in [(x+shift,top-.6-extra),(x+shift,bottom+.6+extra),(left-1.7-extra,y+shift),(right+1.7+extra,y+shift)]:candidates.append((math.hypot(a-x,z-y),a,z))
 for _,a,z in sorted(candidates):
  t.SetPosition(k.VECTOR2I(k.FromMM(a),k.FromMM(z)));bb=t.GetBoundingBox()
  if k.ToMM(bb.GetX())<50.5 or k.ToMM(bb.GetRight())>109.5 or k.ToMM(bb.GetY())<50.5 or k.ToMM(bb.GetBottom())>(109.5 if name=='voice-a' else 149.5):continue
  if not any(bb.Intersects(o) for o in obstacles):bb.Inflate(k.FromMM(.15));obstacles.append(bb);break
 else:failed.append(f.GetReference())
print(name,'moved',len(to_move),'unplaced',failed)
k.SaveBoard(str(p),b)
