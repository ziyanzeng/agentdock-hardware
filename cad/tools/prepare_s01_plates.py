"""Retain R29 solids; adjust only a print transform and plate placement."""
from pathlib import Path
import json
import zipfile
import xml.etree.ElementTree as ET

CAD = Path(__file__).resolve().parents[1]
R29 = CAD/'prototypes/R29-integrable'
OUT = R29/'slicing/S01-P1S-PLA-04'
NS = 'http://schemas.microsoft.com/3dmanufacturing/core/2015/02'
ET.register_namespace('', NS)


def main():
    dst = OUT/'inputs'
    dst.mkdir(exist_ok=True)
    changes = []
    for code in ['N3','B3','S10','S14']:
        with zipfile.ZipFile(R29/'plates'/f'{code}.3mf') as archive:
            members = {n: archive.read(n) for n in archive.namelist()}
        model = ET.fromstring(members['3D/3dmodel.model'])
        objects = {o.attrib['id']:o.attrib['name'] for o in model.find(f'{{{NS}}}resources')}
        for item in model.find(f'{{{NS}}}build'):
            if objects[item.attrib['objectid']] == 'N3_03_top_release_latch':
                original = item.attrib['transform']
                # Face Z=4.3 is planar across root, flexure and hook. Rotate X 180°.
                item.attrib['transform'] = '1 0 0 0 -1 0 0 0 -1 128 72 4.3'
                changes.append({'part':'N3_03_top_release_latch','from':original,
                                'to':item.attrib['transform'], 'units':'mm',
                                'reason':'Eliminate the 0.3 mm air gap under the flexible arm; no mesh edits.'})
        members['3D/3dmodel.model'] = ET.tostring(model, encoding='utf-8', xml_declaration=True)
        with zipfile.ZipFile(dst/f'{code}.3mf','w',zipfile.ZIP_DEFLATED) as archive:
            for n,data in members.items():archive.writestr(n,data)
    (OUT/'evidence/print-orientation-changes.json').write_text(json.dumps(changes,indent=2)+'\n')
    print('Four S01 inputs prepared; only N3 latch orientation changed')


if __name__ == '__main__':
    main()
