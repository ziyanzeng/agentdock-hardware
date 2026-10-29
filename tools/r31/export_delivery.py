"""Export the inspected native R31 boards; never regenerate schematics or routing."""
from pathlib import Path
import argparse
from collections import defaultdict
import hashlib
import json
import shutil
import subprocess
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'releases/r31-controls-2026-10-29'
CLI = '/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli'
DNP_SLOT = {'D2', 'Q2', 'R2', 'R4', 'R6'}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def native_inputs():
    return {str(p.relative_to(ROOT)): sha(p) for p in (ROOT/'pcb/r31').rglob('*')
            if p.is_file() and p.suffix in ('.kicad_pcb', '.kicad_sch', '.kicad_pro')
            and not any(x.startswith('.') for x in p.relative_to(ROOT).parts)
            and p.stem in ('panel','voice-a','mainboard','mic-a')}


def export():
    before = native_inputs()
    log = []
    def run(*args):
        cmd = [CLI, *map(str, args)]
        r = subprocess.run(cmd, capture_output=True, text=True)
        log.append({'argv': cmd, 'exit_code': r.returncode, 'stdout':r.stdout, 'stderr':r.stderr})
        (OUT/'export-log.json').write_text(json.dumps(log,indent=2)+'\n')
        print(' '.join(map(str,args[:3])), r.returncode, flush=True)
        if r.returncode:
            raise RuntimeError(r.stdout+r.stderr)
    for name, layers in [('panel','F.Cu,B.Cu'), ('voice-a','F.Cu,In1.Cu,In2.Cu,B.Cu')]:
        native = ROOT/'pcb/r31'/name/name
        fab = OUT/'fabrication'/name
        fab.mkdir(parents=True,exist_ok=True)
        review = OUT/'review'; review.mkdir(exist_ok=True)
        run('pcb','export','gerbers','-l',layers+',F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,Edge.Cuts',
            '--check-zones','--subtract-soldermask','-o',str(fab)+'/',native.with_suffix('.kicad_pcb'))
        run('pcb','export','drill','--format','excellon','--excellon-units','mm',
            '--drill-origin','absolute','--excellon-separate-th','--generate-map','--map-format','pdf',
            '--generate-report','-o',str(fab)+'/',native.with_suffix('.kicad_pcb'))
        run('sch','export','pdf','-o',review/f'{name}-schematic.pdf',native.with_suffix('.kicad_sch'))
        run('pcb','export','pdf','--mode-multipage','--black-and-white','--scale','3','-l',
            'F.Fab,B.Fab,F.Silkscreen,B.Silkscreen','--cl','Edge.Cuts','--sp',
            '-o',review/f'{name}-assembly.pdf',native.with_suffix('.kicad_pcb'))
        step = OUT/'mechanical'; step.mkdir(exist_ok=True)
        run('pcb','export','step','--subst-models','--force','--user-origin','50x50mm',
            '-o',step/f'{name}.step',native.with_suffix('.kicad_pcb'))
    assert native_inputs() == before, 'Native files changed during export; recheck before packaging'
    (OUT/'native-inputs.sha256.json').write_text(json.dumps(before,indent=2)+'\n')
    bom()


def bom():
    variants = []
    for board, variant, count, dnp in [('voice-a','Voice A',1,set()),
                                     ('panel','Slot',3,DNP_SLOT), ('panel','Master',1,set())]:
        root = ET.parse(ROOT/'validation/r31'/f'{board}-final-netlist.xml')
        rows=[]
        for c in root.findall('./components/comp'):
            if c.find("property[@name='exclude_from_bom']") is not None:
                continue
            ref=c.get('ref')
            mpn=c.find("fields/field[@name='MPN']")
            rows.append({'reference':ref,'value':c.findtext('value'),'mpn':mpn.text if mpn is not None else None,
                         'footprint':c.findtext('footprint'),'fit':ref not in dnp})
        variants.append({'board':board,'variant':variant,'board_quantity':count,'parts':rows})
    (OUT/'assembly-bom.json').write_text(json.dumps(variants,indent=2)+'\n')
    text=['# R31 assembly BOM','', 'One Voice A + three Slot panels + one Master panel. All four panels use the same bare PCB.', '',
          '**Slot DNP: D2, Q2, R2, R4, R6. Master: populate both channels. J1 is on the BACK of every panel.**','',
          'The native panel default displays the fully populated Master. The assembly variants in this table are authoritative for the four-board population.', '']
    for v in variants:
        text.extend([f"## {v['variant']} — {v['board_quantity']} board(s)",'', '| References | Value | MPN | Per board | Total fit |',
                     '|---|---|---|---:|---:|'])
        groups=defaultdict(list)
        for p in v['parts']:
            groups[(p['value'],p['mpn'],p['fit'])].append(p['reference'])
        for (value,mpn,fit),refs in sorted(groups.items()):
            text.append(f"| {', '.join(refs)} | {value} | {mpn or 'Not a purchased part'} | {len(refs)} | {len(refs)*v['board_quantity'] if fit else 'DNP'} |")
        text.append('')
    (OUT/'ASSEMBLY_BOM.md').write_text('\n'.join(text).rstrip()+'\n')


def package():
    recorded=json.loads((OUT/'native-inputs.sha256.json').read_text())
    assert native_inputs()==recorded, 'Native changed after export'
    assert (OUT/'visual-review.json').exists(), 'Complete output visual review before packaging'
    source=[]
    for p in (ROOT/'pcb/r31').rglob('*'):
        rel=p.relative_to(ROOT/'pcb/r31')
        if not p.is_file() or any(x.startswith('.') for x in rel.parts): continue
        if p.suffix in ('.kicad_pcb','.kicad_sch','.kicad_pro') and p.stem not in ('panel','voice-a','mainboard','mic-a'): continue
        if p.suffix in ('.kicad_pcb','.kicad_sch','.kicad_pro','.kicad_sym','.kicad_mod') or p.name in ('fp-lib-table','sym-lib-table','source-baseline.json'):
            source.append(p)
    source += [p for p in (ROOT/'components/prototype2').rglob('*') if p.is_file() and not p.name.startswith('.')]
    with zipfile.ZipFile(OUT/'AgentDock-R31-native-source.zip','w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(source): z.write(p,Path('AgentDock-R31')/p.relative_to(ROOT))
    for name in ('panel','voice-a'):
        with zipfile.ZipFile(OUT/f'{name}-fabrication.zip','w',zipfile.ZIP_DEFLATED) as z:
            for p in sorted((OUT/'fabrication'/name).iterdir()):
                if p.suffix in ('.gbr','.gbrjob','.gbl','.gtl','.g1','.g2','.gts','.gbs','.gto','.gbo','.gm1','.drl'):
                    z.write(p,p.name)
    ev=OUT/'validation'; ev.mkdir(exist_ok=True)
    for pattern in ('*-final-erc.json','*-final-drc.json','*-final-netlist.xml','*-delivery-gui-drc.rpt',
                    '*-verified-*.png','voice-a-final-top.png','native-scope-and-connectivity.json'):
        for p in (ROOT/'validation/r31').glob(pattern):
            if p.name != 'voice-a-verified-top.png':
                shutil.copy2(p,ev/p.name)
    manifest={str(p.relative_to(OUT)):sha(p) for p in OUT.rglob('*') if p.is_file()
              and p.name not in ('SHA256SUMS.json','AgentDock-R31-TA-package.zip')}
    (OUT/'SHA256SUMS.json').write_text(json.dumps(manifest,indent=2)+'\n')
    with zipfile.ZipFile(OUT/'AgentDock-R31-TA-package.zip','w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(OUT.rglob('*')):
            if p.is_file() and p.name!='AgentDock-R31-TA-package.zip': z.write(p,Path('AgentDock-R31')/p.relative_to(OUT))
    print(OUT/'AgentDock-R31-TA-package.zip')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('action',choices=['export','bom','package'])
    args=parser.parse_args(); OUT.mkdir(parents=True,exist_ok=True)
    {'export':export,'bom':bom,'package':package}[args.action]()
