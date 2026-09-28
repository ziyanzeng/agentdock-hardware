"""Download only the enumerated public manufacturer references; keep provenance."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import subprocess
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent
SOURCES = [
    ('USB4085/USB4085_manufacturer_drawing_TME_mirror.pdf', 'https://www.tme.com/Document/08d809c981f720992117822da2502378/USB4085.pdf', 'GCT via TME', 'Manufacturer drawing mirrored by authorized distributor; original GCT endpoint returned 403'),
    ('74LVC125A/sn74lvc125a.pdf', 'https://www.ti.com/lit/ds/symlink/sn74lvc125a.pdf', 'TI', 'Alternative 74LVC125A manufacturer; exact MPN remains pending'),
    ('USB4085/USB4085_drawing.pdf', 'https://gct.co/download?name=USB4085.pdf&type=PDFDrawing', 'GCT', 'USB4085 manufacturer mechanical drawing; candidate from CAD assignment'),
    ('STM32G431RBT6/stm32g431rb.pdf', 'https://www.st.com/resource/en/datasheet/stm32g431rb.pdf', 'ST', 'MCU exact family/package datasheet'),
    ('STM32G431RBT6/AN5093_hardware_development.pdf', 'https://www.st.com/resource/en/application_note/an5093-getting-started-with-stm32g4-series--hardware-development-boards-stmicroelectronics.pdf', 'ST', 'MCU hardware design application note'),
    ('ULN2003A/uln2003a.pdf', 'https://www.ti.com/lit/ds/symlink/uln2003a.pdf', 'TI', 'Driver family datasheet; kit chip manufacturer not verified'),
    ('MFRC522/MFRC522.pdf', 'https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf', 'NXP', 'IC datasheet only; not the hiBCTR module mechanical drawing'),
    ('NTAG215/NTAG213_215_216.pdf', 'https://www.nxp.com/docs/en/data-sheet/NTAG213_215_216.pdf', 'NXP', 'Tag IC datasheet only; not PVC coin assembly dimensions'),
    ('74LVC125A/74LVC125A.pdf', 'https://assets.nexperia.com/documents/data-sheet/74LVC125A.pdf', 'Nexperia', 'Buffer candidate; exact purchased MPN unconfirmed'),
    ('US5881/us5881.pdf', 'https://www.melexis.com/-/media/files/documents/datasheets/us5881-datasheet-melexis.pdf', 'Melexis', 'Unconfirmed sensor; incompatible with direct 3.3 V supply'),
    ('DRV5033/drv5033.pdf', 'https://www.ti.com/lit/ds/symlink/drv5033.pdf', 'TI', 'Alternative sensor only; not user-confirmed'),
    ('AP2112/AP2112.pdf', 'https://www.diodes.com/datasheet/download/AP2112.pdf', 'Diodes', 'Unconfirmed LDO candidate'),
    ('TLV73333/tlv733p.pdf', 'https://www.ti.com/lit/ds/symlink/tlv733p.pdf', 'TI', 'Prior CAD assignment LDO; not selected for current aggregate load'),
]

def fetch(item):
    rel, url, maker, scope = item
    dest = ROOT / 'datasheets' / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    rec = dict(path=str(dest.relative_to(ROOT)), url=url, publisher=maker, applicability=scope,
               retrieved_utc=datetime.now(timezone.utc).isoformat())
    if not dest.exists():
        tmp = dest.with_suffix('.download')
        p = subprocess.run(['curl','--http1.1','--silent','--show-error','--fail','--location','--connect-timeout','15','--max-time','45',url,'--output',str(tmp)],capture_output=True,text=True)
        if p.returncode or not tmp.exists() or not tmp.read_bytes().startswith(b'%PDF-'):
            rec.update(status='download_failed',error=p.stderr.strip()[:300] or 'Response is not a PDF')
            if tmp.exists(): tmp.unlink()
            return rec
        tmp.rename(dest)
    data=dest.read_bytes()
    rec.update(status='downloaded',bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
    return rec

if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows=list(pool.map(fetch,SOURCES))
    (ROOT/'reference_manifest.json').write_text(json.dumps(rows,indent=2,ensure_ascii=False)+'\n')
    for r in rows: print(r['status'],r['path'],r.get('bytes',r.get('error')))
