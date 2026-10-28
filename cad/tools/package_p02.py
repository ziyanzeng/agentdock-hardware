"""Package only the active conditional mounting trial, preserving its file hashes."""
from pathlib import Path
import hashlib
import json
import posixpath
import re
import zipfile

CAD = Path(__file__).resolve().parents[1]
TRIAL = CAD / 'prototypes/P02-flip-mount'
DEST = CAD / 'deliverables/AgentDock_P02_A37_P1S_PLA_04.zip'


def main():
    sources = list(TRIAL.glob('*.md'))
    for folder in ('native', 'stl', 'images', 'inputs', 'profiles', 'projects', 'print'):
        sources.extend(p for p in (TRIAL / folder).rglob('*') if p.is_file())
    sources.extend(p for p in (TRIAL / 'evidence').iterdir()
                   if p.is_file() and (p.suffix in ('.svg', '.png') or p.name in (
                       'design.json', 'mesh-qa.json', 'toolpath-qa.json', 'visual-review.json')))
    payload = {str(p.relative_to(TRIAL)): p.read_bytes() for p in sources}
    payload['START-HERE.md'] = '''# P02 — conditional flip-base mounting trial / 翻页底座连接试件

[中文说明](README.zh-CN.md) · [English guide](README.md)

P1S / PLA / 0.4 mm / textured PEI, one plate, two parts, about 56.75 g / 4 h 51 min.
核对学校材料、喷嘴和热床；不同则使用 projects/ 重切。没有启动打印机。
Check the actual setup; re-slice projects/ if it differs. No printer was started.

P02 tests four locating keys and one M3 locking point, not the NFC latch or voice button.
P02 验证四个定位键和单颗 M3 锁定接口，不是 NFC 卡槽或语音按钮。

The failed A36 trial and full-frame study remain in the complete CAD repository;
they are deliberately excluded from this print handoff. Current native files are separate
assembly and print-layout documents. No physical fit or whole-frame qualification is claimed.
失败 A36 试件和完整框架研究保留于完整 CAD 仓库，不包含在本打印包；
当前装配和打印布置为独立文件，尚未完成实物配合或完整框架验证。

Read the guide and fill TEST_RECORD after printing. SHA256SUMS.txt covers all payload files.
'''.encode()
    hashes = {name: hashlib.sha256(raw).hexdigest() for name, raw in sorted(payload.items())}
    for name, raw in payload.items():
        if not name.endswith('.md'):
            continue
        for url in re.findall(r'\[[^\]]+\]\(([^)]+)\)', raw.decode()):
            if re.match(r'^(https?://|#|mailto:)', url):
                continue
            target = posixpath.normpath(posixpath.join(posixpath.dirname(name), url.split('#')[0]))
            assert target in payload or any(p.startswith(target + '/') for p in payload), (name, url)
    payload['SHA256SUMS.txt'] = ''.join(f'{sha}  {name}\n' for name, sha in hashes.items()).encode()
    DEST.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(DEST, 'w', zipfile.ZIP_DEFLATED) as archive:
        for name, raw in sorted(payload.items()):
            archive.writestr(name, raw)
    with zipfile.ZipFile(DEST) as archive:
        assert archive.testzip() is None
        assert not any('rejected-A36' in name for name in archive.namelist())
        for name, digest in hashes.items():
            assert hashlib.sha256(archive.read(name)).hexdigest() == digest
    report = {
        'file': str(DEST.relative_to(CAD)), 'bytes': DEST.stat().st_size,
        'sha256': hashlib.sha256(DEST.read_bytes()).hexdigest(),
        'payload_file_count': len(hashes), 'zip_crc_passed': True,
        'payload_sha256_passed': True, 'portable_links_passed': True,
        'physical_validation': False, 'whole_product_print_release': False,
    }
    (TRIAL / 'evidence/package-qa.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
