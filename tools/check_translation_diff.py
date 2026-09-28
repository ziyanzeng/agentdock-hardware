"""Require paired team-document changes in a pull request."""
import json
from pathlib import Path
import subprocess
import sys

root=Path(__file__).resolve().parents[1]
base=sys.argv[1]
changed=set(subprocess.check_output(['git','diff','--name-only',base+'...HEAD'],cwd=root,text=True).splitlines())
pairs=json.loads((root/'docs/translations.json').read_text())
errors=[]
for en,zh in pairs.items():
    if (en in changed)!=(zh in changed):errors.append(f'Update both language pages: {en} / {zh}')
if 'bom/catalog.json' in changed and 'bom/zh-CN.json' not in changed:
    prior=subprocess.run(['git','show',base+':bom/catalog.json'],cwd=root,capture_output=True,text=True)
    previous={r['id']:r for r in json.loads(prior.stdout)} if prior.returncode==0 else {}
    current=json.loads((root/'bom/catalog.json').read_text())
    fields=('group','part','selection','purchase','notes')
    if any(any(r.get(k)!=previous.get(r['id'],{}).get(k) for k in fields) for r in current):
        errors.append('Update Chinese BOM text when English descriptions or statuses change')
print(json.dumps({'errors':errors},indent=2))
raise SystemExit(bool(errors))
