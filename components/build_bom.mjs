import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { Workbook, SpreadsheetFile, FileBlob } from '@oai/artifact-tool';
const dir=path.dirname(fileURLToPath(import.meta.url));
if(process.argv.includes('--refresh-layout') || process.argv.includes('--inspect-layout')){
 const en=process.argv.includes('--english'),lang=en?'EN':'ZH';
 const root=path.dirname(dir),file=path.join(root,`ECE445_BOM_${lang}.xlsx`);
 const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(file));
 const bom=wb.worksheets.getItem('BOM'),files=wb.worksheets.getItem(en?'File index':'资料索引'),notes=wb.worksheets.getItem(en?'Read me':'说明与缺项');
 const preview=path.join(dir,'previews');await fs.mkdir(preview,{recursive:true});
 if(process.argv.includes('--inspect-layout')){
  const blob=await wb.render({sheetName:'BOM',range:'B29:F31',scale:1,format:'png'});
  await fs.writeFile(path.join(preview,`before_resize_${lang}.png`),new Uint8Array(await blob.arrayBuffer()));
  console.log((await wb.inspect({kind:'table',range:'BOM!C29:N31',include:'values,formulas',tableMaxRows:3,tableMaxCols:12,maxChars:2200})).ndjson);
  process.exit(0);
 }
 bom.getRange('A1').values=[['AgentDock Hardware BOM']];
 bom.getRange('E30').values=[[en?'Four layers confirmed; target at most 50×100 mm; stackup pending':'已确认四层；目标不超过 50×100 mm；叠层待确认']];
 bom.getRange('N30').values=[[en?'R1 is laid out at 50×100 mm. Revisit size after routing-density review. Manufacturer stackup, impedance and enclosure fit remain pending.':'R1 已按 50×100 mm 布置，后续可按实际布线密度调整。厂家叠层、阻抗与最终外壳尺寸待确认。']];
 const paths=files.getRange('A6:A27').values;
 files.getRange('A6:A27').values=paths.map(([p])=>[p.startsWith('components/')?p:'components/'+p]);
 files.getRange('A2').values=[[en?'Paths start at the repository root. Saved IC files do not establish module geometry. Original manufacturer/mirror and library provenance are retained.':'文件路径相对仓库根目录。IC 文件不能替代模块机械图；厂家、镜像及 KiCad 库来源分别保留。']];
 notes.getRange('A2').values=[[en?'Use with DESIGN_PROGRESS_EN.md in the repository root.':'与仓库根目录中的 DESIGN_PROGRESS_ZH.md 一起使用。']];
 notes.getRange('B9').values=[[en?'USB4085-GF-A remains a candidate. R1 uses AgentDock:USB_C_Receptacle_GCT_USB4085_BoardEdge, derived from the prior assignment footprint with only off-board silk removed.':'USB4085-GF-A 仍为候选。R1 使用 AgentDock:USB_C_Receptacle_GCT_USB4085_BoardEdge，由旧作业封装仅删除板外丝印得到。']];
 notes.getRange('B10').values=[[en?'Four layers. Target PCB outline 50×100 mm. Stackup, impedance, drill limits and enclosure fit remain pending. The USB body extends 2.51 mm beyond the PCB edge.':'四层，PCB 板框目标 50×100 mm。叠层、阻抗、孔径和外壳配合待确认；USB 本体按封装超出板边 2.51 mm。']];
 notes.getRange('A1:B15').format.horizontalAlignment='left';
 notes.freezePanes.unfreeze();
 if(!en){notes.getRange('A1:B15').format.font.name='PingFang SC';files.getRange('A1:F27').format.font.name='PingFang SC';}
 wb.recalculate();
 for(const [sheetName,range,name] of [['BOM','B29:F31','board_row'],[files.name,'A1:D12','files'],[notes.name,'A1:B15','notes']]){
  const blob=await wb.render({sheetName,range,scale:1,format:'png'});await fs.writeFile(path.join(preview,`r1_${name}_${lang}.png`),new Uint8Array(await blob.arrayBuffer()));
 }
 const check=await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:30},maxChars:2000});
 await fs.writeFile(path.join(preview,`r1_verification_${lang}.json`),JSON.stringify({ndjson:check.ndjson},null,2));
 console.log((await wb.inspect({kind:'table',range:'BOM!H6:J8',include:'values,formulas',tableMaxRows:3,tableMaxCols:3,maxChars:1600})).ndjson);
 await (await SpreadsheetFile.exportXlsx(wb)).save(file);console.log('Updated',lang,'in place');process.exit(0);
}

const data=JSON.parse(await fs.readFile(path.join(dir,'bom_catalog.json'),'utf8'));
const en=process.argv.includes('--english');
if(en){
 const translated=JSON.parse(await fs.readFile(path.join(dir,'bom_english.json'),'utf8'));
 if(translated.length!==data.length)throw new Error('Translation row count mismatch');
 data.forEach((r,i)=>[r.group,r.part,r.selection,r.purchase,r.notes]=translated[i]);
}
const refs=JSON.parse(await fs.readFile(path.join(dir,'reference_manifest.json'),'utf8'));
const cad=JSON.parse(await fs.readFile(path.join(dir,'cad_manifest.json'),'utf8'));
const wb=Workbook.create();
const sh=wb.worksheets.add('BOM');
const files=wb.worksheets.add(en?'File index':'资料索引');
const note=wb.worksheets.add(en?'Read me':'说明与缺项');
function base(s,title,subtitle,heads,rows,widths){
 const n=heads.length, last=String.fromCharCode(64+n), end=rows.length+5;
 s.showGridLines=false;
 s.getRange(`A1:${last}${end}`).format.font={name:'Arial',size:11,color:'#172B40'};
 const titleEnd=String.fromCharCode(64+Math.min(n,4));
 s.getRange(`A1:${titleEnd}1`).merge();s.getRange('A1').values=[[title]];
 s.getRange(`A1:${last}1`).format.fill='#16324F';
 s.getRange(`A1:${last}1`).format.font={bold:true,size:19,color:'#FFFFFF'};
 s.getRange('A1').format.rowHeight=34;
 s.getRange(`A2:${titleEnd}3`).merge();s.getRange('A2').values=[[subtitle]];
 s.getRange(`A2:${titleEnd}3`).format.wrapText=true;
 s.getRange('A2').format.rowHeight=27;
 s.getRange(`A5:${last}5`).values=[heads];
 s.getRange(`A6:${last}${end}`).values=rows;
 s.getRange(`A5:${last}${end}`).format.wrapText=true;
 s.getRange(`A5:${last}${end}`).format.verticalAlignment='center';
 s.getRange(`A5:${last}5`).format.font={bold:true,color:'#FFFFFF'};
 s.getRange(`A5:${last}5`).format.fill='#255775';
 s.getRange(`A5:${last}5`).format.rowHeight=32;
 s.getRange(`A6:${last}${end}`).format.rowHeight=64;
 widths.forEach((w,i)=>s.getRange(`${String.fromCharCode(65+i)}:${String.fromCharCode(65+i)}`).format.columnWidth=w);
 s.tables.add(`A5:${last}${end}`,true,`Table${s.name.replace(/[^a-z]/gi,'')||'Sheet'+n}`);
 s.freezePanes.freezeRows(5);s.freezePanes.freezeColumns(3);
 return end;
}
const dsStatus=r=>{
 if(r.id==='C07')return en?'Old Rev A2 drawing only; current revision pending':'仅有旧 A2 图纸；当前修订版待补';
 const paths=r.datasheet.split(';').map(x=>x.trim()).filter(Boolean);
 if(!paths.length)return en?'Pending selection / N/A':'待选型/不适用';
 const found=refs.filter(x=>paths.some(p=>x.path.includes('/'+p+'/'))&&x.status==='downloaded');
 if(!found.length)return en?'Download incomplete':'未下载成功';
 return (en?(['C04','C05'].includes(r.id)?'IC file saved; assembly data missing':'Reference datasheet saved'): (['C04','C05'].includes(r.id)?'IC 手册已存；模块资料缺失':'已存参考手册'))+' ('+found.length+')';
};
base(sh,'ECE445 · Hardware BOM',en?'2026-09-27 | USD excluding tax/shipping. Blank means unverified, not $0. Selection, procurement and file completeness are separate states.':'2026-09-27 | 金额为 USD，未含税运。空白表示尚未核实，不等于 $0。已确认选型、采购和资料状态相互独立。',
 en?['ID','Subsystem','Part / model','Qty used','Selection status','Procurement status','Units per pack','Pack price USD','Packs required','Purchase subtotal USD','Datasheet','CAD / 3D','Source','Notes']:['ID','模块','器件 / 型号','用量','选型状态','购买 / 领用状态','每包数量','每包价格 USD','所需包数','购置小计 USD','Datasheet','CAD / 3D','来源','备注'],
 data.map(r=>[r.id,r.group,r.part,r.quantity,r.selection,r.purchase,r.units_per_pack,r.pack_price_usd,null,null,dsStatus(r),en?(r.cad?'Library footprint + STEP; dimensions need review':'Exact model not obtained'):(r.cad?'库封装+STEP；待尺寸复核':'未取得准确模型'),r.source,r.notes]),
 [8,13,43,8,29,31,11,15,11,17,34,30,54,75]);
for(let i=6;i<data.length+6;i++){
 sh.getRange(`I${i}`).formulas=[[`=ROUNDUP(D${i}/G${i},0)`]];
 sh.getRange(`J${i}`).formulas=[[`=IF(H${i}="","",H${i}*I${i})`]];
}
sh.getRange(`H6:H${data.length+5}`).setNumberFormat('$0.00');
sh.getRange(`J6:J${data.length+5}`).setNumberFormat('$0.00');
sh.getRange(`E6:E${data.length+5}`).conditionalFormats.add('containsText',{text:en?'pending':'待确认',format:{fill:'#FFF0CB'}});
sh.getRange(`F6:F${data.length+5}`).conditionalFormats.add('containsText',{text:en?'Purchased;':'已购买',format:{fill:'#D8EFDF'}});
sh.getRange(`H6:H${data.length+5}`).format.font.color='#006D38';
const fr=[...refs.map(r=>["components/"+r.path,en?(r.status==='downloaded'?'Downloaded':'Failed / pending'):(r.status==='downloaded'?'已下载':'失败 / 待补'),r.publisher,r.applicability,r.url,r.sha256||r.error||'']),...cad.map(r=>["components/"+r.path,en?'Local library copy':'本地库已复制',r.publisher,r.scope,r.source,r.sha256])];
base(files,en?'File index · Provenance and completeness':'资料索引 · 来源与完整性',en?'Downloaded means the specific file is stored and checked. An IC datasheet is not a module mechanical drawing. STEP provenance is separate.':'“已下载”仅表示该文件已存在并校验；IC datasheet 不能替代模块机械图。STEP 来源单独标注。',
 en?['Local relative path','Status','Publisher','Applicability / limits','Original source','SHA-256 / failure reason']:['本地相对路径','状态','发布者','适用范围 / 限制','原始来源','SHA-256 / 失败原因'],fr,[61,23,30,70,88,75]);
const nr=en?[
 ['Pricing','User confirmed $15 paid for five motor sets. ST MCU 1–9 price table lists $6.79; the page also shows $6.65. Confirm checkout. Current Amazon NFC prices could not be verified.'],
 ['Totals','No complete project total is claimed. Many prices/MPNs remain unknown. Per-row subtotal uses whole purchase packs, not a 3/5 allocation of the motor bundle.'],
 ['Procurement','School availability does not mean collected. ULN2003 kit boards are not two separate SOIC-16 ICs.'],
 ['Prior USB-C','Prior assignment footprint is Connector_USB:USB_C_Receptacle_GCT_USB4085. USB4085-GF-A remains a candidate pending stock/physical verification.'],
 ['Four layers','Four layers retained. Quote, actual stackup, impedance, drill limits and mechanical outline still require confirmation.'],
 ['Omitted blocks','LDO, soft-start switches, Hall sensors, ESD/TVS, HSE load network and final harness connectors are pending. No fictitious complete MPNs are assigned.'],
 ['Interface contract','PIN_ASSIGNMENT_PLAN_EN.md defines logical nets. Generic board-side interfaces do not establish the exact purchased module pin order.'],
 ['Documentation limits','Exact ELEGOO motor geometry/winding specifications remain unavailable. Existing TS-24BYJ48A-25 PDF describes a different motor. NXP PDFs describe the MFRC522/NTAG215 ICs.'],
 ['Fabrication status','This is an editable review iteration. Pending blocks, power-path closure, connector keying and manufacturer rules prevent fabrication release.'],
 ['Revision','2026-09-27. Original DOCX unchanged. Added passives are engineering proposals, not user-confirmed vendor parts or purchased inventory.']
]:[
 ['价格','已知支出 $15 为用户确认的 5 套电机套装。MCU $6.79 是 ST 阶梯参考标价，页面另有 $6.65，结账复核。NFC 当前 Amazon 价格无法读取。'],
 ['总计','不提供伪完整总价：大部分型号/报价未确认。BOM 小计按“所需整包”计算，而不是按 3/5 套装摊销。'],
 ['采购','学校可提供不等于已领用；套装有 ULN2003 板不等于已有两颗 SOIC-16 散片。'],
 ['旧 USB-C','旧项目 footprint：Connector_USB:USB_C_Receptacle_GCT_USB4085。GCT 对应 USB4085-GF-A；作为候选，等待实物/库存确认。'],
 ['四层 PCB','已确认保留四层；费用、实际叠层、阻抗、孔径和板框仍需厂家/机械设计闭合。'],
 ['跳过项','LDO、软启动开关、Hall、ESD/TVS、晶体负载、最终线束/连接器均待确认，不用虚构完整料号。'],
 ['接口约定','PIN_ASSIGNMENT_PLAN_ZH.md 定义本轮逻辑网络；板端通用接口不是外购模块的已核实物理线序。'],
 ['资料边界','ELEGOO 28BYJ-48 精确机械图和绕组规格未得到；已有 TS-24BYJ48A-25 PDF 属于另一个电机。MFRC522/NTAG215 下载的是 NXP IC 文件。'],
 ['投板状态','本轮是可编辑的设计迭代；未选型块、供电闭环、连接器键位和制造规则未完成时，不能标为可投板。'],
 ['更新时间','2026-09-27；原始 DOCX 保留未修改。新增阻容是工程设计建议，不是用户已确认/已购的厂商物料。']
];
base(note,en?'Read me · Open items':'阅读说明 · 未完成项',en?'Use with DESIGN_PROGRESS_EN.md.':'BOM 与 DESIGN_PROGRESS_ZH.md 一起使用。', en?['Topic','Explanation']:['主题','说明'],nr,[23,120]);
wb.recalculate();
await fs.mkdir(path.join(dir,'previews'),{recursive:true});
for(const [s,range,file] of [['BOM','A1:F12','bom'],[files.name,'A1:D12','files'],[note.name,'A1:B15','notes']]){
 const png=await wb.render({sheetName:s,range,scale:1,format:'png'});
 await fs.writeFile(path.join(dir,'previews',file+(en?'_EN':'_ZH')+'.png'),new Uint8Array(await png.arrayBuffer()));
}
const errors=await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A',options:{useRegex:true,maxResults:20},maxChars:2500});
await fs.writeFile(path.join(dir,'previews','verification'+(en?'_EN':'_ZH')+'.json'),JSON.stringify(errors,null,2));
const out=await SpreadsheetFile.exportXlsx(wb);await out.save(path.join(path.dirname(dir),'ECE445_BOM'+(en?'_EN':'_ZH')+'.xlsx'));
console.log('Wrote bilingual BOM variant',en?'EN':'ZH',data.length,'rows;',fr.length,'reference files');
