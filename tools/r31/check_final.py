"""Check the saved R31 native designs without editing an open KiCad document."""
from pathlib import Path
import hashlib
import json
import re
import xml.etree.ElementTree as ET

from sexp import field, fields, parse

ROOT = Path(__file__).resolve().parents[2]
PCB = ROOT / 'pcb/r31'
OUT = ROOT / 'validation/r31'
BASE = ROOT.parent / 'agentdock-hardware-worktrees/prototype2-modular-voice/pcb/prototype2'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def props(item):
    return {p[1]: p[2] for p in fields(item, 'property')}


def norm(net):
    return net.lstrip('/')


def board(name, root=PCB):
    return parse((root / name / f'{name}.kicad_pcb').read_text())


def footprints(data):
    return {props(f)['Reference']: f for f in fields(data, 'footprint')}


def pinmap(fp):
    return {p[1]: norm(field(p, 'net', ['', ''])[1]) for p in fields(fp, 'pad') if p[1]}


def geometry(fp):
    # Ignore text/metadata, but preserve actual body placement, pad copper and models.
    return {k: fields(fp, k) for k in ('at', 'layer', 'model')} | {
        'pads': [{k: fields(p, k) for k in ('at', 'size', 'drill', 'layers', 'roundrect_rratio')}
                 | {'number': p[1], 'type': p[2:4]} for p in fields(fp, 'pad')]
    }


def main():
    baseline = json.loads((PCB / 'source-baseline.json').read_text())
    unchanged = {}
    for name in ('mainboard', 'mic-a'):
        for ext in ('kicad_pcb', 'kicad_sch', 'kicad_pro'):
            key = f'{name}/{name}.{ext}'
            actual = sha(PCB / key)
            assert actual == baseline['source_files_sha256'][key], key
            unchanged[key] = actual

    results = {}
    for name in ('panel', 'voice-a'):
        data = board(name)
        fps = footprints(data)
        xml = ET.parse(OUT / f'{name}-final-netlist.xml')
        sch = {}
        no_connects = []
        for net in xml.findall('./nets/net'):
            for node in net.findall('node'):
                key = (node.get('ref'), node.get('pin'))
                sch[key] = norm(net.get('name'))
                if 'no_connect' in node.get('pintype', ''):
                    no_connects.append({'ref': key[0], 'pin': key[1], 'net': sch[key]})
        checked = 0
        for ref, fp in fps.items():
            for pin, net in pinmap(fp).items():
                key = (ref, pin)
                if key not in sch:
                    assert net == '', (name, 'unexpected PCB net', key, net)
                    continue
                assert net == sch[key], (name, key, net, sch[key])
                checked += 1
        for (ref, pin), net in sch.items():
            if ref.startswith('#'):
                continue
            assert ref in fps and pin in pinmap(fps[ref]), (name, 'missing pad', ref, pin)

        erc = json.loads((OUT / f'{name}-final-erc.json').read_text())
        assert all(not s['violations'] for s in erc['sheets'])
        drc = json.loads((OUT / f'{name}-final-drc.json').read_text())
        assert not drc['violations'] and not drc['unconnected_items'] and not drc['ignored_checks']
        # Keep the raw CLI findings. Only the individually verified NC pins may differ
        # from GUI parity; no general net-conflict exemption is allowed.
        nc_keys = {(x['ref'], x['pin']) for x in no_connects}
        cli_nc = []
        for issue in drc['schematic_parity']:
            assert issue['description'] == 'No corresponding pin found in schematic'
            assert issue['severity'] == 'warning' and issue['type'] == 'net_conflict'
            for item in issue['items']:
                match = re.search(r'pad (\S+) .* of (\S+)', item['description'], re.I)
                assert match, item
                pin, ref = match.groups()
                assert (ref, pin) in nc_keys, (name, ref, pin)
                assert pinmap(fps[ref])[pin] == sch[(ref, pin)]
                cli_nc.append({'ref': ref, 'pin': pin, 'net': sch[(ref, pin)]})
        results[name] = {
            'inputs_sha256': {f'{name}.{ext}': sha(PCB / name / f'{name}.{ext}')
                              for ext in ('kicad_pcb', 'kicad_sch', 'kicad_pro')},
            'all_numbered_pad_nets_match_exported_schematic': True,
            'connected_and_explicit_NC_pins_checked': checked,
            'cli_parity_warnings_retained_and_mapped_to_explicit_NC': cli_nc,
            'footprints': len(fps), 'segments': len(fields(data, 'segment')),
            'vias': len(fields(data, 'via')),
            'placements_mm': {ref: {'at': field(fp, 'at')[1:], 'layer': field(fp, 'layer')[1]}
                              for ref, fp in sorted(fps.items())},
        }

    voice, original = footprints(board('voice-a')), footprints(board('voice-a', BASE))
    removed = {'SW4', 'D1', 'D2', 'D3', 'D4', 'R9', 'R10', 'R11', 'R12'}
    modified = {'J5', 'J6', 'J7', 'J8', 'R19'}
    assert original.keys() - voice.keys() == removed
    assert voice.keys() - original.keys() == {'R33'}
    for ref in original.keys() & voice.keys() - modified:
        assert geometry(original[ref]) == geometry(voice[ref]), ('unrelated geometry changed', ref)
        oldpins, newpins = pinmap(original[ref]), pinmap(voice[ref])
        for pin, net in oldpins.items():
            # KiCad gives explicit NC pins an auto-generated net during GUI sync.
            assert net == newpins[pin] or (not net and newpins[pin].startswith('unconnected-')), (ref, pin)
    for ref in ('J1', 'J9'):
        assert geometry(original[ref]) == geometry(voice[ref]), ('FFC geometry', ref)
    for i in range(1, 5):
        expected = {'1': 'GND', '2': f'KEY{i}_CONTACT', '3': '5V_PROTECTED',
                    '4': f'SLOT{i}_LED' if i < 4 else 'POWER_LED_EN',
                    '5': 'GND' if i < 4 else 'REC_LED'}
        assert pinmap(voice[f'J{i+4}']) == expected
    assert set(pinmap(voice['R33']).values()) == {'3V3_LOGIC', 'POWER_LED_EN'}
    panel = footprints(board('panel'))
    assert pinmap(panel['J1']) == {'1':'GND','2':'KEY_CONTACT','3':'5V_LED','4':'LED_A_EN','5':'LED_B_EN'}
    assert pinmap(panel['SW1'])['2'] == 'KEY_CONTACT' and pinmap(panel['SW1'])['3'] == 'GND'
    assert field(panel['J1'], 'layer')[1] == 'B.Cu'
    for n, ch in ((1, 'A'), (2, 'B')):
        assert pinmap(panel[f'D{n}']) == {'1':f'LED_{ch}_K', '2':f'LED_{ch}_A'}
        assert pinmap(panel[f'Q{n}']) == {'1':f'GATE_{ch}', '2':'GND', '3':f'LED_{ch}_K'}
        assert props(panel[f'D{n}'])['MPN'] == 'SMLMN2WB1CW1'
        assert props(panel[f'R{n}'])['Value'] == '3.3k 1%'
    report = {'status': 'saved native connectivity and scope checks passed; raw CLI NC warnings retained',
              'unchanged_reference_files': unchanged, 'FFC_geometry_and_pin_meaning_unchanged': True,
              'only_modified_existing_footprint_placements': sorted(modified), 'boards': results,
              'physical_validation': False}
    (OUT / 'native-scope-and-connectivity.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k: {x: v[x] for x in ('footprints','segments','vias','connected_and_explicit_NC_pins_checked')}
                      for k,v in results.items()}, indent=2))


if __name__ == '__main__':
    main()
