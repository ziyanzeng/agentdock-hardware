"""Project-local RPW and inductor lands transcribed from manufacturer drawings.

No substitution with the visually similar but incompatible TI RPU package.
"""
from pathlib import Path
import json
H=Path(__file__).resolve().parent.parent

def header(name,descr):
 return f'(footprint "{name}" (version 20241229) (generator "pcbnew") (layer "F.Cu") (descr "{descr}") (attr smd)\n(property "Reference" "REF**" (at 0 -2.1) (layer "F.SilkS") (effects (font (size 0.7 0.7) (thickness 0.12))))\n(property "Value" "{name}" (at 0 2.1) (layer "F.Fab") (effects (font (size 0.7 0.7) (thickness 0.12))))\n'
def pad(n,x,y,w,h):
 return f'(pad "{n}" smd roundrect (at {x} {y}) (size {w} {h}) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15))\n'
def rect(x,y,l):
 return f'(fp_rect (start {-x} {-y}) (end {x} {y}) (stroke (width 0.05) (type default)) (fill none) (layer "{l}"))\n'
s=header('TI_RPW0010A','TI RPW0010A drawing 4225183/A, TPS25947 Rev C page 73; inspect before fabrication')+rect(1,1,'F.Fab')+rect(1.45,1.45,'F.CrtYd')
# Corner L-shaped lands use overlapping primitives with the same pad number.
for n,x,y in [(1,-.9,-.7),(4,-.9,.7),(7,.9,.7),(10,.9,-.7)]:
 s+=pad(n,x,y,.6,.3)+pad(n,(-.725 if x<0 else .725),(-.875 if y<0 else .875),.25,.65)
for n,x,y in [(2,-.9,-.225),(3,-.9,.225),(8,.9,.225),(9,.9,-.225)]:s+=pad(n,x,y,.6,.25)
s+=pad(5,-.25,0,.3,2.4)+pad(6,.25,0,.3,2.4)
s+='(fp_circle (center -1.45 -1.3) (end -1.35 -1.3) (stroke (width 0.12) (type default)) (fill none) (layer "F.SilkS"))\n)\n'
l=header('Bourns_SRP4020TA','SRP4020TA manufacturer recommended lands: total 5.2, gap 2.2, pad height 2.4 mm')+rect(2.35,2.16,'F.Fab')+rect(2.85,2.4,'F.CrtYd')+pad(1,-1.85,0,1.5,2.4)+pad(2,1.85,0,1.5,2.4)+')\n'
for o in ['option-a-buck','option-b-ldo']:
 p=H/o/'pcb';d=p/'PowerProposal.pretty';d.mkdir(exist_ok=True)
 (d/'TI_RPW0010A.kicad_mod').write_text(s)
 if o=='option-a-buck':(d/'Bourns_SRP4020TA.kicad_mod').write_text(l)
 (p/'fp-lib-table').write_text('(fp_lib_table (version 7) (lib (name "PowerProposal") (type "KiCad") (uri "${KIPRJMOD}/PowerProposal.pretty") (options "") (descr "Proposal-only manufacturer land patterns")))\n')
print('Local exact-package footprints created for both variants')
