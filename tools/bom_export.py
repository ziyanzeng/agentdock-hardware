"""Portable BOM export. Edit catalog JSON; workbooks are review outputs."""
from datetime import datetime
import io
import json
import math
from pathlib import Path
import xml.etree.ElementTree as ET
import zipfile

def export(root):
    import hw
    hw.ROOT=root
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Alignment, Font, PatternFill
        from openpyxl.utils import get_column_letter
        from openpyxl.workbook.properties import CalcProperties
    except ImportError as exc:
        raise RuntimeError('BOM export requires: python3 -m pip install -r tools/requirements.txt') from exc
    for language,suffix in [('en',''),('zh','.zh-CN')]:
        headers,rows=hw.bom_table(language);zh=language=='zh'
        book=Workbook();sheet=book.active;sheet.title='BOM'
        sheet['A2']='AgentDock 硬件 BOM' if zh else 'AgentDock Hardware BOM'
        sheet['A2'].font=Font(name='Arial',size=18,bold=True,color='183246')
        sheet.row_dimensions[2].height=30
        sheet.row_dimensions[3].height=22
        sheet.row_dimensions[4].height=22
        sheet.merge_cells('A3:O3');sheet['A3']='R1 审阅版；报价截至原记录日期，税费与运费未计入。' if zh else 'R1 review; prices retain their original checked dates and exclude tax/shipping.'
        sheet.merge_cells('A4:O4');sheet['A4']='分摊成本不等于采购现金支出；空白价格为未知。资料存在不代表选型或机械适配已确认。' if zh else 'Allocated cost is not purchase cash outlay; blank prices are unknown. Saved files do not establish selection or fit.'
        for j,value in enumerate(headers,1):sheet.cell(5,j,value)
        caches={}
        for i,row in enumerate(rows,6):
            for j,value in enumerate(row,1):sheet.cell(i,j,value)
            sheet.cell(i,9,f'=IF(G{i}="","",G{i}/H{i})')
            sheet.cell(i,10,f'=IF(I{i}="","",I{i}*D{i})')
            caches[f'I{i}']=row[8];caches[f'J{i}']=row[9]
            sheet.cell(i,14,datetime.strptime(row[13],'%Y-%m-%d')).number_format='yyyy-mm-dd'
            if row[12]:sheet.cell(i,13).hyperlink=row[12]
            for j in (7,9,10):sheet.cell(i,j).number_format='"$"0.00'
            widths_for_text={1:10,2:18,3:42,5:36,6:34,13:52,15:76}
            lines=max(math.ceil(sum(2 if ord(c)>255 else 1 for c in str(row[j-1]))/width)
                      for j,width in widths_for_text.items())
            sheet.row_dimensions[i].height=max(34,lines*15+10)
        last=5+len(rows);total=last+2
        sheet.cell(total,8,'已知分摊小计' if zh else 'Known allocated subtotal')
        sheet.cell(total,10,f'=SUM(J6:J{last})');sheet.cell(total,10).number_format='"$"0.00'
        caches[f'J{total}']=sum(r[9] for r in rows if r[9] is not None)
        sheet.cell(total+1,8,'不是完整预算' if zh else 'Not a complete budget')
        sheet.freeze_panes='D6';sheet.auto_filter.ref=f'A5:O{last}'
        widths=[10,18,42,10,36,34,16,13,16,19,20,20,52,16,76]
        for j,width in enumerate(widths,1):sheet.column_dimensions[get_column_letter(j)].width=width
        sheet.row_dimensions[5].height=34
        files=book.create_sheet('资料索引' if zh else 'Files')
        file_headers=['编号','文件路径（仓库相对）','状态','发布者','来源','适用范围'] if zh else ['ID','Repository path','Status','Publisher','Source','Applicability']
        files.append(file_headers)
        for r in hw.references():files.append([r['id'],r['path'],r['status'],r.get('publisher',''),r.get('url',r.get('source','')),r.get('applicability',r.get('scope',''))])
        for col,width in zip('ABCDEF',[12,82,30,32,85,95]):files.column_dimensions[col].width=width
        files.freeze_panes='C2';files.auto_filter.ref=files.dimensions
        for i in range(2,files.max_row+1):files.row_dimensions[i].height=54
        notes=book.create_sheet('使用说明' if zh else 'Read me')
        notes.append(['主题' if zh else 'Topic','说明' if zh else 'Guidance'])
        notes_rows=[
            ('Editing','Edit bom/catalog.json and the matching ID in bom/zh-CN.json, then run python3 tools/hw.py bom.','编辑','修改 bom/catalog.json 与 bom/zh-CN.json 对应 ID，然后运行 python3 tools/hw.py bom。'),
            ('Selection','Confirmed function, family and exact MPN are different. Read the selection and notes columns.','选型','功能、系列和完整料号确认程度不同；需一起阅读选型与备注。'),
            ('Purchase','The five-set motor bundle was reported purchased for $15; one set is photo-verified and total stock needs counting. School catalog stock is not pickup confirmation.','采购','用户报告五套电机套装已购、合计 $15；照片核实至少一套，总库存待清点。学校目录库存不等于已领用。'),
            ('Prices','Blank is unknown, not zero. Unit price = pack price / units per pack; allocated cost = unit price × quantity. No total project budget is established.','价格','空白为未知，不是零。单价 = 包价 / 每包数量；分摊成本 = 单价 × 数量。尚无完整项目预算。'),
            ('Files','File coverage refers to saved references. IC and package files do not prove purchased module geometry. Failed downloads remain visible in the file index.','文件','资料状态只反映已存文件；IC 或封装文件不能证明所购模块几何。失败下载保留在索引中。'),
            ('Design','Use STATUS.md and docs/sensor-implementation.md. USB4085 is selected; HiLetgo NFC and DRV5023 Hall are ordered. NFC buffer, Hall probe and simple peripherals are drawn candidates; exact parts and physical checks remain open. D1-D4 use 0805 SMD LEDs, MPN/source TBD. Power/protection remains deferred.','设计','参阅 STATUS.md 和 docs/zh/sensor-implementation.md。USB4085已选定，HiLetgo NFC与DRV5023 Hall已下单；缓冲器、Hall探头及简单外围已画，完整料号与实测待完成。D1–D4为0805贴片LED，型号/供货待定；电源和保护仍待讨论。')]
        for a,b,c,d in notes_rows:notes.append([c,d] if zh else [a,b])
        notes.column_dimensions['A'].width=18;notes.column_dimensions['B'].width=120
        for i in range(2,notes.max_row+1):notes.row_dimensions[i].height=44
        for ws in book:
            ws.sheet_view.showGridLines=False
            header=5 if ws.title=='BOM' else 1
            for row in ws.iter_rows(min_row=header):
                for cell in row:
                    cell.font=Font(name='Arial',size=11,color='172B40')
                    cell.alignment=Alignment(vertical='top',wrap_text=True)
                    if ws.title=='BOM' and cell.row>header:
                        cell.alignment=Alignment(vertical='center',wrap_text=True,indent=1,
                                                 horizontal='right' if cell.column in (7,9,10) else 'center' if cell.column in (4,8) else 'left')
                    if cell.row==header:
                        cell.fill=PatternFill('solid',fgColor='263F50');cell.font=Font(name='Arial',size=11,bold=True,color='FFFFFF')
                    elif cell.row%2==0:cell.fill=PatternFill('solid',fgColor='F3F5F6')
        book.calculation=CalcProperties(calcId=191029,fullCalcOnLoad=True)
        data=io.BytesIO();book.save(data)
        # Populate simple formula caches so previewers display the same independently computed values.
        ns='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
        target=root/f'bom/BOM{suffix}.xlsx'
        with zipfile.ZipFile(data) as source,zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as dest:
            for name in source.namelist():
                payload=source.read(name)
                if name=='xl/worksheets/sheet1.xml':
                    tree=ET.fromstring(payload)
                    for cell in tree.iter('{'+ns+'}c'):
                        if cell.get('r') in caches:
                            value=caches[cell.get('r')];v=cell.find('{'+ns+'}v')
                            if v is None:v=ET.SubElement(cell,'{'+ns+'}v')
                            v.text='' if value is None else str(value)
                    payload=ET.tostring(tree,encoding='utf-8')
                dest.writestr(name,payload)
        (root/f'bom/BOM{suffix}.csv').write_text(hw.csv_text(language),encoding='utf-8')
        print(target.relative_to(root))
