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
sys.path.insert(0, str(ROOT / 'tools'))
from repository_paths import historical
sys.path.insert(0, str(ROOT / 'tools/prototype2'))
from sexp import parse, field, fields

VERSIONS = {
    'v0.1.0': [('main', 'pcb/agentslot_g431'), *[(f'probe{i}', 'pcb/hall_probe') for i in range(1, 4)]],
    'v0.2.0': [(n, f'pcb/prototype2/{n}/{n}') for n in ['mainboard', 'voice-a', 'voice-c', 'mic-a']],
}
HEADERS = ['PCB reference / 丝印', 'Board / 板名', 'Type / 类型', 'Amount / 数量',
           'Status / 状态', 'Usage / 用途', 'Value / 规格', 'MPN / 型号', 'Mount / 安装',
           'Assembly / 装配', 'KiCad footprint / 封装', 'X mm', 'Y mm', 'Details / 说明', 'Part source', 'Datasheet']
KEYS = ['ref', 'board', 'type', 'quantity', 'procurement', 'usage', 'value', 'mpn', 'mount',
        'assembly', 'footprint', 'x_mm', 'y_mm', 'notes', 'source_url', 'datasheet_url']


def read(path):
    return json.loads(historical(ROOT, path).read_text())


def sha(path):
    return hashlib.sha256(historical(ROOT, path).read_bytes()).hexdigest()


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
        'owned': 'Received', 'ordered': 'Ordered',
        'school_not_obtained': 'Find at school', 'not_obtained': 'To source',
        'not_required': 'Not required', 'pending': 'Select part',
        'fabrication': 'PCB item',
    }.get(cat.get('procurement_status'), 'N/A')


def component_type(ref, mpn):
    if ref.startswith('TP'): return 'Test pad'
    if ref.startswith('MIC'): return 'Microphone'
    if ref.startswith('SW'): return 'Switch'
    if ref.startswith('D'):
        return 'LED' if mpn == 'LTST-C170KGKT' else 'Protection'
    return {'C':'Capacitor', 'R':'Resistor', 'U':'IC', 'J':'Connector',
            'Q':'MOSFET', 'H':'Mount hole'}.get(ref[0], 'Other')


def generate(version):
    usage_path = f'bom/{version}/usage.json'
    usage = read(usage_path)
    catalog = read('bom/catalog.json')
    by_ref = {ref: c for c in catalog for ref in c.get('assembly_refs', [])}
    by_mpn = defaultdict(list)
    for c in catalog:
        if c.get('mpn'):
            by_mpn[c['mpn']].append(c)
    p2_sources = {c['mpn']: c for c in read('bom/prototype2/procurement.json')} if version == 'v0.2.0' and (ROOT/'bom/prototype2/procurement.json').exists() else {}
    references = {c['id']: c for c in read('components/reference_manifest.json')}
    reviews = {c['mpn']: c for c in read('components/prototype2/package-review.json')} if (ROOT/'components/prototype2/package-review.json').exists() else {}
    family_sources = {'P2DS18':'https://yageogroup.com/content/datasheet/asset/file/PYU-RC_GROUP_51_ROHS_L', 'P2DS31':'https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/8942/Chip_Multilayer_CAT2021_MLCC.pdf'}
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
            ds = reviews.get(mpn, {}).get('source', {}).get('url', '') if version == 'v0.2.0' else ''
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
            proc = 'PCB only' if feature else 'DNP' if dnp else status_text(source_cat) if version == 'v0.1.0' else 'Not ordered'
            pos = field(fp, 'at')
            rows.append(dict(ref=ref, board=board, type=component_type(ref, mpn), quantity=0 if feature or dnp else 1,
                usage=usage['pcb'][board][ref],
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
    assert usage['cad_sha256'] == source_hashes, 'Review component usage after CAD changes'
    assert {(b, ref) for b, entries in usage['pcb'].items() for ref in entries} == {(r['board'], r['ref']) for r in rows}, 'Usage mapping differs from PCB references'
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
                connection='Offboard', procurement='Not ordered', notes=p.get('selection_status', ''),
                source_url=p['source_url'], legacy_catalog_id=None))
        external.append(dict(item='Three existing Hall probe assemblies / 三块既有 Hall 探头',
            mpn='', quantity=3, connection='voice-a / voice-c Hall headers', procurement='Reuse planned',
            notes='See v0.1.0 probe1/probe2/probe3 BOM; sensor receipt does not establish a populated probe. / 见旧版探头清单；传感器到货不等于探头已装配。',
            source_url='', legacy_catalog_id=None))
    groups = defaultdict(list)
    short_names = {'C02':'Motor + driver', 'C03':'Unused driver', 'C04':'NFC reader',
        'C05':'NFC tags', 'C10':'Unused crystal', 'C11':'Unused crystal caps', 'C13':'Magnets',
        'C23':'Panel LED', 'C25':'Main PCB', 'C26':'M3 fasteners', 'C36':'Hall probe PCB',
        'C62':'Development board', 'C63':'Motor harness', 'C64':'NFC harness',
        'C65':'Hall harness', 'C66':'Panel LED cable', '0150200323':'30-way FFC',
        '0150200095':'10-way FFC', 'AOM-5024L-HD-R':'Analog microphone', 'FB15ANEP4':'Latch detector'}
    for r in external:
        r['type'] = short_names.get(r['legacy_catalog_id'] or r['mpn'], 'Hall probe assembly')
        r['usage'] = usage['external'][r['type']]
        r['notes'] = r['notes'].replace('Submit through TA; see PROTOTYPE1_REMAINING.md.', 'Find at school; other laboratories may also supply parts.')
        if version == 'v0.2.0' and r['procurement'] == 'Received':
            r['procurement'] = 'Reuse planned'
        if r['legacy_catalog_id'] == 'C25':
            r['procurement'] = 'Received'
            r['notes'] += ' Bare main PCB received, soldering in progress; user report 2026-10-23.'
    assert set(usage['external']) == {r['type'] for r in external}, 'External usage mapping differs from BOM'
    for r in rows + external:
        assert isinstance(r['usage'], str) and 0 < len(r['usage'].split()) <= 10, ('Usage must contain 1–10 words', r)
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
        status = status_text(cat) if version == 'v0.1.0' else 'Not ordered'
        if version == 'v0.2.0' and cat.get('procurement_status') == 'owned' and all('item' in p for p in parts):
            status = 'Reuse planned'
        procurement.append(dict(mpn=mpn, quantity=sum(r['quantity'] for r in parts),
            usage=summary_usage(parts),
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
        rows=rows, external=external, procurement=procurement, groups=spec_groups(rows,external), cad_sha256=source_hashes,
        usage_source=dict(path=usage_path, sha256=sha(usage_path), basis=usage['basis']),
        audit=audit, fitted_count=sum(r['quantity'] for r in rows),
        notes=['First column is the actual CAD/PCB reference. Use board + reference together.',
            'PCB features and DNP have quantity zero. No new spares are added.',
            'Procurement is historical evidence, not a fresh physical stock count or live supplier reservation.',
            'Find at school: nothing collected; other laboratories may supply parts. Candidate substitutes remain unapproved.',
            'Blank received quantity means unknown, never zero. P2 uses no automatic P1 inventory credit.'])


def summary_usage(members):
    uses = {r['usage'] for r in members}
    return next(iter(uses)) if len(uses) == 1 else 'Multiple uses; see By Spec details'


def spec_groups(rows, external):
    """Exact MPN and mounting footprint define a part, never nominal value alone."""
    grouped = defaultdict(list)
    for i,r in enumerate(rows,6):
        if r['mpn']:
            grouped[(r['mpn'],r['footprint'])].append(dict(board=r['board'],ref=r['ref'],
                quantity=r['quantity'],status=r['procurement'],value=r['value'],type=r['type'],usage=r['usage'],source=f"'PCB BOM'!D{i}"))
    for i,r in enumerate(external,6):
        if r['quantity']:
            key=(r['mpn'] or 'Unselected: '+r['type'], 'External')
            grouped[key].append(dict(board='external',ref=r['type'],quantity=r['quantity'],
                status=r['procurement'],value=r['type'],type=r['type'],usage=r['usage'],source=f"'External'!B{i}"))
    specs={'C0805C104K3RACTU':'100 nF, 25 V, X7R, 10%', 'C0805C105K3RACTU':'1 µF, 25 V, X7R, 10%',
        'C0805C102J5GACTU':'1 nF, 50 V, C0G, 5%', 'LTST-C170KGKT':'Green LED, 0805',
        'TL1105AF100Q':'Momentary pushbutton'}
    result=[]
    for (mpn,fp),members in sorted(grouped.items(),key=lambda kv:(kv[1][0]['type'],kv[0])):
        values={r['value'] for r in members}
        spec=specs.get(mpn, max(values,key=len))
        if mpn.startswith('61300'):spec=f"1×{int(mpn[5])}, 2.54 mm header"
        state={r['status'] for r in members if r['quantity']}
        result.append(dict(mpn=mpn,footprint=fp,specification=spec,type=members[0]['type'],usage=summary_usage(members),
            quantity=sum(r['quantity'] for r in members),status=next(iter(state)) if len(state)==1 else 'Mixed' if state else 'DNP',members=members))
    return result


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
            ('Excel 新增 **By Spec**：主行是同型号/封装的总需求，左侧 +/− 展开或收起板名与丝印明细。数量不扣库存；DNP 为零；板外件有名称但没有虚构丝印。' if zh else 'Excel **By Spec** groups exact MPN + footprint. Use the left +/− controls to expand/collapse board and reference details. Totals are gross demand, DNP is zero, and offboard items keep names rather than invented references.'), '',
            ('**Usage / 用途** 按实际电路连接说明每个元件的功能，英文不超过 10 词。同型号承担多种功能时，展开 By Spec 查看各丝印用途。' if zh else '**Usage** explains each component’s circuit function in ten English words or fewer. Expand By Spec for individual uses when one MPN serves multiple functions.'), '',
            f"**{data['fitted_count']} {'件拟装 PCB 元件' if zh else 'fitted PCB parts'}**. " + ('第一列直接使用板上的位号；必须同时看板名。外置元件另列，不分配虚构 Cxx 位号。' if zh else 'The first column is the PCB reference. Always select the board as well. External parts have no invented Cxx references.'), '',
            ('旧表内部编号 C23 是外置 HLMP3301 灯；实际主板 C23 是 C0805C105K3RACTU、1 µF、0805 贴片电容（选用件额定 25 V）。旧主板 D1–D4 才是 LTST-C170KGKT 0805 LED。' if zh else 'Legacy catalog ID C23 denotes the external HLMP3301 lamp. Actual mainboard C23 is C0805C105K3RACTU, a 1 µF 0805 SMD capacitor (selected part rated 25 V). Prototype 1 D1–D4 are LTST-C170KGKT 0805 LEDs.'), '',
            ('状态：Received＝已报收；Ordered＝已下单待收；Find at school＝在学校找；Not ordered＝未下单；To source＝待获取；DNP＝不装。采购证据和说明见表后。' if zh else 'Status: Received = previously reported received; Ordered = receipt pending; Find at school = not collected; Not ordered = new demand; To source = unsecured; DNP = do not fit. Detailed evidence follows the tables.'), '',
            ('DNP 数量为 0；PCB feature 是测试点／安装孔，非采购件。保留的 CAD 文本可能含 TBD，但已选型号另列。封装安装类型已逐项检查；本次不重绘 PCB，也不构成实物验收。' if zh else 'DNP quantity is zero. PCB features are test pads/mounting holes, not purchased parts. Frozen CAD values can retain TBD text; the selected MPN is listed separately. Every package mounting type was checked; this update changes no PCB and does not establish physical acceptance.'), '',
            '| ' + ' | '.join(HEADERS[:9]) + ' |', '|' + '|'.join(['---'] * 9) + '|']
        for r in data['rows']:
            lines.append('| ' + ' | '.join(str(r[k]).replace('|', '/') for k in KEYS[:9]) + ' |')
        lines += ['', '## ' + ('板外元件、线束及历史非装配项' if zh else 'External parts, harnesses and historical non-fitted items'), '',
                  '| Type / 类型 | MPN | Amount | Status / 状态 | Usage / 用途 |', '|---|---|---:|---|---|']
        for r in data['external']:
            lines.append('| ' + ' | '.join(str(r[k]).replace('|', '/') for k in ['type', 'mpn', 'quantity', 'procurement', 'usage']) + ' |')
        lines += ['', '## '+('说明和采购依据' if zh else 'Details and procurement evidence'), '',
            '348739: 10 MPNs / 13 pieces, purchased 2026-10-20, receipt pending as observed 2026-10-21. Earlier six categories were reported received 2026-10-06; counts remain unknown. 学校件全部未领：在学校找，可询问其他实验室。Candidate substitutions remain unapproved. P2 stock is not automatically credited from P1.', '',
            ('Excel 后部列保留完整封装、坐标、器件说明、资料链接；Procurement 按型号只记录一次订单数量。' if zh else 'Later Excel columns retain full footprints, positions, notes and sources. Procurement records purchase quantities once per MPN.'), '',
            '| Board:ref / 板名:位号 | Details / 说明 |', '|---|---|']
        lines += [f"| {r['board']}:{r['ref']} | {r['notes']} |" for r in data['rows'] if r['notes']]
        lines += ['', '| External / 板外件 | Details / 说明 |', '|---|---|']
        lines += [f"| {r['type']} | {r['item']}; {r['connection']}; {r['notes']} |".replace('\n',' ') for r in data['external']]
        lines += ['', '[Audit / 核对记录](../reference-audit/README.md) · [Original order / 原始订单](../../archive/legacy-bom/order-348739.json)', '']
        out[f"bom/{data['version']}/{name}"] = '\n'.join(lines)
    return out


def main():
    parser = argparse.ArgumentParser(); parser.add_argument('--check', action='store_true'); args = parser.parse_args()
    baseline = read('pcb/prototype2/baseline.json') if (ROOT/'pcb/prototype2/baseline.json').exists() else read('archive/baseline-460e6fa.json')
    assert all(sha(p) == h for p, h in baseline['files'].items()), 'Frozen baseline changed'
    all_data = [generate(v) for v, boards in VERSIONS.items() if (ROOT/(boards[0][1]+'.kicad_pcb')).exists()]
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
