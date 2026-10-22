"""Run project-scoped KiCad checks without editing CAD; reports never imply bench acceptance."""
import argparse,json,hashlib,subprocess,datetime,os,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];P2=ROOT/'pcb/prototype2'
CLI='/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli'
PROJECTS=['mainboard','voice-a','voice-c','mic-a']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def inputs(name):
 paths=list((P2/name).rglob('*'))+list((P2/'libraries').rglob('*'))+list((ROOT/'components/prototype2/models').rglob('*'))+[P2/'interface.json',Path(__file__)]
 return {str(p.relative_to(ROOT)):sha(p) for p in sorted(paths) if p.is_file() and (p.suffix in ['.kicad_sch','.kicad_pcb','.kicad_pro','.kicad_sym','.kicad_mod','.json','.step','.stp','.py'] or p.name in ['fp-lib-table','sym-lib-table']) and not p.name.endswith('prl')}
def verify(name,mode,record=False):
 out=ROOT/('validation/prototype2' if record else '.local/prototype2/checks')/name;out.mkdir(parents=True,exist_ok=True)
 before=inputs(name);logs=[];results={};version=subprocess.check_output([CLI,'version'],text=True).strip();assert version=='10.0.6',version
 env=dict(os.environ);env['FONTCONFIG_FILE']=str(ROOT/'.local/prototype2/fonts.conf')
 for m in (['erc','drc'] if mode=='all' else [mode]):
  file=out/(m+'.json');file.unlink(missing_ok=True)
  cmd=[CLI,'sch' if m=='erc' else 'pcb',m,'--format','json','--severity-all','--exit-code-violations']
  if m=='drc':cmd+=['--schematic-parity']
  cmd+=['-o',str(file),str(P2/name/(name+('.kicad_sch' if m=='erc' else '.kicad_pcb')))]
  r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,env=env)
  log={'check':m,'exit_code':r.returncode,'output':(r.stdout+r.stderr)[-3000:]};logs.append(log)
  if file.exists():
   a=json.loads(file.read_text());v=[v for s in a['sheets'] for v in s['violations']] if m=='erc' else a['violations']
   results[m]={'errors':sum(vv['severity']=='error' for vv in v),'warnings':sum(vv['severity']=='warning' for vv in v),'report_sha256':sha(file)}
   if m=='drc':results[m].update(unconnected=len(a['unconnected_items']),schematic_parity=len(a['schematic_parity']))
  else:results[m]={'tool_failure':r.returncode}
 assert before==inputs(name),'CAD changed during validation'
 ok=all(not sum(v for k,v in a.items() if k!='report_sha256') for a in results.values())
 result={'project':name,'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'kicad_version':version,'input_sha256':before,'checks':results,'commands':logs,'checks_passed':ok,'cad_complete':False,'physical_validation_performed':False,'fabrication_ready':False}
 (out/'evidence.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'project':name,'checks':results,'passed':ok}))
 return ok
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--project',required=True,choices=PROJECTS+['all']);p.add_argument('--mode',choices=['erc','drc','all'],default='all');p.add_argument('--record',action='store_true');a=p.parse_args()
 good=True
 for n in PROJECTS if a.project=='all' else [a.project]:good=verify(n,a.mode,a.record) and good
 raise SystemExit(0 if good else 1)
