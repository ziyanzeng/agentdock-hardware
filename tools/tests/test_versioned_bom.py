"""Regression cases for assembly lookup and purchase-history preservation."""
import json
import hashlib
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[2]
NS = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}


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
        for version in ['v0.1.0', 'v0.2.0']:
            data = self.data(version)
            order = [p for p in data['procurement'] if p['order_id'] == '348739']
            self.assertEqual(len(order), 10)
            self.assertEqual(sum(p['historical_ordered'] for p in order), 13)
            self.assertEqual(sum(p['historical_received'] for p in order), 0)
            mcu = next(p for p in data['procurement'] if p['mpn'] == 'STM32G431RBT6')
            self.assertEqual(mcu['historical_ordered'], 2)
            self.assertIsNone(mcu['historical_received'])
        self.assertTrue(all(r['quantity'] == 0 for r in self.data('v0.2.0')['rows'] if r['assembly'].startswith('DNP')))

    def test_exported_workbooks_preserve_every_placement_and_exact_mpn_text(self):
        export_hashes = json.loads((ROOT / 'bom/reference-audit/export-sha256.json').read_text())
        for name, digest in export_hashes.items():
            self.assertEqual(hashlib.sha256((ROOT / name).read_bytes()).hexdigest(), digest, name)
        for version in ['v0.1.0', 'v0.2.0']:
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
                    self.assertEqual(int(pcb[f'C{index}'][0]), row['quantity'])
                    self.assertEqual(pcb[f'F{index}'][0] or '', row['mpn'])
                    self.assertEqual(pcb[f'I{index}'][0], row['footprint'])
                proc = sheet(3)
                for index, row in enumerate(data['procurement'], 6):
                    self.assertEqual(proc[f'A{index}'], (row['mpn'], 'str'))
                    got = proc[f'E{index}'][0]
                    self.assertEqual(None if got is None else int(got), row['historical_received'])


if __name__ == '__main__':
    unittest.main()
