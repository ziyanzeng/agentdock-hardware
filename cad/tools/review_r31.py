"""Turn the native A43 survey into an explicit, per-body simplification ledger."""
from collections import Counter
from pathlib import Path
import hashlib
import json

CAD = Path(__file__).resolve().parents[1]
OUT = CAD/'assemblies/R31-simple'
SOURCE = OUT/'evidence/A43-audit/native-geometry.json'

# The decision is engineering judgement; face counts never decide usefulness.
POLICY = {
    'M30-F01': ('redesign', 'Flat cover panels with accessible lap glue seams; retain independent front/rear service and three-wall support.', '平盖板与可接近搭接胶面；保留前后盖独立维护、后盖三面承力。', 'Largest flat face on bed; holes vertical.', '最大平面贴床、通孔竖直。', 'Seam flushness, clip force, access to panel harnesses.', '接缝齐平、卡扣力、面板线束拆卸。'),
    'M30-F02': ('redesign', 'Remove dovetails, retired selector seats and unnecessary pockets; plain shell floor/walls and short rectangular glue laps.', '删除燕尾、旧按钮定位座和多余凹腔；保留规则底板、直壁、短矩形搭接胶面。', 'Floor on bed; no roof over wiring/fastener cavities.', '底面贴床，不在线束和紧固腔上形成封闭顶面。', 'Warping, glue joint strength, retained PCB/MIC datums.', '翘曲、胶缝强度、PCB和麦克风基准。'),
    'M30-F04': ('remove', 'Remove the complete printed push-push train and tall supports; use one TL2201EEYA on each panel PCB.', '完整删除打印锁止传动和高支架；每块面板PCB采用一颗TL2201EEYA。', 'No successor print for cams, springs, keepers or detector bridges.', '凸轮、弹簧、挡片和检测桥均不再打印。', 'New switch/cap travel, solder-joint load and panel stiffness.', '新按钮及帽行程、焊点载荷、面板刚度。'),
    'M30-F05': ('replace', '32x60x3 card; straight open guide and bottom stop. Remove latch, release and pins. Flat bonded front retainer if needed.', '32×60×3卡；直线开放导向及底挡。删除锁钩、释放件、小销；必要时用平直胶接前限位片。', 'Guide back flat, channel open upwards; card pocket upwards.', '槽背贴床、槽口朝上；卡片凹位朝上。', '3 mm card clearance, bottom repeatability, tag-to-antenna alignment.', '3 mm卡厚配合、落底重复性、标签与天线对准。'),
    'M30-F07': ('redesign', 'Replace integrated tall irregular frame/ledge with two flat side plates, simple base and flat ledge where this removes inaccessible support. Delete four-key base interface.', '将高大异形整体框架/承台改为两块平侧板、简单底板和平承台，以消除难清支撑；删除四键底座配合。', 'Side plates flat, bearing bores vertical; other plates flat.', '侧板平放、轴承孔竖直；其余平板贴床。', 'Shaft coaxiality, module stiffness, motor/Hall alignment and removable shaft access.', '轴系同轴、模块刚度、电机/Hall对准、轴系可拆。'),
    'M30-F09': ('simplify', 'Keep front-wall acoustic datum and seal; retain only one flat keeper and necessary metal fasteners.', '保留前壁声学基准与密封，仅保留一块平压片及必要金属紧固件。', 'Keeper broad face on bed; open tool access.', '压片大面贴床、工具通道开放。', 'PCB preload, gasket compression, sound path and FFC access.', 'PCB预紧、密封压缩、声道、FFC操作空间。'),
    'M30-F10': ('remove', 'Remove old REC cap, guide, remote tactile and adjustable stops; fourth latching panel switch replaces them.', '删除旧REC帽、导向、远置瞬时开关和可调止挡，由第四块自锁面板替代。', 'No replacement printed linkage.', '不再打印替代传动。', 'Actual capture feedback, manual restart and power-up inhibit.', '实际采集反馈、手动重启、开机抑制。'),
    'M30-F11': ('simplify', 'Review carrier/base double retention; use simple edge stops and the minimum accessible removable restraint.', '审查载板与底座双层固定；采用简单挡边和最少的可接近可拆保持件。', 'Broad carrier face on bed, no undercut slots.', '载板大面贴床，不用倒扣槽。', 'Actual board dimensions, connector access and retention.', '实际板尺寸、插头操作、保持力。'),
    'M30-F12': ('replace', 'Remove sideways dovetails; locate reader against flat NFC back with simple stops and removable restraint.', '删除横向燕尾；读卡板贴平直NFC背板定位，采用简单止挡和可拆保持。', 'Flat rear support; keep antenna area free of metal.', '平直背撑；天线区避开金属。', 'Actual antenna centre, board edges, mated plug and RF tests.', '实际天线中心、板边、配对插头、RF测试。'),
    'M30-F15': ('simplify', 'Retain sensor location; replace recessed multi-level holding geometry with open planar support and a flat keeper.', '保留感应位置；用开放平面支承和平压片替换深埋多层固定几何。', 'Keeper flat; sensing datum must not require support cleanup.', '压片平放，感应基准面不能依赖清理支撑。', 'Magnetic gap, lead forming, nut/tool access and retention.', '磁隙、引脚成形、螺母/工具空间、保持力。'),
    'M30-F16': ('retain_review', 'Keep already-flat top bridge and necessary leaf-contact function; remove redundant clamping layers only after motion check.', '保留已平直的顶桥及必要翻片接触功能；运动核验后再删冗余夹层。', 'Flat face down; tongue orientation follows layer strength.', '大面贴床，接触舌方向考虑层间强度。', 'Leaf release, bridge stiffness and tool access.', '翻片释放、顶桥刚度、工具空间。'),
    'M30-F18': ('simplify', 'Keep removable bearing access; use simple flat bearing caps and ordinary metal hardware.', '保留可拆轴承入口；采用简单平轴承压盖和普通金属紧固件。', 'Caps flat; bearing seat without support scars.', '压盖平放，轴承配合面无支撑痕。', 'Bearing fit, preload, endplay and clamp torque.', '轴承配合、预紧、轴向间隙、夹紧扭矩。'),
    'M30-F19': ('retain_review', 'Keep functional gears/drum/shaft train; inspect hubs and spacers for unnecessary bosses/fasteners. Never merge rotating parts.', '保留功能齿轮、转鼓、轴系；审查轮毂/隔套的多余凸台和紧固，不合并相对运动件。', 'Gear axis vertical; open bores, simple flat spacers.', '齿轮轴竖直；通孔开放，隔套规则。', 'Gear fit, shaft clamp, friction and complete rotation.', '齿轮配合、轴夹紧、摩擦、完整旋转。'),
    'M30-F20': ('simplify', 'Preserve positive magnet retention and pole orientation; review curved cap for flat accessible equivalent.', '保留磁铁可靠保持及磁极方向；审查曲面压盖能否改为可接近的平片。', 'Cap flat if redesigned; magnet pocket open upwards.', '改版压盖平放，磁铁坑朝上。', 'Magnet polarity, adhesive cure, rotating clearance.', '磁极、胶固化、旋转净空。'),
    'M30-F21': ('retain_review', 'Preserve 82x30 leaves; thin hinge features are functional and require separate print/motion validation.', '保留82×30翻片；薄铰接特征有功能必要性，需独立打印/运动验证。', 'Broad face flat; inspect hinge overhangs in slicer.', '大面贴床，切片检查铰接悬垂。', 'Hinge clearance, gravity release and repeated cycles.', '铰接间隙、重力释放、重复循环。'),
}


def kind(row):
    p, f = row['path'], row['family']
    if f in ('M30-F14', 'M30-F22') or p.startswith('AD-EC-'):
        return 'electrical_reference'
    if f == 'M30-F13' or 'KEYED_RESIN' in p or 'MIC_EDGE_PAD' in p or 'GASKET' in p:
        return 'soft_material_reference'
    if '_WIRE_' in p:
        return 'space_reference'
    if any(x in p for x in ('_SCREW_', '_NUT_', '_BEARING_', '_WASHER_', '_M3x', '_M3_', '_STOP_M3', '_STOP_NUT', '_mount_nut')):
        return 'metal_hardware_reference'
    if '_EC_' in p or '_ELECTRONICS' in p or '_REC_REMOTE_' in p or '_DRIVER_S' in p or '_READER_PCB_' in p or '_9098_' in p:
        return 'electrical_reference' if '_9098_' not in p else 'magnet_reference'
    if f == 'M30-F17' or f == 'M30-F15' and 'HALL_KEEPER' not in p:
        return 'electrical_reference'
    if '_D_SHAFT_' in p or '_SLEEVE_' in p:
        return 'fabrication_method_open'
    if f in POLICY:
        return 'printed_candidate'
    raise ValueError('Unclassified body: '+p)


def orientations(row):
    results = []
    for axis in range(3):
        for sign in (1, -1):
            b = row['bounds_mm']
            floor = b['min'][axis] if sign == 1 else -b['max'][axis]
            contact, downward = 0.0, 0.0
            for plane in row.get('planes', []):
                normal = sign*plane['outward_normal'][axis]
                low = plane['min_mm'][axis] if sign == 1 else -plane['max_mm'][axis]
                high = plane['max_mm'][axis] if sign == 1 else -plane['min_mm'][axis]
                if normal < -0.7071:
                    if high-floor < 0.05:
                        contact += plane['area_mm2']
                    elif low-floor > 0.2:
                        downward += plane['area_mm2']
            results.append({'up': ('+' if sign > 0 else '-')+'XYZ'[axis],
                            'planar_bed_contact_mm2': round(contact, 2),
                            'elevated_downward_plane_area_mm2': round(downward, 2)})
    return results


def main():
    source = json.loads(SOURCE.read_text())
    records = []
    for index, row in enumerate(source['bodies'], 1):
        classification = kind(row)
        result = {k: row[k] for k in ('path', 'name', 'family', 'faces', 'edges', 'bounds_mm')}
        result.update(id=f'R31-B{index:04}', classification=classification)
        if classification == 'printed_candidate':
            p = POLICY[row['family']]
            result.update(decision=p[0], decision_en=p[1], decision_zh=p[2],
                          orientation_en=p[3], orientation_zh=p[4],
                          fit_and_assembly_gate_en=p[5], fit_and_assembly_gate_zh=p[6],
                          orientation_screen=orientations(row), native_surface_types=row['surface_types'],
                          support_accepted=False, assembly_accepted=False)
        else:
            result['decision'] = ('retire_with_old_control' if row['family'] in ('M30-F04', 'M30-F10')
                                  else 'interface_review_not_a_print')
        records.append(result)
    counts = Counter(r['classification'] for r in records)
    printed = [r for r in records if r['classification'] == 'printed_candidate']
    report = {'source': source['source'], 'source_sha256': source['source_sha256'],
              'survey_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
              'covered_bodies': len(records), 'classification_counts': dict(counts),
              'printed_candidate_decisions': dict(Counter(r['decision'] for r in printed)),
              'coverage_complete_for_saved_native': len(records) == source['body_count'],
              'physical_pass': False, 'whole_design_complete': False,
              'limitations': ['A body is not always a separate manufactured part.',
                  'Unplaced legacy pins/fasteners are absent from this native inventory.',
                  'Six-axis planar screening ignores curved overhangs, bridging and support occlusion; it cannot certify a print direction.',
                  'No fit tolerance is accepted from nominal CAD; changed interfaces require P06 and later full-module trials.'],
              'bodies': records}
    (OUT/'evidence/part-review.json').write_text(json.dumps(report, indent=2, ensure_ascii=False)+'\n')
    for zh in (False, True):
        suffix = '.zh-CN' if zh else ''
        lines = ['# '+('R31 逐件结构简化审查' if zh else 'R31 per-body simplification review'), '',
                 ('A43 原生文件逐件覆盖；下表只列打印候选。电子器件、金属件、软材料与空间参考另在 JSON 中逐项分类。所有决定尚待实施和验证。' if zh else
                  'Every A43 native body is classified. This table lists printable candidates; electrical, metal, soft-material and space references remain individually recorded in JSON. Decisions await implementation and verification.'), '',
                 f"Source SHA-256: `{source['source_sha256']}`. {len(records)} bodies; {len(printed)} printable candidate bodies.", '',
                 '[Machine-readable ledger](evidence/part-review.json) · [Native survey](evidence/A43-audit/native-geometry.json)', '',
                 ('六向平面面积仅用于筛查；曲面悬垂、桥接、支撑是否可拆仍需切片与实物。不能用面数宣称复杂度已解决。原生模型未放置的旧小销/紧固件不计入此表，随旧按钮机构一并淘汰。' if zh else
                  'Six-axis plane areas are screening only; curved overhangs, bridges and support access still require slicing and physical trials. Face count is not a complexity pass. Unplaced legacy pins/fasteners are excluded from the count and retire with the old button mechanism.'), '',
                 '| ID | Component / body | Faces | Decision | Print approach | Fit / assembly gate |',
                 '|---|---|---:|---|---|---|']
        for r in printed:
            lang = 'zh' if zh else 'en'
            lines.append(f"| {r['id']} | `{r['path']}` / {r['name']} | {r['faces']} | {r['decision_'+lang]} | {r['orientation_'+lang]} | {r['fit_and_assembly_gate_'+lang]} |")
        (OUT/('PART_REVIEW'+suffix+'.md')).write_text('\n'.join(lines)+'\n')
    print(json.dumps({k: v for k, v in report.items() if k != 'bodies'}, indent=2))


if __name__ == '__main__':
    main()
