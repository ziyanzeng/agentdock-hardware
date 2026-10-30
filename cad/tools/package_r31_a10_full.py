"""Assemble the A10 laboratory handoff from the reviewed complete-device slices."""
from pathlib import Path
import csv, hashlib, json, math, shutil, zipfile
import xml.etree.ElementTree as ET

CAD = Path(__file__).resolve().parents[1]
OUT = CAD / 'assemblies/R31-simple/manufacturing/A10-full'
PACKAGE = CAD / 'deliverables/Team17_R31-A10_FullAssembly_QTY1set_9Plates_X1C_PLA_04.zip'


def duration(seconds):
    return f'{seconds//3600} h {(seconds%3600)//60:02d} min {seconds%60:02d} s'


def main():
    packing = json.loads((OUT/'evidence/packing.json').read_text())
    qa = json.loads((OUT/'evidence/toolpath-qa.json').read_text())
    assert qa['pass'] and packing['plate_count'] == 9
    fast = {r['code']:r for r in qa['plates'] if r['kind']=='faster'}
    old = {r['code']:r for r in qa['plates'] if r['kind']=='baseline'}
    parts = {p['id']:p for p in packing['parts']}
    assert len(parts)==133 and len(fast)==len(old)==9
    total = sum(r['print_seconds'] for r in fast.values())
    baseline = sum(r['print_seconds'] for r in old.values())
    grams = round(sum(r['grams'] for r in fast.values()),2)
    saved = round(100*(1-total/baseline),2)
    padded_area = sum((p['dimensions_mm'][0]+2*p['padding_mm'])*(p['dimensions_mm'][1]+2*p['padding_mm']) for p in parts.values())
    bed_area = 248*237 - 16*15
    lower_bound = math.ceil(padded_area/bed_area)
    assert lower_bound == 9
    rows=[]; table=[]; all_objects=[]; no_brim=[]
    purposes_en=['Right integral base, control/top beams and guide 1', 'Left integral base, guide 3 and 4 leaves', 'Frame plates, large/motor gears and control beam', 'All 3 NFC cards, guide 2, 15 leaves and small parts', 'Bottom beam, NFC fronts, drums, idlers and 13 leaves', 'Bottom beam, drums, driver pad and 16 leaves', 'Bottom beam, NFC front and 18 leaves', 'Front-right/rear-left covers, reader frame and 2 leaves', 'Front-left/rear-right covers, reader frames and 3 leaves']
    purposes_zh=['右一体底座、控制／顶梁及导轨1','左一体底座、导轨3及4片翻片','支架直板、大／电机齿轮及控制梁','3张NFC卡、导轨2、15片翻片及小件','底梁、NFC前挡、鼓盘、惰轮及13片翻片','底梁、鼓盘、驱动垫及16片翻片','底梁、NFC前挡及18片翻片','右前／左后盖、读卡背板及2片翻片','左前／右后盖、读卡背板及3片翻片']
    for number, plate in enumerate(packing['plates'],1):
        code=plate['code']; result=fast[code]
        assert result['object_count']==len(plate['parts'])
        assert result['support_path_count']==0 and not result['warnings']
        assert result['extrusion_width_bounds_mm'][0][1]>=13.5
        assert result['grams']==old[code]['grams']
        assert hashlib.sha256((CAD/result['file']).read_bytes()).hexdigest()==result['sha256']
        with zipfile.ZipFile(OUT/'print'/(code+'.gcode.3mf')) as z:
            settings=json.loads(z.read('Metadata/project_settings.config'))
            assert settings['print_sequence']=='by layer'
            assert settings['filament_max_volumetric_speed']==['8']
            model=ET.fromstring(z.read('Metadata/model_settings.config'))
            for obj in model.findall('object'):
                metadata={m.attrib['key']:m.attrib['value'] for m in obj.findall('metadata') if 'key' in m.attrib}
                name=metadata['name'];all_objects.append(name)
                if parts[name]['brim_mm']==0:
                    assert metadata['brim_type']=='no_brim' and metadata['brim_width']=='0'
                    no_brim.append(name)
        for placement in plate['parts']:
            part=parts[placement['id']]
            rows.append({'plate':number,'part_id':part['id'],'quantity':1,'component_name':part['name'],'fusion_path':part['path'],
                         'stl':'stl/'+part['id']+'.stl','x_mm':placement['xy_mm'][0],'y_mm':placement['xy_mm'][1],
                         'rotate_90':placement['rotate_90'],'brim_mm':part['brim_mm']})
        table.append({'plate':number,'code':code,'parts':len(plate['parts']),'seconds':result['print_seconds'],'grams':result['grams'],
                      'purpose_en':purposes_en[number-1],'purpose_zh':purposes_zh[number-1]})
    assert sorted(all_objects)==sorted(parts) and len(no_brim)==72
    with (OUT/'parts.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n');writer.writeheader();writer.writerows(rows)
    summary={'revision':'R31-A10','plate_count':9,'part_count':133,'leaf_count':72,'structural_card_drivetrain_count':61,
             'print_seconds':total,'baseline_seconds':baseline,'time_reduction_percent':saved,'grams':grams,'plates':table,
             'packing_lower_bound_under_selected_rectangular_clearance_policy':lower_bound,
             'reserved_area_mm2':padded_area,'usable_area_per_plate_mm2':bed_area,
             'all_133_unique_objects_in_sliced_files':True,'all_72_leaf_brim_overrides_verified':True,
             'front_purge_strip_clear':True,'actual_extrusion_min_y_mm':min(r['extrusion_width_bounds_mm'][0][1] for r in fast.values()),
             'support_path_count':0,'warning_count':0,'physical_validation':False,'print_job_sent':False}
    (OUT/'evidence/final-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    images=OUT/'guide-images';images.mkdir(exist_ok=True)
    for row in table:
        shutil.copyfile(OUT/'images'/(row['code']+'-faster-plate_1.png'),images/f"Plate{row['plate']:02d}.png")
    for name in ('assembly-iso.png','nfc-pocket.png'):
        shutil.copyfile(CAD/'assemblies/R31-simple/evidence/A10'/name,images/name)
    for zh in (False,True):
        title='# Team 17 · R31 A10 整机打印与模拟装配' if zh else '# Team 17 · R31 A10 complete-device printing and dry assembly'
        link='[English](README.md)' if zh else '[中文](README.zh-CN.md)'
        intro=(f'整套共 **9 盘、133 件，每盘打印一次**：72 片翻片和 61 件结构／卡片／传动件。预计合计 **{duration(total)}、{grams:.2f} g**；同排版旧速度为 {duration(baseline)}，缩短 **{saved:.1f}%**。建议准备至少 1.1 kg PLA；一卷完整 1 kg 不够整套。用时未包含盘间人工换盘与额外等待。'
               if zh else f'Print **each of the 9 plates once** for one complete set of **133 parts**: 72 leaves plus 61 structural/card/drivetrain pieces. Estimated total **{duration(total)}, {grams:.2f} g**; the same layout with the old speeds takes {duration(baseline)}, a **{saved:.1f}%** reduction. Have at least 1.1 kg PLA available; a full 1 kg spool is insufficient for the complete set. Manual plate changes and additional waiting are not included.')
        use=('在 Bambu Studio 打开 `projects/` 中的逐盘 `.3mf`，已带打印方向、排版及提速设置。`print/` 是对应的已切片 `.gcode.3mf`，供实验室确认机器配置后使用；`stl/` 为逐件模型，`parts.csv` 对应 Bambu 对象编号和 Fusion 组件。不要把 projects 和 print 当成两套重复打印。全部保持 100% 比例、原位置及“逐层”；不要自动重排或切换逐对象打印。'
             if zh else 'Open the individual `.3mf` files in `projects/` in Bambu Studio: orientations, placement and faster settings are embedded. `print/` contains the corresponding sliced `.gcode.3mf` for the matching laboratory machine; `stl/` provides individual parts, and `parts.csv` maps Bambu object IDs to Fusion components. Projects and print files are two formats of the same set, not two sets to print. Keep 100% scale, existing positions and by-layer printing; do not auto-arrange or change to by-object printing.')
        config=('配置：**X1 Carbon、0.4 mm 喷嘴、Generic PLA、纹理 PEI 板**；喷嘴 220°C、热床 55°C，层高 0.16 mm／首层 0.20 mm，4 道墙、25% 填充、上下各 5 层。打印机用 Normal 100% 速度。长条薄翻片平放、无 brim；其余件外 brim 3 mm。自动支撑开启用于检查，最终 9 盘实际支撑路径均为零。待板冷却后取件，薄翻片沿板面轻取，避免扭折铰链。实验室若用不同热床板／喷嘴，应从项目文件选择实际配置后重新切片。'
                if zh else 'Profile: **X1 Carbon, 0.4 mm nozzle, Generic PLA, Textured PEI plate**; nozzle 220°C, bed 55°C, 0.16 mm layers/0.20 mm first layer, four walls, 25% infill, five top and bottom layers. Use Normal 100% printer speed. Broad thin leaves lie flat without brims; other objects have 3 mm outer brims. Automatic support is enabled as a check, but all nine final slices contain zero support paths. Let the plate cool before removal; lift thin leaves gently without twisting their hinges. If the laboratory uses another plate/nozzle, select that actual configuration in the project and reslice.')
        speed=('空走 300→400 mm/s，内壁／内部实心填充 60→100，稀疏填充 80→120；一般加速度 2000→4000、内壁 3000、空走 5000→7000 mm/s²。保留外壁 40、顶面 35、首层 20／填充30、桥接25 mm/s，外壁加速度1000；保留冷却和悬垂减速，耗材流量上限仍为 **8 mm³/s**。实际挤出速度受流量和冷却约束，不用 Sport／Ludicrous 倍速。该配置以保护外观和配合为目的；成形效果仍以实验室实物为准。'
               if zh else 'Travel changes 300→400 mm/s, inner walls/internal solid infill 60→100, sparse infill 80→120; default acceleration 2000→4000, inner walls 3000, travel 5000→7000 mm/s². Preserve outer walls 40, top 35, first layer 20/infill30, bridges25 mm/s, outer acceleration1000; cooling/overhang slowdown and the **8 mm³/s** filament flow limit remain. Actual extrusion speeds are flow/cooling limited. Do not add Sport/Ludicrous multipliers. These choices protect surfaces and fits; physical print quality remains to be observed in the laboratory.')
        packing_note=('排版保留前沿校准区、切刀禁区及 brim／零件间距。400 组确定性排版尝试得到 9 盘；按本次方向与矩形留边策略，所需面积 472,531 mm²，而 8 盘可用面积只有 468,288 mm²，因此本策略下 9 盘已达下限；不声称任意形状嵌套的全局最优。'
                      if zh else 'Packing reserves the front calibration strip, cutter exclusion and brim/object gaps. Four hundred deterministic trials produced nine plates. Under these orientations and rectangular clearances, required area is 472,531 mm² versus 468,288 mm² on eight beds, so nine reaches the lower bound for this policy; this is not a claim of global optimality under arbitrary shape nesting.')
        lines=[title,'',link,'',intro,'',use,'',config,'',speed,'',packing_note,'',
               '| 盘号（各1次） | 用途 | 件数 | 预计用时 | PLA | 项目 |' if zh else '| Plate (once each) | Contents | Parts | Estimated time | PLA | Project |',
               '|---|---|---:|---:|---:|---|']
        for row in table:
            lines.append(f"| {row['plate']:02d} | {row['purpose_zh' if zh else 'purpose_en']} | {row['parts']} | {duration(row['seconds'])} | {row['grams']:.2f} g | [{row['code']}](projects/{row['code']}.3mf) |")
        lines += ['', '建议先打 01、02 得到底座，随后 03 的支架与齿轮、04 的 NFC 卡／导轨；其余盘可按实验室时间安排。单台 X1C 需要 9 次打印；多台相同配置机器可并行。' if zh else 'Print 01/02 first for the base, then 03 for frame/gears and 04 for NFC cards/guide; schedule the remaining plates around laboratory availability. One X1C requires nine runs; identical machines can run plates concurrently.', '',
                  '模拟装配顺序：' if zh else 'Dry assembly sequence:', '',
                  '1. 两个一体底座放在平面上，短凸点对合；先干装检查中缝和翘曲，确认后再粘。' if zh else '1. Put both integral base halves on a flat surface and engage the short locators; dry-fit and inspect the seam/warpage before bonding.',
                  '2. 按组件编号安装控制横梁、翻页竖板／直柱和底梁。暂不安装 PCB、电子元件、线束，顶盖最后放上。' if zh else '2. Use component IDs to position the control beams, flip plates/columns and bottom beams. Omit PCBs, electronics and harnesses; fit covers last.',
                  '3. 先装 NFC 导轨并试插三张卡，再粘前挡板；圆坑朝读卡器一侧。本轮不需要贴 NFC。' if zh else '3. Fit NFC guides and trial-insert all three cards before bonding the front retainers. Face the circular pockets toward the reader; stickers are unnecessary for this assembly.',
                  '4. 有实物轴和轴承时，再装鼓盘、齿轮、72片翻片及顶梁，并手动检查转动；没有轴／轴承时只能静态摆位，打印件本身不能代替这些五金。胶不要进入轴承转动圈、翻片铰链和活动间隙。' if zh else '4. With actual shafts and bearings, install drums, gears, 72 leaves and top beams, then turn by hand. Without shafts/bearings, only static placement is possible; printed parts do not replace that hardware. Keep glue out of bearing rotating races, leaf hinges and moving clearances.',
                  '5. 最后放四块平盖，检查盖板落座、抽卡和整体结构。先保持可拆，发现问题记录组件编号、照片及间隙尺寸。键帽仍留待后续，不包含在133件中。' if zh else '5. Fit the four flat covers last and inspect seating, card removal and overall structure. Keep the assembly removable initially; record part IDs, photos and gap measurements for issues. Keycaps remain deferred and are not part of these 133 pieces.', '',
                  'A10 的三张卡均为 32×60×3 mm，圆坑 Ø26×2 mm，底厚1 mm；凹面朝上打印。卡片外廓、四键齐平高度、左右一体底座和 PCB／FFC 接口保持。A10 已在本地及私有 Fusion 保存并重开核对。' if zh else 'All three A10 cards are 32×60×3 mm with Ø26×2 mm recesses and 1 mm floors, printed pocket-up. Card envelopes, four-button level, integral base halves and PCB/FFC interfaces are preserved. A10 is saved locally and in private Fusion and was reopened for comparison.', '',
                  'P07 小样已按用户要求撤回，整机模拟装配取代小样步骤。本包没有远程发送打印任务；用时、耗料和无支撑是切片结果，未宣称实物装配或整机功能通过。' if zh else 'P07 samples are withdrawn at the owner’s request; full-device dry assembly replaces that step. No remote print job was sent. Time/material/support figures are slicer results, not physical assembly or full-device functional acceptance.', '',
                  '![A10 assembly](guide-images/assembly-iso.png)', '', '![2 mm NFC pocket](guide-images/nfc-pocket.png)']
        for row in table:lines += ['',f"![Plate {row['plate']:02d}](guide-images/Plate{row['plate']:02d}.png)"]
        (OUT/('README.zh-CN.md' if zh else 'README.md')).write_text('\n'.join(lines)+'\n')
    files=[OUT/'README.md',OUT/'README.zh-CN.md',OUT/'parts.csv']
    for folder in ('projects','print','stl','guide-images'):files.extend(sorted((OUT/folder).glob('*')))
    with zipfile.ZipFile(PACKAGE,'w',zipfile.ZIP_DEFLATED) as z:
        for path in files:z.write(path,str(path.relative_to(OUT)))
    with zipfile.ZipFile(PACKAGE) as z:
        assert z.testzip() is None and len(z.namelist())==len(files)
        for path in files:assert z.read(str(path.relative_to(OUT)))==path.read_bytes()
    record={'package':str(PACKAGE.relative_to(CAD)),'sha256':hashlib.sha256(PACKAGE.read_bytes()).hexdigest(),
            'bytes':PACKAGE.stat().st_size,'file_count':len(files),'files':{str(f.relative_to(OUT)):hashlib.sha256(f.read_bytes()).hexdigest() for f in files}}
    (OUT/'evidence/package.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps({'summary':summary,'package':{k:v for k,v in record.items() if k!='files'}},indent=2))


if __name__=='__main__':main()
