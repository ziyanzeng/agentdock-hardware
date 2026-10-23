"""One-time 60 x 100 mm placement revision, based on the saved 50 mm studies.

Restores the frozen baseline's complete routing before placing the new power
circuits in the added right-hand strip. Never operates on root pcb/.
"""
from pathlib import Path
import sys, json, subprocess
import pcbnew as k
from sexp import parse, fields, dump

H = Path(__file__).resolve().parent.parent
R = H.parents[1]
option = sys.argv[1]
assert option in ['option-a-buck', 'option-b-ldo']
p = H / option / 'pcb/agentslot_g431.kicad_pcb'
assert not p.with_name('~' + p.name + '.lck').exists(), 'Close the PCB editor first.'
assert (R / 'pcb/agentslot_g431.kicad_pcb').read_bytes() == subprocess.check_output(
    ['git', 'show', '64f5387:pcb/agentslot_g431.kicad_pcb'], cwd=R)
root = parse(p.read_text())
assert not (H / option / 'review/resize.json').exists(), 'Already widened; do not reset routing.'
base = parse((R / 'pcb/agentslot_g431.kicad_pcb').read_text())
root = [x for x in root if not (isinstance(x, list) and x[0] in ['segment', 'via'])]
root += fields(base, 'segment') + fields(base, 'via')
temp = R / '.local' / ('widen-' + option + '.kicad_pcb')
temp.write_text(dump(root))
b = k.LoadBoard(str(temp))
assert k.ToMM(b.GetBoardEdgesBoundingBox().GetWidth()) < 51, 'Already widened.'

def v(x, y):
    return k.VECTOR2I(k.FromMM(x), k.FromMM(y))

positions = {
    'U5': (104, 62, 0), 'C17': (102.5, 57.5, 90), 'D5': (100, 54, 90),
    'R35': (99, 59, 90), 'R36': (99, 63.5, 90),
    'R37': (97, 63.5, 90), 'R38': (97, 68, 90),
    'R39': (107, 59.5, 90), 'C16': (107, 65.5, 90),
    'C18': (103, 68, 90), 'R40': (100, 71, 0),
    'U6': (103, 77, 0), 'C19': (100, 79, 90),
    'C20': (107, 75, 90), 'L1': (105, 81.25, 0),
    'C21': (101.5, 87, 90), 'C22': (106, 87, 90),
    'U8': (104, 97, 0), 'C27': (100, 94.5, 90), 'C28': (106.5, 93, 90),
    'R43': (100, 101, 90), 'R44': (107, 100, 90), 'C26': (105, 104, 0),
    'U7': (104, 114, 0), 'C23': (100, 110, 90), 'R41': (100, 117, 90),
    'R42': (107, 117, 90), 'C25': (107, 110, 90), 'C24': (104, 126, 90),
    'U13': (104, 138, 0), 'R45': (100, 133, 90), 'R46': (100, 137, 90),
    'C29': (107, 134, 90), 'C30': (100, 141, 90),
    'U9': (77.25, 59.75, 0), 'U10': (82, 56, 0),
    'U11': (70.5, 141.5, 90), 'U12': (91.25, 139.75, 90),
}
if option == 'option-b-ldo':
    positions.update({'U6': (103.5, 79, 0), 'C19': (100, 84.5, 90), 'C21': (106, 87, 90)})
fps = {f.GetReference(): f for f in b.GetFootprints()}
for ref, (x, y, a) in positions.items():
    if ref not in fps:
        continue
    f = fps[ref]
    f.SetOrientationDegrees(a)
    f.SetPosition(v(x, y))
    f.Reference().SetPosition(v(x, y-2))
    f.Reference().SetTextAngle(k.EDA_ANGLE(0, k.DEGREES_T))
for ref in ['H2', 'H4']:
    fps[ref].Move(v(10, 0))
for d in b.GetDrawings():
    if d.GetLayer() == k.Edge_Cuts:
        a, z = d.GetStart(), d.GetEnd()
        if a.x == k.FromMM(100): a.x = k.FromMM(110)
        if z.x == k.FromMM(100): z.x = k.FromMM(110)
        d.SetStart(a); d.SetEnd(z)
    if isinstance(d, k.PCB_TEXT) and 'TA REVIEW' in d.GetText():
        d.SetText(('A BUCK' if option == 'option-a-buck' else 'B LDO') + ' 60x100 / TA REVIEW')
        d.SetPosition(v(79, 148.5))
for zone in b.Zones():
    outline = zone.Outline()
    for i in range(outline.TotalVertices()):
        pt = outline.CVertex(i)
        if pt.x > k.FromMM(99):
            outline.SetVertex(i, v(109.2, k.ToMM(pt.y)))
k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p), b)
(H / option / 'placement.json').write_text(json.dumps(positions, indent=2) + '\n')
(H / option / 'review/resize.json').write_text(json.dumps({
    'from_commit': 'f738acc434badcabb7b4a4ab435b441c2bdefe39',
    'frozen_base_commit': '64f5387a74b294624bb5d7ed6e6e8279c9d18dc1',
    'outline_mm': [60, 100], 'bounds_mm': [50, 50, 110, 150],
    'baseline_copper_restored_before_local_reroute': True,
    'baseline_footprints_moved': ['H2', 'H4'],
    'placement_rationale': 'Power components moved into the added right strip; connector ESD remains near external interfaces.'
}, indent=2) + '\n')
print(option, 'expanded; original copper restored; new power island placed')
