"""Run Bambu Studio locally; never connect to or start a printer."""
from pathlib import Path
import argparse
import json
import subprocess
import shutil

CAD = Path(__file__).resolve().parents[1]
OUT = CAD/'prototypes/R29-integrable/slicing/S01-P1S-PLA-04'
SLICER = Path('/Applications/BambuStudio.app/Contents/MacOS/BambuStudio')


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--code', choices=['N3','B3','S10','S14','all'], default='all')
    args=parser.parse_args()
    records=[]
    codes=['N3','B3','S10','S14'] if args.code=='all' else [args.code]
    for code in codes:
        process='process-supported.json' if code in ('N3','B3') else 'process.json'
        base=[str(SLICER),'--datadir','/tmp/agentdock-slicer-config','--debug','2',
              '--load-settings',str(OUT/'profiles/machine.json')+';'+str(OUT/'profiles'/process),
              '--load-filaments',str(OUT/'profiles/filament.json'),
              '--curr-bed-type','Textured PEI Plate','--arrange','0','--orient','0']
        for sliced in [False,True]:
            folder='print' if sliced else 'projects'
            suffix='.gcode.3mf' if sliced else '.3mf'
            output=f'{code}_P1S_PLA_04'+suffix
            job=OUT/'evidence/cli-output'/code/folder
            job.mkdir(parents=True,exist_ok=True)
            cmd=base+(['--slice','0'] if sliced else [])+[
                '--outputdir',str(job),'--export-3mf',output,str(OUT/'inputs'/f'{code}.3mf')]
            log=OUT/'evidence'/f'{code}-{folder}.log'
            with log.open('w') as stream:
                result=subprocess.run(cmd,cwd=OUT,stdout=stream,stderr=subprocess.STDOUT)
            record={'code':code,'sliced':sliced,'returncode':result.returncode,
                    'output':f'{folder}/{output}', 'command':cmd,'log':str(log.relative_to(OUT))}
            records.append(record)
            (OUT/'evidence/slice-commands.json').write_text(json.dumps(records,indent=2)+'\n')
            print(code,folder,result.returncode,flush=True)
            if result.returncode:raise SystemExit(result.returncode)
            shutil.move(str(job/output),str(OUT/folder/output))


if __name__=='__main__':main()
