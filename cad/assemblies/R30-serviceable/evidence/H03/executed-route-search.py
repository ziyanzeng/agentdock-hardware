from pathlib import Path
import sys,json,time,numpy as np
sys.path.insert(0,str(Path('cad/tools').resolve()))
import design_ffc_route as R
p0=np.array([107.4,40,12.7]);d=np.array([1.,0,0]);w=np.array([0.,1,0]);output=[];stats=[]
for label,p1,endd,endw in [('original',[167,11.6,14.7],[0,1,0],[1,0,0]),('clockwise90',[137.6,41,14.7],[1,0,0],[0,-1,0])]:
 for n in range(1,5):
  rows,count=R.candidates(p0,np.array(p1),d,w,np.array(endd,dtype=float),np.array(endw,dtype=float),16,n)
  fits=[]
  for row in rows:
   if row['length']>131:continue
   f=R.make(row,p0,d,w,16);pts=np.array([f(s,u) for s in np.linspace(0,row['length'],121) for u in (-8,0,8)])
   lo=pts.min(0);hi=pts.max(0)
   if lo[1]<2.0 or lo[2]<4 or hi[2]>67 or lo[0]<98:continue
   row['bounds']={'min':lo.tolist(),'max':hi.tolist()};row['orientation']=label;fits.append(row)
  output+=fits
  stats.append(dict(orientation=label,folds=n,frame_sequences=count,solutions_up_to_180mm=len(rows),minimum_length_mm=rows[0]['length'] if rows else None,bounded_solutions_up_to_131mm=len(fits)))
  print(stats[-1],flush=True)
p=Path('cad/assemblies/R30-serviceable/evidence/H03');p.mkdir(exist_ok=True)
(p/'search.json').write_text(json.dumps(dict(source='R30-A40',main_mouth_mm=p0.tolist(),width_reserve_mm=16,minimum_radius_mm=4,maximum_length_screen_mm=131,required_bounds={'xmin':98,'ymin':2,'zmin':4,'zmax':67},method='Finite discrete developable-cylinder family and basic feasible solutions; bounds sampled at 121 stations and 3 across-width positions. Not a global feasibility proof or collision acceptance.',stats=stats,candidates=sorted(output,key=lambda r:r['length'])),indent=2)+'\n')
(p/'executed-route-search.py').write_bytes(Path(__file__).read_bytes())
print('best',sorted(output,key=lambda r:r['length'])[:2])
