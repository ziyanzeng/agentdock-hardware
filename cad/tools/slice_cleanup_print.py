"""Slice local X1C trials and orientation evidence; never communicate with a printer."""
from pathlib import Path
import argparse,json,subprocess,shutil
CAD=Path(__file__).resolve().parents[1];OUT=CAD/'prototypes/P05-cleanup'
SLICER=Path('/Applications/BambuStudio.app/Contents/MacOS/BambuStudio')
def main():
 p=argparse.ArgumentParser();p.add_argument('--codes',nargs='+',default=['NFC','B4_X','B4_Y','FLIP_STUDY']);a=p.parse_args();records=[]
 for code in a.codes:
  for sliced in (False,True):
   folder='print' if sliced else 'projects';name=code+'_X1C_PLA_04'+('.gcode.3mf' if sliced else '.3mf');job=OUT/'evidence/cli-output'/code/folder;job.mkdir(parents=True,exist_ok=True)
   cmd=[str(SLICER),'--datadir','/tmp/agentdock-x1c-cleanup-config','--debug','2','--load-settings',str(OUT/'profiles/machine.json')+';'+str(OUT/'profiles/process-supported.json'),'--load-filaments',str(OUT/'profiles/filament.json'),'--curr-bed-type','Textured PEI Plate','--arrange','0','--orient','0']+(['--slice','0'] if sliced else [])+['--outputdir',str(job),'--export-3mf',name,str(OUT/'inputs'/(code+'.3mf'))]
   with (OUT/'evidence'/(code+'-'+folder+'.log')).open('w') as f:r=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT)
   records.append({'code':code,'sliced':sliced,'returncode':r.returncode,'command':cmd});(OUT/'evidence/slice-commands.json').write_text(json.dumps(records,indent=2)+'\n');print(code,folder,r.returncode,flush=True)
   if r.returncode:raise SystemExit(r.returncode)
   shutil.move(str(job/name),str(OUT/folder/name))
if __name__=='__main__':main()
