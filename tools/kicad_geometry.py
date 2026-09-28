"""Inspect with KiCad's Python. Never save or refill the board."""
import argparse
import json
from pathlib import Path
import pcbnew as k
from routing_widths import audit

parser = argparse.ArgumentParser()
parser.add_argument('root', type=Path)
parser.add_argument('output', type=Path)
args = parser.parse_args()
config = json.loads((args.root/'project.json').read_text())
board = k.LoadBoard(str(args.root/config['paths']['pcb']))
footprints = {f.GetReference(): f for f in board.GetFootprints()}
points = [(k.ToMM(p.x), k.ToMM(p.y)) for d in board.GetDrawings()
          if d.GetLayer() == k.Edge_Cuts for p in (d.GetStart(), d.GetEnd())]
bounds = [min(p[0] for p in points), min(p[1] for p in points), max(p[0] for p in points), max(p[1] for p in points)]
size = [round(bounds[2]-bounds[0], 6), round(bounds[3]-bounds[1], 6)]
mismatches, outside, checked = [], [], 0
intent = json.loads((args.root/config['paths']['pin_intent']).read_text())
expected_absent = {'J6', 'J7', 'J8'}
for item in intent:
    ref = item['ref']
    if ref not in footprints:
        if ref not in expected_absent: mismatches.append({'missing_footprint': ref})
        continue
    pads = [p for p in footprints[ref].Pads() if p.GetNumber() == item['pin']]
    if not pads: mismatches.append({'missing_pad': item})
    for pad in pads:
        actual, expected = pad.GetNetname(), item['net']
        checked += 1
        ok = (actual == '' or actual.startswith('unconnected-')) if expected == 'NC' else actual.lstrip('/') == expected
        if not ok: mismatches.append(dict(ref=ref, pin=item['pin'], expected=expected, actual=actual))
for footprint in footprints.values():
    for pad in footprint.Pads():
        box = pad.GetBoundingBox()
        if (k.ToMM(box.GetX()) < bounds[0] or k.ToMM(box.GetRight()) > bounds[2]
                or k.ToMM(box.GetY()) < bounds[1] or k.ToMM(box.GetBottom()) > bounds[3]):
            outside.append([footprint.GetReference(), pad.GetNumber()])
tracks = list(board.GetTracks())
vias = sum(isinstance(t, k.PCB_VIA) for t in tracks)
def xy(point):
    return [round(k.ToMM(point.x), 6), round(k.ToMM(point.y), 6)]
widths = audit([dict(uuid=t.m_Uuid.AsString(), net=t.GetNetname(),
                    width_mm=round(k.ToMM(t.GetWidth()), 6),
                    start_mm=xy(t.GetStart()), end_mm=xy(t.GetEnd()),
                    length_mm=k.ToMM(t.GetLength())) for t in tracks if not isinstance(t, k.PCB_VIA)],
               json.loads((args.root/'pcb/routing-policy.json').read_text()))
result = dict(board_outline_mm=size, board_bounds_mm=bounds, copper_layers=board.GetCopperLayerCount(),
              footprints=len(footprints), track_segments=len(tracks)-vias, vias=vias, checked_pads=checked,
              pin_mismatches=mismatches, pads_outside=outside, excluded_logical_connectors=sorted(expected_absent),
              routing_widths=widths,
              within_target=all(a <= b for a,b in zip(size,config['board_target_mm'])))
result['passed'] = not mismatches and not outside and result['within_target'] and result['copper_layers']==config['copper_layers'] and widths['passed']
args.output.write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result))
raise SystemExit(0 if result['passed'] else 1)
