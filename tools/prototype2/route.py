"""Prepare or import a local-only Specctra routing job; keeps native checkpoints."""
import sys,json,shutil,re
from pathlib import Path
import pcbnew as k
from sexp import parse,field,fields,dump,Atom as A
ROOT=Path(__file__).resolve().parents[2];P2=ROOT/'pcb/prototype2'
name,mode=sys.argv[1:3];p=P2/name/(name+'.kicad_pcb');w=ROOT/'.local/prototype2/routing'/name;w.mkdir(parents=True,exist_ok=True)
b=k.LoadBoard(str(p));pro=p.with_suffix('.kicad_pro').read_bytes()
if mode=='prepare':
 assert not (w/'base.kicad_pcb').exists(),'Use a new named checkpoint for a subsequent routing pass'
 k.ZONE_FILLER(b).Fill(b.Zones())
 for t in b.GetTracks():t.SetLocked(True)
 k.SaveBoard(str(w/'base.kicad_pcb'),b);k.ExportSpecctraDSN(b,str(w/'raw.dsn'))
 s=(w/'raw.dsn').read_text();start=s.index('    (class kicad_default');end=s.index('\n  )\n  (wiring',start)
 ns=[str(n[1]) for n in fields(parse(s[s.index('  (network'):start]+')'),'net')]
 wide={'/VBUS_RAW','/VBUS_IDEAL','/5V_PROTECTED','/5V_MOTOR','/3V3_NFC_RESERVED','/GND'};mid={'/3V3_LOGIC','/3V3_VOICE'}
 via=re.findall(r'\(padstack "(Via\[[^"]+)"',s);assert via,'no via padstack'
 selected=next((v for v in via if '650:300' in v),via[0]);cs=[]
 for cname,nets,width in [('power',[n for n in ns if n in wide],1000),('logic',[n for n in ns if n in mid],500),('signals',[n for n in ns if n not in wide|mid],250)]:
  cs.append([A('class'),A(cname),*nets,[A('circuit'),[A('use_via'),selected]],[A('rule'),[A('width'),width],[A('clearance'),200]]])
 s=s[:start]+'\n'.join('    '+dump(c) for c in cs)+s[end:]
 settings='(autoroute_settings (autoroute on) (postroute on) (vias on) (layer_rule F.Cu (active on) (preferred_direction horizontal)) '
 if name!='mic-a':settings+='(layer_rule GND (active off) (preferred_direction horizontal)) (layer_rule Power_Signals (active on) (preferred_direction vertical)) '
 settings+='(layer_rule B.Cu (active on) (preferred_direction vertical)))'
 s=s.replace('    (boundary',settings+'\n    (boundary',1);(w/'route.dsn').write_text(s);print(name,'DSN ready',len(ns),'nets',selected)
elif mode=='import':
 assert (w/'route.ses').exists(),'No completed local routing result'
 assert k.ImportSpecctraSES(b,str(w/'route.ses')),'Specctra import failed'
 for t in b.GetTracks():t.SetLocked(False)
 k.ZONE_FILLER(b).Fill(b.Zones());k.SaveBoard(str(p),b);p.with_suffix('.kicad_pro').write_bytes(pro);print(name,'imported; DRC and width review REQUIRED')
else:raise ValueError(mode)
