"""Package only the twelve replacement pieces from the already-printed blue plate 02."""
from pathlib import Path
import csv,hashlib,json,shutil,zipfile
C=Path(__file__).resolve().parents[1];P=C/'assemblies/R31-simple/manufacturing/A20-plate02-repair';E=C/'assemblies/R31-simple/evidence/A20'
def read(p):return json.loads(p.read_text())
def put(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
a=read(P/'evidence/packing.json');q=read(P/'evidence/toolpath-qa.json');assert q['pass'] and len(q['plates'])==1 and read(P/'evidence/hole-support-qa.json')['pass_all'];t=q['plates'][0];seconds=t['print_seconds'];duration=f'{seconds//3600}:{seconds%3600//60:02}:{seconds%60:02}'
assert all(sha(C/f)==h for f,h in read(E/'frozen-plates.json')['files_sha256'].items())
notes=[
('Print this one blue replacement plate only. It contains H-1/2/3, L-1/2/3, N-1/2/3 and P-1/2/3: twelve pieces total. Reuse D-3, E-3 and R-1 from the completed original plate 02. Plates 01 and 03 already printing are unchanged; A19 orange 04/05 also remain unchanged. Do not restart those files. The full assembly still uses 88 pieces; this is an incremental repair, not a complete fresh-build package.', '只打印这一盘蓝色补打件：H-1／2／3、L-1／2／3、N-1／2／3、P-1／2／3，共 12 件。已完成的原 02 盘中 D-3、E-3、R-1 继续使用。正在打印的 01、03 原文件不变；A19 橙色 04、05 也不变，不需要重新开始。整机仍使用 88 件；本包是增量修复，不是完整新机打印包。'),
('H pin roots now join continuous ribs across the backplate. The ribs add 2.4 mm behind the existing 2 mm plate; lower/upper beam heights are 3.5/5 mm. Pin axes and Ø2.4 mm fit remain unchanged. H parts are laid with the pins pointing upward, moving removable support to the broad rear surface instead of around the pins. Peel that support sheet from the open edge; do not lever against either pin.', 'H 固定桩根部改为贯穿背板的加强梁：在原 2 mm 板后增加 2.4 mm，下／上梁高度 3.5／5 mm。桩轴线和 Ø2.4 mm 配合尺寸保持不变。H 改为固定桩朝上打印，支撑转到宽背面，从开放边缘剥除，避免以固定桩作为撬点。'),
('Each L backplate has an 18×26 mm side-open relief through its 3.2 mm rear wall at the header end. Both locating sockets, bottom PCB shelf and four original base-foot screw datums per H/L pair are retained. The relief leaves the rear pin/solder zone accessible; no PCB adhesive or extra screws are introduced.', '每个 L 背夹板在排针端增加 18×26 mm 的侧向开放缺口，贯穿 3.2 mm 背壁，给背面针脚／焊点让位。上下定位孔、PCB 底部托台及每组 H／L 原来的四个底脚螺丝位置不变，不增加 PCB 粘胶或额外固定螺丝。'),
('N is a flat, open C clamp with plain through holes and no recessed screw heads; it prints without support. P loses the upper projecting lip and opens the shelf screw-head seats to the edge. Keep two M2×8 clamp screws and two M2×10 shelf screws per station. Clamp heads now sit outside N, 1.79 mm farther out; nominal pilot engagement is 3.95 mm. PCB, Hall package and magnet datums are unchanged. Tighten only enough to retain the PCB.', 'N 改为平板式开放 C 形夹板，通孔且螺丝头外露，取消埋头凹窝，打印不加支撑。P 去掉上方伸出的挡唇，把支架螺丝头位置开到边缘。每组仍用两颗 M2×8 夹紧螺丝和两颗 M2×10 支架螺丝；夹紧螺丝头移到 N 外侧，比旧位置外移 1.79 mm，名义导孔啮合长度 3.95 mm。PCB、Hall 感应器和磁铁位置不变，拧至 PCB 固定即可。'),
('The Bambu project retains 36 native support-blocker volumes: all 30 screw bores and six locating sockets. Actual support extrusion is checked against these bores and all six upward pins. P uses manual support with 15 native enforcer regions under external ledges; broad accessible H/L backs can still use support. Small horizontal holes may sag; the owner explicitly prefers drilling them clear rather than filling them with support. Do not remove the blockers/enforcers or automatically reorient the parts before slicing.', 'Bambu 工程保留 36 个原生支撑屏蔽体：覆盖全部 30 个螺丝孔和 6 个定位孔；并检查实际支撑挤出路径与这些孔及 6 根朝上固定桩不相交。P 仅使用 15 个原生支撑添加区域托住外部悬空台阶；H／L 宽阔、可清理的背面仍保留必要支撑。小横孔可能有桥接下垂，按用户要求可自行钻通，不用支撑填孔。重新切片时不要删除屏蔽体／支撑添加区域或自动翻转零件。'),
('Use the included print/*.gcode.3mf once, or open projects/*.3mf for editing; these are alternative representations of the same plate. X1C / 0.4 mm / Generic PLA / textured PEI / normal 100% speed. Retain 0.16 mm layers, 0.20 mm first layer, four walls, 25% gyroid, 220/55°C and 12 mm³/s. Travel 180 mm/s, outer/inner/infill 110/140/140, first-layer wall/infill 15/20. No remote print was dispatched.', '打印 print/*.gcode.3mf 一次即可；projects/*.3mf 是同一盘的可编辑工程，不要两份各打一次。设置为 X1C／0.4 mm／Generic PLA／纹理 PEI／正常 100% 速度；保持 0.16 mm 层高、0.20 mm 首层、4 墙、25% gyroid、220／55°C 和 12 mm³/s。空载 180 mm/s，外墙／内墙／填充 110／140／140，首层墙／填充 15／20。未远程发送打印任务。'),
('This revision responds to the owner’s completed plate-02 print and RC522 fit photo. Static interference, card withdrawal, native/cloud consistency, frozen-file identity and actual hole-support exclusions are checked digitally. The repaired parts have not yet been printed or physically accepted.', '本次依据用户完成的 02 盘及 RC522 实物安装照片修订。已进行静态干涉、卡片抽出、本地／云端一致性、冻结文件一致性与孔内支撑路径检查；修订件尚未实物打印，不能视为装配验证通过。')]
for zh in (False,True):
 suffix='.zh-CN.md' if zh else '.md';rows=['# Team 17 · R31-A20 · '+('02 盘补打件' if zh else 'Plate 02 replacement mounts'),'','[English](README.md)' if zh else '[中文](README.zh-CN.md)','',f'**02R · Blue · 12 parts · {duration} · {t["grams"]:.2f} g PLA**','']
 for pair in notes:rows += [pair[int(zh)],'']
 rows += ['![NFC ribs](images/A20-nfc-front.png)','','![Rear relief](images/A20-nfc-back.png)','','![Open Hall clamps](images/A20-hall-open-clamps.png)','','[PARTS.csv](PARTS.csv)',''];(P/('README'+suffix)).write_text('\n'.join(rows))
with (P/'PARTS.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['part_id','engraving','plate','color','quantity','native_component'])
 for r in a['parts']:w.writerow([r['id'],r['assembly_code'],'02R','Blue',1,r['path']])
for n in ('assembly-iso','nfc-front','nfc-back','hall-open-clamps'):shutil.copyfile(E/(n+'.png'),P/'images'/('A20-'+n+'.png'))
name='Team17_R31-A20_Plate02_NFC-Hall_MountRepair_QTY12_Blue_X1C_PLA_04.zip';dest=C/'deliverables'/name
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
 for folder in ('print','projects','stl','images'):
  for f in sorted((P/folder).iterdir()):
   if f.is_file():z.write(f,str(f.relative_to(P)))
 for n in ('README.md','README.zh-CN.md','PARTS.csv'):z.write(P/n,n)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None;assert len([n for n in z.namelist() if n.startswith('print/')])==1;assert len([n for n in z.namelist() if n.startswith('stl/')])==12;assert not any('Plate01_' in n or 'Plate03_' in n for n in z.namelist())
record=dict(path=str(dest.relative_to(C)),sha256=sha(dest),bytes=dest.stat().st_size,delivery='incremental_plate02_repair',plate_count=1,delivered_plate_count=1,full_assembly_part_count=88,delivered_part_count=12,print_seconds=seconds,grams=t['grams'],colors=['Blue'],frozen_plates=[1,3,4,5],reuse_completed_plate02=['D-3','E-3','R-1'],physical_validation=False,print_job_sent=False)
put(P/'evidence/package.json',record);print(json.dumps(record,indent=2))
