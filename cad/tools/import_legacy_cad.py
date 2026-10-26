"""Preserve existing native archives byte-for-byte; inventory large interchange exports."""
from pathlib import Path
import hashlib,json,shutil,gzip
CAD=Path(__file__).resolve().parents[1]
SRC=CAD.parents[1]/'agentdock-hardware-worktrees/prototype2-modular-voice'
rows=[]
for p in sorted(SRC.rglob('*')):
 if not p.is_file() or p.suffix.lower() not in ('.f3d','.f3z'):continue
 rel=p.relative_to(SRC);target=CAD/'archive/voice-branch'/rel
 target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,target)
 h=hashlib.sha256(p.read_bytes()).hexdigest();assert hashlib.sha256(target.read_bytes()).hexdigest()==h
 rows.append({'source_checkout':'hw/v0.2.0-voice@03ce694 plus local mechanical work','source_path':str(rel),'path':str(target.relative_to(CAD)),'sha256':h,'bytes':p.stat().st_size,'status':'rejected_or_superseded' if 'superseded' in str(rel) else 'experimental' if 'R28' in str(rel) else 'reference' if '/reference/' in str(rel) or '/library/' in str(rel) else 'assembly_baseline' if p.name=='AgentDock_R26_Magnet_Retention_Review.f3d' else 'historical'})
# The last assembly and prototype interoperability exports are retained compressed.
for folder in [SRC/'mechanical/enclosure-v0.2.1a/cad/fusion',SRC/'mechanical/enclosure-v0.2.1a/prototypes/R28-spring-free/native']:
 for p in folder.glob('*.step'):
  if folder.name=='fusion' and p.name!='AgentDock_R26_Magnet_Retention_Review.step':continue
  rel=p.relative_to(SRC);target=CAD/'archive/voice-branch'/Path(str(rel)+'.gz');target.parent.mkdir(parents=True,exist_ok=True)
  with p.open('rb') as inp,target.open('wb') as out,gzip.GzipFile(filename='',mode='wb',fileobj=out,mtime=0) as gz:shutil.copyfileobj(inp,gz)
  rows.append({'source_path':str(rel),'path':str(target.relative_to(CAD)),'encoding':'gzip','original_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'status':'derived_interchange'})
# Preserve the code and design evidence that give the archives their meaning.
src=SRC/'mechanical/enclosure-v0.2.1a'
for sub in ['tools/AgentDockR01','inputs','data']:
 if not (src/sub).exists():continue
 for p in (src/sub).rglob('*'):
  if p.is_file() and p.suffix in ('.py','.json','.md','.csv'):
   q=CAD/'archive/voice-branch/mechanical/enclosure-v0.2.1a'/p.relative_to(src);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
for p in (src/'cad').rglob('*.json'):
 q=CAD/'archive/voice-branch/mechanical/enclosure-v0.2.1a/cad'/p.relative_to(src/'cad');q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
for p in (src/'cad').rglob('*'):
 if p.is_file() and p.name.lower() in ('license','license.txt','source.md','readme.md','readme.zh-cn.md'):
  q=CAD/'archive/voice-branch/mechanical/enclosure-v0.2.1a/cad'/p.relative_to(src/'cad');q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
for name in ['enclosure-controls.md','enclosure-controls.zh-CN.md']:
 q=CAD/'references'/name;q.parent.mkdir(exist_ok=True);shutil.copy2(SRC/'docs/prototype2'/name,q)
shutil.copy2(SRC/'components/prototype2/datasheets/FB15ANEP4/FB.pdf',CAD/'references/NKK_FB.pdf')
(CAD/'registry/legacy-native-files.json').write_text(json.dumps({'source_commit':'03ce694','native_count':sum(r.get('encoding')!='gzip' for r in rows),'files':rows},ensure_ascii=False,indent=2)+'\n')
print('Preserved',len(rows),'artifacts; native archives',sum(r.get('encoding')!='gzip' for r in rows))
