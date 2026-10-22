"""Explicit review corrections; native board changes are always committed separately."""
from place import *
def clean(name):
 path=P2/name/(name+'.kicad_pcb');b=k.LoadBoard(str(path));fps={f.GetReference():f for f in b.GetFootprints()}
 sch=parse(path.with_suffix('.kicad_sch').read_text())
 for s in fields(sch,'symbol'):
  p={z[1]:z[2] for z in fields(s,'property')};f=fps.get(p['Reference'])
  if f:
   for key in ['MPN']:
    if key in p:f.SetField(key,p[key]);f.GetField(key).SetVisible(False)
 if name=='mainboard':
  # Deleted Hall connector ground escapes are obsolete under the new FFC pads.
  for t in list(b.GetTracks()):
   if isinstance(t,k.PCB_VIA) and t.GetNetname()=='/GND':
    x,y=mm(t.GetPosition())
    if 69<x<91 and 140<y<150:b.RemoveNative(t)
  for r in ['R50','R51','C40','R58']:
   f=fps[r];x0,y0=mm(f.GetPosition());candidates=[]
   for a in [0,90]:
    for dx in range(-24,25):
     for dy in range(-24,25):candidates.append((dx*dx+dy*dy+(1 if a!=f.GetOrientationDegrees() else 0),x0+dx*.25,y0+dy*.25,a))
   for _,x,y,a in sorted(candidates):
    f.SetOrientationDegrees(a);f.SetPosition(v(x,y));box=f.GetBoundingBox(False,False)
    if k.ToMM(box.GetX())<51 or k.ToMM(box.GetRight())>109 or k.ToMM(box.GetY())<51 or k.ToMM(box.GetBottom())>149:continue
    if any(box.Intersects(other.GetBoundingBox(False,False)) for other in fps.values() if other!=f):continue
    pads=list(f.Pads());collides=False
    for pad in pads:
     shape=pad.GetEffectiveShape(k.F_Cu)
     for t in b.GetTracks():
      if t.IsOnLayer(k.F_Cu) and shape.Collide(t.GetEffectiveShape(k.F_Cu),k.FromMM(.25)):
       collides=True;break
     if collides:break
    if not collides:
     f.Reference().SetPosition(v(x,y-2));f.Reference().SetTextAngle(k.EDA_ANGLE(0,k.DEGREES_T));print(name,r,(x,y,a));break
   else:raise RuntimeError('No collision-free local location for '+r)
 pro=path.with_suffix('.kicad_pro').read_bytes();k.ZONE_FILLER(b).Fill(b.Zones());k.SaveBoard(str(path),b);path.with_suffix('.kicad_pro').write_bytes(pro)
if __name__=='__main__':clean(sys.argv[1])
