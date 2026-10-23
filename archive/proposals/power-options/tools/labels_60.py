"""Move proposal reference labels off pads; preserve connector pin names."""
from pathlib import Path
import sys
import pcbnew as k
H=Path(__file__).resolve().parent.parent;o=sys.argv[1];p=H/o/'pcb/agentslot_g431.kicad_pcb';b=k.LoadBoard(str(p));fps={f.GetReference():f for f in b.GetFootprints()}
pos={'U6':(103,74.4),'U7':(104,111.4),'U8':(104,94.4),'U13':(104,135.4),'U9':(79.5,61.1),'U12':(92.5,142),'R45':(101,134.6),'R46':(97.9,137),'C24':(104,119.5),'C21':(98,87),'C22':(108.7,87),'C19':(99.5,82.9),'C28':(108.7,93),'D5':(102.5,54),'R40':(100,72.7),'R36':(99,65.5),'R38':(99.5,69.7)}
if o=='option-b-ldo':pos.update({'U6':(103.5,73.8),'C19':(97,87),'C21':(106,90.1)})
def v(x,y):return k.VECTOR2I(k.FromMM(x),k.FromMM(y))
for r,(x,y) in pos.items():
 if r in fps:
  fps[r].Reference().SetPosition(v(x,y))
  if r in ['C28','C22']:fps[r].Reference().SetTextAngle(k.EDA_ANGLE(90,k.DEGREES_T))
for t in b.GetDrawings():
 if not isinstance(t,k.PCB_TEXT):continue
 if 'TA REVIEW' in t.GetText() or '60 x 100 mm' in t.GetText():
  t.SetText(('A BUCK' if o=='option-a-buck' else 'B LDO')+' | 60 x 100 mm');t.SetPosition(v(82,148.5));t.SetTextSize(v(.8,.8));t.SetTextThickness(k.FromMM(.11))
 if t.GetText()=='GND' and abs(k.ToMM(t.GetPosition().x)-91)<.1 and abs(k.ToMM(t.GetPosition().y)-139.7)<.1:t.SetPosition(v(88,141.8))
k.SaveBoard(str(p),b)
