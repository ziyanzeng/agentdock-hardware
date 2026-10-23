#!/usr/bin/env python3
"""Repository interface. Repository integrity and hardware readiness are separate results."""
import argparse
import csv
from datetime import datetime, timezone, timedelta
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'tools'))
from repository_paths import historical, archive_errors
TEXT_FIELDS = ('group', 'part', 'selection', 'purchase', 'notes')

def read_json(path):
    return json.loads(historical(ROOT,path).read_text(encoding='utf-8'))

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

def load_catalog():
    rows, zh = read_json('bom/catalog.json'), read_json('bom/zh-CN.json')
    ids = [r['id'] for r in rows]
    if len(ids)!=len(set(ids)) or set(ids)!=set(zh):
        raise ValueError('BOM IDs must be unique and match Chinese translation IDs exactly')
    for row in rows:
        if any(not zh[row['id']].get(k) for k in TEXT_FIELDS):
            raise ValueError('Incomplete Chinese translation: '+row['id'])
        if row['quantity']<0 or row['units_per_pack']<=0:
            raise ValueError('Invalid BOM quantity or pack size: '+row['id'])
        if row['pack_price_usd'] is not None and row['pack_price_usd']<0:
            raise ValueError('Negative BOM price: '+row['id'])
    return sorted(rows,key=lambda x:x['id']),zh

def references():
    return read_json('components/reference_manifest.json')+read_json('components/cad_manifest.json')

def coverage(ids, refs):
    rows=[refs[i] for i in ids]
    saved=sum(r.get('status') in ('downloaded','copied_local_library') and (ROOT/r['path']).is_file() for r in rows)
    return 'not_specified' if not rows else 'available' if saved==len(rows) else 'partial' if saved else 'not_available'

def bom_table(language='en'):
    rows,zh=load_catalog();refs={r['id']:r for r in references()}
    headers=['ID','Group','Part / specification','Quantity','Selection','Procurement','Pack price USD',
             'Units / pack','Unit price USD','Allocated cost USD','Datasheet files','CAD files','Source / purchase link','Checked','Notes']
    if language=='zh':
        headers=['编号','模块','元件 / 规格','数量','选型状态','采购状态','每包价格 USD','每包数量',
                 '单价 USD','分摊成本 USD','Datasheet 文件','CAD 文件','来源 / 购买链接','核对日期','备注']
    status_zh=dict(available='已有文件',partial='部分已有',not_available='尚未取得',not_specified='未指定资料')
    result=[]
    for original in rows:
        r={**original,**(zh[original['id']] if language=='zh' else {})}
        unit=None if r['pack_price_usd'] is None else r['pack_price_usd']/r['units_per_pack']
        ds,cad=coverage(r['reference_ids'],refs),coverage(r['cad_ids'],refs)
        result.append([r['id'],r['group'],r['part'],r['quantity'],r['selection'],r['purchase'],r['pack_price_usd'],r['units_per_pack'],
                       unit,None if unit is None else round(unit*r['quantity'],4),status_zh[ds] if language=='zh' else ds,
                       status_zh[cad] if language=='zh' else cad,r['source'],r['checked'],r['notes']])
    return headers,result

def csv_text(language):
    output=io.StringIO(newline='');headers,rows=bom_table(language)
    writer=csv.writer(output,lineterminator='\n');writer.writerow(headers);writer.writerows(rows)
    return output.getvalue()

def design_inputs():
    paths=sorted(p for p in (ROOT/'pcb').rglob('*') if p.is_file() and 'prototype2' not in p.relative_to(ROOT/'pcb').parts and
                 not any(part.startswith(('.', '~')) or part.endswith('-backups') for part in p.relative_to(ROOT/'pcb').parts) and
                 (p.suffix in ('.kicad_pcb','.kicad_sch','.kicad_pro','.kicad_mod','.kicad_sym') or p.name in ('fp-lib-table','sym-lib-table')))
    paths += [ROOT/'validation/pin_net_intent.json', ROOT/'validation/hall_probe_pin_intent.json', ROOT/'pcb/routing-policy.json',
              ROOT/'tools/kicad_geometry.py', ROOT/'tools/hall_probe_geometry.py', ROOT/'tools/routing_widths.py', ROOT/'tools/hw.py', ROOT/'tools/repository_paths.py']
    return {str(p.relative_to(ROOT)):sha(p) for p in paths}

def evidence_status():
    config=read_json('project.json');path=ROOT/config['paths']['evidence']
    if not path.exists(): return dict(freshness='missing',hardware_checks_passed=False)
    record=read_json(config['paths']['evidence'])
    changed=[n for n,h in record.get('input_sha256',{}).items() if not (ROOT/n).is_file() or sha(ROOT/n)!=h]
    if record.get('input_sha256')!=design_inputs(): changed.append('design input set')
    damaged=[n for n,h in record.get('output_sha256',{}).items() if not (ROOT/n).is_file() or sha(ROOT/n)!=h]
    if record.get('constraints')!={'board_target_mm':config['board_target_mm'],'copper_layers':config['copper_layers']}:
        changed.append('geometry constraints')
    return dict(record,freshness='damaged' if damaged else 'stale' if changed else 'current',changed_inputs=changed,damaged_outputs=damaged)

def status():
    p=read_json('project.json')
    return dict(schema_version=1,project=p['name'],revision=p['revision'],stage=p['stage'],fabrication_ready=p['fabrication_ready'],
                physical_validation_performed=p['physical_validation_performed'],modules=p['modules'],blockers=p['blockers'],paths=p['paths'],evidence=evidence_status())

def summary_markdown(language, prefix=''):
    p=read_json('project.json'); zh=language=='zh'
    if p.get('primary_version')=='v0.2.0':
        return ('**v0.2.0：CAD 与 BOM 已完成，PCB 未收，正在备料；实物验证待执行。**' if zh else
                '**v0.2.0: CAD and BOM complete; PCB not received, parts preparation in progress; physical validation pending.**') +                 f"\n\n[CAD checks]({prefix}validation/prototype2/README.md) · [BOM]({prefix}bom/v0.2.0/README.md)\n"
    e=evidence_status();c=e.get('counts',{})
    return ('**v0.1.0 LDO：PCB 已收，焊接中；实物验证待执行。**' if zh else
            '**v0.1.0 LDO: PCB received, soldering in progress; physical validation pending.**') +             f"\n\nERC {c.get('erc_errors','?')} errors; DRC {c.get('drc_violations','?')} findings; unconnected {c.get('unconnected','?')}. Evidence: `{e['freshness']}`. " +             f"[Native reports]({prefix}validation/verification.json) · [Status]({prefix}STATUS.md)\n"

def generated_status(language):
    p=read_json('project.json');zh=language=='zh';pre='../../' if zh else ''
    lines=['# 当前状态' if zh else '# Current status','',
           '[English](../../STATUS.md) · [首页](README.md)' if zh else '[中文](docs/zh/STATUS.md) · [Home](README.md)','',
           '<!-- Generated by python3 tools/hw.py docs; edit project.json and verification evidence. -->','',summary_markdown(language,pre),
           '## v0.1.0 继承电路与待测项' if zh else '## v0.1.0 inherited circuit and pending tests','',
           '| 模块 | 状态 | 已有内容 / 待完成 | 待办 |' if zh else '| Module | State | Implemented / remaining | Work items |','|---|---|---|---|']
    blockers={b['id']:b for b in p['blockers']}
    for m in p['modules']:
        links=', '.join(f"[{key}]({blockers[key]['issue_url']})" if blockers[key]['issue_url'] else key for key in m['blockers'])
        lines.append('| '+' | '.join([m['name_zh' if zh else 'name'],m['status_zh' if zh else 'status'],m['summary_zh' if zh else 'summary'],links])+' |')
    lines += ['',
              'Prototype 2 开发副本、独立验证与 BOM：' if zh else 'Prototype 2 development copies, separate validation and BOM:',
              (f'[CAD]({pre}pcb/prototype2/README.md) · [Review]({pre}validation/prototype2/README.md) · [BOM]({pre}bom/v0.2.0/README.md)' if (ROOT/'pcb/prototype2').is_dir() else '[v0.2.0 development branch](https://github.com/ziyanzeng/agentdock-hardware/tree/hw/v0.2.0-voice)'),
              'Prototype 1 基线保持不变；Prototype 2 尚未合入 main。' if zh else 'Prototype 1 remains the frozen baseline; Prototype 2 has not been merged into main.',
              '', '## 当前阻塞项' if zh else '## Open blockers','']
    for b in p['blockers']:
        title=b['title_zh' if zh else 'title']
        if b['issue_url']:title=f"[{title}]({b['issue_url']})"
        lines.append(f"- [ ] **{b['priority']} — {title}**: {b['description_zh' if zh else 'description']}")
    lines += ['','## 证据适用范围' if zh else '## Evidence scope','',
              '已选 LDO 主板包含电源保护、VBUS 检测、电机/NFC/Hall 接口及独立 Hall 探头。零未连接不代表实测、最终线束或制造验收通过；两条可见 USB 丝印板边警告为本设计基线接受项。' if zh else
              'The selected LDO mainboard includes power/protection, VBUS sensing, motor/NFC/Hall interfaces and the separate Hall probe. Zero unconnected items does not establish physical validation, final harness acceptance or fabrication readiness. The two visible USB silkscreen edge warnings are accepted for this design baseline.','',
              '`check` 验证仓库一致性；`verify` 执行硬件检查。保留的两条丝印警告使严格的 `verify` 返回 1；需阅读报告，不能只看退出码。' if zh else
              '`check` verifies repository integrity; `verify` runs hardware checks. The two retained silkscreen warnings make strict `verify` return 1; inspect the report, not just the exit code.','',
              '[装配验证](assembly-validation.md) · [验证范围和忽略项](validation.md)' if zh else
              '[Assembly and validation](docs/assembly-validation.md) · [Verification scope and ignored checks](validation/README.md)','']
    return '\n'.join(lines)

def docs_outputs():
    outputs={'STATUS.md':generated_status('en'),'docs/zh/STATUS.md':generated_status('zh'),
             'components/INDEX.md':reference_index(False),'docs/zh/component-index.md':reference_index(True)}
    for path,lang,prefix in [('README.md','en',''),('docs/zh/README.md','zh','../../')]:
        if (ROOT/path).exists():
            outputs[path]=re.sub(r'(?s)(<!-- status:start -->\n).*?(<!-- status:end -->)',
                                lambda m:m[1]+summary_markdown(lang,prefix)+'\n'+m[2],(ROOT/path).read_text())
    return outputs

def reference_index(zh):
    pre='../../' if zh else '../'
    lines=['# 元件资料索引' if zh else '# Component file index','',
           '[English](../../components/INDEX.md) · [BOM](bom.md)' if zh else '[中文](../docs/zh/component-index.md) · [BOM](../bom/README.md)','',
           '<!-- Generated from reference_manifest.json and cad_manifest.json by hw.py docs. -->','',
           '下载失败的条目保留为记录；只有已保存的文件提供本地链接。第三方适用范围说明保留英文来源措辞。' if zh else
           'Failed attempts remain recorded; only saved files have local links. IC/package references do not establish external-module geometry.','',
           '| ID | 文件 / File | 状态 / Status | 来源 / Source | 适用范围 / Applicability |','|---|---|---|---|---|']
    for r in references():
        saved=r['status'] in ('downloaded','copied_local_library') and (ROOT/r['path']).is_file()
        file=f"[{r['path']}]({pre+r['path']})" if saved else '`'+r['path']+'`'
        source=f"[{r.get('publisher','Source')}]({r['url']})" if r.get('url') else r.get('publisher','KiCad library')
        scope=r.get('applicability',r.get('scope','')).replace('|','/')
        lines.append(f"| {r['id']} | {file} | {r['status']} | {source} | {scope} |")
    lines += ['','[资料归属](component-notice.md)' if zh else '[Attribution and licenses](NOTICE.md)','']
    return '\n'.join(lines)

def repo_files():
    run=subprocess.run(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT,capture_output=True,check=True)
    return [ROOT/p for p in set(run.stdout.decode().split('\0')) if p and (ROOT/p).is_file()]

def check_links(files):
    errors=[]
    for file in files:
        if file.suffix!='.md':continue
        # Immutable original pages retain their historical relative-link context.
        # Their bytes are checked by archive_errors; navigable reading copies are
        # checked normally below.
        if file.is_relative_to(ROOT/'archive/frozen-inputs'):continue
        text=re.sub(r'```.*?```','',file.read_text(),flags=re.S)
        for raw in re.findall(r'\]\(([^)]+)\)',text):
            url=raw.split(' "')[0].strip('<>')
            if re.match(r'[a-z]+:|#',url):continue
            path,_,anchor=urllib.parse.unquote(url).partition('#')
            target=ROOT/path.lstrip('/') if path.startswith('/') else file.parent/path
            if not target.exists():errors.append(f'{file.relative_to(ROOT)}: broken link {raw}')
            elif anchor and target.suffix=='.md':
                headers=re.findall(r'^#{1,6}\s+(.+)$',target.read_text(),re.M)
                slugs=[re.sub(r'[^\w\- ]','',h.lower()).replace(' ','-') for h in headers]
                if anchor not in slugs:errors.append(f'{file.relative_to(ROOT)}: missing anchor {raw}')
    return errors

def xlsx_values(path):
    ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
    with zipfile.ZipFile(path) as z:
        sheet=ET.fromstring(z.read('xl/worksheets/sheet1.xml'));values={}
        for cell in sheet.findall('.//s:c',ns):
            if cell.get('t')=='inlineStr':
                node=cell.find('s:is',ns);value='' if node is None else ''.join(node.itertext())
            else:
                v=cell.find('s:v',ns);value=None if v is None else v.text
                if value and cell.get('r','').startswith('N'):
                    value=(datetime(1899,12,30)+timedelta(days=float(value))).strftime('%Y-%m-%d')
            values[cell.get('r')]=value
        return values

def check_bom():
    errors=[];rows,zh=load_catalog();refs=references();ids=[r['id'] for r in refs]
    if len(ids)!=len(set(ids)):errors.append('Duplicate reference IDs')
    for row in rows:
        for key in row['reference_ids']+row['cad_ids']:
            if key not in ids:errors.append('Unknown reference ID: '+key)
    for r in refs:
        if r['status'] in ('downloaded','copied_local_library'):
            p=ROOT/r['path']
            if not p.is_file() or sha(p)!=r['sha256']:errors.append('Reference hash mismatch: '+r['path'])
    if errors:return errors
    for language,suffix in [('en',''),('zh','.zh-CN')]:
        if historical(ROOT,f'bom/BOM{suffix}.csv').read_text()!=csv_text(language):errors.append('BOM CSV drift: '+language)
        _,rows=bom_table(language);values=xlsx_values(historical(ROOT,f'bom/BOM{suffix}.xlsx'))
        for i,row in enumerate(rows,6):
            for j,expected in enumerate(row):
                actual=values.get(f'{chr(65+j)}{i}')
                if expected is None or expected=='':ok=actual in (None,'')
                elif isinstance(expected,(int,float)):ok=actual is not None and abs(float(actual)-expected)<1e-8
                else:ok=actual==str(expected)
                if not ok:errors.append(f'BOM workbook drift: {language} {chr(65+j)}{i}')
    return errors

def check():
    errors=[]
    try:
        errors+=archive_errors(ROOT)
        errors+=check_bom()
        current_bom=subprocess.run([sys.executable,str(ROOT/'tools/bom_versions.py'),'--check'],cwd=ROOT,capture_output=True,text=True)
        if current_bom.returncode:errors.append('Current BOM verification failed: '+current_bom.stdout+current_bom.stderr)
        for en,zh in read_json('docs/translations.json').items():
            for path in (en,zh):
                if not (ROOT/path).is_file():errors.append('Missing language document: '+path)
        for path,expected in docs_outputs().items():
            if (ROOT/path).read_text()!=expected:errors.append('Generated document drift: '+path)
        e=evidence_status()
        if e['freshness']!='current':errors.append('Verification evidence is '+e['freshness'])
        p=read_json('project.json')
        if p['fabrication_ready'] or p['physical_validation_performed']:
            errors.append('The design requires a new reviewed acceptance record before fabrication or physical acceptance can be claimed')
        errors+=check_links(repo_files())
    except (KeyError,ValueError,OSError,zipfile.BadZipFile) as exc:errors.append(str(exc))
    return dict(schema_version=1,repository_integrity_passed=not errors,errors=errors,hardware_readiness='review_only',fabrication_ready=False)

def discover_tools():
    cli=os.environ.get('KICAD_CLI') or shutil.which('kicad-cli');mac=Path('/Applications/KiCad/KiCad.app/Contents')
    if not cli and (mac/'MacOS/kicad-cli').is_file():cli=str(mac/'MacOS/kicad-cli')
    python=os.environ.get('KICAD_PYTHON')
    if not python:
        bundled=mac/'Frameworks/Python.framework/Versions/3.9/bin/python3.9'
        python=str(bundled) if bundled.is_file() else sys.executable
    if not cli:raise RuntimeError('KiCad CLI missing. Install KiCad 10.0.6 or set KICAD_CLI.')
    return cli,python

def drc_counts(report):
    # Keep approved exclusions visible without reporting them as unresolved findings.
    result={}
    for source,target in [('violations','drc_violations'),('unconnected_items','unconnected'),('schematic_parity','schematic_parity')]:
        result[target]=sum(not v.get('excluded',False) for v in report[source])
    result['drc_exclusions']=sum(v.get('excluded',False) for key in ('violations','unconnected_items','schematic_parity') for v in report[key])
    return result


def verify(record=False):
    cli,python=discover_tools();p=read_json('project.json')
    version=subprocess.run([cli,'version'],capture_output=True,text=True,check=True).stdout.strip()
    if version!=p['kicad_version']:raise RuntimeError(f'Expected KiCad {p["kicad_version"]}; found {version}')
    before=design_inputs()
    with tempfile.TemporaryDirectory(prefix='agentdock-verify-') as d:
        out=Path(d)
        commands=[
            [cli,'sch','erc','--format','json','--severity-all','--exit-code-violations','-o',str(out/'erc.json'),str(ROOT/p['paths']['schematic'])],
            [cli,'pcb','drc','--format','json','--schematic-parity','--severity-all','--exit-code-violations','-o',str(out/'drc.json'),str(ROOT/p['paths']['pcb'])],
            [python,str(ROOT/'tools/kicad_geometry.py'),str(ROOT),str(out/'geometry.json')],
            [cli,'sch','erc','--format','json','--severity-all','--exit-code-violations','-o',str(out/'hall_probe_erc.json'),str(ROOT/'pcb/hall_probe.kicad_sch')],
            [cli,'pcb','drc','--format','json','--schematic-parity','--severity-all','--exit-code-violations','-o',str(out/'hall_probe_drc.json'),str(ROOT/'pcb/hall_probe.kicad_pcb')],
            [python,str(ROOT/'tools/hall_probe_geometry.py'),str(ROOT),str(out/'hall_probe_geometry.json')]]
        logs=[]
        for command,name in zip(commands,['erc','drc','geometry','hall_probe_erc','hall_probe_drc','hall_probe_geometry']):
            run=subprocess.run(command,cwd=ROOT,capture_output=True,text=True)
            expected_codes=(0,1) if name.endswith('geometry') else (0,5)
            if run.returncode not in expected_codes:
                raise RuntimeError(f'{name} tool failed (exit {run.returncode}): {(run.stderr+run.stdout)[-1500:]}')
            if not (out/f'{name}.json').exists():raise RuntimeError(f'{name} produced no report (exit {run.returncode}): {(run.stderr+run.stdout)[-1500:]}')
            logs.append(dict(name=name,command=[s.replace(str(ROOT),'${REPO}').replace(d,'${OUTPUT}') for s in command],exit_code=run.returncode))
        if before!=design_inputs():raise RuntimeError('Design inputs changed during verification; record refused')
        erc=json.loads((out/'erc.json').read_text());drc=json.loads((out/'drc.json').read_text());geo=json.loads((out/'geometry.json').read_text())
        findings=[v for sheet in erc['sheets'] for v in sheet['violations']]
        counts=dict(erc_errors=sum(v['severity']=='error' for v in findings),erc_warnings=sum(v['severity']=='warning' for v in findings),
                    **drc_counts(drc))
        passed=not any(v for key,v in counts.items() if key!='drc_exclusions') and geo['passed'] and all(
            l['exit_code']==0 or (l['name']=='drc' and l['exit_code']==5 and counts['drc_exclusions']>0) for l in logs)
        probe_erc=json.loads((out/'hall_probe_erc.json').read_text());probe_drc=json.loads((out/'hall_probe_drc.json').read_text());probe_geo=json.loads((out/'hall_probe_geometry.json').read_text())
        probe_findings=[v for sheet in probe_erc['sheets'] for v in sheet['violations']]
        probe_counts=dict(erc_errors=sum(v['severity']=='error' for v in probe_findings),erc_warnings=sum(v['severity']=='warning' for v in probe_findings),**drc_counts(probe_drc))
        passed=passed and not any(probe_counts.values()) and probe_geo['passed']
        result=dict(schema_version=1,revision=p['revision'],checked_at=datetime.now(timezone.utc).isoformat(),kicad_version=version,
                    source_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),input_sha256=before,
                    constraints={'board_target_mm':p['board_target_mm'],'copper_layers':p['copper_layers']},commands=logs,counts=counts,
                    geometry=geo,hall_probe={'counts':probe_counts,'geometry':probe_geo},ignored_drc_categories=drc.get('ignored_checks',[]),hardware_checks_passed=passed,
                    fabrication_ready=False,physical_validation_performed=False)
        if record:
            outputs={}
            for name in ['erc.json','drc.json','geometry.json','hall_probe_erc.json','hall_probe_drc.json','hall_probe_geometry.json']:
                target=ROOT/'validation'/name;shutil.copyfile(out/name,target);outputs[str(target.relative_to(ROOT))]=sha(target)
            result['output_sha256']=outputs;write_json(ROOT/p['paths']['evidence'],result)
        return result

def main():
    parser=argparse.ArgumentParser(description=__doc__);sub=parser.add_subparsers(dest='command',required=True)
    for name in ['status','check']:sub.add_parser(name).add_argument('--json',action='store_true')
    sub.add_parser('bom').add_argument('--check',action='store_true')
    sub.add_parser('docs').add_argument('--check',action='store_true')
    v=sub.add_parser('verify');v.add_argument('--record',action='store_true');v.add_argument('--json',action='store_true')
    v.add_argument('--project',default='prototype1',choices=['prototype1','prototype2','mainboard','voice-a','voice-c','mic-a'])
    args=parser.parse_args()
    try:
        if args.command=='status':
            result=status();print(json.dumps(result,ensure_ascii=False,indent=2) if args.json else
                f"{result['project']} {result['revision']} / {result['stage']}\nEvidence: {result['evidence']['freshness']}\nOpen design blockers: {len(result['blockers'])}\nFabrication ready: no\nStart: README.md → STATUS.md → docs/interfaces.md")
            return 0
        if args.command=='check':
            result=check();print(json.dumps(result,ensure_ascii=False,indent=2));return 0 if result['repository_integrity_passed'] else 1
        if args.command=='verify':
            if args.project!='prototype1':
                cmd=[sys.executable,str(ROOT/'tools/prototype2/verify.py'),'--project','all' if args.project=='prototype2' else args.project]
                if args.record:cmd.append('--record')
                return subprocess.call(cmd,cwd=ROOT)
            result=verify(args.record);print(json.dumps(result,ensure_ascii=False,indent=2));return 0 if result['hardware_checks_passed'] else 1
        if args.command=='docs':
            outputs=docs_outputs();drift=[p for p,t in outputs.items() if not (ROOT/p).exists() or (ROOT/p).read_text()!=t]
            if not args.check:
                for p,t in outputs.items():(ROOT/p).write_text(t)
            print(json.dumps({'generated_documents':list(outputs),'drift':drift},indent=2));return 1 if args.check and drift else 0
        if args.command=='bom':
            cmd=[sys.executable,str(ROOT/'tools/bom_versions.py')]
            if args.check:cmd.append('--check')
            return subprocess.call(cmd,cwd=ROOT)
    except (RuntimeError,OSError,ValueError,subprocess.CalledProcessError,KeyError) as exc:
        print(json.dumps({'schema_version':1,'error':str(exc),'completed':False}),file=sys.stderr);return 2

if __name__=='__main__':raise SystemExit(main())
