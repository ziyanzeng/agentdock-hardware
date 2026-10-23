// Run with the bundled @oai/artifact-tool installed in the module search path.
import fs from 'node:fs/promises';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { Workbook, SpreadsheetFile } from '@oai/artifact-tool';

const root = path.resolve(process.argv[2] || '.');
const previewDir = path.join(root, '.local/bom-review');
await fs.mkdir(previewDir, { recursive: true });
const col = n => String.fromCharCode(65 + n);

function exactMpnDisplay(sheet, column, rows) {
  rows.forEach((r, i) => {
    // The renderer coerces numeric-looking strings even with Text format.
    // Keep the stored string and display its original number of digits.
    if (/^\d+$/.test(r.mpn)) sheet.getRange(`${column}${i + 6}`).setNumberFormat('0'.repeat(r.mpn.length));
  });
}

function table(wb, name, title, context, headers, values, widths, wrapColumns = []) {
  const s = wb.worksheets.add(name);
  const end = values.length + 5;
  s.showGridLines = false;
  s.getRange(`A1:${col(headers.length - 1)}${end}`).format.font = { name: 'Arial', size: 10, color: '#202B3B' };
  s.getRange(`A1:${col(headers.length - 1)}${end}`).format.rowHeight = 34;
  // Exact supplier numbers, especially Molex's leading zeroes, must display as text.
  s.getRange(`A1:${col(headers.length - 1)}${end}`).setNumberFormat('@');
  widths.forEach((width, i) => { s.getRange(`${col(i)}1:${col(i)}${end}`).format.columnWidth = width; });
  s.getRange('A2').values = [[title]];
  s.getRange('A2').format.font = { name: 'Arial', size: 18, bold: true, color: '#172D4B' };
  s.getRange('A3').values = [[context]];
  s.getRange('A3').format.font = { name: 'Arial', size: 10, color: '#536275' };
  s.getRange('A3:H3').format.borders = { bottom: { style: 'thin', color: '#A3B5CB' } };
  s.getRange(`A5:${col(headers.length - 1)}5`).values = [headers];
  s.getRange(`A6:${col(headers.length - 1)}${end}`).values = values;
  const t = s.tables.add(`A5:${col(headers.length - 1)}${end}`, true, name.replaceAll(' ', '') + 'Table');
  t.showFilterButton = true;
  s.getRange(`A5:${col(headers.length - 1)}5`).format.fill = '#213C60';
  s.getRange(`A5:${col(headers.length - 1)}5`).format.font = { name: 'Arial', size: 10, bold: true, color: '#FFFFFF' };
  s.getRange(`A5:${col(headers.length - 1)}5`).format.wrapText = true;
  s.getRange(`A5:${col(headers.length - 1)}5`).format.rowHeight = 36;
  s.getRange(`A6:${col(headers.length - 1)}${end}`).format.verticalAlignment = 'center';
  for (const c of wrapColumns) s.getRange(`${c}6:${c}${end}`).format.wrapText = true;
  s.freezePanes.freezeRows(5);
  s.freezePanes.freezeColumns(name === 'PCB BOM' ? 2 : 1);
  s.tabColor = name === 'PCB BOM' ? '#213C60' : '#8193AA';
  return s;
}

for (const version of ['v0.1.0', 'v0.2.0']) {
  if (!(await fs.stat(path.join(root, 'bom', version, 'BOM.json')).catch(() => null))) continue;
  const d = JSON.parse(await fs.readFile(path.join(root, 'bom', version, 'BOM.json'), 'utf8'));
  const wb = Workbook.create();
  const pcb = table(wb, 'PCB BOM', `${version} · Assembly by PCB reference`,
    `${d.fitted_count} fitted parts | Board + reference identify one position | DNP = 0 | 按板名和丝印查找`,
    ['PCB reference\n丝印', 'Board\n板名', 'Type\n类型', 'Amount\n数量', 'Status\n状态', 'Usage\n用途', 'Value\n规格', 'MPN\n型号', 'Mount\n安装', 'KiCad footprint / 封装', 'Assembly / 装配', 'X mm', 'Y mm', 'Details / 说明', 'Part source', 'Datasheet'],
    d.rows.map(r => [r.ref, r.board, r.type, r.quantity, r.procurement, r.usage, r.value, r.mpn, r.mount.split(' / ')[0], r.footprint, r.assembly, r.x_mm, r.y_mm, r.notes, r.source_url, r.datasheet_url]),
    [15, 14, 14, 9, 19, 48, 26, 30, 10, 84, 22, 10, 10, 120, 135, 135], ['F', 'G']);
  pcb.getRange(`D6:D${d.rows.length + 5}`).setNumberFormat('0');
  pcb.getRange(`D6:D${d.rows.length + 5}`).format.horizontalAlignment = 'center';
  pcb.getRange(`L6:M${d.rows.length + 5}`).setNumberFormat('0.00');
  exactMpnDisplay(pcb, 'H', d.rows);
  d.rows.forEach((r, i) => {
    if (!r.quantity) pcb.getRange(`A${i + 6}:P${i + 6}`).format.font.color = '#758092';
    if (r.ref === 'C23' && ['main', 'mainboard'].includes(r.board)) pcb.getRange(`A${i + 6}:I${i + 6}`).format.fill = '#FFF0CB';
  });
  const bySpec = wb.worksheets.add('By Spec');
  const ext = table(wb, 'External', `${version} · External parts and supplies`,
    'No PCB reference is invented for offboard items | 板外元件无虚构位号；连接位置单独列出',
    ['Type / 类型', 'Amount / 数量', 'Status / 状态', 'Usage / 用途', 'MPN / 型号', 'Connection / 连接', 'Details / 说明', 'Source'],
    d.external.map(r => [r.type, r.quantity, r.procurement, r.usage, r.mpn, r.connection, r.item + '. ' + r.notes, r.source_url]),
    [25, 12, 19, 48, 40, 50, 180, 135], ['D', 'E', 'F']);
  ext.getRange(`B6:B${d.external.length + 5}`).setNumberFormat('0');
  ext.getRange(`B6:B${d.external.length + 5}`).format.horizontalAlignment = 'center';
  exactMpnDisplay(ext, 'E', d.external);
  const proc = table(wb, 'Procurement', `${version} · MPN demand and purchase history`,
    'Gross build demand, not a buy-now list | Unknown receipt counts stay blank | P2 has no P1 inventory credit',
    ['Exact MPN / 型号', 'Build qty\n装配毛需求', 'Current state / 状态', 'Usage / 用途', 'Historical ordered\n历史下单件数', 'Recorded received\n记录实收件数', 'Order / 订单', 'Receipt basis / 记录依据', 'PCB references or external item / 位号或板外元件', 'Source'],
    d.procurement.map(r => [r.mpn, r.quantity, r.procurement, r.usage, r.historical_ordered ?? null, r.historical_received ?? null, r.order_id, r.receipt_basis, r.references, r.source_url]),
    [35, 17, 19, 48, 22, 22, 20, 65, 100, 135], ['D', 'H', 'I']);
  for (const c of ['B', 'E', 'F']) proc.getRange(`${c}6:${c}${d.procurement.length + 5}`).setNumberFormat('0');
  proc.getRange(`B6:B${d.procurement.length + 5}`).format.horizontalAlignment = 'center';
  exactMpnDisplay(proc, 'A', d.procurement);
  const guideRows = [
    ['Scope / 范围', d.scope],
    ['By Spec / 规格汇总', 'Exact MPN + footprint, total above references. Use Excel +/− or outline 1/2. Gross demand includes external supplies, DNP = 0; no stock subtraction.'],
    ['Usage / 用途', 'Each placement has a circuit-specific description of at most 10 English words. Expand By Spec for individual uses when one MPN serves several functions.'],
    ['C23 correction / 更正', 'PCB C23 = 1 µF 0805 capacitor C0805C105K3RACTU. Legacy catalog ID C23 = external HLMP3301 LED. 两者不是同一元件。'],
    ['LED / 灯', 'Prototype 1 D1–D4 = LTST-C170KGKT SMD 0805; the external 5 mm THT panel lamp connects through J12.'],
    ['Board identity / 板名', 'v0.1.0 includes main + probe1/probe2/probe3. v0.2.0 includes mainboard + voice-a + voice-c + mic-a.'],
    ['Procurement / 采购', 'Order 348739: 10 MPNs / 13 pieces; purchased Oct 20, receipt pending as observed Oct 21. Earlier receipts reported Oct 6; physical count unknown.'],
    ['Status / 状态', 'Received 已报收; Ordered 已下单待收; Find at school 在学校找; Not ordered 未下单; To source 待获取; Reuse planned 计划复用; DNP 不装.'],
    ['School / 学校', 'Find at school / 在学校找。Nothing collected; other laboratories may supply parts. Candidate substitutions still need review.'],
    ['Quantities / 数量', 'One row per PCB position; PCB features and DNP are zero. Procurement totals are recorded once per MPN. Unknown received counts remain blank.'],
    ['Prototype 2 / 新版', 'New P2 parts not ordered. Historical P1 purchases do not establish free P2 stock. Confirm existing probe assembly and allocate physical spares before ordering.'],
    ['Audit / 检查', 'Native schematic/PCB reference, value, footprint and DNP agreement; expected mounting/package-family checks. CAD unchanged; no new physical validation.'],
    ['Source / 来源', 'Native CAD and procurement input hashes: BOM.json. Review: bom/reference-audit/README.md. Frozen old catalog retained for history only.'],
    ...Object.entries(d.cad_sha256).map(([p, hash]) => [p, `SHA-256 ${hash}`]),
  ];
  const guide = table(wb, 'Guide', `${version} · Reading guide / 使用说明`,
    'Reviewed 2026-10-23 | Filter PCB BOM by Board and PCB reference',
    ['Topic / 事项', 'Meaning / 说明'], guideRows, [60, 150], ['B']);
  guide.getRange(`A6:B${guideRows.length + 5}`).format.rowHeight = 48;
  // Artifact Tool writes the values, formulas and presentation. Row outlines are
  // added by a narrow OOXML pass because its documented API has no grouping API.
  const outline = { sheet: 'By Spec', groups: [] };
  let row = 6;
  const specValues = [];
  for (const g of d.groups) {
    const summary = row++;
    specValues.push([g.mpn, g.specification, null, g.status, g.type, g.usage, g.footprint]);
    for (const m of g.members) {
      specValues.push([`${m.board}:${m.ref}`, m.value, null, m.status, m.board === 'external' ? 'Offboard' : 'PCB position', m.usage, '']);
      row++;
    }
    outline.groups.push({ summary, start: summary + 1, end: row - 1, mpn: g.mpn, footprint: g.footprint, quantity: g.quantity });
  }
  bySpec.showGridLines = false;
  bySpec.tabColor = '#24615B';
  bySpec.getRange(`A1:G${row - 1}`).format.font = { name: 'Arial', size: 10, color: '#202B3B' };
  bySpec.getRange(`A1:G${row - 1}`).format.rowHeight = 30;
  bySpec.getRange(`A1:G${row - 1}`).setNumberFormat('@');
  [34, 37, 12, 19, 20, 48, 80].forEach((w,i) => { bySpec.getRange(`${col(i)}1:${col(i)}${row - 1}`).format.columnWidth = w; });
  bySpec.getRange('A2').values = [[`${version} · Parts grouped by specification`]];
  bySpec.getRange('A2').format.font = { name: 'Arial', size: 18, bold: true, color: '#172D4B' };
  bySpec.getRange('A3').values = [['Use +/− to expand or collapse. 1 = totals; 2 = all references. 数量为本版整套毛需求。']];
  bySpec.getRange('A5:G5').values = [['MPN / Board:ref\n型号 / 板名:丝印', 'Specification\n规格', 'Amount\n数量', 'Status\n状态', 'Type\n类型', 'Usage\n用途', 'Footprint / 封装']];
  bySpec.getRange('A5:G5').format.fill = '#213C60';
  bySpec.getRange('A5:G5').format.font = { name: 'Arial', size: 10, bold: true, color: '#FFFFFF' };
  bySpec.getRange('A5:G5').format.rowHeight = 38;
  bySpec.getRange('A5:G5').format.wrapText = true;
  bySpec.getRange(`A6:G${row - 1}`).values = specValues;
  bySpec.getRange(`B6:B${row - 1}`).format.wrapText = true;
  bySpec.getRange(`F6:F${row - 1}`).format.wrapText = true;
  bySpec.getRange(`C6:C${row - 1}`).setNumberFormat('0');
  bySpec.getRange(`C6:C${row - 1}`).format.horizontalAlignment = 'center';
  outline.groups.forEach((g,i) => {
    bySpec.getRange(`A${g.summary}:G${g.summary}`).format.fill = '#DDECE8';
    bySpec.getRange(`A${g.summary}:G${g.summary}`).format.font.bold = true;
    bySpec.getRange(`C${g.summary}`).formulas = [[`=SUM(C${g.start}:C${g.end})`]];
    bySpec.getRange(`C${g.start}:C${g.end}`).formulas = d.groups[i].members.map(m => [`=${m.source}`]);
    if (/^\d+$/.test(g.mpn)) bySpec.getRange(`A${g.summary}`).setNumberFormat('0'.repeat(g.mpn.length));
  });
  bySpec.freezePanes.freezeRows(5);
  bySpec.freezePanes.freezeColumns(1);
  await fs.writeFile(path.join(root, 'bom', version, 'outline.json'), JSON.stringify(outline, null, 2) + '\n');
  wb.recalculate();
  const errors = await wb.inspect({ kind: 'match', searchTerm: '#REF!|#DIV/0!|#VALUE!|#N/A|#NAME\\?', options: { useRegex: true, maxResults: 10 }, maxChars: 1200 });
  console.log(version, errors.ndjson);
  console.log((await wb.inspect({ kind: 'region', sheetId: 'PCB BOM', range: 'A5:H8', maxChars: 1700 })).ndjson);
  for (const [sheetName, range] of [['PCB BOM', 'A1:I12'], ['By Spec', 'A1:F18'], ['External', 'A1:E10'], ['Procurement', 'A1:G10'], ['Guide', 'A1:B14']]) {
    const preview = await wb.render({ sheetName, range, scale: 1.5, format: 'png' });
    await fs.writeFile(path.join(previewDir, `${version}-${sheetName.replaceAll(' ', '-')}.png`), new Uint8Array(await preview.arrayBuffer()));
  }
  const c23Index = d.rows.findIndex(r => r.ref === 'C23' && ['main', 'mainboard'].includes(r.board));
  const detail = await wb.render({ sheetName: 'PCB BOM', range: `A${c23Index + 5}:I${c23Index + 8}`, scale: 1.5, format: 'png' });
  await fs.writeFile(path.join(previewDir, `${version}-C23.png`), new Uint8Array(await detail.arrayBuffer()));
  await (await SpreadsheetFile.exportXlsx(wb)).save(path.join(root, 'bom', version, 'BOM.xlsx'));
  execFileSync(process.env.BOM_PYTHON || 'python3', [path.join(root, 'tools/bom_outline.py'), path.join(root, 'bom', version, 'BOM.xlsx'), path.join(root, 'bom', version, 'outline.json')], { stdio: 'inherit' });
  console.log(`Exported ${version}/BOM.xlsx: ${d.rows.length} PCB rows, ${d.fitted_count} fitted parts.`);
}

const hashes = {};
for (const version of ['v0.1.0', 'v0.2.0']) {
  if (!(await fs.stat(path.join(root, 'bom', version, 'BOM.json')).catch(() => null))) continue;
  for (const file of ['BOM.xlsx', 'BOM.csv', 'BOM.json', 'outline.json']) {
    const relative = `bom/${version}/${file}`;
    hashes[relative] = createHash('sha256').update(await fs.readFile(path.join(root, relative))).digest('hex');
  }
}
await fs.writeFile(path.join(root, 'bom/reference-audit/export-sha256.json'), JSON.stringify(hashes, null, 2) + '\n');
