"""Package labeled A11 parts, the nine refreshed slices, and the assembly key."""
from pathlib import Path
import csv,hashlib,json,shutil,zipfile
import xml.etree.ElementTree as ET
from package_r31_a10_full import duration

CAD=Path(__file__).resolve().parents[1]
BASE=CAD/'assemblies/R31-simple/manufacturing/A10-full'
OUT=CAD/'assemblies/R31-simple/manufacturing/A11-labeled'
PACKAGE=CAD/'deliverables/Team17_R31-A11_Labeled_FullAssembly_QTY1set_9Plates_X1C_PLA_04.zip'


def main():
    packing=json.loads((OUT/'evidence/packing.json').read_text())
    qa=json.loads((OUT/'evidence/toolpath-qa.json').read_text());assert qa['pass']
    labels=json.loads((CAD/'assemblies/R31-simple/evidence/A11/labels.json').read_text())['labels']
    parts={p['id']:p for p in packing['parts']};fast={r['code']:r for r in qa['plates']}
    assert len(parts)==133 and len(labels)==46 and len(fast)==9
    previous=json.loads((BASE/'evidence/final-summary.json').read_text())
    rows=[];table=[];all_objects=[];no_brim=[];plate_by_id={}
    images=OUT/'guide-images';images.mkdir(exist_ok=True)
    for i,plate in enumerate(packing['plates'],1):
        code=plate['code'];result=fast[code]
        assert result['object_count']==len(plate['parts']) and result['support_path_count']==0 and not result['warnings']
        assert hashlib.sha256((CAD/result['file']).read_bytes()).hexdigest()==result['sha256']
        with zipfile.ZipFile(OUT/'print'/(code+'.gcode.3mf')) as z:
            settings=json.loads(z.read('Metadata/project_settings.config'))
            assert settings['print_sequence']=='by layer' and settings['filament_max_volumetric_speed']==['8']
            for obj in ET.fromstring(z.read('Metadata/model_settings.config')).findall('object'):
                meta={m.attrib['key']:m.attrib['value'] for m in obj.findall('metadata') if 'key' in m.attrib}
                name=meta['name'];all_objects.append(name)
                if parts[name]['brim_mm']==0:
                    assert meta['brim_type']=='no_brim' and meta['brim_width']=='0';no_brim.append(name)
        for placement in plate['parts']:
            p=parts[placement['id']];plate_by_id[p['id']]=i
            rows.append({'assembly_code':p['assembly_code'],'plate':i,'part_id':p['id'],'quantity':1,
                         'description_en':p.get('description_en',p['name']),'description_zh':p.get('description_zh',''),
                         'component_name':p['name'],'fusion_path':p['path'],'stl':'stl/'+p['id']+'.stl'})
        table.append(dict(previous['plates'][i-1],code=code,seconds=result['print_seconds'],grams=result['grams']))
        shutil.copyfile(OUT/'images'/(code+'-faster-plate_1.png'),images/f'Plate{i:02d}.png')
    assert sorted(all_objects)==sorted(parts) and len(no_brim)==72
    total=sum(r['print_seconds'] for r in fast.values());grams=round(sum(r['grams'] for r in fast.values()),2)
    summary={k:v for k,v in previous.items() if k not in ('baseline_seconds','time_reduction_percent')}
    summary.update(revision='R31-A11',print_seconds=total,grams=grams,plates=table,engraved_part_count=46,
                   previous_A10_seconds=previous['print_seconds'],label_time_delta_seconds=total-previous['print_seconds'],
                   actual_extrusion_min_y_mm=min(r['extrusion_width_bounds_mm'][0][1] for r in fast.values()))
    (OUT/'evidence/final-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    with (OUT/'parts.csv').open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n');writer.writeheader();writer.writerows(rows)
    shutil.copyfile(CAD/'assemblies/R31-simple/evidence/A11/assembly-iso.png',images/'assembly-iso.png')
    shutil.copyfile(CAD/'assemblies/R31-simple/evidence/A10/nfc-pocket.png',images/'nfc-pocket.png')
    for r in labels:shutil.copyfile(CAD/'assemblies/R31-simple/evidence/A11/labels'/(r['code']+'.png'),images/(r['code']+'.png'))
    for zh in (False,True):
        suffix='.zh-CN.md' if zh else '.md'
        lines=(BASE/('README'+suffix)).read_text().replace('A10','A11').splitlines()
        for n,line in enumerate(lines):
            if line.startswith(('整套共','Print **each')):
                lines[n]=(f'整套共 **9 盘、133 件，每盘打印一次**，其中 **46 个大件带 0.4 mm 深的字母－数字凹字**。预计合计 **{duration(total)}、{grams:.2f} g**；准备至少 1.1 kg Generic PLA。编号版取代 A10 打印包；不要重复打印旧包。' if zh else f'Print **each of the 9 plates once** for **133 pieces**, including **46 major parts with 0.4 mm recessed alphanumeric IDs**. Estimated total **{duration(total)}, {grams:.2f} g**; have at least 1.1 kg Generic PLA. This labeled set replaces the A10 print package; do not print both.')
            if line.startswith('| ') and len(line.split('|'))>2 and line.split('|')[1].strip().isdigit():
                r=table[int(line.split('|')[1])-1]
                lines[n]=f"| {r['plate']:02d} | {r['purpose_zh' if zh else 'purpose_en']} | {r['parts']} | {duration(r['seconds'])} | {r['grams']:.2f} g | [{r['code']}](projects/{r['code']}.3mf) |"
        lines[4:4]=[('[装配编号对照表](ASSEMBLY_IDS.zh-CN.md)：按字母找零件类别，三组槽位按 1／2／3 对齐。' if zh else '[Assembly ID key](ASSEMBLY_IDS.md): letters identify part families; slot components use suffixes 1/2/3.'),'']
        (OUT/('README'+suffix)).write_text('\n'.join(lines)+'\n',encoding='utf-8')
        guide=['# A11 装配编号对照表' if zh else '# A11 assembly ID key','',
               '[English](ASSEMBLY_IDS.md) · [打印说明](README.zh-CN.md)' if zh else '[中文](ASSEMBLY_IDS.zh-CN.md) · [Print instructions](README.md)','',
               '面对设备正面，从左到右为槽位 1／2／3。同一槽位的 D、E、F、G、H、J、K、L、M、N、P、T 均用相同数字。A、B、C 的数字按下表；R-1 是唯一麦克风固定片。跳过 I、O，避免和数字混淆。' if zh else 'Facing the device front, slots 1/2/3 run left to right. D/E/F/G/H/J/K/L/M/N/P/T share the slot suffix. A/B/C numbers follow the table; R-1 is the single microphone keeper. I and O are omitted to avoid confusion with digits.','',
               '46 个大件直接刻凹字，深 0.4 mm、字高约 3.93–4.63 mm。编号不凸出零件表面，外廓及定位几何保持；卡片圆坑仍深 2 mm。72 片薄翻片和 15 个较小传动件不刻字，通过 parts.csv 与打印盘对象号识别。' if zh else 'The 46 major pieces carry 0.4 mm recessed IDs, approximately 3.93–4.63 mm high. The marks do not protrude; outer envelopes and locating geometry remain unchanged. Card pockets remain 2 mm deep. The 72 thin leaves and 15 smaller drivetrain pieces retain their part IDs in parts.csv and the plate object lists without engraving.','',
               '| 实体编号 | 零件／位置 | 打印盘 | 文件对象号 |' if zh else '| Physical ID | Part / location | Plate | File object ID |','|---|---|---:|---|']
        for r in sorted(labels,key=lambda r:r['code']):
            guide.append(f"| {r['code']} | {r['description_zh' if zh else 'description_en']} | {plate_by_id[r['id']]:02d} | {r['id']} |")
        guide += ['', '装配顺序：先对合 A-1／A-2；装 C 控制横梁以及 D／E 竖件、F 底梁；H 导轨配 K 卡试插后再装 J 前挡。L 为读卡器背板，M 为驱动板垫，N／P 配对，R 固定麦克风板。传动装好再放 G 顶梁，B 盖板最后落座。此次不装 PCB／元件；没有轴承和轴时先做静态摆位。编号所在的凹字区不要填胶。' if zh else 'Assembly order: mate A-1/A-2; fit C control beams, D/E upright members and F bottom beams. Trial-fit K cards in H guides before adding J front retainers. L backs the readers, M supports drivers, N/P pair together, and R retains the microphone board. Fit G top beams after the drivetrain; B covers go on last. Omit PCBs/electronics for this dry assembly; without shafts/bearings, use static placement. Keep glue out of the ID recesses.','',
                  '编号示例（原生 CAD 实体局部视图）：' if zh else 'ID examples (native CAD close-ups):','']
        for code in ('A-1','B-1','C-1','D-1','E-1','F-1','G-1','H-1','J-1','K-1','L-1','M-1','N-1','P-1','R-1','T-1'):
            guide += [f'![{code}](guide-images/{code}.png)','']
        (OUT/('ASSEMBLY_IDS'+suffix)).write_text('\n'.join(guide).rstrip()+'\n',encoding='utf-8')
    files=[OUT/n for n in ('README.md','README.zh-CN.md','ASSEMBLY_IDS.md','ASSEMBLY_IDS.zh-CN.md','parts.csv')]
    for folder in ('projects','print','stl','guide-images'):files.extend(sorted((OUT/folder).glob('*')))
    with zipfile.ZipFile(PACKAGE,'w',zipfile.ZIP_DEFLATED) as z:
        for path in files:z.write(path,str(path.relative_to(OUT)))
    with zipfile.ZipFile(PACKAGE) as z:
        assert z.testzip() is None
        for path in files:assert z.read(str(path.relative_to(OUT)))==path.read_bytes()
    record={'package':str(PACKAGE.relative_to(CAD)),'sha256':hashlib.sha256(PACKAGE.read_bytes()).hexdigest(),
            'bytes':PACKAGE.stat().st_size,'file_count':len(files),'files':{str(f.relative_to(OUT)):hashlib.sha256(f.read_bytes()).hexdigest() for f in files}}
    (OUT/'evidence/package.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps({k:v for k,v in record.items() if k!='files'},indent=2));print(total,grams)


if __name__=='__main__':main()
