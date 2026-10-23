"""Add only Excel row-outline metadata to an Artifact Tool-authored workbook.

The public Artifact Tool API has no documented row grouping operation. This
standard-library OOXML pass preserves all cell values, formulas and styles.
Spec: Microsoft Open XML Row / OutlineProperties.SummaryBelow documentation.
"""
import json
import re
import sys
from pathlib import Path
import xml.etree.ElementTree as ET
import zipfile

NS={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}


def apply(path, manifest):
    with zipfile.ZipFile(path) as z:
        entries={i.filename:(i,z.read(i)) for i in z.infolist()}
    workbook=ET.fromstring(entries['xl/workbook.xml'][1])
    sheets=workbook.find('s:sheets',NS)
    sheet=next(s for s in sheets if s.get('name')==manifest['sheet'])
    rid=sheet.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')
    rels=ET.fromstring(entries['xl/_rels/workbook.xml.rels'][1])
    target=next(r.get('Target') for r in rels if r.get('Id')==rid)
    member=target.lstrip('/') if target.startswith('/') else 'xl/'+target
    ET.register_namespace('x',NS['s'])
    ET.register_namespace('r','http://schemas.openxmlformats.org/officeDocument/2006/relationships')
    tree=ET.fromstring(entries[member][1])
    original_cells=[ET.tostring(c) for c in tree.findall('s:sheetData/s:row/s:c',NS)]
    summaries={g['summary'] for g in manifest['groups']}
    details={i for g in manifest['groups'] for i in range(g['start'],g['end']+1)}
    assert not summaries & details
    for r in tree.findall('s:sheetData/s:row',NS):
        n=int(r.get('r'))
        if n in summaries:r.set('collapsed','1')
        if n in details:r.set('outlineLevel','1');r.set('hidden','1')
    properties=tree.find('s:sheetPr',NS)
    if properties is None:
        properties=ET.Element('{'+NS['s']+'}sheetPr');tree.insert(0,properties)
    outline=properties.find('s:outlinePr',NS)
    if outline is None:outline=ET.SubElement(properties,'{'+NS['s']+'}outlinePr')
    outline.set('summaryBelow','0');outline.set('showOutlineSymbols','1')
    tree.find('s:sheetFormatPr',NS).set('outlineLevelRow','1')
    for view in tree.findall('s:sheetViews/s:sheetView',NS):view.set('showOutlineSymbols','1')
    assert [ET.tostring(c) for c in tree.findall('s:sheetData/s:row/s:c',NS)]==original_cells, 'Cell data changed'
    entries[member]=(entries[member][0],ET.tostring(tree,encoding='utf-8',xml_declaration=True))
    temporary=path.with_suffix('.outline-tmp.xlsx')
    with zipfile.ZipFile(temporary,'w') as z:
        for info,content in entries.values():z.writestr(info,content)
    temporary.replace(path)
    print(path.parent.name, 'Excel outline groups:',len(summaries),'; detail rows:',len(details))


if __name__=='__main__':
    apply(Path(sys.argv[1]),json.loads(Path(sys.argv[2]).read_text()))
