"""Fetch explicitly listed manufacturer references without replacing good files."""
from pathlib import Path
import concurrent.futures
import datetime
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / 'components/prototype2/references.json'

def acquire(record):
    dest = ROOT / record['path']
    if record.get('status') == 'downloaded' and dest.exists():
        assert hashlib.sha256(dest.read_bytes()).hexdigest() == record['sha256']
        return record
    dest.parent.mkdir(parents=True, exist_ok=True)
    temp = dest.with_suffix('.download')
    result = subprocess.run(['curl', '-fL', '--max-time', '45', '--retry', '1',
                             '-o', str(temp), record['url']], capture_output=True)
    record['retrieved_utc'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    if result.returncode == 0 and temp.read_bytes().startswith(b'%PDF'):
        temp.replace(dest)
        record.update(status='downloaded', bytes=dest.stat().st_size,
                      sha256=hashlib.sha256(dest.read_bytes()).hexdigest())
    else:
        record.update(status='download_failed', error=result.stderr.decode()[-500:])
        temp.unlink(missing_ok=True)
    return record

if __name__ == '__main__':
    records = json.loads(MANIFEST.read_text())
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        records = list(pool.map(acquire, records))
    MANIFEST.write_text(json.dumps(records, indent=2) + '\n')
    for item in records:
        print(item['id'], item['mpn'], item['status'])
