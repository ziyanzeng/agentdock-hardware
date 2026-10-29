"""Bundle only P07 fit files, with self-contained instructions and source hashes."""
from pathlib import Path
import hashlib,json,zipfile
CAD=Path(__file__).resolve().parents[1]
ROOT=CAD.parent
BASE=CAD/'prototypes/P07-a09-fit'
DEST=CAD/'deliverables/Team17_P07-V1_A09_NFC-Panel-Bond_QTY1set_X1C_PLA_04.zip'
files={n:(BASE/n).read_bytes() for n in ('README.md','README.zh-CN.md','TEST_RECORD.md','TEST_RECORD.zh-CN.md','test-record.csv')}
for folder in ('projects','print','stl','images','evidence'):
    for p in (BASE/folder).glob('*'):
        if folder=='evidence' and p.name not in ('design.json','preparation.json','toolpath-qa.json'):continue
        if folder=='images' and p.name not in ('P07_V1_nfc.png','P07_V1_panel_height.png','P07_V1_panel_seating.png','P07_V1_seam.png'):continue
        if p.is_file():files[str(p.relative_to(BASE))]=p.read_bytes()
for suffix in ('md','zh-CN.md'):
    name='README.'+suffix
    text=files[name].decode().replace(' · [Current product](../../assemblies/R31-simple/README.md)','').replace(' · [当前整机](../../assemblies/R31-simple/README.zh-CN.md)','')
    files[name]=text.encode()
    name='TEST_RECORD.'+suffix
    files[name]=files[name].decode().replace('../../../releases/r31-controls-2026-10-29/INTERACTION.','reference/INTERACTION.').encode()
    files['reference/INTERACTION.'+suffix]=(ROOT/'releases/r31-controls-2026-10-29'/('INTERACTION.'+suffix)).read_bytes()
# Keep the included behavior reference self-contained instead of adding unrelated fabrication material.
for name in ('reference/INTERACTION.md','reference/INTERACTION.zh-CN.md'):
    text=files[name].decode();lines=text.splitlines();lines=[l for l in lines if '](README' not in l]
    files[name]=('\n'.join(lines)+'\n').encode()
with zipfile.ZipFile(DEST,'w',zipfile.ZIP_DEFLATED) as z:
    for name,raw in sorted(files.items()):z.writestr(name,raw)
with zipfile.ZipFile(DEST) as z:
    assert z.testzip() is None
    assert len([n for n in z.namelist() if n.startswith('stl/')])==8
    assert len([n for n in z.namelist() if n.startswith('projects/')])==2
    assert len([n for n in z.namelist() if n.startswith('print/')])==2
    for n,b in files.items():assert z.read(n)==b
record={'zip':str(DEST.relative_to(CAD)),'sha256':hashlib.sha256(DEST.read_bytes()).hexdigest(),
        'files':[{'path':n,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()} for n,b in sorted(files.items())],
        'archive_markdown_links_adjusted':True,'physical_validation':False,'printer_job_sent':False}
(BASE/'evidence/package.json').write_text(json.dumps(record,indent=2)+'\n')
print(DEST,len(files),'files',round(DEST.stat().st_size/1e6,2),'MB')
