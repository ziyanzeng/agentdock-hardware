"""Record/check canonical CAD hashes without altering native designs."""
from pathlib import Path
import argparse,hashlib,json,sys
P=Path(__file__).resolve().parents[1]
a=argparse.ArgumentParser();g=a.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--check',action='store_true');args=a.parse_args()
manifest=P/'registry/file-manifest.json'
def eligible(p):
 # User-unpacked copies beside their ZIP are not independent maintained inputs.
 if p.is_relative_to(P/'deliverables') and any((a.parent/(a.name+'.zip')).is_file() for a in p.parents if a!=P):return False
 return p.is_file() and '__pycache__' not in p.parts and p.suffix not in ('.pyc','.tmp') and p!=manifest and p.name not in ('operation.txt','error.txt','build-status.json')
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for block in iter(lambda:f.read(1048576),b''):h.update(block)
 return h.hexdigest()
rows={str(p.relative_to(P)):{'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(P.rglob('*')) if eligible(p)}
if args.write:manifest.write_text(json.dumps({'revision':json.loads((P/'registry/current-design.json').read_text())['revision'],'files':rows},indent=2)+'\n');print('Recorded',len(rows),'files')
else:
 old=json.loads(manifest.read_text())['files'];errors=[k for k in old.keys()|rows.keys() if old.get(k)!=rows.get(k)];print(json.dumps({'passed':not errors,'file_count':len(rows),'changed_missing_or_unrecorded':errors},indent=2));sys.exit(bool(errors))
