"""Prepare or import a local-only Specctra routing job; keeps native checkpoints."""
import sys,json,shutil,re
from pathlib import Path
import pcbnew as k
from sexp import parse,field,fields,dump,Atom as A
ROOT=Path(__file__).resolve().parents[2];P2=ROOT/'pcb/prototype2'
name,mode=sys.argv[1:3];p=P2/name/(name+'.kicad_pcb');w=ROOT/'.local/prototype2/routing'/(sys.argv[3] if len(sys.argv)>3 else name);w.mkdir(parents=True,exist_ok=True)
b=k.LoadBoard(str(p));pro=p.with_suffix('.kicad_pro').read_bytes()
if mode in ['prepare','prepare-flex']:
 assert not (w/'base.kicad_pcb').exists(),'Use a new named checkpoint for a subsequent routing pass'
 k.ZONE_FILLER(b).Fill(b.Zones())
 protected={'/GND','/VBUS_RAW','/VBUS_IDEAL','/5V_PROTECTED','/5V_MOTOR','/3V3_LOGIC','/3V3_NFC_RESERVED','/USB_D_P','/USB_D_N','/SWDIO','/SWCLK'}
 for t in b.GetTracks():
  # A flexible checkpoint permits local signal rip-up while preserving power,
  # USB and the short front-layer MCU escapes that have already passed DRC.
  a,z=t.GetStart(),t.GetEnd()
  mcu_front=t.GetLayer()==k.F_Cu and not isinstance(t,k.PCB_VIA) and all(72<k.ToMM(v.x)<88 and 71<k.ToMM(v.y)<90 for v in [a,z])
  t.SetLocked(mode=='prepare' or t.GetNetname() in protected or mcu_front)
 (w/'mode.json').write_text(json.dumps({'flexible':mode=='prepare-flex'})+'\n')
 k.SaveBoard(str(w/'base.kicad_pcb'),b);k.ExportSpecctraDSN(b,str(w/'raw.dsn'))
 s=(w/'raw.dsn').read_text();start=s.index('    (class kicad_default');end=s.index('\n  )\n  (wiring',start)
 ns=[str(n[1]) for n in fields(parse(s[s.index('  (network'):start]+')'),'net')]
 wide={'/VBUS_RAW','/VBUS_IDEAL','/5V_PROTECTED','/5V_MOTOR','/3V3_NFC_RESERVED','/GND'};mid={'/3V3_LOGIC','/3V3_VOICE'}
 via=re.findall(r'\(padstack "(Via\[[^"]+)"',s);assert via,'no via padstack'
 selected=next((v for v in via if '500:300' in v),next((v for v in via if '650:300' in v),via[0]));cs=[]
 for cname,nets,width in [('power',[n for n in ns if n in wide],1000),('logic',[n for n in ns if n in mid],500),('signals',[n for n in ns if n not in wide|mid],250)]:
  cs.append([A('class'),A(cname),*nets,[A('circuit'),[A('use_via'),selected]],[A('rule'),[A('width'),width],[A('clearance'),200]]])
 s=s[:start]+'\n'.join('    '+dump(c) for c in cs)+s[end:]
 settings='(autoroute_settings (autoroute on) (postroute on) (vias on) (layer_rule F.Cu (active on) (preferred_direction horizontal)) '
 if name!='mic-a':settings+='(layer_rule GND (active off) (preferred_direction horizontal)) (layer_rule Power_Signals (active on) (preferred_direction vertical)) '
 settings+='(layer_rule B.Cu (active on) (preferred_direction vertical)))'
 s=s.replace('    (boundary',settings+'\n    (boundary',1);(w/'route.dsn').write_text(s);print(name,'DSN ready',len(ns),'nets',selected)
elif mode=='import':
 assert (w/'route.ses').exists(),'No completed local routing result'
 before=k.LoadBoard(str(w/'base.kicad_pcb'));flex=json.loads((w/'mode.json').read_text()).get('flexible',False) if (w/'mode.json').exists() else False
 original=[t for t in before.GetTracks() if not flex or t.IsLocked()]
 assert k.ImportSpecctraSES(b,str(w/'route.ses')),'Specctra import failed'
 # The KiCad SES importer replaces copper, while a router may omit fixed wires.
 def key(t):return (t.GetNetname(),t.GetLayer(),t.GetStart().x,t.GetStart().y,t.GetEnd().x,t.GetEnd().y,t.GetWidth(k.F_Cu) if isinstance(t,k.PCB_VIA) else t.GetWidth())
 present={key(t) for t in b.GetTracks()}
 for t in original:
  if key(t) not in present:
   copy=t.Duplicate();copy.SetNet(b.FindNet(t.GetNetname()));b.Add(copy)
 for t in b.GetTracks():t.SetLocked(False)
 k.ZONE_FILLER(b).Fill(b.Zones());k.SaveBoard(str(p),b);p.with_suffix('.kicad_pro').write_bytes(pro);print(name,'imported; DRC and width review REQUIRED')
else:raise ValueError(mode)
