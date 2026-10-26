"""Index preserved session documents without opening additional Fusion windows."""
from pathlib import Path
import json,zipfile,html,os
from native_zip import read_entry
C=Path(__file__).resolve().parents[1];D=C/'archive/live-session-2026-10-26';thumb=D/'previews';thumb.mkdir(exist_ok=True)
s=json.loads((C/'registry/session-snapshots.json').read_text());r=json.loads((C/'archive/2026-10-26-fusion-recovery/registry.json').read_text());lookup={}
for x in r['files']:
 for k in ('DocGuid','LineageId'):
  key=x['metadata'].get(k,'').strip('{}')
  if key:lookup.setdefault(key,[]).append(x['stored'])
rows=[];cards=[]
for x in s['files']:
 if not x.get('closed'):continue
 key=x.get('creation_id','').strip('{}');link=list(dict.fromkeys(lookup.get(key,[])));p=C/x['path'];preview=None
 with zipfile.ZipFile(p) as z:
  names=[n for n in z.namelist() if n.endswith('/Previews/big.png')]
  if names:
   try:preview=thumb/(p.stem+'.png');preview.write_bytes(read_entry(z,z.getinfo(names[0])))
   except NotImplementedError:preview=None
 rows.append({'session_path':x['path'],'creation_id':key,'recovery_archives':link,'preview':str(preview.relative_to(C)) if preview else None})
 im=f'<img loading="lazy" src="previews/{p.stem}.png" alt="{html.escape(x["name"])}">' if preview else '<div class="empty">No embedded preview / 无内嵌预览</div>'
 cards.append(f'<article>{im}<h2>{html.escape(p.stem)}</h2><p>Bodies 实体: {x.get("body_count")} · Components 组件: {x.get("component_count")} · Timeline 时间线: {x.get("timeline_items")}</p><p><a href="{p.name}">Open native archive / 打开原生档案</a></p><small>SHA-256 {x["sha256"][:16]}…<br>Recovery matches / 恢复记录: {len(link)}</small></article>')
(C/'registry/session-recovery-crosswalk.json').write_text(json.dumps(rows,indent=2,ensure_ascii=False)+'\n')
page='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Fusion session history</title><style>body{font:15px/1.6 -apple-system,sans-serif;background:#f0f3f5;color:#17334a;max-width:1500px;margin:auto;padding:24px}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:18px}article{background:white;padding:16px;border:1px solid #ccd6de}img,.empty{width:100%;height:200px;object-fit:contain}h2{font-size:16px;overflow-wrap:anywhere}a{color:#12678b}small{color:#576c7c}</style><h1>Fusion session history / 会话文件历史</h1><p>One complete native archive per closed document. Preview is embedded in the saved archive, not a new geometry render. Empty previews do not imply empty designs. These snapshots are history, not approved revisions.</p><p>每个已关闭文档都先导出完整原生档案。缩略图取自档案内嵌预览；空预览不代表文件无内容。此处保存文件历史，不代表已通过设计评审。</p>'''
page+=f'<p>Saved and closed / 已保存关闭: {len(rows)} · Remaining open / 仍打开: {s["remaining_open_count"]}</p><div class="grid">'+''.join(cards)+'</div></html>'
(D/'index.html').write_text(page)
print(json.dumps({'saved_closed':len(rows),'previews':sum(bool(x['preview']) for x in rows),'with_recovery_match':sum(bool(x['recovery_archives']) for x in rows)}))
