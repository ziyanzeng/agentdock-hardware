"""Copy disk recovery archives with byte hashes; never alter Fusion source caches."""
from pathlib import Path
import argparse,hashlib,json,shutil,xml.etree.ElementTree as ET,zipfile
from datetime import datetime,timezone
C=Path(__file__).resolve().parents[1]
a=argparse.ArgumentParser();a.add_argument('--profile',type=Path,required=True);a.add_argument('--label',default='2026-10-26-fusion-recovery');args=a.parse_args();src=args.profile
D=C/'archive'/args.label;D.mkdir(parents=True,exist_ok=True);files=D/'native';files.mkdir(exist_ok=True)
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
xml=src/'CrashRecovery/AutoSavedFileList.xml';raw=xml.read_bytes();(D/'AutoSavedFileList.xml').write_bytes(raw)
root=ET.fromstring(raw);metadata={Path(e.findtext('RecoveryPath','')).name:dict(e.attrib) for e in root}
rows=[];seen={}
for p in sorted(list((src/'CrashRecovery').glob('*.backup'))+list((src/'W.login/F').glob('*.f3d'))+list((src/'W.login/F').glob('*.f3z'))):
 before=p.stat();digest=sha(p);q=files/(digest+'.f3d' if p.suffix!='.f3z' else digest+'.f3z')
 if not q.exists():shutil.copy2(p,q)
 after=p.stat();assert sha(q)==digest and before.st_size==after.st_size and before.st_mtime_ns==after.st_mtime_ns,('source_changed_during_copy',p)
 crc=False;zip_note=''
 try:
  with zipfile.ZipFile(q) as z:
   bad=z.testzip();crc=bad is None;zip_note='' if crc else 'CRC failure: '+str(bad)
 except NotImplementedError:zip_note='ZIP directory readable; compression unsupported by local Python CRC verifier'
 except zipfile.BadZipFile:zip_note='Not a readable standard ZIP; preserve for Fusion inspection'
 rows.append({'source':str(p),'stored':str(q.relative_to(C)),'sha256':digest,'bytes':q.stat().st_size,'mtime_utc':datetime.fromtimestamp(p.stat().st_mtime,timezone.utc).isoformat(),'archive_crc_verified':crc,'archive_check_note':zip_note,'opened_in_fusion':False,'metadata':metadata.get(p.name,{}),'status':'recovery_or_cache_snapshot_not_approved_design'})
 if len(rows)%20==0:print('Preserved',len(rows),flush=True)
report={'captured_utc':datetime.now(timezone.utc).isoformat(),'source_profile':str(src),'metadata_source_sha256':hashlib.sha256(raw).hexdigest(),'source_file_count':len(rows),'unique_archive_count':len(set(r['sha256'] for r in rows)),'files':rows,'limitations':['Disk snapshots only; unsaved RAM after the latest recovery timestamp is not guaranteed.','CRC and byte hashes do not prove that linked components resolve or the design imports.','No credentials, browser caches or account databases were copied.']}
(D/'registry.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
(D/'README.md').write_text('# Fusion recovery snapshots / Fusion恢复档案\n\nPreserved before application recovery on 2026-10-26. Original BACKUP bytes are stored with an F3D extension; cloud cache F3D/F3Z files are also retained. [Registry](registry.json) maps every original path/name/time to its content hash and stored file. Exact byte duplicates share one file. These are disk snapshots, not accepted revisions; CRC/hash checks do not replace Fusion reopening. No source recovery files were changed. Unsaved RAM newer than these snapshots cannot be claimed preserved.\n\n应用恢复前复制的磁盘档案。原BACKUP改扩展名为F3D，内容字节保持不变；同时保留本机云缓存原生文件。台账记录原路径、名称、时间和SHA-256，完全相同字节共用一个文件。仅验证字节与ZIP完整性，尚不代表Fusion能逐个打开，不能声称涵盖自动保存之后仍仅存在内存中的编辑。原缓存未修改。\n\n[Autodesk manual recovery guidance](https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Unable-to-open-a-file-after-crash-in-Fusion-360.html) applies to designs without linked components; linked designs need their dependencies.\n')
print(json.dumps({k:report[k] for k in ('source_file_count','unique_archive_count')},indent=2))
