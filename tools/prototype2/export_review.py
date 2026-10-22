"""Export review PDFs, rendered previews and fitted-component STEP; no fabrication output."""
from pathlib import Path
import subprocess,json,hashlib,os,argparse
ROOT=Path(__file__).resolve().parents[2];CLI='/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli'
projects=['mainboard','voice-a','voice-c','mic-a']
parser=argparse.ArgumentParser();parser.add_argument('--project',choices=projects+['all'],default='all');args=parser.parse_args()
manifest=[]
for name in projects if args.project=='all' else [args.project]:
 p=ROOT/'pcb/prototype2'/name;out=ROOT/'validation/prototype2/review'/name;out.mkdir(parents=True,exist_ok=True)
 commands=[['sch','export','pdf','-o',str(out/'schematic.pdf'),str(p/(name+'.kicad_sch'))],['pcb','export','step','--force','--no-dnp','--subst-models','-o',str(out/(name+'.step')),str(p/(name+'.kicad_pcb'))],['pcb','render','--width','1200','--height','1000','--side','top','--background','opaque','--quality','basic','-o',str(out/'top.png'),str(p/(name+'.kicad_pcb'))]]
 for cmd in commands:
  r=subprocess.run([CLI]+cmd,cwd=ROOT,capture_output=True,text=True,timeout=180);(out/(cmd[0]+'-'+cmd[1]+'.log')).write_text((r.stdout+r.stderr).replace(str(ROOT),'${REPOSITORY}'));assert r.returncode==0,(name,cmd,r.stderr[-1000:]);print(name,cmd[:3],'ok',flush=True)
for name in projects:
 p=ROOT/'pcb/prototype2'/name;out=ROOT/'validation/prototype2/review'/name
 for f in out.iterdir():
  if f.suffix in ['.pdf','.step','.png']:manifest.append(dict(path=str(f.relative_to(ROOT)),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),source_pcb_sha256=hashlib.sha256((p/(name+'.kicad_pcb')).read_bytes()).hexdigest(),source_sch_sha256=hashlib.sha256((p/(name+'.kicad_sch')).read_bytes()).hexdigest()))
(ROOT/'validation/prototype2/review/manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
