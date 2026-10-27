"""Build a portable print handoff with selected outputs and verified local links."""
from pathlib import Path
import hashlib
import json
import os
import re
import zipfile

CAD = Path(__file__).resolve().parents[1]
R29 = CAD / 'prototypes/R29-integrable'
S01 = R29 / 'slicing/S01-P1S-PLA-04'
DEST = CAD / 'deliverables/AgentDock_R29_S01_P1S_PLA_04.zip'


def main():
    mapping = {}
    for source, target in [
        (S01/'README.md', 'PRINT_GUIDE.md'),
        (S01/'README.zh-CN.md', 'PRINT_GUIDE.zh-CN.md'),
        (R29/'README.md', 'ASSEMBLY.md'),
        (R29/'README.zh-CN.md', 'ASSEMBLY.zh-CN.md'),
        (R29/'STATUS.md', 'STATUS.md'),
        (R29/'TEST_RECORD.md', 'TEST_RECORD.md'),
        (R29/'SOURCE_NOTICES.md', 'SOURCE_NOTICES.md'),
        (R29/'review.html', 'REVIEW.html'),
        (CAD/'references/NKK_FB.pdf', 'references/NKK_FB.pdf'),
    ]:
        mapping[source.resolve()] = target
    for folder in ['print', 'projects', 'profiles']:
        for source in (S01/folder).iterdir():
            mapping[source.resolve()] = str(source.relative_to(S01))
    for folder in ['stl', 'images', 'native', 'plates']:
        for source in (R29/folder).iterdir():
            if source.name == 'R29_R26_fit_review.f3d':
                continue
            target = str(source.relative_to(R29))
            mapping[source.resolve()] = target.replace('plates/', 'legacy-geometry/')
    for source in (S01/'evidence').iterdir():
        if (source.suffix in ('.svg', '.png') and 'first-slice' not in source.name and '.gcode.png' not in source.name) or source.name in (
            'toolpath-qa.json', 'profile-provenance.json', 'print-orientation-changes.json'
        ):
            mapping[source.resolve()] = 'evidence/' + source.name
    data = {}
    unavailable = set()
    for source, target in mapping.items():
        raw = source.read_bytes()
        if source.suffix in ('.md', '.html'):
            content = raw.decode()

            def new_link(url):
                if re.match(r'^(https?://|#|mailto:)', url):
                    return url
                path = (source.parent / url.split('#')[0]).resolve()
                mapped = mapping.get(path)
                if mapped is None:
                    unavailable.add(str(path.relative_to(CAD)))
                    return None
                result = os.path.relpath(mapped, str(Path(target).parent))
                return result + ('#' + url.split('#', 1)[1] if '#' in url else '')

            if source.suffix == '.md':
                def md(match):
                    label, url = match.groups()
                    updated = new_link(url)
                    return f'[{label}]({updated})' if updated else label + ' (full CAD repository / 完整CAD仓库)'
                content = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', md, content)
            else:
                content = re.sub(r'href="([^"]+)"', lambda m: 'href="' + (new_link(m[1]) or 'START-HERE.md') + '"', content)
            raw = content.encode()
        data[target] = raw
    data['START-HERE.md'] = '''# AgentDock R29 / S01 print handoff

**P1S · standard 0.4 mm · Generic PLA · Textured PEI Plate — conditional trial.**

先核对学校料卷、喷嘴和热床；任一不同须打开projects重切，不直接运行本版G-code。
Check the actual spool, nozzle and bed; re-slice the projects if any differs.

- [中文打印说明](PRINT_GUIDE.zh-CN.md) / [English print guide](PRINT_GUIDE.md)
- [中文装配说明](ASSEMBLY.zh-CN.md) / [English assembly guide](ASSEMBLY.md)
- [机构图示 / Mechanism views](REVIEW.html)
- [测试记录 / Test form](TEST_RECORD.md)
- [来源与许可 / Source notices](SOURCE_NOTICES.md)

先印N3卡槽和B3按钮；B3已含1.2 mm弹簧，S10/S14是可换的1.0/1.4版本，一次只装一个。
Print N3 and B3 first. B3 includes the 1.2 mm spring; S10/S14 are optional 1.0/1.4 mm alternatives.

| Print file / 已切片文件 | Approximate time / 约时长 |
|---|---|
| [N3 NFC](print/N3_P1S_PLA_04.gcode.3mf) | 1 h 36 m |
| [B3 button](print/B3_P1S_PLA_04.gcode.3mf) | 2 h 36 m |
| [S10 spring](print/S10_P1S_PLA_04.gcode.3mf) | 21 m |
| [S14 spring](print/S14_P1S_PLA_04.gcode.3mf) | 23 m |

Total approximately 4 h 55 m / 45.25 g. Each plate is single-material. Blue/orange may be used.
总计约4小时55分／45.25 g，单色打印，可用蓝／橙。开关、螺钉和导线另备。

The real NKK switch, fasteners and wires are separate. No extra metal return spring is used in the printed mechanism; the electrical switch still has its own internal spring. These are unprinted experimental prototypes, not verified latches or a production release.

`print/` embeds G-code; `projects/` is editable for re-slicing. `native/` holds the isolated Fusion designs, `stl/` individual parts, `legacy-geometry/` older unsliced generic layouts (N3 latch orientation differs from S01). Full design history, source code, R26 integration model and recovery archives remain in agentdock-hardware/cad. Printed colors do not have to match preview colors.

`SHA256SUMS.txt` covers every payload file. No printer was connected or started during preparation.
哈希清单覆盖全部交付文件。本次准备没有连接或启动打印机；打印后按测试表记录动作和通断。
'''.encode()
    # A ZIP is a handoff, not a mirror of failed slices, logs or machine recovery caches.
    hashes = {name: hashlib.sha256(raw).hexdigest() for name, raw in sorted(data.items())}
    data['SHA256SUMS.txt'] = ''.join(f'{digest}  {name}\n' for name, digest in hashes.items()).encode()
    for name, raw in data.items():
        if not name.endswith(('.md', '.html')):
            continue
        text = raw.decode()
        links = re.findall(r'\[[^\]]+\]\(([^)]+)\)', text) if name.endswith('.md') else re.findall(r'(?:href|src)="([^"]+)"', text)
        for url in links:
            if re.match(r'^(https?://|#|mailto:)', url):
                continue
            target = os.path.normpath(str(Path(name).parent / url.split('#')[0]))
            assert target in data, (name, url)
    DEST.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(DEST, 'w', zipfile.ZIP_DEFLATED) as archive:
        for name, raw in sorted(data.items()):
            archive.writestr(name, raw)
    with zipfile.ZipFile(DEST) as archive:
        assert archive.testzip() is None
        for name, digest in hashes.items():
            assert hashlib.sha256(archive.read(name)).hexdigest() == digest
    report = {
        'file': str(DEST.relative_to(CAD)), 'bytes': DEST.stat().st_size,
        'sha256': hashlib.sha256(DEST.read_bytes()).hexdigest(),
        'payload_file_count': len(hashes), 'zip_crc_passed': True,
        'payload_sha256_passed': True, 'portable_links_passed': True,
        'references_retained_only_in_full_repo': sorted(unavailable),
        'physically_printed': False,
    }
    (DEST.parent / (DEST.stem + '.json')).write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
