"""One-time placement migration from schematics. Refuses to overwrite new boards."""
import pcbnew as k
from pathlib import Path
import json,sys,hashlib,xml.etree.ElementTree as ET
from sexp import parse,field,fields
ROOT=Path(__file__).resolve().parents[2];P2=ROOT/'pcb/prototype2';LOCAL=ROOT/'.local/prototype2';LIB=Path('/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints')
def v(x,y):return k.VECTOR2I(k.FromMM(x),k.FromMM(y))
def mm(p):return (k.ToMM(p.x),k.ToMM(p.y))
def drawtext(b,t,x,y,layer=k.F_SilkS,size=.8):
 d=k.PCB_TEXT(b);d.SetText(t);d.SetPosition(v(x,y));d.SetTextSize(v(size,size));d.SetTextThickness(k.FromMM(.12));d.SetLayer(layer);b.Add(d)
def load(name):
 p=P2/name;path=p/(name+'.kicad_pcb');main=name=='mainboard'
 if main:
  frozen=json.loads((P2/'baseline.json').read_text())['files']['pcb/agentslot_g431.kicad_pcb']
  assert hashlib.sha256(path.read_bytes()).hexdigest()==frozen,'Mainboard already edited'
  b=k.LoadBoard(str(path))
 else:
  assert not path.exists(),'Refusing to overwrite existing native board'
  b=k.BOARD();b.SetCopperLayerCount(2 if name=='mic-a' else 4)
  if name!='mic-a':b.SetLayerName(k.In1_Cu,'GND');b.SetLayerName(k.In2_Cu,'Power_Signals')
  w,h=(15,20) if name=='mic-a' else (60,100)
  for a,c in [((50,50),(50+w,50)),((50+w,50),(50+w,50+h)),((50+w,50+h),(50,50+h)),((50,50+h),(50,50))]:
   d=k.PCB_SHAPE(b);d.SetShape(k.SHAPE_T_SEGMENT);d.SetStart(v(*a));d.SetEnd(v(*c));d.SetLayer(k.Edge_Cuts);d.SetWidth(k.FromMM(.05));b.Add(d)
  ds=b.GetDesignSettings();ds.m_MinClearance=k.FromMM(.2);ds.m_TrackMinWidth=k.FromMM(.2);ds.m_ViasMinSize=k.FromMM(.6);ds.m_MinThroughDrill=k.FromMM(.3)
 sch=parse((p/(name+'.kicad_sch')).read_text());rid=field(sch,'uuid')[1]
 comps={next(z[2] for z in fields(s,'property') if z[1]=='Reference'):s for s in fields(sch,'symbol')}
 xml=ET.parse(LOCAL/(name+'.xml'));netpins={};funcs={}
 nets={n.GetNetname():n for n in b.GetNetsByNetcode().values()}
 for n in xml.findall('.//nets/net'):
  nn=n.get('name')
  if nn not in nets:q=k.NETINFO_ITEM(b,nn);b.Add(q);nets[nn]=q
  for node in n.findall('node'):
   netpins[(node.get('ref'),node.get('pin'))]=nn;funcs[(node.get('ref'),node.get('pin'))]=(node.get('pinfunction',''),node.get('pintype','passive'))
 fps={f.GetReference():f for f in b.GetFootprints()}
 removed=[]
 for r,f in list(fps.items()):
  if r not in comps and not r.startswith('H'):
   removed.extend([mm(z.GetPosition()) for z in f.Pads()]);b.RemoveNative(f);del fps[r]
 changed={'/NFC3_IRQ_N','/M3_IN4','/QUAL_LED_RESERVED','/HEARTBEAT_RESERVED','/VALID_LED_RESERVED','/LED3_A','/LED4_A','/VALID_LED_A','/HALL1_RAW','/HALL2_RAW','/HALL3_RAW'}
 for t in list(b.GetTracks()):
  if t.GetNetname() in changed or (not isinstance(t,k.PCB_VIA) and (mm(t.GetStart()) in removed or mm(t.GetEnd()) in removed)):b.RemoveNative(t)
 for r,s in comps.items():
  props={z[1]:z[2] for z in fields(s,'property')};fp=props.get('Footprint')
  if not fp:continue
  if r not in fps:
   ln,fn=fp.split(':');folder=P2/'libraries'/f'{ln}.pretty' if ln=='Prototype2' else p/f'{ln}.pretty' if ln=='PowerProposal' else LIB/f'{ln}.pretty'
   f=k.FootprintLoad(str(folder),fn);assert f,(r,fp)
   f.SetFPID(k.LIB_ID(ln,fn));f.SetReference(r);f.SetValue(props['Value']);b.Add(f);fps[r]=f
   f.Value().SetVisible(False);f.Reference().SetTextSize(v(.8,.8));f.Reference().SetTextThickness(k.FromMM(.12))
  f=fps[r];kp=k.KIID_PATH();kp.push_back(k.KIID(rid));kp.push_back(k.KIID(field(s,'uuid')[1]));f.SetPath(kp)
  f.SetSheetfile(name+'.kicad_sch');f.SetSheetname('')
  f.SetDNP(field(s,'dnp',['dnp','no'])[1]=='yes')
  for pad in f.Pads():
   key=(r,pad.GetNumber());nn=netpins.get(key)
   pad.SetNet(nets[nn] if nn else None)
   if key in funcs:pad.SetPinFunction(funcs[key][0]);pad.SetPinType(funcs[key][1])
  if r.startswith('U') and props.get('Value')=='TPD2E2U06DRLR':
   for pad in f.Pads():pad.SetLocalClearance(k.FromMM(.15))
 return b,fps,path

def positions(name,fps):
 if name=='mainboard':
  return {'J13':(80,145,0),'R49':(73,94,0),'R50':(77,94,0),'R51':(60,95,90),'C40':(64,95,90),'R52':(99.5,97,0),'R53':(99.5,103,0),'R54':(104,77,90),'R55':(106.5,78,90),'R56':(96,97,90),'R57':(96,103,90),'R58':(65,134,0),'R59':(83,134,0),'R60':(97,135,0)}
 if name=='mic-a':return {'J1':(57.5,64.5,0),'MIC1':(57.5,55,0),'C1':(53,54,90),'C2':(53,58,90),'R1':(62,54,90),'R2':(62,58,90)}
 pos={'H1':(55,55,0),'H2':(105,55,0),'H3':(55,145,0),'H4':(105,145,0),'J1':(80,145,0),'U1':(80,120,0),'U2':(80,92,0),'U3':(97,136,0),'U4':(61,106,0),'U5':(61,120,0),'J2':(54,90,0),'J3':(54,104,0),'J4':(54,118,0),'SW1':(62,65,0),'SW2':(80,65,0),'SW3':(98,65,0),'SW4':(76.75,76,0),'SW5':(95,126,0),'J5':(62,72,90),'J6':(80,72,90),'J7':(98,72,90),'J8':(90,77,90)}
 for i,x in enumerate([62,74,86,98],1):
  pos['R'+str(2*i-1)]=(x,84,0);pos['R'+str(2*i)]=(x,87,0);pos['C'+str(i)]=(x,90,0)
 for i,(x,y) in enumerate([(62,56),(80,56),(98,56),(86,77),(65,97),(65,101),(65,105)],1):
  pos['D'+str(i)]=(x,y,0);pos['R'+str(8+i)]=(x,y+3,0);pos['R'+str(15+i)]=(x+4,y+3,90)
 for i in range(2):pos['R'+str(23+i)]=(73+i*5,131,90)
 for i in range(4):pos['R'+str(25+i)]=(87,117+i*3,0)
 for i in range(3):pos['R'+str(29+i)]=(59,92+i*14,90)
 pos.update({'R32':(92,136,90),'C5':(80,99,0),'C6':(80,113,0),'C7':(75,113,0),'C8':(101,136,90),'C9':(97,141,0),'C10':(92,141,0)})
 if name=='voice-a':
  pos['J9']=(97,108,180)
  for i in range(1,11):pos['TP'+str(i)]=(69+((i-1)%5)*4,137-((i-1)//5)*3,0)
 else:
  pos.update({'J9':(104,92,0),'U6':(96,98,0),'U7':(96,116,90),'R33':(101,99,90),'C11':(104,99,90),'C12':(91,96,90),'C13':(91,100,90),'C14':(101,103,0),'C15':(96,93,0),'C16':(92,92,90),'R34':(96,104,0),'R35':(96,107,0),'R36':(101,107,0),'R37':(91,110,0),'R38':(96,110,0),'C17':(91,114,90),'C18':(101,111,90),'R39':(92,121,0),'R40':(98,121,0),'C19':(92,125,0),'C20':(104,119,90),'C21':(104,115,90),'R41':(104,124,90)})
  for i in range(1,13):pos['TP'+str(i)]=(65+((i-1)%6)*4,136-((i-1)//6)*3,0)
 return pos

if __name__=='__main__':
 name=sys.argv[1];b,fps,path=load(name);pos=positions(name,fps)
 for r,q in pos.items():
  f=fps[r];f.SetOrientationDegrees(q[2]);f.SetPosition(v(q[0],q[1]));f.Reference().SetPosition(v(q[0],q[1]-2));f.Reference().SetTextAngle(k.EDA_ANGLE(0,k.DEGREES_T))
 if name!='mainboard':
  assert set(pos)==set(fps),('missing positions',set(fps)-set(pos),'extra',set(pos)-set(fps))
  nets={n.GetNetname():n for n in b.GetNetsByNetcode().values()};zone=k.ZONE(b);zone.SetLayer(k.B_Cu if name=='mic-a' else k.In1_Cu);zone.SetNet(nets['/GND']);zone.SetLocalClearance(k.FromMM(.2));zone.SetPadConnection(k.ZONE_CONNECTION_FULL);zone.SetThermalReliefGap(k.FromMM(.3));zone.SetThermalReliefSpokeWidth(k.FromMM(.25));zone.SetMinThickness(k.FromMM(.2))
  o=zone.Outline();o.NewOutline();w,h=(15,20) if name=='mic-a' else(60,100)
  for x,y in [(50.5,50.5),(49.5+w,50.5),(49.5+w,49.5+h),(50.5,49.5+h)]:o.Append(k.FromMM(x),k.FromMM(y))
  b.Add(zone)
 if name!='mic-a':drawtext(b,'P2 '+name.upper()+' / REVIEW',80,52,size=.9)
 else:drawtext(b,'P2 MIC-A',57.5,51.5,size=.7)
 drawtext(b,'PIN 1',70 if name!='mic-a' else 52,141 if name!='mic-a' else 61,layer=k.F_SilkS,size=.7)
 pro=path.with_suffix('.kicad_pro').read_bytes();k.SaveBoard(str(path),b);path.with_suffix('.kicad_pro').write_bytes(pro)
 out={'board':name,'positions_mm':{r:[*mm(f.GetPosition()),f.GetOrientationDegrees()] for r,f in fps.items()},'status':'unrouted placement; native DRC and GUI review pending'}
 (path.parent/'placement.json').write_text(json.dumps(out,indent=2)+'\n')
 print(name,'placed',len(fps),'footprints')
