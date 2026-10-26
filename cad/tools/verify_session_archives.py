"""Verify all saved session native archives and cache archives before handoff."""
from pathlib import Path
import zipfile,json,hashlib
from native_zip import verify
C=Path(__file__).resolve().parents[1];s=json.loads((C/'registry/session-snapshots.json').read_text());r=json.loads((C/'archive/2026-10-26-fusion-recovery/registry.json').read_text());paths={x['path']:x['sha256'] for x in s['files'] if x.get('closed')}
paths.update({x['stored']:x['sha256'] for x in r['files']});results=[]
for path,digest in paths.items():
 p=C/path;assert hashlib.sha256(p.read_bytes()).hexdigest()==digest
 with zipfile.ZipFile(p) as z:verify(z)
 results.append({'path':path,'sha256':digest,'zip_crc_passed':True})
(C/'registry/archive-integrity.json').write_text(json.dumps({'archive_count':len(results),'all_hash_and_crc_passed':True,'opened_in_fusion':False,'files':results},indent=2)+'\n')
print('Verified',len(results),'native archives: SHA-256 and every ZIP entry CRC')
