"""Check the P04 conditional plate using the established toolpath validator."""
from pathlib import Path
import json
from check_p02_print import inspect
CAD=Path(__file__).resolve().parents[1]
OUT=CAD/'prototypes/P04-mic-guides'
row=inspect(OUT,OUT/'print/P04_P1S_PLA_04.gcode.3mf',3,'P04')
report=json.loads((OUT/'evidence/cli-output/print/result.json').read_text())
assert report['return_code']==0
plate=report['sliced_plates'][0]
assert plate['warning_message']==''
row['support_feature_seconds']=sum(v for k,v in plate['feature_type_times'].items() if k.startswith('Support'))
row['pass']=True
(OUT/'evidence/toolpath-qa.json').write_text(json.dumps(row,indent=2)+'\n')
print(json.dumps(row,indent=2))
