"""Regression cases for assembly lookup and purchase-history preservation."""
import json
import hashlib
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[2]
NS = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
VERSIONS = [v for v in ['v0.1.0','v0.2.0'] if (ROOT/'bom'/v/'BOM.json').exists()]


class VersionedBomTests(unittest.TestCase):
    def data(self, version):
        return json.loads((ROOT / 'bom' / version / 'BOM.json').read_text())

    def test_c23_is_capacitor_and_external_led_has_no_pcb_ref(self):
        p1 = self.data('v0.1.0')
        c23 = next(r for r in p1['rows'] if (r['board'], r['ref']) == ('main', 'C23'))
        self.assertEqual(c23['mpn'], 'C0805C105K3RACTU')
        self.assertEqual(c23['footprint'], 'Capacitor_SMD:C_0805_2012Metric')
        self.assertFalse(any(r['mpn'] == 'HLMP3301' for r in p1['rows']))
        self.assertEqual(next(r for r in p1['external'] if r['mpn'] == 'HLMP3301')['quantity'], 1)
        probes = [r for r in p1['rows'] if r['ref'] == 'U1' and r['board'].startswith('probe')]
        self.assertEqual({r['board'] for r in probes}, {'probe1', 'probe2', 'probe3'})
        self.assertEqual({r['mpn'] for r in probes}, {'DRV5023AJELPGMQ1'})

    def test_order_quantities_are_once_per_mpn_and_unknown_receipts_stay_unknown(self):
        for version in VERSIONS:
            data = self.data(version)
            order = [p for p in data['procurement'] if p['order_id'] == '348739']
            self.assertEqual(len(order), 10)
            self.assertEqual(sum(p['historical_ordered'] for p in order), 13)
            self.assertEqual(sum(p['historical_received'] for p in order), 0)
            mcu = next(p for p in data['procurement'] if p['mpn'] == 'STM32G431RBT6')
            self.assertEqual(mcu['historical_ordered'], 2)
            self.assertIsNone(mcu['historical_received'])
        for version in VERSIONS:
            self.assertTrue(all(r['quantity'] == 0 for r in self.data(version)['rows'] if r['assembly'].startswith('DNP')))

    def test_exported_workbooks_preserve_every_placement_and_exact_mpn_text(self):
        export_hashes = json.loads((ROOT / 'bom/reference-audit/export-sha256.json').read_text())
        for name, digest in export_hashes.items():
            self.assertEqual(hashlib.sha256((ROOT / name).read_bytes()).hexdigest(), digest, name)
        for version in VERSIONS:
            data = self.data(version)
            with zipfile.ZipFile(ROOT / 'bom' / version / 'BOM.xlsx') as z:
                def sheet(index):
                    root = ET.fromstring(z.read(f'xl/worksheets/sheet{index}.xml'))
                    cells = {}
                    for c in root.findall('.//s:c', NS):
                        self.assertNotEqual(c.get('t'), 'e', c.attrib)
                        v = c.find('s:v', NS)
                        cells[c.get('r')] = (v.text if v is not None else None, c.get('t'))
                    return cells
                pcb = sheet(1)
                self.assertTrue(pcb['A5'][0].startswith('PCB reference'))
                for index, row in enumerate(data['rows'], 6):
                    self.assertEqual(pcb[f'A{index}'][0], row['ref'])
                    self.assertEqual(pcb[f'B{index}'][0], row['board'])
                    self.assertEqual(pcb[f'C{index}'][0], row['type'])
                    self.assertEqual(int(pcb[f'D{index}'][0]), row['quantity'])
                    self.assertEqual(pcb[f'E{index}'][0], row['procurement'])
                    self.assertEqual(pcb[f'F{index}'][0], row['usage'])
                    self.assertEqual(pcb[f'H{index}'][0] or '', row['mpn'])
                    self.assertEqual(pcb[f'J{index}'][0], row['footprint'])
                external = sheet(3)
                for index, row in enumerate(data['external'], 6):
                    self.assertEqual(external[f'D{index}'][0], row['usage'])
                proc = sheet(4)
                for index, row in enumerate(data['procurement'], 6):
                    self.assertEqual(proc[f'A{index}'], (row['mpn'], 'str'))
                    self.assertEqual(proc[f'D{index}'][0], row['usage'])
                    got = proc[f'F{index}'][0]
                    self.assertEqual(None if got is None else int(got), row['historical_received'])

    def test_usage_is_short_complete_and_tied_to_reviewed_cad(self):
        for version in VERSIONS:
            data = self.data(version)
            source = data['usage_source']
            raw = (ROOT / source['path']).read_bytes()
            self.assertEqual(hashlib.sha256(raw).hexdigest(), source['sha256'])
            usage = json.loads(raw)
            self.assertEqual(usage['cad_sha256'], data['cad_sha256'])
            for row in data['rows']:
                self.assertEqual(row['usage'], usage['pcb'][row['board']][row['ref']])
            for row in data['external']:
                self.assertEqual(row['usage'], usage['external'][row['type']])
            members = [m for g in data['groups'] for m in g['members']]
            for row in data['rows'] + data['external'] + data['groups'] + members + data['procurement']:
                self.assertTrue(1 <= len(row['usage'].split()) <= 10, row)
        c23 = next(r for r in self.data('v0.1.0')['rows'] if (r['board'], r['ref']) == ('main', 'C23'))
        self.assertEqual(c23['usage'], 'Decouple motor switch 5 V input')
        if 'v0.2.0' in VERSIONS:
            roles = {r['board']: r['usage'] for r in self.data('v0.2.0')['rows'] if r['ref'] == 'R41'}
            self.assertEqual(roles['mainboard'], 'Pull down motor power enable')
            self.assertEqual(roles['voice-c'], 'Isolate audio op-amp output from cable capacitance')

    def test_spec_groups_preserve_every_position_and_native_excel_outline(self):
        for version in VERSIONS:
            data=self.data(version)
            members=[m for g in data['groups'] for m in g['members'] if m['board']!='external']
            self.assertEqual(sorted((m['board'],m['ref'],m['quantity']) for m in members),
                sorted((r['board'],r['ref'],r['quantity']) for r in data['rows'] if r['mpn']))
            self.assertEqual(sum(m['quantity'] for m in members),data['fitted_count'])
            outline=json.loads((ROOT/'bom'/version/'outline.json').read_text())
            with zipfile.ZipFile(ROOT/'bom'/version/'BOM.xlsx') as z:
                sheet=ET.fromstring(z.read('xl/worksheets/sheet2.xml'))
                self.assertEqual(sheet.find('s:sheetPr/s:outlinePr',NS).get('summaryBelow'),'0')
                rows={int(r.get('r')):r for r in sheet.findall('s:sheetData/s:row',NS)}
                for g,part in zip(outline['groups'],data['groups']):
                    self.assertEqual((g['mpn'],g['footprint']),(part['mpn'],part['footprint']))
                    self.assertEqual(rows[g['summary']].get('collapsed'),'1')
                    cell=rows[g['summary']].find(f"s:c[@r='C{g['summary']}']",NS)
                    self.assertEqual(cell.find('s:f',NS).text,f"SUM(C{g['start']}:C{g['end']})")
                    self.assertEqual(float(cell.find('s:v',NS).text),part['quantity'])
                    usage=rows[g['summary']].find(f"s:c[@r='F{g['summary']}']/s:v",NS)
                    self.assertEqual(usage.text,part['usage'])
                    for n in range(g['start'],g['end']+1):
                        self.assertEqual(rows[n].get('outlineLevel'),'1')
                        self.assertEqual(rows[n].get('hidden'),'1')
                        usage=rows[n].find(f"s:c[@r='F{n}']/s:v",NS)
                        self.assertEqual(usage.text,part['members'][n-g['start']]['usage'])


if __name__ == '__main__':
    unittest.main()
