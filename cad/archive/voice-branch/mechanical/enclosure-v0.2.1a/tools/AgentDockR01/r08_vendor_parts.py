"""Integrate exact vendor header and capacitor references without changing electrical CAD."""
import importlib.util
import json
import math
import csv
import hashlib
from pathlib import Path
import adsk
import adsk.core as core
import adsk.fusion as fusion

NAME='AgentDock_R08_Compact_VendorHeaders_Capacitor'

def run(api,mode):
 global A,M,C,R,Q,P
 A=api;M=fusion.TemporaryBRepManager.get()
 for filename,key in [('r04_tall.py','R'),('r05_compact.py','Q'),('r06_components.py','C'),('r07_interconnect.py','P')]:
  sp=importlib.util.spec_from_file_location('r08_'+key,Path(__file__).with_name(filename));mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod);globals()[key]=mod;mod.A=A;mod.M=M
 C.R=R;C.Q=Q;Q.R=R;P.C=C;P.R=R;P.Q=Q;C.activate()
 if mode=='r08_inspect':inspect()
 elif mode=='r08_build':build()
 elif mode=='r08_check':check()
 elif mode=='r08_present':present()
 A.APP.userInterface.messageBox(mode+' completed.')

def inspect():
 data={'native':[],'vendor':{}}
 for o in A.ROOT.allOccurrences:
  if not o.isVisible:continue
  if not (o.fullPathName.startswith('AD-PCB') or 'HALL' in o.fullPathName or 'PinHeader' in o.component.name):continue
  for b in o.bRepBodies:
   if not b.isVisible:continue
   if 'pad' not in o.component.name and 'PCB' not in o.component.name or 'HALL' in o.fullPathName:
    data['native'].append({'path':o.fullPathName,'name':b.name,'volume_mm3':b.volume*1000,'bounds':R.bounds(b.preciseBoundingBox)})
 for n in (2,3,5,6,8):
  name=f'61300{n}11121';rows=C.step_records(A.CAD/f'vendor/{name}.stp');data['vendor'][name]=[{'component':cn,'body':bn,'bounds':R.bounds(b.preciseBoundingBox),'volume_mm3':b.volume*1000} for cn,bn,b in rows]
 rows=C.step_records(A.CAD/'vendor/Panasonic_DS_Alumi_E.stp');data['vendor']['EEE-FK1A221P']=[{'component':cn,'body':bn,'bounds':R.bounds(b.preciseBoundingBox),'volume_mm3':b.volume*1000} for cn,bn,b in rows]
 (A.OUTPUT/'r08-inspection.json').write_text(json.dumps(data,indent=2))


NATIVE_HEADERS={
 'mainboard:J1':'PinHeader_1x05_P254mm_Vertical:1',
 'mainboard:J3':'PinHeader_1x06_P254mm_Vertical (1):1',
 'mainboard:J4':'PinHeader_1x06_P254mm_Vertical:1',
 'mainboard:J5':'PinHeader_1x06_P254mm_Vertical (2):1',
 'mainboard:J6':'PinHeader_1x08_P254mm_Vertical (2):1',
 'mainboard:J7':'PinHeader_1x08_P254mm_Vertical:1',
 'mainboard:J8':'PinHeader_1x08_P254mm_Vertical (1):1',
 'voice-a:J2':'PinHeader_1x03_P254mm_Vertical (1):1',
 'voice-a:J3':'PinHeader_1x03_P254mm_Vertical (2):1',
 'voice-a:J4':'PinHeader_1x03_P254mm_Vertical (3):1',
 'voice-a:J5':'PinHeader_1x02_P254mm_Vertical (2):1',
 'voice-a:J6':'PinHeader_1x02_P254mm_Vertical:1',
 'voice-a:J7':'PinHeader_1x02_P254mm_Vertical (1):1',
 'probe1:J1':'PinHeader_1x03_P254mm_Vertical (7):1',
 'probe2:J1':'PinHeader_1x03_P254mm_Vertical (8):1',
 'probe3:J1':'PinHeader_1x03_P254mm_Vertical (9):1',
}


def audit_rows():
 rows=list(csv.DictReader((A.PACKAGE/'data/component-audit.csv').open(encoding='utf-8-sig')))
 rows=[r for r in rows if r['assembly']=='fitted' and r['component_id'] in NATIVE_HEADERS]
 if len(rows)!=16:raise RuntimeError('Fitted header audit changed')
 for r in rows:
  pcb=A.PACKAGE.parents[1]/r['source_pcb']
  if hashlib.sha256(pcb.read_bytes()).hexdigest()!=r['source_sha256']:raise RuntimeError('Stale PCB coordinate audit: '+str(pcb))
 return rows


def footprint_pose(row):
 u,v,az=(float(row[k]) for k in ('u_mm','v_mm','rotation_deg'))
 board=row['board'];m=core.Matrix3D.create()
 if board=='mainboard':
  xyz=(8+v,10+u,11.6);az+=90;prefix='AD-PCB-MAIN_R04_ACTUAL:1'
 elif board=='voice-a':
  xyz=(137+u,71-v,13.6);prefix='AD-PCB-VOICE_R04_ACTUAL:1'
 else:
  slot=int(board[-1]);shift=28+Q.AXIS_Z-Q.OLD_Z
  xyz=(57.3-1.6+56.55+120*(slot-1),131.75+v,139.75-u+shift)
  m.setWithCoordinateSystem(A.point(*xyz),core.Vector3D.create(0,-1,0),core.Vector3D.create(0,0,1),core.Vector3D.create(-1,0,0))
  return m,f'AD-MA-105_COMPACT_FLIP_SLOT{slot}:1',xyz
 m.setToRotation(math.radians(az),core.Vector3D.create(0,0,1),A.point(0,0,0));m.translation=core.Vector3D.create(*(v/10 for v in xyz))
 return m,prefix,xyz


def normalize_header(body,n):
 t=M.copy(body);m=core.Matrix3D.create()
 m.setWithArray([0,0,-1,0, -1,0,0,-(n-1)*1.27/10, 0,1,0,1.27/10, 0,0,0,1])
 if not M.transform(t,m):raise RuntimeError('Header normalization failed')
 return t


def hide(paths):
 found=[]
 for o in A.ROOT.allOccurrences:
  if o.fullPathName in paths:
   o.isLightBulbOn=False;found.append(o.fullPathName)
 if set(found)!=set(paths):raise RuntimeError('Native replacement mismatch '+str(paths)+' / '+str(found))
 A.REPORT['hidden_native_parts']+=found


def build():
 rows=audit_rows()
 A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(P.NAME+'.f3d'))));C.activate()
 doc=A.APP.activeDocument;A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
 A.REPORT={'revision':'R08','geometry_base':'R07','hidden_native_parts':[],'headers':[],'capacitor':{},'status':'building','electrical_CAD_changed':False}
 sources={n:C.step_records(A.CAD/f'vendor/61300{n}11121.stp') for n in (2,3,5,6,8)}
 for row in rows:
  key=row['component_id'];n=int(row['mpn'][5]);pose,prefix,xyz=footprint_pose(row)
  if len(sources[n])!=n+1:raise RuntimeError('Unexpected vendor body count '+row['mpn'])
  hide([prefix+'+'+NATIVE_HEADERS[key]])
  _,c=A.component('AD-EC-HEADER_'+key.replace(':','_')+'_WURTH_FACTORY','EXACT_MPN_MANUFACTURER_STEP')
  c.attributes.add('AgentDock','PCB_reference',key);c.attributes.add('AgentDock','MPN',row['mpn'])
  c.attributes.add('AgentDock','source_file',f'vendor/{row["mpn"]}.stp')
  pins=[];pieces=[]
  for cn,bn,t in sources[n]:
   bb=t.preciseBoundingBox;is_pin=(bb.maxPoint.y-bb.minPoint.y)*10>5
   p=normalize_header(t,n)
   if not M.transform(p,pose):raise RuntimeError('Header placement failed')
   name='Housing'
   if is_pin:
    sx=(bb.minPoint.x+bb.maxPoint.x)*5;pin=round((sx+(n-1)*1.27)/2.54)+1;name=f'Pin_{pin}'
    center=A.point(0,-(pin-1)*2.54,0);center.transformBy(pose)
    pins.append({'pin':pin,'seat_center_mm':[v*10 for v in center.asArray()]})
   b=C.writebody(c,name,p,'gray' if is_pin else 'black');pieces.append({'name':name,'bounds_mm':R.bounds(b.preciseBoundingBox),'volume_mm3':b.volume*1000})
  A.REPORT['headers'].append({'reference':key,'mpn':row['mpn'],'seat_mm':xyz,'pins':pins,'parts':pieces,'housing_height_mm':2.54,'tip_height_above_board_mm':8.54,'tail_below_board_top_mm':3,'tail_beyond_1_6mm_board_mm':1.4})
  A.checkpoint('R08 manufacturer header '+key)
 cap=C.step_records(A.CAD/'vendor/Panasonic_DS_Alumi_E.stp')
 if len(cap)!=4:raise RuntimeError('Unexpected capacitor bodies')
 hide(['AD-PCB-MAIN_R04_ACTUAL:1+C_Elec_8x62:1','AD-PCB-MAIN_R04_ACTUAL:1+C_Elec_8x62 (1):1'])
 _,c=A.component('AD-EC-CAP_MAIN_C24_PANASONIC_E_FACTORY','MANUFACTURER_SIZE_CODE_REFERENCE_LINKED_FOR_EXACT_MPN')
 c.attributes.add('AgentDock','MPN','EEE-FK1A221P');c.attributes.add('AgentDock','source_file','vendor/Panasonic_DS_Alumi_E.stp')
 norm=core.Matrix3D.create();norm.setWithArray([1,0,0,0, 0,0,-1,0, 0,1,0,0, 0,0,0,1])
 pose=core.Matrix3D.create();pose.setToRotation(math.pi/2,core.Vector3D.create(0,0,1),A.point(0,0,0));pose.translation=core.Vector3D.create(8.6,5.85,1.16)
 pieces=[]
 for i,(cn,bn,t) in enumerate(cap):
  p=M.copy(t)
  if not M.transform(p,norm) or not M.transform(p,pose):raise RuntimeError('Capacitor placement failed')
  name=('Can','Base','Terminal_A','Terminal_B')[i];b=C.writebody(c,name,p,'black' if i==1 else 'gray')
  pieces.append({'name':name,'bounds_mm':R.bounds(b.preciseBoundingBox),'volume_mm3':b.volume*1000})
 A.REPORT['capacitor']={'reference':'mainboard:C24','mpn':'EEE-FK1A221P','evidence_class':'manufacturer_size_code_E_model_explicitly_linked_for_exact_MPN','electrical_polarity_not_encoded_by_model':True,'seat_mm':[86,58.5,11.6],'parts':pieces}
 capture()
 exp=A.DESIGN.exportManager
 A.REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
 A.REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
 for project in A.APP.data.dataProjects:
  if project.name=='AgentDock':
   A.REPORT['cloud_save_requested']=doc.saveAs(NAME,project.rootFolder,'R08: exact Wurth headers and Panasonic size-code capacitor reference; compact 4 mm front gap and 12 mm NFC exposure retained. Review assembly; not manufacturing release.','');break
 A.REPORT['status']='exported_pending_reopen_check'
 (A.OUTPUT/'r08-integration.json').write_text(json.dumps(A.REPORT,indent=2))


def capture():
 R.views('R08',A.OUTPUT)
 state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
 try:
  for o,_ in state:
   if o.component.name.startswith(('AD-MP-001','AD-MP-002','AD-MP-003','AD-MP-004')):o.isLightBulbOn=False
  P.saveview('R08_internal',core.ViewOrientations.IsoTopRightViewOrientation)
  for o,on in state:o.isLightBulbOn=on
  for o,_ in state:o.isLightBulbOn=o.component.name.startswith(('AD-PCB','AD-EC-FFC_','AD-EC-HEADER_mainboard','AD-EC-HEADER_voice','AD-EC-CAP_'))
  P.saveview('R08_pcb_detail',core.ViewOrientations.IsoTopRightViewOrientation)
 finally:
  for o,on in state:o.isLightBulbOn=on
 P.saveview('R08_review',core.ViewOrientations.FrontViewOrientation)


def check():
 A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))));C.activate()
 rows=Q.bodies();new=[r for r in rows if r[0].startswith(('AD-EC-HEADER_','AD-EC-CAP_'))];rest=[r for r in rows if r not in new]
 report={'revision':'R08','scope':'manufacturer headers and capacitor vs remaining visible assembly; own PCB holes included; compact invariants','new_body_count':len(new),'other_body_count':len(rest),'intersections':Q.collide([new,rest]),'new_parts_intersections':Q.collide([new],True),'physical_validation':False,'mating_harnesses_complete':False}
 integration=json.loads((A.OUTPUT/'r08-integration.json').read_text())
 report['pin_alignment']=[]
 for h in integration['headers']:
  occ=next(o for o in A.ROOT.occurrences if o.component.name=='AD-EC-HEADER_'+h['reference'].replace(':','_')+'_WURTH_FACTORY')
  axis=0 if h['reference'].startswith('probe') else 2
  for pin in h['pins']:
   b=next(b for b in occ.bRepBodies if b.name==f'Pin_{pin["pin"]}');bb=b.preciseBoundingBox
   center=[(getattr(bb.minPoint,k)+getattr(bb.maxPoint,k))*5 for k in ('x','y','z')]
   err=max(abs(center[i]-pin['seat_center_mm'][i]) for i in range(3) if i!=axis)
   report['pin_alignment'].append({'reference':h['reference'],'pin':pin['pin'],'lateral_error_mm':err})
 report['front_gaps_mm']=[o.preciseBoundingBox.minPoint.z*10-71 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')]
 report['visible_flap_count']=sum(1 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_'))
 report['nfc_exposure_mm']=[o.preciseBoundingBox.maxPoint.z*10-71 for o in A.ROOT.occurrences if o.isVisible and o.component.name.startswith('AD-MP-010_CARD_R05_LOW')]
 report['compact_invariants_pass']=report['visible_flap_count']==72 and len(report['front_gaps_mm'])==3 and all(abs(g-4)<1e-6 for g in report['front_gaps_mm']) and len(report['nfc_exposure_mm'])==3 and all(abs(g-12)<1e-6 for g in report['nfc_exposure_mm'])
 report['vendor_instance_counts_pass']=len(integration['headers'])==16 and len(new)==91 and len(report['pin_alignment'])==71
 report['pin_alignment_pass']=all(r['lateral_error_mm']<1e-6 for r in report['pin_alignment'])
 source=C.step_records(A.CAD/'vendor/Panasonic_DS_Alumi_E.stp')
 source_rows=[(f'Panasonic_source_{i}',t,t.preciseBoundingBox) for i,(_,_,t) in enumerate(source)]
 report['unaltered_capacitor_source_intersections']=Q.collide([source_rows],True)
 raw_volumes=sorted(r['volume_mm3'] for r in report['unaltered_capacitor_source_intersections']['interferences'])
 placed_overlaps=report['new_parts_intersections']['interferences']
 placed_volumes=sorted(r['volume_mm3'] for r in placed_overlaps)
 report['new_overlap_classification']={'all_within_same_capacitor':all(r['a'].startswith('AD-EC-CAP_MAIN_C24_') and r['b'].startswith('AD-EC-CAP_MAIN_C24_') for r in placed_overlaps),'matches_unscaled_source':len(raw_volumes)==len(placed_volumes) and all(abs(a-b)<1e-6 for a,b in zip(raw_volumes,placed_volumes)),'source_preserved_unchanged':True}
 (A.OUTPUT/'r08-reopen-qa.json').write_text(json.dumps(report,indent=2))
 present()


def present():
 candidates=[d for d in A.APP.documents if d.name.startswith(NAME)]
 if not candidates:raise RuntimeError('R08 assembly not found')
 doc=next((d for d in reversed(candidates) if d.dataFile),candidates[-1]);doc.activate();C.activate()
 info={'document':doc.name,'saved':bool(doc.dataFile)}
 if doc.dataFile:info.update({'data_file_id':doc.dataFile.id,'version':doc.dataFile.versionNumber})
 (A.OUTPUT/'r08-active-document.json').write_text(json.dumps(info,indent=2))
 P.saveview('R08_review',core.ViewOrientations.FrontViewOrientation)
