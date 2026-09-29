"""Regression checks for failures that could mislead a collaborator."""
import copy
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec=importlib.util.spec_from_file_location('hw',Path(__file__).resolve().parents[1]/'hw.py')
hw=importlib.util.module_from_spec(spec);spec.loader.exec_module(hw)

class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.rows,self.zh=hw.load_catalog()
    def data(self,path):
        return self.rows if path=='bom/catalog.json' else self.zh
    def test_reordering_keeps_translation_identity(self):
        expected=hw.bom_table('zh')[1]
        original=hw.read_json
        self.rows.reverse()
        with patch.object(hw,'read_json',side_effect=lambda p:self.data(p) if p.startswith('bom/') else original(p)):
            self.assertEqual(expected,hw.bom_table('zh')[1])
    def test_missing_translation_fails(self):
        del self.zh[self.rows[0]['id']]
        with patch.object(hw,'read_json',side_effect=self.data):
            with self.assertRaises(ValueError):hw.load_catalog()
    def test_duplicate_id_fails(self):
        self.rows.append(copy.deepcopy(self.rows[0]))
        with patch.object(hw,'read_json',side_effect=self.data):
            with self.assertRaises(ValueError):hw.load_catalog()
    def test_zero_and_unknown_prices_are_distinct(self):
        self.rows[0]['pack_price_usd']=0;self.rows[1]['pack_price_usd']=None
        original=hw.read_json
        with patch.object(hw,'read_json',side_effect=lambda p:self.data(p) if p.startswith('bom/') else original(p)):
            result=hw.bom_table()[1]
        self.assertEqual(result[0][8:10],[0,0]);self.assertEqual(result[1][8:10],[None,None])

class EvidenceTests(unittest.TestCase):
    def test_editor_backups_do_not_change_design_evidence(self):
        names=list(hw.design_inputs())
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            for name in names:
                p=root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text('active design')
            with patch.object(hw,'ROOT',root):
                before=hw.design_inputs()
                for name in ['pcb/.history/old.kicad_pcb','pcb/design-backups/old.kicad_sch','pcb/~old.kicad_pcb']:
                    p=root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text('editor backup')
                self.assertEqual(before,hw.design_inputs())

    def test_exclusions_stay_visible_and_do_not_hide_active_findings(self):
        report={'violations':[{'severity':'warning','excluded':True},{'severity':'error'}],
                'unconnected_items':[{'severity':'error'}],'schematic_parity':[]}
        self.assertEqual(hw.drc_counts(report),{'drc_violations':1,'unconnected':1,'schematic_parity':0,'drc_exclusions':1})

    def test_changed_input_is_stale(self):
        current=hw.design_inputs();current['pcb/agentslot_g431.kicad_pcb']='changed'
        with patch.object(hw,'design_inputs',return_value=current):
            self.assertEqual(hw.evidence_status()['freshness'],'stale')
    def test_changed_report_is_damaged(self):
        real=hw.sha
        with patch.object(hw,'sha',side_effect=lambda p:'changed' if p.name=='erc.json' else real(p)):
            self.assertEqual(hw.evidence_status()['freshness'],'damaged')
    def test_current_erc_failure_remains_visible(self):
        record=dict(freshness='current',counts={'erc_errors':2},hardware_checks_passed=False)
        with patch.object(hw,'evidence_status',return_value=record):
            result=hw.status()
        self.assertEqual(result['evidence']['counts']['erc_errors'],2)
        self.assertFalse(result['evidence']['hardware_checks_passed'])
    def test_missing_kicad_does_not_reuse_evidence(self):
        with patch.object(hw,'discover_tools',side_effect=RuntimeError('missing KiCad')):
            with self.assertRaises(RuntimeError):hw.verify()
    def test_broken_link_is_detected(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);f=root/'README.md';f.write_text('[Broken](absent.md)')
            with patch.object(hw,'ROOT',root):self.assertTrue(hw.check_links([f]))

if __name__=='__main__':unittest.main()
