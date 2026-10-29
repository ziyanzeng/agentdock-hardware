"""Package only B02 and B05, retaining the established separate Gerber ZIP format."""
from pathlib import Path
import argparse
import hashlib
import io
import json
import shutil
import subprocess
import xml.etree.ElementTree as ET
import zipfile

import export_delivery as delivery
from check_final import footprints, pinmap, norm
from sexp import parse, fields

ROOT = delivery.ROOT
EXPORT = ROOT / '.local/r31-team17-export'
OUT = ROOT / 'submissions/2026-10-29_R31_Incremental_TA'
BASE = 'f11f9c019ad5788cae0535789d31cf437cacccec'
BOARDS = [
    dict(name='voice-a', id='B02', purpose='VoiceA_Controls', qty=1, size='60x60mm', layers=4,
         old='Team 17\nv0.2.1a\n20261022', silk='TEAM17\nB02 R31\n20261029'),
    dict(name='panel', id='B05', purpose='LatchedButton_LED_Panel', qty=4, size='30x30mm', layers=2,
         old='R31 PANEL', silk='TEAM17 B05 R31'),
]
EXTENSIONS = {'.gtl', '.gbl', '.g1', '.g2', '.gts', '.gbs', '.gto', '.gbo', '.gm1', '.drl'}
OUTER = 'Team17_R31_B02-QTY1_B05-QTY4_Controls_Incremental_20261029.zip'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def original(path):
    return subprocess.check_output(['git', 'show', f'{BASE}:{path}'], cwd=ROOT)


def without_export_dates(data):
    return [line for line in data.decode().splitlines()
            if not any(s in line for s in ('TF.CreationDate', 'G04 Created by KiCad', '; DRILL file KiCad'))]


def build():
    native = delivery.native_inputs()
    assert native == json.loads((EXPORT/'native-inputs.sha256.json').read_text()), 'Re-export changed inputs'
    baseline = json.loads((ROOT/'pcb/r31/source-baseline.json').read_text())
    for board in ('mainboard', 'mic-a'):
        for ext in ('kicad_pcb', 'kicad_sch', 'kicad_pro'):
            p = f'{board}/{board}.{ext}'
            assert native['pcb/r31/'+p] == baseline['source_files_sha256'][p]
    OUT.mkdir(parents=True, exist_ok=True)
    ref = OUT/'REFERENCE_ONLY_PDF_BOM_PREVIEW'; ref.mkdir(exist_ok=True)
    evidence = OUT/'REFERENCE_ONLY_VALIDATION'; evidence.mkdir(exist_ok=True)
    records = []
    for b in BOARDS:
        name = b['name']; rel = f'pcb/r31/{name}/{name}.kicad_pcb'
        before = parse(original(rel).decode()); now = parse((ROOT/rel).read_text())
        hits = [x for x in fields(before, 'gr_text') if x[1] == b['old']]
        assert len(hits) == 1
        hits[0][1] = b['silk']
        assert before == now, f'{name}: unexpected change beyond requested silkscreen'
        drc_path = ROOT/f'validation/r31/{name}-team17-cli-drc.json'
        drc = json.loads(drc_path.read_text())
        assert not drc['violations'] and not drc['unconnected_items'] and not drc['ignored_checks']
        assert len(drc['schematic_parity']) == (9 if name == 'voice-a' else 4)
        assert all(x['type'] == 'net_conflict' and x['description'] == 'No corresponding pin found in schematic'
                   and x['severity'] == 'warning' for x in drc['schematic_parity'])
        xml = ET.parse(ROOT/f'validation/r31/{name}-final-netlist.xml')
        sch = {(p.get('ref'), p.get('pin')): norm(n.get('name'))
               for n in xml.findall('./nets/net') for p in n.findall('node')}
        pads = {(r, p): net for r, f in footprints(now).items() for p, net in pinmap(f).items()}
        assert all(pads[k] == net for k, net in sch.items() if not k[0].startswith('#'))
        assert all(net == sch.get(k, '') for k, net in pads.items())
        stem = f"Team17_{b['id']}_{b['purpose']}_R31_{b['size']}_{b['layers']}Layer_QTY{b['qty']}"
        archive = OUT/(stem+'_Gerbers_Drill.zip')
        files = sorted(p for p in (EXPORT/'fabrication'/name).iterdir() if p.suffix in EXTENSIONS)
        assert len(files) == b['layers'] + 7
        assert len([p for p in files if p.suffix == '.drl']) == 2
        for p in files:
            if p.suffix != '.gto':
                old = original(f'releases/r31-controls-2026-10-29/fabrication/{name}/{p.name}')
                assert without_export_dates(old) == without_export_dates(p.read_bytes()), p.name
        with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as z:
            for p in files: z.write(p, p.name)
        for kind in ('schematic', 'assembly'):
            shutil.copy2(EXPORT/'review'/f'{name}-{kind}.pdf', ref/f'{stem}_{kind}.pdf')
        shutil.copy2(ROOT/f'validation/r31/{name}-team17-gerber.png', ref/f'{stem}_Gerber_Preview.png')
        shutil.copy2(drc_path, evidence/f'{stem}_CLI_DRC.json')
        records.append({**{k: b[k] for k in ('id','purpose','qty','size','layers','silk')},
                        'fabrication_zip': archive.name,
                        'native_files_sha256': {k: v for k,v in native.items() if k.startswith(f'pcb/r31/{name}/')},
                        'gerber_and_drill_sha256': {p.name: sha(p.read_bytes()) for p in files},
                        'drc_violations': 0, 'unconnected': 0,
                        'cli_explicit_no_connect_parity_warnings': len(drc['schematic_parity']),
                        'numbered_pads_matched': len(sch),
                        'only_silkscreen_changed_since_R31_commit': True,
                        'all_other_fabrication_layers_equal_ignoring_export_date': True})
    for n in ('ASSEMBLY_BOM.md', 'assembly-bom.json'): shutil.copy2(EXPORT/n, ref/n)
    shutil.copy2(ROOT/'releases/r31-controls-2026-10-29/ASSEMBLY_BOM.zh-CN.md', ref/'ASSEMBLY_BOM.zh-CN.md')
    manifest = {'team': 17, 'revision': 'R31', 'date': '2026-10-29', 'scope': 'incremental bare-PCB submission',
                'unique_designs': 2, 'total_required_bare_pcbs': 5, 'boards': records,
                'excluded': ['Mainboard', 'MIC-A', 'Hall sensor boards', 'Voice C', 'CAD print parts'],
                'source_base_commit': BASE, 'source_state': 'base plus two silkscreen text edits; identified by file hashes',
                'gui_review': 'Native KiCad text editing and PCB inspection; refreshed Gerber silk/mask/outline inspection',
                'physical_tests_passed': False, 'ta_message_sent': False, 'fabrication_order_placed': False}
    (OUT/'SOURCE_AND_QUANTITY_MANIFEST.json').write_text(json.dumps(manifest, indent=2)+'\n')
    # The owner requires only the two named Gerber/drill ZIPs in the TA handoff.
    members = [OUT/r['fabrication_zip'] for r in records]
    hashes = {p.name: sha(p.read_bytes()) for p in members}
    (OUT/'FILE_SHA256.json').write_text(json.dumps(hashes, indent=2)+'\n')
    archive = OUT.parent/OUTER
    with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as z:
        for p in members: z.write(p, p.name)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        assert set(z.namelist()) == set(hashes)
        for n in z.namelist():
            with zipfile.ZipFile(io.BytesIO(z.read(n))) as child:
                assert child.testzip() is None
                assert all(Path(x).suffix in ('.gtl','.gbl','.g1','.g2','.gts','.gbs','.gto','.gbo','.gm1','.drl') for x in child.namelist())
    print(json.dumps({'zip': str(archive), 'bytes': archive.stat().st_size,
                      'sha256': sha(archive.read_bytes()), 'verified_content_hashes': len(hashes),
                      'designs': 2, 'quantity': 5}, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=('export', 'package'))
    args = parser.parse_args()
    if args.action == 'export':
        EXPORT.mkdir(parents=True, exist_ok=True)
        delivery.OUT = EXPORT
        delivery.export()
    else:
        build()
