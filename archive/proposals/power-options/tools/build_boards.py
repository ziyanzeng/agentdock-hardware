"""Place new proposal parts on an independent, frozen-baseline PCB copy.

Routing is a separate step so the baseline bytes and placement decision are auditable.
"""
import pcbnew as k
from pathlib import Path
import sys,json,subprocess
from sexp import parse,field,fields
H=Path(__file__).resolve().parent.parent;REPO=H.parents[1]
option=sys.argv[1];p=H/option/'pcb'
assert option in ['option-a-buck','option-b-ldo']
(p/'agentslot_g431.kicad_pcb').write_bytes(subprocess.check_output(['git','show','64f5387:pcb/agentslot_g431.kicad_pcb'],cwd=REPO))
b=k.LoadBoard(str(p/'agentslot_g431.kicad_pcb'));root=parse((p/'agentslot_g431.kicad_sch').read_text());rootid=field(root,'uuid')[1]
intent=json.loads((H/option/'new-pin-intent.json').read_text());parts=json.loads((H/option/'new-parts.json').read_text())
def v(x,y):return k.VECTOR2I(k.FromMM(x),k.FromMM(y))
nets={n.GetNetname():n for n in b.GetNetsByNetcode().values()}
for name in sorted({i['net'] for i in intent if i['net']!='NC'}):
 name='/'+name
 if name not in nets:n=k.NETINFO_ITEM(b,name);b.Add(n);nets[name]=n
fps={f.GetReference():f for f in b.GetFootprints()};lib=Path('/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints')
positions={
 'U5':(61.8,58.6,0),'R35':(58.5,58,90),'R36':(58.5,62,90),'R37':(62.2,62.5,0),'R38':(62.2,65,0),'R39':(63.5,54,0),'C16':(60,54.5,0),'C17':(67,53,0),'D5':(66.5,56.5,90),'C18':(65.5,62.5,90),'R40':(60,67,0),
 'U6':(68.5,63,0),'C19':(67.5,67,0),'C20':(72,67,0),'L1':(72.5,61.5,90),'C21':(77,65.5,90),'C22':(81,65.5,90),
 'U7':(70,130.5,0),'R41':(66.5,126,0),'R42':(71,126,0),'C23':(67,130,90),'C24':(78,130.5,180),'C25':(78,125.8,0),
 'U8':(63.8,104.5,0),'R43':(62,100,0),'R44':(62,109,0),'C26':(66.4,109,90),'C27':(63,96.9,0),'C28':(66.5,112.5,90),
 'U9':(76.5,59.7,0),'U10':(80,57.8,0),
 'U11':(68.5,143,90),'U12':(89.2,143,90),
 'U13':(87.3,63.7,0),'R45':(86.5,67,0),'R46':(91,66.1,0),'C29':(86,60.3,90),'C30':(95,65,0)}
if option=='option-b-ldo':positions.update({'U6':(72,63.5,0),'C19':(65.5,67.3,0),'C21':(78.5,65.5,90)})
for s in fields(root,'symbol'):
 props={z[1]:z[2] for z in fields(s,'property')};ref=props['Reference'];fp=props.get('Footprint')
 if not fp or ref in fps:continue
 l,n=fp.split(':');f=k.FootprintLoad(str(p/(l+'.pretty') if l=='PowerProposal' else lib/(l+'.pretty')),n)
 assert f,fp
 f.SetFPID(k.LIB_ID(l,n));f.SetReference(ref);f.SetValue(props['Value']);path=k.KIID_PATH();path.push_back(k.KIID(rootid));path.push_back(k.KIID(field(s,'uuid')[1]));f.SetPath(path);b.Add(f);fps[ref]=f
 for pad in f.Pads():
  nn=next((i['net'] for i in intent if i['ref']==ref and i['pin']==pad.GetNumber()),None)
  if nn and nn!='NC':pad.SetNet(nets['/'+nn])
 f.Value().SetVisible(False);f.Reference().SetTextSize(v(.65,.65));f.Reference().SetTextThickness(k.FromMM(.11))
 x,y,a=positions[ref];f.SetOrientationDegrees(a);f.SetPosition(v(x,y));f.Reference().SetPosition(v(x,y-1.8));f.Reference().SetTextAngle(k.EDA_ANGLE(0,k.DEGREES_T))
# The only new MCU signal assignment is PA15, pin 51.
for pad in fps['U1'].Pads():
 if pad.GetNumber()=='51':pad.SetNet(nets['/VBUS_PRESENT'])
for d in list(b.GetDrawings()):
 if isinstance(d,k.PCB_TEXT) and any(t in d.GetText().upper() for t in ['RESERV','NOT FITTED']):
  d.SetText(d.GetText().replace('RESERVED','PROPOSAL').replace('RESERVE','PROPOSAL'))
t=k.PCB_TEXT(b);t.SetText(('A: BUCK' if option=='option-a-buck' else 'B: LDO')+' / TA REVIEW');t.SetPosition(v(74,148.5));t.SetTextSize(v(.8,.8));t.SetTextThickness(k.FromMM(.12));t.SetLayer(k.F_SilkS);b.Add(t)
k.ZONE_FILLER(b).Fill(b.Zones());k.SaveBoard(str(p/'agentslot_g431.kicad_pcb'),b)
(H/option/'placement.json').write_text(json.dumps(positions,indent=2)+'\n')
print(option,'footprints',len(fps),'new',len(parts))
