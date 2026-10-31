"""Deliver plates 03–05 while keeping the already-printing A18 plates intact."""
from pathlib import Path
import csv,hashlib,json,shutil,zipfile
C=Path(__file__).resolve().parents[1];P=C/'assemblies/R31-simple/manufacturing/A19-twelve-home';OLD=C/'assemblies/R31-simple/manufacturing/A18-open-eight-color';E=C/'assemblies/R31-simple/evidence/A19'
def read(p):return json.loads(p.read_text())
def put(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def duration(t):return f'{t//3600} h {(t%3600)//60:02d} min {t%60:02d} s'
a=read(P/'evidence/packing.json');q=read(P/'evidence/toolpath-qa.json');old=read(OLD/'evidence/packing.json');oq=read(OLD/'evidence/toolpath-qa.json');assert q['pass'] and len(q['plates'])==2
frozen=read(E/'frozen-plates.json');assert all(sha(C/f)==h for f,h in frozen['files_sha256'].items())
blue=[p for p in old['parts'] if p['print_color']=='Blue'];parts=blue+a['parts'];plates=old['plates'][:3]+a['plates'];qa=oq['plates'][:3]+q['plates'];assert len(parts)==88 and len(plates)==5
plate={r['id']:i for i,b in enumerate(plates,1) for r in b['parts']};lookup={r['id']:r for r in parts};assert len(plate)==88
for i,b in enumerate(plates):
 assert len({lookup[r['id']]['print_color'] for r in b['parts']})==1
 b['plate_number']=i+1;b['source_revision']='R31-A18' if i<3 else 'R31-A19';b['reused_without_reslicing']=i<3
for folder,suffix in [('projects','.3mf'),('print','.gcode.3mf')]:
 code=plates[2]['code'];src=OLD/folder/(code+suffix);dst=P/folder/src.name;shutil.copyfile(src,dst);assert sha(src)==sha(dst)
 for b in plates[2:]:
  with zipfile.ZipFile(P/folder/(b['code']+suffix)) as z:assert json.loads(z.read('Metadata/project_settings.config'))['filament_colour']==['#315D7C' if b['print_color']=='Blue' else '#ED7B24']
for r in plates[2]['parts']:
 src=C/lookup[r['id']]['stl'];shutil.copyfile(src,P/'stl'/src.name)
seconds=sum(r['print_seconds'] for r in qa);remaining=sum(r['print_seconds'] for r in qa[2:]);grams=round(sum(r['grams'] for r in qa),2)
put(P/'evidence/full-set.json',dict(revision='R31-A19',part_count=88,plates=plates,parts=parts,toolpaths=qa,frozen_plates=[1,2],reused_blue_plates=[1,2,3],delivered_plates=[3,4,5],physical_validation=False))
notes=[
('Continue A18 plates 01 and 02 already printing. Their six original files and all 20 contained parts are unchanged. Plate 03 also remains byte-for-byte A18; it is included here for convenience. Replace only the old orange plates 04 and 05 with these A19 files. The ZIP contains no 01/02 files. If 03 has already been printed, only print the two orange files. Do not print both a project and its sliced file.', '继续正在打印的 A18 第 01、02 盘：六份原文件和其中 20 件零件均未改动。03 盘也原样复用 A18，包中附带它便于继续打印；只将旧橙色 04、05 换成 A19。ZIP 不含 01、02，避免误重打。若 03 已打印，只需打印两份橙色文件；工程和对应切片不要各打一次。'),
('Each module uses 12 leaves and two 12-hole disks, 30° apart: 36 leaves total across three modules. Each module has 12 cyclic states, with six intended states plus six reserved positions; artwork is still blank. Leaves retain the 52×20.4 mm outline and are thickened from 0.50 to 0.68 mm, four layers at 0.20+3×0.16 mm. Their 0.50×0.68 mm pivot ears fit the nominal Ø1.20 mm holes. Minimum modeled gap between adjacent hanging leaves is 0.191 mm; printed fit remains to be checked.', '每组 12 片叶片、两片 12 孔鼓片，孔位间隔 30°；三组共 36 片，每组可形成 12 个循环状态，供 6 个目标状态及 6 个预留位置，图文仍为空白。叶片保持 52×20.4 mm 轮廓，厚度从 0.50 增至 0.68 mm，对应 0.20+3×0.16 mm 四层。转轴耳截面 0.50×0.68 mm、名义孔径 Ø1.20 mm；相邻下垂叶片最小名义间隙 0.191 mm，实物配合待装配检查。'),
('Home is defined mechanically: the magnet is above the shaft and faces the unchanged Hall sensor; the upper displayed leaf hinge is at the frontmost hole (180° from +Y), and the lower displayed hinge is the next hole down (210°). D-shaped disk and magnet-hub bores preserve their relative phase. The lower display leaf hangs vertically. The upper display leaf rests against the new G catch with a deliberate 2° forward bias so gravity sends it forward, avoiding the unstable exactly-upright position. Upper/lower faces are approximately upright but not precisely coplanar.', 'home 的机械定义：磁铁位于轴上方并面对位置不变的 Hall；上显示片的铰孔位于鼓轮最前端（从 +Y 算 180°），下显示片在沿运动方向向下的下一孔（210°）。鼓片和磁铁盘的 D 形孔保持相对相位。下显示片自然竖直；上显示片由新 G 挡片支撑，特意保留向前 2° 的重力偏置，使其向前落下，避免完全直立的无稳定方向死点。上下显示面接近竖直，但不是严格共面。'),
('At home, install the lower half of the HOME artwork on the hanging leaf and the upper half on the leaf held by G; install the remaining artwork in the forward sequence. Viewed from +X, motion increases atan2(Z−84.4,Y−128), moving the front hinge downward. The calculated upper tip clears the catch after approximately 9.1° of the 30° advance. A prescribed single-leaf forward fall was checked against fixed solids in all three modules; this is a geometric clearance sweep, not a friction/contact or multi-leaf dynamic simulation. Other upper stack poses are clearance illustrations.', '在机械 home 位装配图文：下半幅放在下垂显示片，上半幅放在 G 挡住的显示片，其余图文按正向顺序安装。从 +X 看，运动使 atan2(Z−84.4,Y−128) 增大，也就是最前端铰点向下移动。30° 步进过程中约转过 9.1° 后，上片顶边脱离挡片。三组均检查了单片向前翻落与固定结构的几何间隙；它不是摩擦、接触或多片动态仿真。其余上半部叶片姿态只是间隙展示。'),
('Do not equate the first Hall edge with display home. The 9098 magnet is diametrically magnetized; its round geometry does not key its pole direction. Orient the S pole toward the +X Hall face and retain it in the existing pocket only after checking sensor response. Find the Hall active-window center in the intended direction and calibrate the offset to the above mechanical home, including settling time. Confirm the same displayed state after a complete revolution. The 20/24/60 gears are unchanged: 30° drum means 90° motor-output travel, nominally 1024 half-steps at 4096/turn; actual gearbox ratio and backlash need calibration. Firmware was not changed.', '不能把 Hall 刚触发的边沿直接当成显示 home。9098 是径向充磁磁铁，圆形外形不能保证磁极方向；将 S 极朝向 +X 的 Hall 感应面，确认响应后再固定在既有槽内。按预定转向找到 Hall 有效窗口中心，并校准到上述机械 home 的偏移、设置落片等待时间；整圈后应回到同一显示状态。20／24／60 齿轮不变：鼓轮每状态 30°、电机输出轴 90°，名义每圈 4096 半步时为 1024 半步／状态；实际减速比和回差仍需标定。本次未修改固件。'),
('All blue parts, all PCB/FFC/magnet/Hall datums, the one-piece base, front cover and exposed side paddles are unchanged. The rear remains open. F beams still insert into D/E mortises; no adhesive at those six joints. Other PCB mounts retain screws, with the existing two-pin RC522 clamp exception. NFC cards retain their centered 2 mm tag cavity and 0.64 mm skins.', '全部蓝色零件、PCB／FFC／磁铁／Hall 安装基准、一体底座、前盖和外露侧拨片不变，后半部仍开放。F 横梁继续插入 D／E 的孔，六个接头不用胶；其他 PCB 保持螺丝固定，RC522 使用既有两桩夹合例外。NFC 卡片保持中置 2 mm tag 腔和两侧 0.64 mm 薄壁。'),
('Use X1 Carbon / 0.4 mm / Generic PLA / textured PEI / 100% normal speed. The uniform A16 profile is retained: 0.16 mm layer, 0.20 mm first layer, 4 walls, 25% gyroid, 220/55°C, 12 mm³/s flow cap. Travel 180 mm/s / 2500 mm/s²; first-layer travel acceleration 500; outer/inner/infill 110/140/140 mm/s, first wall/infill 15/20. The two orange plates remain separate from blue; no printer job was dispatched.', '使用 X1 Carbon／0.4 mm／Generic PLA／纹理 PEI／正常 100% 速度。沿用 A16 均匀速度：层高 0.16、首层 0.20 mm，4 墙、25% gyroid、220／55°C、12 mm³/s。空载 180 mm/s／2500 mm/s²，首层空载加速度 500；外墙／内墙／填充 110／140／140，首层墙／填充 15／20。橙色两盘与蓝色分开打印；未发送打印任务。'),
('The digital review covers native/cloud identity, frozen part preservation, static interference, a scoped forward-fall sweep and sliced output. It does not establish reliable powered homing, multi-leaf motion, printed hole fit, adhesion or magnetic sensing. The owner will perform full unpowered assembly in the laboratory.', '数字检查覆盖本地／云端一致性、已打印零件保护、静态干涉、限定范围的向前翻落路径和切片输出；不代表带电回零、多片运动、打印孔配合、贴床或磁感应已通过。接下来由用户在实验室进行整机无电模拟装配。')]
for zh in (False,True):
 suffix='.zh-CN.md' if zh else '.md';rows=['# Team 17 · R31-A19 · '+('剩余 03–05 盘' if zh else 'Remaining plates 03–05'),'', '[English](README.md)' if zh else '[中文](README.zh-CN.md)','',('整机仍为 5 盘、88 件；此包包含剩余 3 盘、68 件。' if zh else 'The full assembly remains 5 plates / 88 parts; this ZIP contains the remaining 3 plates / 68 parts.'),'',('剩余预计：' if zh else 'Remaining estimate: ')+duration(remaining)+'.', '', '| 盘号 / Plate | 版本 / Revision | 颜色 / Color | 件数 / Parts | 预计 / Estimate | PLA |','|---|---|---|---:|---|---:|']
 for i,(b,r) in enumerate(zip(plates,qa),1):rows.append(f"| {i:02d} | {'A18 原样' if i<=3 else 'A19'} | {b['print_color']} | {len(b['parts'])} | {duration(r['print_seconds'])} | {r['grams']:.2f} g |")
 for note in notes:rows+=['',note[int(zh)]]
 rows+=['','![Home](images/A19-home-front.png)','','[装配编号 / Assembly IDs](ASSEMBLY_IDS'+suffix+') · [PARTS.csv](PARTS.csv)',''];(P/('README'+suffix)).write_text('\n'.join(rows))
 rows=['# A19 '+('装配编号与盘号' if zh else 'Assembly IDs and plates'),'','[English](ASSEMBLY_IDS.md)' if zh else '[中文](ASSEMBLY_IDS.zh-CN.md)','',('01／02 中的 20 件原样保留。36 片叶片的 P 编号仅用于清单，没有在薄片上刻字。' if zh else 'Keep the 20 parts from plates 01/02. The 36 leaf P IDs are manifest IDs, not engraving on the thin leaves.'),'','| ID | Code | Plate | Color | Component |','|---|---|---|---|---|']
 for r in parts:rows.append(f"| {r['id']} | {r.get('assembly_code','')} | {plate[r['id']]:02d} | {r['print_color']} | {r['path']} |")
 (P/('ASSEMBLY_IDS'+suffix)).write_text('\n'.join(rows)+'\n')
with (P/'PARTS.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['part_id','engraving','plate','color','quantity','native_component'])
 for r in parts:w.writerow([r['id'],r.get('assembly_code',''),plate[r['id']],r['print_color'],1,r['path']])
for n in ('assembly-iso','home-front','home-detail','home-side'):shutil.copyfile(E/(n+'.png'),P/'images'/('A19-'+n+'.png'))
name='Team17_R31-A19_12Leaves_GravityHome_Remaining03-05_QTY1set_3Plates_X1C_PLA_04.zip';dest=C/'deliverables'/name
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
 for folder in ('print','projects','stl','images'):
  for f in sorted((P/folder).iterdir()):
   if f.is_file():z.write(f,str(f.relative_to(P)))
 for n in ('README.md','README.zh-CN.md','ASSEMBLY_IDS.md','ASSEMBLY_IDS.zh-CN.md','PARTS.csv'):z.write(P/n,n)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None;assert len([n for n in z.namelist() if n.startswith('print/')])==3;assert len([n for n in z.namelist() if n.startswith('stl/')])==68;assert not any('Plate01_' in n or 'Plate02_' in n for n in z.namelist())
record=dict(path=str(dest.relative_to(C)),sha256=sha(dest),bytes=dest.stat().st_size,plate_count=5,delivered_plate_count=3,part_count=88,delivered_part_count=68,engraved_part_count=37,print_seconds=seconds,remaining_print_seconds=remaining,grams=grams,per_plate_seconds=[r['print_seconds'] for r in qa],colors=['Blue']*3+['Orange']*2,frozen_plates=[1,2],reused_blue_plates=[1,2,3],physical_validation=False,print_job_sent=False)
put(P/'evidence/package.json',record);print(json.dumps(record,indent=2))
