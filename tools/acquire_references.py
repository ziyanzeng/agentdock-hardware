"""Explicit reference retries; keep previous successful records and their hashes."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request

ROOT=Path(__file__).resolve().parents[1]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--id',action='append',default=[],help='Reference ID, repeatable; default is all failed entries')
    parser.add_argument('--fetch',action='store_true',help='Perform downloads; without this flag only list candidates')
    args=parser.parse_args()
    manifest=ROOT/'components/reference_manifest.json';rows=json.loads(manifest.read_text())
    known={r['id'] for r in rows}
    if set(args.id)-known:parser.error('Unknown reference IDs: '+str(set(args.id)-known))
    failed=False
    for row in rows:
        if args.id and row['id'] not in args.id:continue
        if not args.id and row['status']!='download_failed':continue
        dest=ROOT/row['path']
        if dest.exists():
            digest=hashlib.sha256(dest.read_bytes()).hexdigest()
            if digest!=row.get('sha256'):
                failed=True;print(row['id'],'existing file hash differs; refusing overwrite')
            else:print(row['id'],'already saved and verified')
            continue
        print(row['id'],row['url'])
        if not args.fetch:continue
        stamp=datetime.now(timezone.utc).isoformat()
        try:
            request=urllib.request.Request(row['url'],headers={'User-Agent':'AgentDock reference acquisition'})
            with urllib.request.urlopen(request,timeout=45) as response:data=response.read()
            if not data.startswith(b'%PDF-'):raise ValueError('Response is not a PDF')
            dest.parent.mkdir(parents=True,exist_ok=True)
            temp=dest.with_suffix('.tmp');temp.write_bytes(data);temp.replace(dest)
            row.update(status='downloaded',bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),retrieved_utc=stamp)
            row.pop('error',None)
        except (OSError,ValueError) as exc:
            failed=True;row.update(status='download_failed',attempted_utc=stamp,error=str(exc)[:300])
        manifest.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
    return 1 if failed else 0

if __name__=='__main__':raise SystemExit(main())
