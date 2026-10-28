"""Compare support occupancy around the five small front-cover optical apertures."""
from pathlib import Path
import sys,json,math,zipfile
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check_s01_toolpaths import paths
O=Path(__file__).resolve().parents[1]/'assemblies/R30-serviceable/manufacturing/P03-shell-study'
export=json.loads((O/'evidence/orientations.json').read_text());meshes=json.loads((O/'evidence/mesh-and-profile-qa.json').read_text())['meshes'];res=[]
for ori in export['orientations']:
 if ori['part']!='FRONT_R':continue
 placement=next(x['plate_translation_xy_mm'] for x in meshes if x['orientation']==ori['name']);a=math.radians(ori['rotation_x_deg']);t=ori['translation_after_rotation_mm']
 with zipfile.ZipFile(O/'sliced-study'/(ori['name']+'_study.gcode.3mf')) as f:seg=paths(f.read('Metadata/plate_1.gcode').decode())
 bores=[]
 for x in [140,151,166,181,196]:
  cx=x+t[0]+placement[0];cy=69*math.cos(a)-70*math.sin(a)+t[1]+placement[1]
  z0=min(68*math.cos(a)+t[2],72*math.cos(a)+t[2]);z1=max(68*math.cos(a)+t[2],72*math.cos(a)+t[2])
  hits=[]
  for s in seg:
   if not s['role'].startswith('Support') or not z0<=s['z']<=z1:continue
   for p,q in zip(s['points'],s['points'][1:]):
    dx=q[0]-p[0];dy=q[1]-p[1];u=max(0,min(1,((cx-p[0])*dx+(cy-p[1])*dy)/(dx*dx+dy*dy))) if dx or dy else 0
    d=math.hypot(p[0]+u*dx-cx,p[1]+u*dy-cy)
    # Conservative entire counterbore radius plus path half-width.
    if d<1.9+s['width']/2:hits.append(s['z'])
  bores.append({'axis_world_x_mm':x,'plate_center_xy_mm':[cx,cy],'aperture_z_span_mm':[z0,z1],'support_segment_contacts':len(hits),'contact_z_range_mm':[min(hits),max(hits)] if hits else None})
 res.append({'orientation':ori['name'],'bores':bores})
report={'scope':'Support segment tubes near the five 3.8 mm counterbore envelopes within the 4 mm panel thickness; not a removal-force test.','rows':res}
(O/'evidence/window-support-qa.json').write_text(json.dumps(report,indent=2)+'\n')
for r in res:print(r['orientation'],[(b['axis_world_x_mm'],b['support_segment_contacts'],b['contact_z_range_mm']) for b in r['bores']])

assert all(b['support_segment_contacts']==0 for b in res[0]['bores'])
assert all(b['support_segment_contacts']>0 for b in res[1]['bores'])
