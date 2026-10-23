// Run with the bundled @oai/artifact-tool installed in the module search path.
import fs from 'node:fs/promises';
import path from 'node:path';
import { createHash } from 'node:crypto';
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
  const d = JSON.parse(await fs.readFile(path.join(root, 'bom', version, 'BOM.json'), 'utf8'));
  const wb = Workbook.create();
  const pcb = table(wb, 'PCB BOM', `${version} · Assembly by PCB reference`,
    `${d.fitted_count} fitted parts | Board + reference identify one position | DNP = 0 | 按板名和丝印查找`,
    ['PCB reference\n丝印位号', 'Board\n板名', 'Qty\n数量', 'Mount\n安装', 'CAD value\n规格', 'Exact MPN\n准确型号', 'Procurement\n获取状态', 'Assembly\n装配', 'KiCad footprint / 封装', 'X mm', 'Y mm', 'Notes / 说明', 'Part source', 'Datasheet'],
    d.rows.map(r => [r.ref, r.board, r.quantity, r.mount, r.value, r.mpn, r.procurement, r.assembly, r.footprint, r.x_mm, r.y_mm, r.notes, r.source_url, r.datasheet_url]),
    [17, 14, 8, 15, 25, 29, 47, 22, 84, 10, 10, 120, 135, 135], ['D', 'E', 'G', 'H']);
  pcb.getRange(`C6:C${d.rows.length + 5}`).setNumberFormat('0');
  pcb.getRange(`C6:C${d.rows.length + 5}`).format.horizontalAlignment = 'center';
  pcb.getRange(`J6:K${d.rows.length + 5}`).setNumberFormat('0.00');
  exactMpnDisplay(pcb, 'F', d.rows);
  d.rows.forEach((r, i) => {
    if (!r.quantity) pcb.getRange(`A${i + 6}:N${i + 6}`).format.font.color = '#758092';
    if (r.ref === 'C23' && ['main', 'mainboard'].includes(r.board)) pcb.getRange(`A${i + 6}:H${i + 6}`).format.fill = '#FFF0CB';
  });
  const ext = table(wb, 'External', `${version} · External parts and supplies`,
    'No PCB reference is invented for offboard items | 板外元件无虚构位号；连接位置单独列出',
    ['Item / 项目', 'Exact MPN / 型号', 'Qty / 数量', 'Connection / 连接', 'Procurement / 状态', 'Details / 说明', 'Source'],
    d.external.map(r => [r.item, r.mpn, r.quantity, r.connection, r.procurement, r.notes, r.source_url]),
    [62, 36, 10, 50, 52, 180, 135], ['A', 'B', 'D', 'E']);
  ext.getRange(`A6:G${d.external.length + 5}`).format.rowHeight = 58;
  ext.getRange(`C6:C${d.external.length + 5}`).setNumberFormat('0');
  exactMpnDisplay(ext, 'B', d.external);
  const proc = table(wb, 'Procurement', `${version} · MPN demand and purchase history`,
    'Gross build demand, not a buy-now list | Unknown receipt counts stay blank | P2 has no P1 inventory credit',
    ['Exact MPN / 型号', 'Build qty\n装配毛需求', 'Current state / 状态', 'Historical ordered\n历史下单件数', 'Recorded received\n记录实收件数', 'Order / 订单', 'Receipt basis / 记录依据', 'PCB references or external item / 用途', 'Source'],
    d.procurement.map(r => [r.mpn, r.quantity, r.procurement, r.historical_ordered ?? null, r.historical_received ?? null, r.order_id, r.receipt_basis, r.references, r.source_url]),
    [35, 17, 49, 22, 22, 20, 65, 100, 135], ['C', 'G', 'H']);
  proc.getRange(`A6:I${d.procurement.length + 5}`).format.rowHeight = 62;
  for (const c of ['B', 'D', 'E']) proc.getRange(`${c}6:${c}${d.procurement.length + 5}`).setNumberFormat('0');
  exactMpnDisplay(proc, 'A', d.procurement);
  const guideRows = [
    ['Scope / 范围', d.scope],
    ['C23 correction / 更正', 'PCB C23 = 1 µF 0805 capacitor C0805C105K3RACTU. Legacy catalog ID C23 = external HLMP3301 LED. 两者不是同一元件。'],
    ['LED / 灯', 'Prototype 1 D1–D4 = LTST-C170KGKT SMD 0805; the external 5 mm THT panel lamp connects through J12.'],
    ['Board identity / 板名', 'v0.1.0 includes main + probe1/probe2/probe3. v0.2.0 includes mainboard + voice-a + voice-c + mic-a.'],
    ['Procurement / 采购', 'Order 348739: 10 MPNs / 13 pieces; purchased Oct 20, receipt pending as observed Oct 21. Earlier receipts reported Oct 6; physical count unknown.'],
    ['School / 学校', 'Nothing collected. Submit TA request form. Candidate substitutes are not automatically approved. 全部仍需获取。'],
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
  wb.recalculate();
  const errors = await wb.inspect({ kind: 'match', searchTerm: '#REF!|#DIV/0!|#VALUE!|#N/A|#NAME\\?', options: { useRegex: true, maxResults: 10 }, maxChars: 1200 });
  console.log(version, errors.ndjson);
  console.log((await wb.inspect({ kind: 'region', sheetId: 'PCB BOM', range: 'A5:G8', maxChars: 1700 })).ndjson);
  for (const [sheetName, range] of [['PCB BOM', 'A1:G12'], ['External', 'A1:E9'], ['Procurement', 'A1:G10'], ['Guide', 'A1:B12']]) {
    const preview = await wb.render({ sheetName, range, scale: 1.5, format: 'png' });
    await fs.writeFile(path.join(previewDir, `${version}-${sheetName.replaceAll(' ', '-')}.png`), new Uint8Array(await preview.arrayBuffer()));
  }
  const c23Index = d.rows.findIndex(r => r.ref === 'C23' && ['main', 'mainboard'].includes(r.board));
  const detail = await wb.render({ sheetName: 'PCB BOM', range: `A${c23Index + 5}:H${c23Index + 8}`, scale: 1.5, format: 'png' });
  await fs.writeFile(path.join(previewDir, `${version}-C23.png`), new Uint8Array(await detail.arrayBuffer()));
  await (await SpreadsheetFile.exportXlsx(wb)).save(path.join(root, 'bom', version, 'BOM.xlsx'));
  console.log(`Exported ${version}/BOM.xlsx: ${d.rows.length} PCB rows, ${d.fitted_count} fitted parts.`);
}

const hashes = {};
for (const version of ['v0.1.0', 'v0.2.0']) {
  for (const file of ['BOM.xlsx', 'BOM.csv', 'BOM.json']) {
    const relative = `bom/${version}/${file}`;
    hashes[relative] = createHash('sha256').update(await fs.readFile(path.join(root, relative))).digest('hex');
  }
}
await fs.writeFile(path.join(root, 'bom/reference-audit/export-sha256.json'), JSON.stringify(hashes, null, 2) + '\n');
