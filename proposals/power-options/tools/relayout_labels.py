"""Place readable references without covering exposed pads or other silk.

This moves labels only. Native DRC and a visual inspection remain necessary.
"""
import pcbnew as k
import sys,json,math
from pathlib import Path
H=Path(__file__).resolve().parent.parent;o=sys.argv[1];p=H/o/'pcb/agentslot_g431.kicad_pcb';b=k.LoadBoard(str(p));pro=p.with_suffix('.kicad_pro').read_bytes()
def v(x,y):return k.VECTOR2I(k.FromMM(x),k.FromMM(y))
def bb(z,pad=0):
    r=z.GetBoundingBox();return [k.ToMM(r.GetX())-pad,k.ToMM(r.GetY())-pad,k.ToMM(r.GetRight())+pad,k.ToMM(r.GetBottom())+pad]
def collide(a,z):return a[0]<z[2] and a[2]>z[0] and a[1]<z[3] and a[3]>z[1]
obs=[];jobs=[];body=[]
for f in b.GetFootprints():
    for pad in f.Pads():obs.append(bb(pad,.23))
    for g in f.GraphicalItems():
        if g.GetLayer()==k.F_SilkS:obs.append(bb(g,.10))
    f.Reference().SetTextSize(v(.8,.8));f.Reference().SetTextThickness(k.FromMM(.12))
    f.Value().SetVisible(False);jobs.append((f.Reference(),k.ToMM(f.GetPosition().x),k.ToMM(f.GetPosition().y),f.GetReference()))
draw=[]
for g in b.GetDrawings():
    if isinstance(g,k.PCB_TEXT) and g.GetLayer()==k.F_SilkS:
        if 'TA REVIEW' in g.GetText():g.SetPosition(v(80,110))
        g.SetTextSize(v(.8,.8));draw.append((g,k.ToMM(g.GetPosition().x),k.ToMM(g.GetPosition().y),'label:'+g.GetText()))
audit=[]
for t,x,y,name in draw+sorted(jobs,key=lambda z:(not z[3].startswith('J'),z[3])):
    radius=4 if name.startswith('label:') else 8
    choices=[]
    for dx in [i*.5 for i in range(-int(radius*2),int(radius*2)+1)]:
        for dy in [i*.5 for i in range(-int(radius*2),int(radius*2)+1)]:
            for angle in ([0] if name.startswith('label:') else [0,90]):
                cost=math.hypot(dx,dy)+(0 if dy<0 else .4)+(.5 if angle else 0)
                choices.append((cost,dx,dy,angle))
    chosen=None
    for _,dx,dy,angle in sorted(choices):
        t.SetPosition(v(x+dx,y+dy));t.SetTextAngle(k.EDA_ANGLE(angle,k.DEGREES_T));r=bb(t,.10)
        if r[0]<50.6 or r[2]>109.4 or r[1]<50.6 or r[3]>149.4:continue
        if any(collide(r,z) for z in obs):continue
        chosen=[x+dx,y+dy,angle];obs.append(r);break
    if chosen is None:t.SetPosition(v(x,y-2));print('NO LABEL SPACE',name)
    audit.append(dict(label=name,position=chosen))
k.SaveBoard(str(p),b);p.with_suffix('.kicad_pro').write_bytes(pro)
(H/o/'review/relayout/labels.json').write_text(json.dumps(audit,indent=2)+'\n');print(o,len(audit),'labels placed')
