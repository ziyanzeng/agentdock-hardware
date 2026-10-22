"""Separate reference/value fields from connected net labels in new voice sheets.

Apply once to the label-based draft; never move electrical objects or regenerate CAD.
"""
from pathlib import Path
from sexp import parse,field,fields,dump,Atom as A
ROOT=Path(__file__).resolve().parents[2]
for name in ['voice-a','voice-c','mic-a']:
 p=ROOT/'pcb/prototype2'/name/(name+'.kicad_sch')
 s=parse(p.read_text())
 for x in fields(s,'symbol'):
  props={z[1]:z for z in fields(x,'property')};ref=props['Reference'][2]
  if ref.startswith('#'):continue
  at=field(x,'at');px,py=map(float,at[1:3]);lib=str(field(x,'lib_id')[1])
  if lib in ['Device:R','Device:C']:
   for key,dy in [('Reference',-1.27),('Value',1.27)]:
    q=props[key];a=field(q,'at');a[1:]=[px+3.81,py+dy,0]
    e=field(q,'effects');e[:]=[z for z in e if not(isinstance(z,list) and z[0]=='justify')];e.append([A('justify'),A('left')])
  elif ref.startswith(('U','J','SW','MIC')):
   for key in ['Reference','Value']:field(props[key],'at')[2]=float(field(props[key],'at')[2])-2.54
 p.write_text('(kicad_sch\n'+'\n'.join(dump(z) for z in s[1:])+'\n)\n')
 print(name,'field positions only')
