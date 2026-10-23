"""Build assembly BOMs keyed by printed references without changing frozen inputs."""
import argparse
import csv
import hashlib
import io
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools/prototype2'))
from sexp import parse, field, fields

VERSIONS = {
    'v0.1.0': [('main', 'pcb/agentslot_g431'), *[(f'probe{i}', 'pcb/hall_probe') for i in range(1, 4)]],
    'v0.2.0': [(n, f'pcb/prototype2/{n}/{n}') for n in ['mainboard', 'voice-a', 'voice-c', 'mic-a']],
}
HEADERS = ['PCB reference / 丝印', 'Board / 板名', 'Qty / 数量', 'Assembly / 装配',
           'Mount / 安装', 'CAD value / 规格', 'Exact MPN / 型号', 'KiCad footprint / 封装',
           'Procurement / 获取状态', 'X mm', 'Y mm', 'Notes / 说明', 'Part source', 'Datasheet']
KEYS = ['ref', 'board', 'quantity', 'assembly', 'mount', 'value', 'mpn', 'footprint',
        'procurement', 'x_mm', 'y_mm', 'notes', 'source_url', 'datasheet_url']


def read(path):
    return json.loads((ROOT / path).read_text())


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def props(node):
    return {str(p[1]): str(p[2]) for p in fields(node, 'property')}


def natural(ref):
    return (re.sub(r'\d+', '', ref), int(re.search(r'\d+', ref)[0]))


def mount_type(fp):
    # Thermal vias and a microphone sound hole do not make an SMD part a THT part.
    attr = field(fp, 'attr') or []
    if 'smd' in attr:
        return 'SMD / 贴片'
    if 'through_hole' in attr:
        return 'THT / 通孔'
    pads = {str(p[2]) for p in fields(fp, 'pad')}
    return 'SMD / 贴片' if 'smd' in pads else 'PCB feature / 板上结构'


def expected_package(mpn):
    """Independent package-family checks; not a replacement for dimensional review."""
    if mpn.startswith('RC0805'):
        return 'SMD', ['R_0805_2012Metric']
    if mpn.startswith('C0805') or mpn.startswith(('GRM21',)):
        return 'SMD', ['C_0805_2012Metric']
    if mpn.startswith('GRM31'):
        return 'SMD', ['C_1206_3216Metric']
    if mpn.startswith('GRM32'):
        return 'SMD', ['C_1210_3225Metric']
    if re.fullmatch(r'61300[23568]11121', mpn):
        n = int(mpn[5])
        return 'THT', [f'PinHeader_1x{n:02}_P2.54mm_Vertical', 'WR_PHD_' + mpn]
    known = {
        'STM32G431RBT6': ('SMD', ['LQFP-64_10x10mm_P0.5mm']),
        'DRV5023AJELPGMQ1': ('THT', ['TO-92_Inline']),
        'USB4085-GF-A': ('THT', ['USB_C_Receptacle_GCT_USB4085', 'USB4085_Prototype1_Preserved']),
        'TL1105AF100Q': ('THT', ['SW_PUSH_6mm_H5mm']),
        'LTST-C170KGKT': ('SMD', ['LED_0805_2012Metric']),
        'EEE-FK1A221P': ('SMD', ['C_Elec_8x6.2']),
        'LDL1117S33R': ('SMD', ['SOT-223-3_TabPin2']),
        'AO3404A': ('SMD', ['SOT-23']),
        'SMF6.0A-T13': ('SMD', ['D_SOD-123F']),
        'SN74LVC125AD': ('SMD', ['SOIC-14_3.9x8.7mm_P1.27mm']),
        'SN74LVC14ADT': ('SMD', ['SOIC-14_3.9x8.7mm_P1.27mm']),
        'SN74LVC1G17DBVT': ('SMD', ['SOT-23-5']),
        'TPS259630DDAR': ('SMD', ['TI_SO-PowerPAD-8_ThermalVias']),
        'TPS2553DBVR-1': ('SMD', ['SOT-23-6']),
        'TPS22918DBVT': ('SMD', ['SOT-23-6']),
        'LM74700QDBVTQ1': ('SMD', ['SOT-23-6']),
        'TPD2E2U06DRLR': ('SMD', ['SOT-553']),
        'TPS7A2433DBVR': ('SMD', ['SOT-23-5']),
        'TCA9539PWR': ('SMD', ['TSSOP-24_4.4x7.8mm_P0.65mm']),
        'TLV9062IDR': ('SMD', ['SOIC-8_3.9x4.9mm_P1.27mm']),
        'MAX9814ETD+T': ('SMD', ['TDFN-14-1EP_3x3mm_P0.4mm_EP1.78x2.35mm']),
        'DMM-4026-B-I2S-R': ('SMD', ['DMM-4026-B-I2S-R']),
    }
    if mpn.startswith('FH12-'):
        n = mpn.split('-')[1][:-1]
        return 'SMD', [f'Hirose_FH12-{n}S-0.5SH_1x{n}-1MP_P0.50mm_Horizontal']
    return known.get(mpn)


def status_text(cat):
    return {
        'owned': 'Receipt reported / 已报收（未重新盘点）',
        'ordered': 'Ordered; receipt pending / 已下单待收',
        'school_not_obtained': 'Still needed; TA form / 仍需向 TA 提表获取',
        'not_obtained': 'Still needed / 仍需获取',
        'not_required': 'Not required / 不需装配',
        'pending': 'Selection pending / 选型待定',
        'fabrication': 'PCB fabrication item / PCB 制造项',
    }.get(cat.get('procurement_status'), 'Not applicable / 不适用')


def generate(version):
    catalog = read('bom/catalog.json')
    by_ref = {ref: c for c in catalog for ref in c.get('assembly_refs', [])}
    by_mpn = defaultdict(list)
    for c in catalog:
        if c.get('mpn'):
            by_mpn[c['mpn']].append(c)
    p2_sources = {c['mpn']: c for c in read('bom/prototype2/procurement.json')}
    references = {c['id']: c for c in read('components/reference_manifest.json')}
    reviews = {c['mpn']: c for c in read('components/prototype2/package-review.json')}
    family_sources = {c['id']: c['url'] for c in read('components/prototype2/references.json')}
    rows, source_hashes, audit = [], {}, []
    for board, path in VERSIONS[version]:
        sch, pcb = path + '.kicad_sch', path + '.kicad_pcb'
        source_hashes.update({p: sha(p) for p in [sch, pcb]})
        schematic = {}
        for s in fields(parse((ROOT / sch).read_text()), 'symbol'):
            p = props(s)
            if p.get('Reference', '#').startswith('#') or (field(s, 'on_board') or ['', 'no'])[1] != 'yes':
                continue
            schematic[p['Reference']] = s
        seen = set()
        for fp in fields(parse((ROOT / pcb).read_text()), 'footprint'):
            p = props(fp); ref = p['Reference']; loc = f'{board}:{ref}'
            assert ref not in seen, (loc, 'duplicate reference')
            seen.add(ref)
            attr = field(fp, 'attr') or []
            feature = ref.startswith(('TP', 'H')) and 'exclude_from_bom' in attr
            dnp = 'dnp' in attr
            if ref in schematic:
                s = schematic[ref]; sp = props(s)
                assert p['Value'] == sp['Value'], (loc, 'schematic/PCB value mismatch')
                assert str(fp[1]) == sp['Footprint'], (loc, 'schematic/PCB footprint mismatch')
                assert ((field(s, 'dnp') or ['', 'no'])[1] == 'yes') == dnp, (loc, 'DNP mismatch')
            else:
                assert feature and 'board_only' in attr, (loc, 'missing schematic component')
                sp = {}
            cat = by_ref.get(loc if version == 'v0.1.0' else 'main:' + ref, {}) if board in ['main', 'mainboard'] or version == 'v0.1.0' else {}
            native = sp.get('MPN') or p.get('MPN')
            if version == 'v0.1.0' and native and cat.get('mpn'):
                assert native == cat['mpn'], (loc, 'selected MPN differs from native MPN')
            mpn = native or cat.get('mpn', '')
            if not mpn and version == 'v0.2.0' and ref in ['C12', 'C13', 'C14']:
                mpn = 'C0805C102J5GACTU'
            assert mpn or feature or dnp, (loc, 'missing selected MPN')
            mounting = mount_type(fp)
            if mpn and not feature:
                expectation = expected_package(mpn)
                assert expectation, (loc, mpn, 'package family not reviewed')
                assert mounting.startswith(expectation[0]), (loc, mpn, 'mount mismatch')
                assert str(fp[1]).split(':')[-1] in expectation[1], (loc, mpn, 'package mismatch')
            source_cat = cat if cat.get('mpn') == mpn else next(iter(by_mpn.get(mpn, [])), {})
            source = p2_sources.get(mpn, {}) if version == 'v0.2.0' else {}
            ds = reviews.get(mpn, {}).get('source', {}).get('url', '')
            if not ds:
                ds = next((references[i]['url'] for i in source_cat.get('reference_ids', []) if i in references and references[i].get('kind') == 'datasheet'), '')
            if mpn == 'LDL1117S33R':
                ds = 'https://www.st.com/resource/en/datasheet/ldl1117.pdf'
            if mpn.startswith('C0805'):
                ds = 'https://search.kemet.com/component-documentation/download/specsheet/' + mpn
            if mpn.startswith('RC0805'):
                ds = family_sources['P2DS18']
            if mpn.startswith('GRM') and not ds:
                ds = family_sources['P2DS31']
            notes = []
            if ref == 'C23' and board in ['main', 'mainboard']:
                notes.append('1 uF capacitor, NOT panel LED / 1 µF 电容，非面板 LED；selected part rated 25 V.')
            if 'TBD' in p['Value'] or 'TBC' in p['Value']:
                notes.append('Frozen CAD placeholder; use selected MPN / 历史 CAD 待定文字，按本表型号装配。')
            if mpn == 'EEE-FK1A221P':
                notes.append('Polarized SMD can, 8 mm diameter; not radial THT / 有极性贴片铝电解。')
            if mpn == 'TPS259630DDAR':
                notes.append('SMD PowerPAD; through holes are thermal vias / 通孔为散热孔。')
            if dnp:
                notes.append('Do not fit; quantity zero / 不装，数量为零。')
            assembly = 'PCB feature / 板上结构' if feature else 'DNP / 不装' if dnp else 'Fitted / 装配'
            proc = 'No purchased part / 无采购件' if feature else 'DNP / 不装' if dnp else status_text(source_cat) if version == 'v0.1.0' else 'P2 not ordered; no stock allocated / P2 未订、未分配库存'
            pos = field(fp, 'at')
            rows.append(dict(ref=ref, board=board, quantity=0 if feature or dnp else 1,
                assembly=assembly, mount=mounting, value=p['Value'], mpn=mpn,
                footprint=str(fp[1]), procurement=proc, x_mm=float(pos[1]), y_mm=float(pos[2]),
                notes=' '.join(notes), source_url=source.get('url') or source_cat.get('source') or '',
                datasheet_url=ds, component_id=f'{version}:{loc}', legacy_catalog_id=source_cat.get('id'),
                pcb=pcb, schematic=sch, package_check='feature' if feature else 'DNP without selected MPN' if not mpn else 'mount and package family matched'))
        assert set(schematic) <= seen, (board, 'schematic component omitted from PCB')
        audit.append(dict(board=board, pcb_positions=len(seen), schematic_positions=len(schematic),
                          fitted=sum(r['quantity'] for r in rows if r['board'] == board)))
    board_order = [b for b, _ in VERSIONS[version]]
    rows.sort(key=lambda r: (board_order.index(r['board']), natural(r['ref'])))
    external = []
    for c in catalog:
        if c.get('assembly_refs') or (version == 'v0.2.0' and c['id'] not in ['C02', 'C04', 'C13', 'C62', 'C63', 'C64', 'C65']):
            continue
        external.append(dict(item=c['part'], mpn=c.get('mpn') or '', quantity=c['quantity'],
            connection='main:J12 (external LED, no PCB reference)' if c['id'] == 'C23' else 'Offboard / 板外',
            procurement=status_text(c), notes=c['notes'], source_url=c.get('source') or '', legacy_catalog_id=c['id']))
    if version == 'v0.2.0':
        for p in read('bom/prototype2/validation-kit.json')['parts']:
            if p['component_ids']:
                continue
            external.append(dict(item=p['note'], mpn=p['mpn'], quantity=p['quantity'],
                connection='Offboard / 板外', procurement='Not ordered / 未下单', notes=p.get('selection_status', ''),
                source_url=p['source_url'], legacy_catalog_id=None))
        external.append(dict(item='Three existing Hall probe assemblies / 三块既有 Hall 探头',
            mpn='', quantity=3, connection='voice-a / voice-c Hall headers', procurement='Reuse planned; assembly unverified / 计划复用，装配未确认',
            notes='See v0.1.0 probe1/probe2/probe3 BOM; sensor receipt does not establish a populated probe. / 见旧版探头清单；传感器到货不等于探头已装配。',
            source_url='', legacy_catalog_id=None))
    groups = defaultdict(list)
    for r in rows:
        if r['quantity']:
            groups[r['mpn']].append(r)
    for r in external:
        if r['mpn']:
            groups[r['mpn']].append(r)
    order = read('bom/order-348739.json')
    latest = {r['mpn']: r for r in order['lines']}
    procurement = []
    for mpn, parts in sorted(groups.items()):
        cats = by_mpn.get(mpn, [])
        cat = next((c for c in cats if c.get('ordered_quantity')), next(iter(cats), {}))
        line = latest.get(mpn)
        ordered = line['quantity'] if line else cat.get('ordered_quantity')
        received = line['received_quantity'] if line else cat.get('received_quantity')
        status = status_text(cat) if version == 'v0.1.0' else 'New P2 demand; no allocation / P2 毛需求未分配'
        if version == 'v0.2.0' and cat.get('procurement_status') == 'owned' and all('item' in p for p in parts):
            status = 'Reuse reported-owned item / 复用已报收的板外物品'
        procurement.append(dict(mpn=mpn, quantity=sum(r['quantity'] for r in parts),
            references='; '.join(f"{r['board']}:{r['ref']}" if 'ref' in r else r['item'] for r in parts),
            procurement=status, historical_ordered=ordered, historical_received=received,
            receipt_basis='Order observed 2026-10-21; receipt pending' if line else ('User reported received 2026-10-06; count unknown' if cat.get('receipt_status') == 'user_reported_received' else 'No receipt recorded; school parts not collected'),
            order_id=str(order['order_page_id']) if line else str(cat.get('order_id') or ''),
            source_url=line['url'] if line else p2_sources.get(mpn, {}).get('url') or cat.get('source') or '',
            inventory_credit=0 if version == 'v0.2.0' else None))
    if version == 'v0.1.0':
        assert set(latest) <= {p['mpn'] for p in procurement}, 'Latest order MPN missing'
    return dict(version=version, reviewed_on='2026-10-23',
        scope='1 main + 3 Hall probes; main silk v0.1.0b' if version == 'v0.1.0' else '1 main v0.2.0 + 1 A v0.2.1a + 1 C v0.2.1b + 1 mic-a; swap A/C with power off',
        rows=rows, external=external, procurement=procurement, cad_sha256=source_hashes,
        audit=audit, fitted_count=sum(r['quantity'] for r in rows),
        notes=['First column is the actual CAD/PCB reference. Use board + reference together.',
            'PCB features and DNP have quantity zero. No new spares are added.',
            'Procurement is historical evidence, not a fresh physical stock count or live supplier reservation.',
            'No school parts collected; submit the TA form. Candidate substitutes remain unapproved.',
            'Blank received quantity means unknown, never zero. P2 uses no automatic P1 inventory credit.'])


def serialize_table(headers, rows):
    s = io.StringIO(); w = csv.writer(s, lineterminator='\n'); w.writerow(headers); w.writerows(rows)
    return s.getvalue()


def outputs(data):
    out = {f"bom/{data['version']}/BOM.json": json.dumps(data, indent=2, ensure_ascii=False) + '\n'}
    out[f"bom/{data['version']}/BOM.csv"] = serialize_table(HEADERS, [[r[k] for k in KEYS] for r in data['rows']])
    for zh in [False, True]:
        name = 'README.zh-CN.md' if zh else 'README.md'
        lines = [f"# {data['version']} {'按 PCB 丝印装配的 BOM' if zh else 'PCB-reference assembly BOM'}", '',
            '[English](README.md) · [中文](README.zh-CN.md) · [Excel](BOM.xlsx) · [CSV](BOM.csv) · [JSON](BOM.json) · [All versions / 全部版本](../INDEX.md)', '',
            data['scope'], '',
            f"**{data['fitted_count']} {'件拟装 PCB 元件' if zh else 'fitted PCB parts'}**. " + ('第一列直接使用板上的位号；必须同时看板名。外置元件另列，不分配虚构 Cxx 位号。' if zh else 'The first column is the PCB reference. Always select the board as well. External parts have no invented Cxx references.'), '',
            ('旧表内部编号 C23 是外置 HLMP3301 灯；实际主板 C23 是 C0805C105K3RACTU、1 µF、0805 贴片电容（选用件额定 25 V）。旧主板 D1–D4 才是 LTST-C170KGKT 0805 LED。' if zh else 'Legacy catalog ID C23 denotes the external HLMP3301 lamp. Actual mainboard C23 is C0805C105K3RACTU, a 1 µF 0805 SMD capacitor (selected part rated 25 V). Prototype 1 D1–D4 are LTST-C170KGKT 0805 LEDs.'), '',
            ('采购信息沿用已记录证据：348739 的 10 个型号／13 件在 10 月 21 日记录为已购待收；早期六类采购在 10 月 6 日由用户报收，数量未重新盘点。学校部分全部未领，需向 TA 提表。Excel 的 Procurement 工作表每个型号只计一次采购数量；P2 不自动扣减 P1 订单。' if zh else 'Procurement retains recorded evidence: order 348739 contains 10 MPNs / 13 pieces, purchased with receipt pending as observed October 21. Six earlier purchase categories were reported received October 6 without a new count. No school parts collected; submit the TA form. The Procurement worksheet lists quantities once per MPN; P2 does not automatically credit P1 orders.'), '',
            ('DNP 数量为 0；PCB feature 是测试点／安装孔，非采购件。保留的 CAD 文本可能含 TBD，但已选型号另列。封装安装类型已逐项检查；本次不重绘 PCB，也不构成实物验收。' if zh else 'DNP quantity is zero. PCB features are test pads/mounting holes, not purchased parts. Frozen CAD values can retain TBD text; the selected MPN is listed separately. Every package mounting type was checked; this update changes no PCB and does not establish physical acceptance.'), '',
            '| ' + ' | '.join(HEADERS[:9]) + ' |', '|' + '|'.join(['---'] * 9) + '|']
        for r in data['rows']:
            lines.append('| ' + ' | '.join(str(r[k]).replace('|', '/') for k in KEYS[:9]) + ' |')
        lines += ['', '## ' + ('板外元件、线束及历史非装配项' if zh else 'External parts, harnesses and historical non-fitted items'), '',
                  '| Item / 项目 | MPN | Qty | Connection / 连接 | Procurement / 状态 |', '|---|---|---:|---|---|']
        for r in data['external']:
            lines.append('| ' + ' | '.join(str(r[k]).replace('|', '/') for k in ['item', 'mpn', 'quantity', 'connection', 'procurement']) + ' |')
        lines += ['', '[Audit / 核对记录](../reference-audit/README.md) · [Original procurement / 原始采购记录](../order-348739.json)', '']
        out[f"bom/{data['version']}/{name}"] = '\n'.join(lines)
    return out


def main():
    parser = argparse.ArgumentParser(); parser.add_argument('--check', action='store_true'); args = parser.parse_args()
    baseline = read('pcb/prototype2/baseline.json')
    assert all(sha(p) == h for p, h in baseline['files'].items()), 'Frozen baseline changed'
    all_data = [generate(v) for v in VERSIONS]
    result = {}
    for data in all_data:
        result.update(outputs(data))
    report = dict(reviewed_on='2026-10-23', baseline_unchanged=len(baseline['files']),
        versions={d['version']: {'boards': d['audit'], 'cad_sha256': d['cad_sha256'], 'fitted': d['fitted_count'],
            'mount_counts': dict(Counter(r['mount'] for r in d['rows'] if r['quantity']))} for d in all_data},
        checks=['unique board + reference', 'schematic/PCB value, footprint and DNP parity',
            'all fitted MPNs mapped to independently expected package family and mounting type',
            'all latest order MPNs retained', 'frozen 46-file baseline SHA-256 unchanged'],
        limits=['Package-family audit is not a fresh dimensional/land-pattern qualification.',
            'No fresh physical stock count or new receipt assertion.', 'Native CAD was not edited. Existing hardware acceptance findings still apply.'])
    result['bom/reference-audit/results.json'] = json.dumps(report, ensure_ascii=False, indent=2) + '\n'
    result['bom/reference-audit/legacy-id-map.json'] = json.dumps([
        dict(legacy_id=c['id'], selected_mpn=c.get('mpn'), pcb_references=c.get('assembly_refs', []),
             external_item=c['part'] if not c.get('assembly_refs') else None) for c in read('bom/catalog.json')], ensure_ascii=False, indent=2) + '\n'
    changed = []
    for p, content in result.items():
        path = ROOT / p
        if args.check:
            if not path.exists() or path.read_text() != content:
                changed.append(p)
        else:
            path.parent.mkdir(parents=True, exist_ok=True); path.write_text(content)
    if changed:
        raise SystemExit('BOM drift: ' + ', '.join(changed))
    print(json.dumps({d['version']: {'positions': len(d['rows']), 'fitted': d['fitted_count'], 'external': len(d['external'])} for d in all_data}))
    print('Frozen baseline: 46 unchanged files; package-family/ref checks passed.')


if __name__ == '__main__':
    main()
