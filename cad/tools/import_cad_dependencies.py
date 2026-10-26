"""Preserve linked review evidence and rewrite only archive-relative links."""
from pathlib import Path
import re,os,shutil,gzip,json,hashlib
C=Path(__file__).resolve().parents[1];V=C.parents[1]/'agentdock-hardware-worktrees/prototype2-modular-voice';D=C/'archive/voice-branch'
queue=[(V/p.relative_to(D),p) for p in D.rglob('*.md')]
queue += [(V/'docs/prototype2'/p.name,p) for p in (C/'references').glob('enclosure-controls*.md')]
seen=set();records=[]
def preserve(src):
 dst=D/src.relative_to(V)
 if src.suffix.lower() in ('.step','.stp'):dst=Path(str(dst)+'.gz')
 if src.is_dir():dst.mkdir(parents=True,exist_ok=True);return dst
 if not dst.exists():
  dst.parent.mkdir(parents=True,exist_ok=True)
  if dst.suffix=='.gz':
   with src.open('rb') as a,dst.open('wb') as b:
    with gzip.GzipFile(filename='',mode='wb',fileobj=b,mtime=0) as z:shutil.copyfileobj(a,z)
  else:shutil.copy2(src,dst)
  records.append({'source':str(src.relative_to(V)),'target':str(dst.relative_to(C)),'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'stored_sha256':hashlib.sha256(dst.read_bytes()).hexdigest()})
 if src.suffix=='.md':queue.append((src,dst))
 return dst
while queue:
 src,dst=queue.pop(0)
 if dst in seen:continue
 seen.add(dst);original=src.read_text()
 def fix(m):
  link=m[1]
  if '://' in link or link.startswith(('#','mailto:')):return m[0]
  part,*anchor=link.split('#',1);q=(src.parent/part).resolve()
  if not q.is_relative_to(V) or not q.exists():return m[0]
  out=preserve(q);url=os.path.relpath(out,dst.parent)+('#'+anchor[0] if anchor else '')
  return ']('+url+')'
 changed=re.sub(r'\]\(([^)]+)\)',fix,original)
 dst.write_text(changed)
 # Preserve unmodified source text as evidence when link rewriting was required.
 if changed!=original:
  snap=Path(str(dst)+'.source.txt');snap.write_text(original)
(C/'registry/linked-evidence-import.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps({'new_dependencies':len(records),'markdown_documents':len(seen)}))
