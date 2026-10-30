"""Package the checked compact full-print set and its assembly key."""
from pathlib import Path
import csv,hashlib,json,shutil,zipfile
C=Path(__file__).resolve().parents[1];P=C/'assemblies/R31-simple/manufacturing/A13-internal-nfc'
a=json.loads((P/'evidence/packing.json').read_text());q=json.loads((P/'evidence/toolpath-qa.json').read_text());assert q['pass'] and len(q['plates'])==5
seconds=sum(r['print_seconds'] for r in q['plates']);grams=round(sum(r['grams'] for r in q['plates']),2)
assert all(not r['warnings'] and r['support_path_count']==0 for r in q['plates'])
plate={r['id']:i for i,b in enumerate(a['plates'],1) for r in b['parts']}
descriptions={'A':('Integral base','一体底座'),'B':('Front cover' ,'前盖板'),'C':('Control beam','按钮横梁'),'D':('Left display plate','显示左立板'),'E':('Right display column','显示右立柱'),'F':('Bottom beam','底横梁'),'G':('Top beam','顶横梁'),'H':('Open NFC card guide','开放式 NFC 卡槽'),'K':('Bonded card half','夹合卡片半壳'),'L':('Reader backing plate','读卡板背板'),'M':('Driver PCB pad','驱动板垫板'),'N':('Hall keeper','Hall 固定板'),'P':('Hall shelf','Hall 托板'),'R':('Microphone keeper','麦克风固定架'),'T':('Drum gear','鼓轮齿轮')}
def purpose(r,zh=False):
 code=r.get('assembly_code')
 if code=='B-2':return '后盖板' if zh else 'Rear cover'
 if code:return descriptions[code[0]][int(zh)]
 return ('翻页叶片' if zh else 'Flip leaf') if 'Compact_leaf' in r['name'] else ('小型传动件，按零件 ID 对照模型' if zh else 'Small drivetrain part; match part ID to native model')
def duration(t):return f'{t//3600} h {(t%3600)//60:02d} min {t%60:02d} s'
for zh in (False,True):
 suffix='.zh-CN.md' if zh else '.md';rows=[]
 rows += ['# A13 装配编号与盘号' if zh else '# A13 assembly IDs and plate key','', '[English](ASSEMBLY_IDS.md)' if zh else '[中文](ASSEMBLY_IDS.zh-CN.md)','']
 rows += ['编号 1/2/3 表示从正面看左／中／右；K-1A 与 K-1B 配成一张卡，其余同理。三张完成的卡可以互换槽位。A13 只有 A-1 一体底座、B-1 前盖和 B-2 后盖，不再使用 A11 的左右分体编号。' if zh else 'Suffixes 1/2/3 mean left/middle/right from the front. Pair K-1A with K-1B, and similarly for cards 2 and 3. Finished cards interchange between slots. A13 has one A-1 base, B-1 front cover and B-2 rear cover; A11 left/right shell IDs are historical.','', '| 编号 | 零件 ID | 用途 | 打印盘 |' if zh else '| Engraving | Part ID | Purpose | Plate |','|---|---|---|---|']
 for r in a['parts']:
  if r.get('assembly_code'):rows.append(f"| {r['assembly_code']} | {r['id']} | {purpose(r,zh)} | {plate[r['id']]:02d} |")
 rows += ['', '另有 72 片叶片和 15 个小型传动件不刻字；其零件 ID 和盘号见 PARTS.csv，不要遗漏。' if zh else 'The 72 leaves and 15 small drivetrain pieces are not engraved. Their part IDs and plates are listed in PARTS.csv.','']
 (P/('ASSEMBLY_IDS'+suffix)).write_text('\n'.join(rows))
with (P/'PARTS.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['part_id','engraving','plate','quantity','purpose_en','用途','native_component'])
 for r in a['parts']:w.writerow([r['id'],r.get('assembly_code') or '',plate[r['id']],1,purpose(r),purpose(r,True),r['path']])
for zh in (False,True):
 suffix='.zh-CN.md' if zh else '.md';rows=['# Team 17 · R31-A13 · 五盘整机打印' if zh else '# Team 17 · R31-A13 · Five-plate full assembly','', '[English](README.md)' if zh else '[中文](README.zh-CN.md)','']
 rows += [f'全套 128 件，五盘各打印一次。切片预计 **{duration(seconds)} / {grams:.2f} g**，比 A11 的九盘、62 h 39 min 50 s / 1021.76 g 减少约一半。用于实验室不带电路板和元件的模拟装配；不需要先打印小样。' if zh else f'Print each of the five plates once: 128 parts total. Predicted **{duration(seconds)} / {grams:.2f} g**, compared with A11 at nine plates / 62 h 39 min 50 s / 1021.76 g. This set is for laboratory dry assembly without electronics; no preliminary sample is required.','']
 rows += ['| 盘号 | 件数 | 预计时间 | PLA |' if zh else '| Plate | Parts | Predicted time | PLA |','|---|---:|---:|---:|']
 for i,(b,r) in enumerate(zip(a['plates'],q['plates']),1):rows.append(f"| {i:02d} | {len(b['parts'])} | {duration(r['print_seconds'])} | {r['grams']:.2f} g |")
 rows += ['', '使用 Bambu Studio 打开 `print/` 下相应的 `.gcode.3mf` 查看已切好的文件；需要改耗材或机器配置时，打开 `projects/` 下对应 `.3mf` 并重新切片。不要重复打印两套文件。`stl/` 用于单件补打，编号表见 [ASSEMBLY_IDS.zh-CN.md](ASSEMBLY_IDS.zh-CN.md)。' if zh else 'Open the corresponding `print/*.gcode.3mf` in Bambu Studio to inspect the sliced file. To change material or machine settings, open `projects/*.3mf` and reslice. These are two representations of the same five plates, not ten print jobs. `stl/` supports individual replacements. See [assembly IDs](ASSEMBLY_IDS.md).','']
 rows += ['配置：X1 Carbon、0.4 mm 喷嘴、Generic PLA、纹理 PEI、0.16 mm 层高、0.20 mm 首层、4 道墙、25% 填充、5 层顶／底，220/55 °C，体积流量限制 8 mm³/s。旅行速度 400 mm/s，内墙 100、稀疏填充 120；外墙仍 40、顶面 35、首层 20、桥接 25 mm/s，保留小周长与悬垂减速、8 秒冷却。打印机使用正常 100% 档。品牌未知，时间是切片估计，不是实测速度。' if zh else 'Profile: X1 Carbon, 0.4 mm nozzle, Generic PLA, textured PEI, 0.16 mm layers / 0.20 mm first layer, 4 walls, 25% infill, 5 top/bottom layers, 220/55 °C and 8 mm³/s flow cap. Travel 400 mm/s, inner walls 100 and sparse infill 120; outer walls remain 40, top 35, first layer 20 and bridge 25 mm/s. Small-perimeter/overhang slowdown and 8-second cooling remain. Use normal 100% printer speed. Brand is unknown and times are slicer estimates.','']
 rows += ['排版包含非叶片 3 mm brim 与间隔，避开左前禁区及校准线；246 mm 底座加 brim 宽 252 mm。底座完整放在第一盘。螺母槽采用短跨距桥接，底座单独关闭支撑，避免填住螺母槽。采用 600 次排版搜索找到五盘方案，不宣称数学上证明了全局最少盘数。五盘切片均无警告、无生成支撑；桥接仍然存在。不要自动重新排版后直接打印，应重新切片查看。' if zh else 'Layout includes 3 mm brims for non-leaf parts, spacing, the front-left exclusion and calibration strip. The 246 mm base spans 252 mm with brim on plate 1. Support is disabled only for the base: its nut pockets use short bridges, keeping those pockets accessible. Five plates were found by 600 packing trials, not a proof of global optimality. All five slices have zero warnings and zero generated support paths; bridges still exist. Reslice and review after any automatic rearrangement.','']
 rows += ['装配顺序：先将四枚 M3 螺母和四枚 M2.5 螺母从 A-1 底面装入六角槽；装螺丝前用手托住。主板配 4 枚 M3×12、Voice 板配 4 枚 M2.5×14 盘头机螺丝。此次无电路板空装无需锁这些螺丝。C-1 横梁用凸点定位，禁止粘死；拆盖板、断开按钮线并取下横梁后，可竖直取出两块 PCB。D/E/F/G 显示框架先试放再粘固定面。按 H/L 编号定位卡槽和读卡器背板，上沿贴合盖板内侧；三块读卡器全部在盒内，顶边 Z50，盖板内侧 Z57。中间读卡器位于卡片前方，左右位于后方。最后试装 B-1/B-2 盖板和三张卡。模拟装配阶段暂不粘死可拆件、卡片两半或未来要装器件的连接面。' if zh else 'Insert four M3 and four M2.5 nuts into the underside hex pockets and hold them while starting the screws. Main PCB: 4 M3x12 pan-head machine screws. Voice PCB: 4 M2.5x14. Do not tighten these without the PCBs during the electronics-free trial. C-1 uses locating bumps and MUST remain unglued. Remove the cover, disconnect the controls and lift C-1 to extract either PCB vertically. Dry-fit the D/E/F/G display frames before bonding fixed faces. Locate H/L guides and reader backings at the cover underside: all readers lie inside the box at Z10–50, below the cover underside Z57. Middle reader is in front of its card, outer readers behind. Fit B-1/B-2 covers and the three cards last. Leave service interfaces, card halves and future electronics seats unbonded during this dry assembly.','']
 rows += ['卡片：外形 32×58 mm，上部保留 12 mm 握持段；每半壳外壁 0.64 mm，中央各深 1 mm，合起来 2 mm 腔深、总厚 3.28 mm。将名义 Ø25.4 mm／不超过 0.6 mm 的 tag 放在四个对称边缘台阶之间，利用凸点对齐 A/B，两半沿周边粘合。不要把 tag 粘到任一侧外壁。贴片尺寸未实测；目前可以不装 tag，但不要提前粘死空卡。' if zh else 'Cards: 32x58 mm outline with a 12 mm exposed grip; each shell has a 0.64 mm skin and 1 mm recess, creating a 2 mm internal cavity and 3.28 mm overall thickness. Place the nominal Ø25.4 mm / up-to-0.6 mm tag between the four opposing edge pads, align A/B locating bumps, and bond around the perimeter. Do not adhere the tag to either exterior skin. Actual tag dimensions are unmeasured; leave an empty trial card unbonded.','', '数字检查不代表实物配合或 NFC 读取已经验证。没有发送打印任务。' if zh else 'Digital checks do not establish physical fit or NFC reading performance. No print job was sent.','']
 (P/('README'+suffix)).write_text('\n'.join(rows))
for n in ('assembly-iso','card-open-halves','internal-wiring','base-fasteners'):shutil.copyfile(C/'assemblies/R31-simple/evidence/A13'/(n+'.png'),P/'images'/(n+'.png'))
name='Team17_R31-A13_InternalNFC_ScrewMount_FullAssembly_QTY1set_5Plates_X1C_PLA_04.zip';dest=C/'deliverables'/name
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
 for folder in ('print','projects','stl'):
  for p in sorted((P/folder).glob('*')):
   if p.is_file():z.write(p,str(p.relative_to(P)))
 for n in ('README.md','README.zh-CN.md','ASSEMBLY_IDS.md','ASSEMBLY_IDS.zh-CN.md','PARTS.csv'):z.write(P/n,n)
 for n in ('assembly-iso','card-open-halves','internal-wiring','base-fasteners'):z.write(P/'images'/(n+'.png'),'images/'+n+'.png')
with zipfile.ZipFile(dest) as z:assert z.testzip() is None;assert len([n for n in z.namelist() if n.startswith('print/')])==5;assert len([n for n in z.namelist() if n.startswith('stl/')])==128
record=dict(path=str(dest.relative_to(C)),sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),bytes=dest.stat().st_size,plate_count=5,part_count=128,print_seconds=seconds,grams=grams,physical_validation=False,print_job_sent=False)
(P/'evidence/package.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
