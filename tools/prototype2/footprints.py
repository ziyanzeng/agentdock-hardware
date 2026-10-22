"""Explicit creation of two project-local footprints from manufacturer drawings."""
from pathlib import Path
import json,hashlib
from schematic import P2
D=P2/'libraries/Prototype2.pretty';D.mkdir(exist_ok=True)
def line(x1,y1,x2,y2,layer='F.SilkS',width=.12):return f'(fp_line (start {x1} {y1}) (end {x2} {y2}) (stroke (width {width}) (type solid)) (layer "{layer}"))'
def rect(x1,y1,x2,y2,layer,width):return f'(fp_rect (start {x1} {y1}) (end {x2} {y2}) (stroke (width {width}) (type solid)) (fill none) (layer "{layer}"))'
def prop(n,v,x,y,layer):return f'(property "{n}" "{v}" (at {x} {y} 0) (layer "{layer}") (effects (font (size 1 1) (thickness .15))))'
def write(name,items):
    path=D/(name+'.kicad_mod')
    assert not path.exists(),'Do not overwrite a manually edited footprint'
    path.write_text(f'(footprint "{name}" (version 20241229) (generator pcbnew) (layer "F.Cu")\n'+ '\n'.join(items)+'\n)\n')
if __name__=='__main__':
    a=['(attr through_hole)',prop('Reference','SW**',0,-5.4,'F.SilkS'),prop('Value','TL2201EEYA',0,5.5,'F.Fab'),rect(-4.25,-4.25,4.25,4.25,'F.Fab',.1),rect(-4.5,-4.5,4.5,4.5,'F.CrtYd',.05),rect(-4.36,-4.36,4.36,4.36,'F.SilkS',.12),line(-3.2,4.6,-1.8,4.6), '(descr "E-Switch TL2201EEYA drawing P021509: 8.5 x 8.5 body, 2.5 x 5.4 pin grid; upper row 4/5/6, lower 1/2/3. COM 2,5; latched NO 3,6")']
    for row,ns in [(-2.7,[4,5,6]),(2.7,[1,2,3])]:
        for x,n in zip([-2.5,0,2.5],ns):a.append(f'(pad "{n}" thru_hole {"rect" if n==1 else "circle"} (at {x} {row}) (size 1.5 1.5) (drill .8) (layers "*.Cu" "*.Mask"))')
    # The official model is archived; placement is attached only after orientation review.
    write('TL2201EEYA',a)
    a=['(attr smd)',prop('Reference','MIC**',0,-3,'F.SilkS'),prop('Value','DMM-4026-B-I2S-R',0,3,'F.Fab'),rect(-1.5,-2,1.5,2,'F.Fab',.1),rect(-1.8,-2.3,1.8,2.3,'F.CrtYd',.05),line(-1.7,-2.15,1.6,-2.15),line(-1.7,-2.15,-1.7,-1.7),'(descr "PUI DMM-4026-B-I2S-R drawing pages 6-7. Bottom view mirrored to PCB top view. Body 3x4x1 mm. Acoustic NPTH 0.6 mm; GND annulus OD 1.65 ID 1.05.")']
    for x,ns in [(-1.075,[1,2,3]),(1.075,[7,6,5])]:
        for y,n in zip([-1.575,-.925,-.275],ns):a.append(f'(pad "{n}" smd rect (at {x} {y}) (size .6 .4) (layers "F.Cu" "F.Paste" "F.Mask"))')
    a.append('(pad "4" smd custom (at .675 1) (size .3 .3) (layers "F.Cu" "F.Paste" "F.Mask") (options (clearance outline) (anchor circle)) (primitives (gr_circle (center -.675 0) (end 0 0) (width .3) (fill no))))')
    a.append('(pad "" np_thru_hole circle (at 0 1) (size .6 .6) (drill .6) (layers "*.Cu" "*.Mask"))')
    a.append('(fp_circle (center 0 1) (end .525 1) (stroke (width .05) (type solid)) (fill none) (layer "Dwgs.User"))')
    write('DMM-4026-B-I2S-R',a)
    print('Wrote datasheet-derived footprints; native loading and DRC pending')
