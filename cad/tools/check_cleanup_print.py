"""Check the actual X1C outputs and compare the two support print directions."""
from pathlib import Path
import json
from check_p02_print import inspect
CAD=Path(__file__).resolve().parents[1];OUT=CAD/'prototypes/P05-cleanup'
def main():
 rows=[]
 for code,count in [('NFC',6),('B4_X',19),('B4_Y',19),('FLIP_STUDY',1)]:
  path=OUT/'print'/(code+'_X1C_PLA_04.gcode.3mf')
  r=inspect(OUT,path,count,code,'Bambu Lab X1 Carbon')
  result=json.loads((OUT/'evidence/cli-output'/code/'print/result.json').read_text());assert result['return_code']==0
  plate=result['sliced_plates'][0];r['warnings']=plate['warning_message'];r['support_feature_seconds']=sum(v for k,v in plate['feature_type_times'].items() if k.startswith('Support'));r['code']=code
  rows.append(r)
 (OUT/'evidence/toolpath-qa.json').write_text(json.dumps({'digital_checks_pass':True,'plates':rows,'physical_validation':False,'selection_pending_visual_review':True},indent=2)+'\n')
 print(json.dumps([{k:r[k] for k in ('code','grams','print_seconds','support_feature_seconds','warnings')} for r in rows],indent=2))
if __name__=='__main__':main()
