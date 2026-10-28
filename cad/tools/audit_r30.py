"""Inventory coverage is not mounting acceptance; retain unresolved families explicitly."""
from pathlib import Path
import collections
import hashlib
import json

CAD = Path(__file__).resolve().parents[1]
OUT = CAD / 'assemblies/R30-serviceable'
current = json.loads((CAD/'registry/current-design.json').read_text())
source = CAD / current['inventory']
raw = json.loads(source.read_text())

# IDs point to the bilingual installation audit. None implies a physical test pass.
def family(row):
    name = row['path']
    if name.startswith('AD-R30A41_'): return 'M30-F24'
    if name.startswith('AD-R30A39_MIC_FFC_ROUTE_REFERENCE'): return 'M30-F23'
    if name.startswith('AD-FLIP_LOCK_'): return 'M30-F07'
    if name.startswith('AD-R30A34_BASE_'): return 'M30-F02'
    if name.startswith('AD-R30A34_BRIDGE_'): return 'M30-F03'
    if name.startswith('AD-R30A34_GUIDE_'): return 'M30-F04'
    if name.startswith('AD-R30A34_MAIN_'): return 'M30-F14'
    if name.startswith('AD-R30A29_BASE_'): return 'M30-F02'
    if name.startswith('AD-R30A29_FRONT_'): return 'M30-F01'
    if name.startswith('AD-R30A29_VOICE_'): return 'M30-F14'
    if name.startswith('AD-R30A29_'): return 'M30-F08'
    if name.startswith(('AD-R30A14_FRONT_', 'AD-R30A14_REAR_')): return 'M30-F01'
    if name.startswith(('AD-R30A14_BASE_', 'AD-R30A15_BASE_')): return 'M30-F02'
    if name.startswith('AD-R30A25_N3_SLOT_'): return 'M30-F05'
    if name.startswith('AD-R30A25_READER_'): return 'M30-F12'
    if name.startswith('AD-R30A21_BASE_'): return 'M30-F02'
    if name.startswith('AD-R30A21_DRIVER_'): return 'M30-F11'
    if name.startswith('AD-R30A15_MIC_'): return 'M30-F09'
    if name.startswith('AD-R30A19_REC_SUPPORT_BRIDGE:'): return 'M30-F03'
    if name.startswith('AD-R30A19_REC_'): return 'M30-F10'
    if 'AD-R30_FRONT_' in name or 'AD-R30_REAR_' in name: return 'M30-F01'
    if 'AD-R30_BASE_' in name: return 'M30-F02'
    if 'AD-R30_BUTTON_BRIDGE_' in name: return 'M30-F03'
    if 'AD-R30_B3_' in name: return 'M30-F04'
    if 'AD-R30_N3_' in name: return 'M30-F05'
    if 'AD-R30_DISPLAY_LEDGE_' in name: return 'M30-F06'
    if name.startswith(('AD-R30A14_FRAME_', 'AD-R30A16_FRAME_')): return 'M30-F07'
    if name.startswith('AD-R30A14_FLAT_BRIDGE_'): return 'M30-F16'
    if 'AD-R30_FRAME_' in name or name.startswith('AD-R17_'): return 'M30-F07'
    if 'LIGHT_GUIDE' in name: return 'M30-F08'
    if 'MIC_SUPPORT' in name or name.startswith('AD-PCB-MIC_'): return 'M30-F09'
    if 'REC_CAP' in name: return 'M30-F10'
    if 'DRIVER_CARRIER' in name or 'ULN2003' in name: return 'M30-F11'
    if 'RC522' in name: return 'M30-F12'
    if 'FOOT_' in name: return 'M30-F13'
    if name.startswith(('AD-PCB-MAIN_', 'AD-PCB-VOICE_')): return 'M30-F14'
    if name.startswith('AD-R13_') or 'HALL' in name or 'probe' in name: return 'M30-F15'
    if name.startswith('AD-R18_BRIDGE'): return 'M30-F16'
    if name.startswith('AD-R18_MOTOR') or '28BYJ-48' in name: return 'M30-F17'
    if name.startswith(('AD-R19_CAP_', 'AD-R19_BEARING_')): return 'M30-F18'
    if name.startswith(('AD-R19_D_SHAFT', 'AD-R19_DRUM', 'AD-R19_GEAR', 'AD-R19_INDEX_CLAMP', 'AD-R20_')): return 'M30-F19'
    if name.startswith(('AD-R25_', 'AD-R26_')): return 'M30-F20'
    if 'COMPACT_FLIP_SLOT' in name and 'flap_' in name: return 'M30-F21'
    if name.startswith(('AD-EC-', 'AD-R21_USB')): return 'M30-F22'
    if name.startswith(('AD-R22_SCREW', 'AD-R22_NUT')): return 'M30-F05'
    return 'M30-F99'

records = [dict(row, audit_family=family(row)) for row in raw['bodies']]
meshes = [dict(row, audit_family=family(row)) for row in raw.get('meshes', [])]
counts = collections.Counter(r['audit_family'] for r in records)
summary = {
    'revision': raw['revision'],
    'inventory_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
    'visible_body_count': len(records),
    'reference_mesh_count': len(meshes),
    'mesh_family_counts': dict(collections.Counter(r['audit_family'] for r in meshes)),
    'all_bodies_assigned_to_a_review_bucket': True,
    'mounting_audit_closed': False,
    'physical_validation': False,
    'family_body_counts': dict(sorted(counts.items())),
    'unresolved_instance_paths': sorted({r['path'] for r in records if r['audit_family']=='M30-F99'}),
    'unmodeled_interfaces_to_audit': [
        '30-way 127 mm main/Voice FFC bend and service path',
        '10-way A39 127 mm candidate: engagement/radius and physical/electrical qualification; dedicated A41 guides withdrawn',
        'NFC, ULN2003, motor, Hall, selector, USB and SWD mated leads and strain relief',
        'Actual PCB, detector and remaining fasteners not completely positioned in native candidate',
        'Adhesive type, bond preparation, clamp path and cure qualification',
    ],
    'claim_limit': 'Complete body coverage is an inventory result only. M30-F99 and the audit table keep unresolved mounting work visible.'
}
(source.parent/'mounting-inventory.json').write_text(json.dumps({'summary':summary, 'bodies':records,'meshes':meshes},indent=2,ensure_ascii=False)+'\n')
print(json.dumps(summary,indent=2,ensure_ascii=False))
