"""Bundle the five speed-adjusted plates with unchanged A14 parts and assembly IDs."""
from pathlib import Path
import hashlib, json, shutil, zipfile
CAD = Path(__file__).resolve().parents[1]
BASE = CAD / 'assemblies/R31-simple/manufacturing/A14-quick-release'
OUT = CAD / 'assemblies/R31-simple/manufacturing/A14-S02-speed'
rows = json.loads((OUT / 'evidence/comparison.json').read_text())['plates']
assert len(rows) == 5 and all(r['pass_all'] and not r['warnings'] for r in rows)
seconds = sum(r['print_seconds'] for r in rows)
grams = round(sum(r['grams'] for r in rows), 2)
saved = sum(r['savings_seconds'] for r in rows)
def duration(t):
    return f'{t//3600} h {(t%3600)//60:02d} min {t%60:02d} s'
for zh in (False, True):
    suffix = '.zh-CN.md' if zh else '.md'
    text = (BASE / ('README' + suffix)).read_text()
    text = text.replace('R31-A14 ·', 'R31-A14-S02 ·')
    start = text.index('全套 128 件' if zh else 'Print each of the five plates once')
    end = text.index('使用 Bambu Studio' if zh else 'Open the corresponding')
    intro = (f'五盘都已调整速度。全套 128 件，各盘打印一次；总计预计 **{duration(seconds)} / {grams:.2f} g**，比原版减少 **{duration(saved)}（{saved/135394:.1%}）**。本版替代原 A14 五盘切片，CAD 仍为 A14。\n\n'
             if zh else f'All five plates have revised speeds. Print each once: 128 parts, estimated **{duration(seconds)} / {grams:.2f} g**, saving **{duration(saved)} ({saved/135394:.1%})**. These slices supersede the original A14 five-plate set; CAD remains A14.\n\n')
    table = ['| 盘号 | 件数 | 原版时间 | S02 时间 | 节省 | PLA |' if zh else '| Plate | Parts | Original | S02 | Saved | PLA |', '|---|---:|---:|---:|---:|---:|']
    for i,r in enumerate(rows,1):
        table.append(f"| {i:02d} | {r['object_count']} | {duration(r['original_seconds'])} | {duration(r['print_seconds'])} | {duration(r['savings_seconds'])} | {r['grams']:.2f} g |")
    text = text[:start] + intro + '\n'.join(table) + '\n\n' + text[end:]
    start = text.index('配置：' if zh else 'Profile:')
    end = text.index('\n\n', start)
    profile = ('配置：X1 Carbon、0.4 mm 喷嘴、Generic PLA、纹理 PEI；保留 0.16 mm 层高、0.20 mm 首层、4 道墙、25% 填充、5 层顶／底、220/55 °C。普通外墙 40→100 mm/s，内墙及实心填充 100→200，稀疏填充 120→200，顶面 35→80。流量上限 8→12 mm³/s，采用拓竹普通 PLA 基础预设的上限；没有采用高速 PLA 上限。小周长固定 20 mm/s，首层 20、首层填充 30、桥接 25、悬垂减速、8 秒冷却均保留。加速度：普通 6000、内墙 5000、外墙 2500 mm/s²。旅行速度仍为 400 mm/s。打印机使用正常 100% 档，不叠加运动／狂暴档。未知品牌 PLA 的表面效果和实际流量能力尚未实测。'
               if zh else 'Profile: X1 Carbon, 0.4 mm nozzle, Generic PLA, textured PEI. Retained: 0.16 mm layers, 0.20 mm first layer, 4 walls, 25% infill, 5 top/bottom layers and 220/55 °C. Ordinary outer walls 40→100 mm/s; inner walls/solid infill 100→200; sparse infill 120→200; top surfaces 35→80. Volumetric limit 8→12 mm³/s follows the ordinary PLA base preset, not a high-speed PLA preset. Small perimeters stay at 20 mm/s; first layer 20, first-layer infill 30, bridges 25, overhang slowdown and 8-second cooling remain. Acceleration: normal 6000, inner 5000, outer 2500 mm/s². Travel remains 400 mm/s. Use normal 100% printer mode; do not stack Sport/Ludicrous multipliers. Surface finish and actual flow capability of the unknown PLA brand remain untested.')
    text = text[:start] + profile + '\n\n' + ('流量依据：' if zh else 'Flow reference: ') + '[Bambu Studio PLA base profile](https://raw.githubusercontent.com/bambulab/BambuStudio/master/resources/profiles/BBL/filament/fdm_filament_pla.json).' + text[end:]
    (OUT / ('README' + suffix)).write_text(text)
    shutil.copyfile(BASE / ('ASSEMBLY_IDS' + suffix), OUT / ('ASSEMBLY_IDS' + suffix))
shutil.copyfile(BASE / 'PARTS.csv', OUT / 'PARTS.csv')
name = 'Team17_R31-A14-S02_SpeedAdjusted_FullAssembly_QTY1set_5Plates_X1C_PLA_04.zip'
dest = CAD / 'deliverables' / name
with zipfile.ZipFile(dest, 'w', zipfile.ZIP_DEFLATED) as z:
    for folder, source in [('print', OUT), ('projects', OUT), ('stl', BASE)]:
        for p in sorted((source / folder).glob('*')):
            if p.is_file(): z.write(p, folder + '/' + p.name)
    for name in ('README.md', 'README.zh-CN.md', 'ASSEMBLY_IDS.md', 'ASSEMBLY_IDS.zh-CN.md', 'PARTS.csv'):
        z.write(OUT / name, name)
    for p in sorted((BASE / 'images').glob('*.png')):
        if p.name in ('assembly-iso.png','card-open-halves.png','internal-wiring.png','base-fasteners.png','cover-clips.png','usb-recess.png'):
            z.write(p, 'images/' + p.name)
    for p in sorted((OUT / 'images').glob('*top_1.png')): z.write(p, 'images/' + p.name)
with zipfile.ZipFile(dest) as z:
    assert z.testzip() is None
    assert sum(n.startswith('print/') for n in z.namelist()) == 5
    assert sum(n.startswith('projects/') for n in z.namelist()) == 5
    assert sum(n.startswith('stl/') for n in z.namelist()) == 128
record = dict(path=str(dest.relative_to(CAD)), sha256=hashlib.sha256(dest.read_bytes()).hexdigest(), bytes=dest.stat().st_size,
              plate_count=5, part_count=128, print_seconds=seconds, grams=grams, savings_seconds=saved,
              physical_validation=False, print_job_sent=False)
(OUT / 'evidence/package.json').write_text(json.dumps(record, indent=2) + '\n')
print(json.dumps(record, indent=2))
