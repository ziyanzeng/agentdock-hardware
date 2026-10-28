"""Render bilingual review links only from recorded completed Fusion uploads."""
from pathlib import Path
import hashlib
import json

cad = Path(__file__).resolve().parents[1]
plan = json.loads((cad/'registry/cloud-sync-plan.json').read_text())
mapping = json.loads((cad/'registry/fusion-cloud-map.json').read_text())
qa_path = cad/'registry/cloud-reopen-qa.json'
qa = json.loads(qa_path.read_text()) if qa_path.exists() else {'files':[]}
checked = {r['path'] for r in qa['files'] if r.get('visible_geometry_summary_equal') and r.get('mesh_geometry_equal',True)}
current = json.loads((cad/'registry/current-design.json').read_text())['assembly_native']
assert len({r['path'] for r in plan['files']}) == len(plan['files'])
for entry in plan['files']:
    p=cad/entry['path'];r=mapping['files'][entry['path']]
    assert p.stat().st_size==entry['bytes']
    assert hashlib.sha256(p.read_bytes()).hexdigest()==entry['sha256']==r['sha256']
    assert r['state']=='complete' and r['is_complete'] and r['file_id'] and r['version']
    assert r['url'].startswith('https://')

for zh in (False, True):
    heading = '# Fusion 云端模型审阅索引' if zh else '# Fusion cloud model review index'
    other = '[English](CLOUD_INDEX.md)' if zh else '[中文](CLOUD_INDEX.zh-CN.md)'
    intro = ('项目：**AgentDock → CAD Review**。Git 长期分支：`cad/mechanical-design`。以下链接需使用有项目权限的 Autodesk 账号打开；没有启用公开分享。模型状态见对应设计 README，上传不等于物理验收。'
             if zh else 'Project: **AgentDock → CAD Review**. Long-lived Git branch: `cad/mechanical-design`. Links require an Autodesk account with project access; public sharing is not enabled. Engineering status follows each design README; upload is not physical acceptance.')
    note = (f'已同步 {len(plan["files"])} 份有名称的原生模型，其中 {len(checked)} 份主要审阅模型已从云端重新打开并与本地几何摘要比较。历史恢复/缓存/会话重复文件保留在 Git，不包含在此日常审阅索引中。'
            if zh else f'{len(plan["files"])} named native models are synchronized; {len(checked)} primary review models were reopened from cloud and compared with local geometry summaries. Recovery/cache/session duplicates remain in Git and are outside this routine review index.')
    rows=[heading,'',other,'',intro,'',note,'',
          '[完整路径、哈希与云端 ID](registry/fusion-cloud-map.json) · [同步流程](SYNC_POLICY.zh-CN.md)' if zh else '[Full paths, hashes and cloud IDs](registry/fusion-cloud-map.json) · [Synchronization workflow](SYNC_POLICY.md)', '',
          '| 模型 | 云端打开 | 本地文件 | 检查状态 |' if zh else '| Model | Open cloud | Local file | Verification |', '|---|---|---|---|']
    # The latest review file comes first; preserved history keeps its prior order.
    for entry in sorted(plan['files'],key=lambda r:r['path']!=current):
        r=mapping['files'][entry['path']];name=Path(entry['path']).stem
        state=('云端重开摘要一致' if zh else 'Cloud reopen summary matched') if entry['path'] in checked else ('上传/云端处理完成' if zh else 'Upload/cloud processing complete')
        rows.append(f'| {name} | [v{r["version"]}]({r["url"]}) | [native]({entry["path"]}) | {state} |')
    (cad/('CLOUD_INDEX.zh-CN.md' if zh else 'CLOUD_INDEX.md')).write_text('\n'.join(rows)+'\n')
print(f'Checked {len(plan["files"])} native hashes and cloud records; rendered paired index.')
