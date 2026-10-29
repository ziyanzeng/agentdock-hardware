"""Add only R31 control routes to a copy of the GUI-reviewed Voice A board.

The router sees the old copper as protected. Its SES serialization can omit
fixed wires or round their coordinates, so retain the native originals and
their UUIDs instead of replacing the existing board with the SES wholesale.
"""
from pathlib import Path
import json
import math
import shutil
import pcbnew as k

ROOT = Path(__file__).resolve().parents[2]
JOB = ROOT / '.local/r31/routing/voice-a-gui'
OUT = ROOT / '.local/r31/voice-a'
OUT.mkdir(parents=True, exist_ok=True)
base = k.LoadBoard(str(JOB / 'base.kicad_pcb'))
routed = k.LoadBoard(str(JOB / 'base.kicad_pcb'))
assert k.ImportSpecctraSES(routed, str(JOB / 'route.ses'))
allowed = {'/KEY%d_CONTACT' % i for i in range(1, 5)} | {
    '/SLOT1_LED', '/SLOT2_LED', '/SLOT3_LED', '/REC_LED',
    '/POWER_LED_EN', '/5V_PROTECTED', '/3V3_LOGIC', '/GND',
}
original = list(base.GetTracks())
original_ids = {t.m_Uuid.AsString() for t in original}
tol = 1000  # 1 micrometre: only compensates the DSN interchange precision.

def xy(p):
    return p.x, p.y

def on_segment(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    length = math.hypot(dx, dy)
    if length == 0:
        return math.dist(p, a) <= tol
    cross = abs((p[0] - a[0]) * dy - (p[1] - a[1]) * dx) / length
    dot = (p[0] - a[0]) * dx + (p[1] - a[1]) * dy
    return cross <= tol and -tol * length <= dot <= length * length + tol * length

def already_present(t):
    for old in original:
        if old.GetNetname() != t.GetNetname():
            continue
        if isinstance(t, k.PCB_VIA):
            if isinstance(old, k.PCB_VIA) and math.dist(xy(t.GetPosition()), xy(old.GetPosition())) <= tol:
                return True
        elif not isinstance(old, k.PCB_VIA) and old.GetLayer() == t.GetLayer():
            if all(on_segment(xy(p), xy(old.GetStart()), xy(old.GetEnd())) for p in (t.GetStart(), t.GetEnd())):
                return True
    return False

added = []
for t in routed.GetTracks():
    if t.GetNetname() not in allowed or already_present(t):
        continue
    dup = t.Duplicate()
    dup.SetNet(base.FindNet(t.GetNetname()))
    dup.SetLocked(False)
    base.Add(dup)
    added.append({'net': dup.GetNetname(), 'via': isinstance(dup, k.PCB_VIA),
                  'start_mm': [k.ToMM(v) for v in xy(dup.GetStart())],
                  'end_mm': [k.ToMM(v) for v in xy(dup.GetEnd())]})
assert original_ids <= {t.m_Uuid.AsString() for t in base.GetTracks()}
k.ZONE_FILLER(base).Fill(base.Zones())
k.SaveBoard(str(OUT / 'voice-a.kicad_pcb'), base)
for suffix in ['kicad_pro', 'kicad_sch']:
    shutil.copyfile(ROOT / 'pcb/r31/voice-a' / ('voice-a.' + suffix), OUT / ('voice-a.' + suffix))
for name in ['fp-lib-table', 'sym-lib-table']:
    shutil.copyfile(ROOT / 'pcb/r31/voice-a' / name, OUT / name)
libs = OUT.parent / 'libraries'
if not libs.exists():
    libs.symlink_to(ROOT / 'pcb/r31/libraries', target_is_directory=True)
(JOB / 'candidate-changes.json').write_text(json.dumps({
    'original_copper_items_preserved': len(original),
    'original_copper_uuids_preserved': True, 'added': added,
}, indent=2) + '\n')
print('Preserved', len(original), 'native copper items; added', len(added), 'control routing items.')
