"""Publish a hash-bound CAD handoff only when all project evidence is current."""
import datetime
import hashlib
import json
import sys
from pathlib import Path
from verify import inputs

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from repository_paths import historical
OUT = ROOT / 'validation/prototype2'
PROJECTS = ['mainboard', 'voice-a', 'voice-c', 'mic-a']

def read(path):
    return json.loads((ROOT / path).read_text())

def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()

def current(mapping):
    assert all(sha(path) == value for path, value in mapping.items()), 'Stale inputs'

evidence = {}
for name in PROJECTS:
    record = read(f'validation/prototype2/{name}/evidence.json')
    assert record['checks_passed'] and record['input_sha256'] == inputs(name), name
    for mode in ['erc', 'drc']:
        assert sha(f'validation/prototype2/{name}/{mode}.json') == record['checks'][mode]['report_sha256']
    evidence[name] = record['checks']

audit = read('validation/prototype2/independent-audit.json')
assert audit['passed']
current(audit['input_sha256'])
baseline = read('pcb/prototype2/baseline.json')
assert all(hashlib.sha256(historical(ROOT,p).read_bytes()).hexdigest()==h for p,h in baseline['files'].items()), 'Frozen baseline changed'
kit = read('bom/prototype2/validation-kit.json')
current(kit['cad_sha256'])
for asset in read('validation/prototype2/review/manifest.json'):
    assert sha(asset['path']) == asset['sha256']
    name = Path(asset['path']).parent.name
    assert sha(f'pcb/prototype2/{name}/{name}.kicad_pcb') == asset['source_pcb_sha256']
    assert sha(f'pcb/prototype2/{name}/{name}.kicad_sch') == asset['source_sch_sha256']
for asset in read('components/prototype2/references.json'):
    if asset.get('status') == 'downloaded':
        assert sha(asset['path']) == asset['sha256'], asset['id']
for asset in read('components/prototype2/models/envelopes/manifest.json'):
    assert sha(asset['path']) == asset['sha256']
parts = read('bom/prototype2/new-parts.json')
packages = {p['mpn']: p for p in read('components/prototype2/package-review.json')}
sources = {p['mpn']: p for p in read('bom/prototype2/procurement.json')}
for part in parts:
    assert part['mpn'] in packages
    source = sources[part['mpn']]
    assert source['moq'] == 1 and source['stock_observed'] > 0 and source['packaging']
gui = read('validation/prototype2/gui-review.json')
assert set(gui['projects']) == set(PROJECTS)
assert all(p['schematic'] and p['pcb'] and p['three_d'] for p in gui['projects'].values())
current(gui['pcb_sha256'])
current(gui['schematic_sha256'])

inputs_to_bind = {}
for folder in ['pcb/prototype2', 'bom/prototype2', 'components/prototype2', 'docs/prototype2']:
    for path in (ROOT / folder).rglob('*'):
        if path.is_file() and not path.name.startswith('~') and path.suffix not in ['.kicad_prl', '.lck'] and 'backups' not in str(path):
            relative = str(path.relative_to(ROOT))
            inputs_to_bind[relative] = sha(relative)
report = dict(
    checked_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    status='CAD and BOM complete; physical validation pending',
    status_zh='CAD 与 BOM 已完成，实物验证待执行',
    branch='hw/v0.2.0-voice', baseline_commit=baseline['baseline_commit'],
    kicad_version='10.0.6', projects=evidence,
    independent_checks=len(audit['checks']), frozen_files=len(baseline['files']),
    fitted_pcb_components=sum(sum(row['quantity'] for row in read(f'bom/prototype2/{name}.json')) for name in PROJECTS), kit_mpns=len(kit['parts']),
    source_review='Exact parts and MOQ1 indexed stock checked; not live reserved inventory.',
    cad_complete=True, bom_complete=True, user_review_pending=True,
    enclosure_controls='Printed 6-10 mm latch plus FB15ANEP4 detector recommended; mechanical review pending',
    enclosure_finalized=False,
    physical_validation_performed=False, fabrication_ready=False,
    firmware_implemented=False, purchasing_authorized=False, main_merge_authorized=False,
    input_sha256=inputs_to_bind,
    evidence_sha256={str(p.relative_to(ROOT)): sha(p.relative_to(ROOT)) for p in OUT.rglob('*.json') if p.name != 'handoff.json'},
)
(OUT / 'handoff.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
print(report['status'], '; independent checks:', report['independent_checks'])
