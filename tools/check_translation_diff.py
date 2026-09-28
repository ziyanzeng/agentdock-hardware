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
if ('bom/catalog.json' in changed)!=('bom/zh-CN.json' in changed):
    errors.append('Review both BOM languages together: catalog.json / zh-CN.json')
print(json.dumps({'errors':errors},indent=2))
raise SystemExit(bool(errors))
