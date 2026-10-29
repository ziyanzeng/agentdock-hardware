"""Inspect actual local slice outputs and retain support findings without a print pass."""
from pathlib import Path
import json
from check_p02_print import inspect
from review_r31_print import OUT

def main():
 plan=json.loads((OUT/'evidence/slice-plan.json').read_text());rows=[]
 for job in plan['jobs']:
  code=job['code'];path=OUT/'sliced-study'/(code+'_review.gcode.3mf')
  r=inspect(OUT,path,1,code,'Bambu Lab X1 Carbon')
  result=json.loads((OUT/'evidence/cli-output'/code/'result.json').read_text());assert result['return_code']==0
  plate=result['sliced_plates'][0]
  r.update({'code':code,'members':job['members'],'warnings':plate['warning_message'],
            'support_feature_seconds':sum(v for k,v in plate['feature_type_times'].items() if k.startswith('Support'))})
  rows.append(r)
 report={'all_outputs_readable_and_within_review_bed_bounds':True,'jobs':rows,
         'physical_validation':False,'print_release':False,
         'limits':['Successful slicing is not support removal, layer strength, dimensional fit or operational acceptance.',
                   'Representatives share only meshes equal after 0.001 mm rounding; all 143 original bodies were separately checked for closed mesh and volume.']}
 (OUT/'evidence/toolpath-review.json').write_text(json.dumps(report,indent=2)+'\n')
 for r in rows:print(r['code'],'support',r['support_used'],r['support_feature_seconds'],'s',r['grams'],'g','warning',r['warnings'])

if __name__=='__main__':main()
