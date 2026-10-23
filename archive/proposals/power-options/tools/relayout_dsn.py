"""Prepare local-only autorouting with explicit widths and an untouched GND layer."""
import sys,json,shutil
from pathlib import Path
import pcbnew as k
from sexp import parse,field,fields,dump,Atom as A
H=Path(__file__).resolve().parent.parent;R=H.parents[1];o=sys.argv[1];p=H/o/'pcb/agentslot_g431.kicad_pcb';w=R/'.local/relayout'/o;w.mkdir(exist_ok=True)
b=k.LoadBoard(str(p));pro=p.with_suffix('.kicad_pro').read_bytes();k.ZONE_FILLER(b).Fill(b.Zones());k.SaveBoard(str(p),b);p.with_suffix('.kicad_pro').write_bytes(pro)
for t in b.GetTracks():t.SetLocked(True)
k.ExportSpecctraDSN(b,str(w/'raw.dsn'));shutil.copy2(p,w/'base.kicad_pcb')
s=(w/'raw.dsn').read_text();start=s.index('    (class kicad_default');end=s.index('\n  )\n  (wiring',start);c=parse(s[start:end]);ns=[str(n[1]) for n in fields(parse(s[s.index('  (network'):start]+')'),'net')]
wide={'/VBUS_RAW','/VBUS_IDEAL','/5V_PROTECTED','/5V_MOTOR','/3V3_NFC_RESERVED'};mid={'/3V3_LOGIC'}
cs=[]
for name,netnames,width in [('power',[n for n in ns if n in wide],1000),('mcu_supply',[n for n in ns if n in mid],1000),('signals',[n for n in ns if n not in wide|mid],250)]:
    cs.append([A('class'),A(name),*netnames,[A('circuit'),[A('use_via'),'Via[0-3]_800:400_um']],[A('rule'),[A('width'),width],[A('clearance'),200]]])
s=s[:start]+'\n'.join('    '+dump(c) for c in cs)+s[end:]
# Export names correspond to the user-visible layer names in this project.
settings='''(autoroute_settings (autoroute on) (postroute on) (vias on)
(layer_rule F.Cu (active on) (preferred_direction horizontal))
(layer_rule GND (active off) (preferred_direction horizontal))
(layer_rule Power_Signals (active on) (preferred_direction vertical))
(layer_rule B.Cu (active on) (preferred_direction horizontal)))'''
s=s.replace('    (boundary',settings+'\n    (boundary',1);s=s.replace('(width 200)','(width 250)')
# Use an existing exported through-via padstack; DSN preserves its drill diameter.
import re
available=re.findall(r'\(padstack "(Via\[0-3\][^"]+)"',s)
assert available, 'No through-via padstack exported'
selected=next((v for v in available if '600:300' in v),available[0]);s=s.replace('Via[0-3]_800:400_um',selected)
(w/'route.dsn').write_text(s);print(o,len(ns),'nets',selected)
