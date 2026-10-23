"""Resolve preserved historical inputs without changing their original hashes."""
import hashlib
import json
from pathlib import Path


def historical(root, path):
    path = str(path)
    manifest = root / 'archive/manifest.json'
    if manifest.exists():
        data = json.loads(manifest.read_text())
        if path in data.get('baseline_locations', {}):
            return root / data['baseline_locations'][path]
        moved = {r['original']: r['path'] for r in data['files']}
        if path in moved:
            return root / moved[path]
    return root / path


def archive_errors(root):
    """Every moved file retains its pre-cleanup bytes in a documented location."""
    manifest = root / 'archive/manifest.json'
    if not manifest.exists():
        return []
    errors = []
    data = json.loads(manifest.read_text())
    for row in data['files']:
        path = root / row.get('original_copy', row['path'])
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != row['sha256']:
            errors.append('Archived source changed or missing: ' + row['original'])
        if not (root / row['path']).is_file():
            errors.append('Missing archived reading copy: ' + row['path'])
    for row in data.get('replaced_documents', []):
        path = root / row['path']
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != row['sha256']:
            errors.append('Replaced document original changed: ' + row['original'])
    return errors
