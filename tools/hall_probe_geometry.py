"""Check the remote probe's physical pins and envelope with KiCad Python."""
import json
import sys
from pathlib import Path
import pcbnew as k

root, output = map(Path, sys.argv[1:])
board = k.LoadBoard(str(root/'pcb/hall_probe.kicad_pcb'))
footprints = {f.GetReference(): f for f in board.GetFootprints()}
intent = json.loads((root/'validation/hall_probe_pin_intent.json').read_text())
errors = []
checked = 0
for item in intent:
    if item['ref'].startswith('#'):
        continue  # Supply flags are schematic declarations, not physical parts.
    f = footprints.get(item['ref'])
    pads = [] if f is None else [p for p in f.Pads() if p.GetNumber() == item['pin']]
    if not pads:
        errors.append({'missing_pad': item})
    for pad in pads:
        checked += 1
        if pad.GetNetname().lstrip('/') != item['net']:
            errors.append({'ref': item['ref'], 'pin': item['pin'], 'expected': item['net'], 'actual': pad.GetNetname()})
points = [k.ToMM(p) for d in board.GetDrawings() if d.GetLayer() == k.Edge_Cuts for p in (d.GetStart(), d.GetEnd())]
bounds = [min(p[0] for p in points), min(p[1] for p in points), max(p[0] for p in points), max(p[1] for p in points)]
size = [round(bounds[2]-bounds[0], 6), round(bounds[3]-bounds[1], 6)]
tracks = []
for t in board.GetTracks():
    if isinstance(t, k.PCB_VIA):
        continue
    width = round(k.ToMM(t.GetWidth()), 6)
    tracks.append({'net': t.GetNetname(), 'width_mm': width, 'start_mm': k.ToMM(t.GetStart()), 'end_mm': k.ToMM(t.GetEnd())})
    expected = .25 if t.GetNetname().endswith('HALL_OUT') else 1.
    # One short 0.5 mm VCC escape leaves the 1.27 mm pitch TO-92 pad.
    escape = t.GetNetname().endswith('3V3_PROBE') and width == .5 and k.ToMM(t.GetLength()) <= 1.1 and max(k.ToMM(t.GetStart())[1], k.ToMM(t.GetEnd())[1]) <= 104.1
    if width != expected and not escape:
        errors.append({'unexpected_width': tracks[-1]})
result = {'board_outline_mm': size, 'copper_layers': board.GetCopperLayerCount(), 'checked_pads': checked, 'pin_or_width_errors': errors, 'tracks': tracks}
result['passed'] = not errors and size == [12., 18.] and board.GetCopperLayerCount() == 2 and checked == 8
output.write_text(json.dumps(result, indent=2)+'\n')
raise SystemExit(0 if result['passed'] else 1)
