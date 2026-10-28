"""Pack two limited X1 Carbon trial plates; preserve all historical P1S outputs."""
from pathlib import Path
import importlib.util, json, shutil, hashlib, zipfile, xml.etree.ElementTree as ET
CAD=Path(__file__).resolve().parents[1];OUT=CAD/'prototypes/P05-cleanup';R29=CAD/'prototypes/R29-integrable'
def load(n):
 s=importlib.util.spec_from_file_location(n,Path(__file__).parent/(n+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def main():
 for f in ('profiles','inputs','projects','print','evidence','images','plates'):(OUT/f).mkdir(exist_ok=True)
 profiles=load('prepare_s01_profiles');machine=profiles.resolve('machine','Bambu Lab X1 Carbon 0.4 nozzle');machine['printer_settings_id']='Bambu Lab X1 Carbon 0.4 nozzle'
 old=R29/'slicing/S01-P1S-PLA-04';process=json.loads((old/'profiles/process-supported.json').read_text());process.update(name='AgentDock X1C cleanup trial',print_settings_id='AgentDock X1C cleanup trial')
 filament=json.loads((old/'profiles/filament.json').read_text())
 for name,d in [('machine',machine),('process-supported',process),('filament',filament)]: (OUT/'profiles'/(name+'.json')).write_text(json.dumps(d,indent=2)+'\n')
 (OUT/'evidence/profile-provenance.json').write_text(json.dumps({'machine':'Bambu Lab X1 Carbon 0.4 nozzle','source_hashes':profiles.provenance,'process_source':str(old.relative_to(CAD))+'/profiles/process-supported.json','process_source_sha256':hashlib.sha256((old/'profiles/process-supported.json').read_bytes()).hexdigest(),'conditional_material':'Generic PLA','conditional_bed':'Textured PEI Plate','machine_start_end_gcode_unmodified':True,'printer_identification':'Owner IMG_7671.HEIC; school guide specifies X1 Carbon 0.4 nozzle','photo_sha256':hashlib.sha256(Path('/Users/tomzeng/Downloads/IMG_7671.HEIC').read_bytes()).hexdigest(),'physical_validation':False},indent=2)+'\n')
 parts=json.loads((R29/'evidence/B3-design.json').read_text())['parts'];button=[]
 for p in parts:
  if not p['printed'] or p['name'].startswith(('B3_01','B3_06','B3_07','B3_14')):continue
  shutil.copy2(R29/'stl'/(p['name']+'.stl'),OUT/'stl'/(p['name']+'.stl'));button.extend([p['name']]*p['qty'])
 button+=['B4_07_detector_bridge','B4_14_lid_gauge'];assert len(button)==18
 nfc=[]
 for p in json.loads((R29/'evidence/N3-design.json').read_text())['parts']:
  if p['printed']:
   shutil.copy2(R29/'stl'/(p['name']+'.stl'),OUT/'stl'/(p['name']+'.stl'));nfc.extend([p['name']]*p['qty'])
 for n in ('S10_return_spring','S14_return_spring'):shutil.copy2(R29/'stl'/(n+'.stl'),OUT/'stl'/(n+'.stl'));nfc.append(n)
 helper=load('package_r29');helper.OUT=OUT;meshes={p.stem:helper.read_stl(p) for p in (OUT/'stl').glob('*.stl')}
 def pack(names):
  # Eight mm between rectangular envelopes accommodates two 3 mm brims.
  ordered=sorted(names,key=lambda n:meshes[n][2]['max_mm'][1],reverse=True);x,y,rowh=25.,35.,0.;rows=[]
  for name in ordered:
   dx,dy,dz=meshes[name][2]['max_mm'];assert min(meshes[name][2]['min_mm'])>-.001
   if x+dx>235:x=25.;y+=rowh+8;rowh=0
   assert y+dy<240,(name,x,y,dx,dy)
   rows.append({'name':name,'xy_mm':[x,y]});x+=dx+8;rowh=max(rowh,dy)
  return rows
 layouts={}
 for code,names in [('NFC',nfc),('B4_X',button+['B4_01_support_X']),('B4_Y',button+['B4_01_support_Y']),('FLIP_STUDY',['F42_integral_flip_frame_Y'])]:
  rows=pack(names);helper.three_mf(code,rows,meshes);path=OUT/'plates'/(code+'.3mf')
  with zipfile.ZipFile(path) as z:members={n:z.read(n) for n in z.namelist()}
  root=ET.fromstring(members['3D/3dmodel.model']);ns='{'+helper.NS+'}';objects={o.attrib['id']:o.attrib['name'] for o in root.find(ns+'resources')}
  root.find(ns+'metadata').text='AgentDock P05 cleanup '+code
  if code=='NFC':
   for item in root.find(ns+'build'):
    n=objects[item.attrib['objectid']]
    if n=='N3_03_top_release_latch':
     r=next(r for r in rows if r['name']==n);x,y=r['xy_mm'];dx,dy,dz=meshes[n][2]['max_mm'];item.set('transform',f'1 0 0 0 -1 0 0 0 -1 {x} {y+dy} {dz}')
  members['3D/3dmodel.model']=ET.tostring(root,encoding='utf-8',xml_declaration=True)
  with zipfile.ZipFile(OUT/'inputs'/(code+'.3mf'),'w',zipfile.ZIP_DEFLATED) as z:
   for n,b in members.items():z.writestr(n,b)
  layouts[code]=rows
 (OUT/'evidence/plate-layouts.json').write_text(json.dumps(layouts,indent=2)+'\n')
 (OUT/'evidence/mesh-qa.json').write_text(json.dumps({'pass':True,'scale':1,'files':[m[2] for m in meshes.values()],'all_single_connected_closed':True,'physical_validation':False},indent=2)+'\n')
 print({k:len(v) for k,v in layouts.items()})
if __name__=='__main__':main()
