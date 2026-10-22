"""Fork symbols for verified package choices, keeping electrical pin definitions."""
from pathlib import Path
import copy
from sexp import parse,dump,field,fields
ROOT=Path(__file__).resolve().parents[2];P=ROOT/'pcb/prototype2';lp=P/'libraries/Prototype2.kicad_sym';lib=parse(lp.read_text())
for name in ['mainboard','voice-a','voice-c']:
 p=P/name/(name+'.kicad_sch');s=parse(p.read_text());cache=field(s,'lib_symbols');syms={z[1]:z for z in fields(cache,'symbol')}
 for inst in fields(s,'symbol'):
  pp={z[1]:z for z in fields(inst,'property')};ref=pp['Reference'][2];source=field(inst,'lib_id')[1];foot=pp.get('Footprint',[None,None,''])[2]
  alias=None
  if name=='mainboard':alias={'C24':'Polarized_Cap_SMD','U4':'SN74LVC125AD_SOIC14','J2':'USB4085_Preserved'}.get(ref)
  elif foot.startswith('Prototype2:WR_PHD_'):alias='WR_PHD_'+('2' if '613002' in foot else '3')
  if not alias:continue
  target='Prototype2:'+alias
  if source==target:continue
  sym=copy.deepcopy(syms[source]);old=source.split(':')[-1];sym[1]=target
  for z in fields(sym,'symbol'):z[1]=str(z[1]).replace(old+'_',alias+'_',1)
  filt=next(z for z in fields(sym,'property') if z[1]=='ki_fp_filters');filt[2]=foot
  cache.append(sym);field(inst,'lib_id')[1]=target
  if not any(z[1]==alias for z in fields(lib,'symbol')):
   z=copy.deepcopy(sym);z[1]=alias;lib.append(z)
 p.write_text('(kicad_sch\n'+'\n'.join(dump(z) for z in s[1:])+'\n)\n')
lp.write_text(dump(lib)+'\n')
