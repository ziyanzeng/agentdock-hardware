"""Place manufacturer-linked RC0805 package models by native BOM reference."""
import csv
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import adsk
import adsk.core as core
import adsk.fusion as fusion

NAME='AgentDock_R10_Compact_VendorResistors'
PREFIX='AD-EC-RES_'

def run(api,mode):
 global A,M,R,Q,C,P,E,N
 A=api;M=fusion.TemporaryBRepManager.get()
 for filename,key in [('r04_tall.py','R'),('r05_compact.py','Q'),('r06_components.py','C'),('r07_interconnect.py','P'),('r08_vendor_parts.py','E'),('r09_mic_usb.py','N')]:
  sp=importlib.util.spec_from_file_location('r10_'+key,Path(__file__).with_name(filename));mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod);globals()[key]=mod;mod.A=A;mod.M=M
 C.R=R;C.Q=Q;Q.R=R;P.C=C;P.R=R;P.Q=Q;C.activate()
 if mode=='r10_build':build()
 elif mode=='r10_check':check()
 A.APP.userInterface.messageBox(mode+' completed.')

def source_rows():
 register=json.loads((A.CAD/'evidence/r10-passive-downloads.json').read_text())
 good={r['mpn']:r for r in register if r['status']=='downloaded'}
 if len(good)!=13 or len(set(r['step_sha256'] for r in good.values()))!=1:raise RuntimeError('Source scope changed')
 rows=[r for r in csv.DictReader((A.PACKAGE/'data/component-audit.csv').open(encoding='utf-8-sig')) if r['assembly']=='fitted' and r['mpn'] in good]
 if len(rows)!=86:raise RuntimeError('Expected 86 fitted resistor instances')
 for r in rows:
  pcb=A.PACKAGE.parents[1]/r['source_pcb']
  if hashlib.sha256(pcb.read_bytes()).hexdigest()!=r['source_sha256']:raise RuntimeError('Stale PCB coordinate audit')
 for mpn,src in good.items():
  if hashlib.sha256((A.CAD/'vendor/r10-passives'/f'{mpn}.STEP').read_bytes()).hexdigest()!=src['step_sha256']:raise RuntimeError('Changed vendor model')
 return rows,good

def pose(row):
 u,v,az=(float(row[k]) for k in ('u_mm','v_mm','rotation_deg'))
 if row['board']=='mainboard':xyz=(8+v,10+u,11.6);az+=90;parent='AD-PCB-MAIN_R04_ACTUAL:1'
 elif row['board']=='voice-a':xyz=(137+u,71-v,13.6);parent='AD-PCB-VOICE_R04_ACTUAL:1'
 elif row['board']=='mic-a':xyz=(201+u,55-v,18.6);parent='AD-PCB-MIC_R04_ACTUAL:1'
 else:raise RuntimeError('Unexpected resistor board')
 m=core.Matrix3D.create();m.setToRotation(math.radians(az),core.Vector3D.create(0,0,1),A.point(0,0,0));m.translation=core.Vector3D.create(*(x/10 for x in xyz))
 return m,parent,xyz,az

def center(bb):return [(getattr(bb.minPoint,k)+getattr(bb.maxPoint,k))*5 for k in ('x','y','z')]

def build():
 rows,sources=source_rows()
 A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(N.NAME+'.f3d'))));C.activate()
 doc=A.APP.activeDocument;A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
 A.REPORT={'revision':'R10','geometry_base':'R09','hidden_native_parts':[],'resistors':[],'status':'building','electrical_CAD_changed':False,'BOM_changed':False}
 raw=C.step_records(A.CAD/'vendor/r10-passives/RC0805FR-0710KL.STEP')
 if len(raw)!=9 or not all(b.isSolid for _,_,b in raw):raise RuntimeError('Unexpected resistor topology')
 bb=raw[0][2].preciseBoundingBox.copy()
 for _,_,b in raw[1:]:bb.combine(b.preciseBoundingBox)
 x0=(bb.minPoint.x+bb.maxPoint.x)/2;z0=(bb.minPoint.z+bb.maxPoint.z)/2;ymin=bb.minPoint.y
 norm=core.Matrix3D.create();norm.setWithArray([1,0,0,-x0,0,0,-1,z0,0,1,0,-ymin,0,0,0,1])
 A.REPORT['source_bounds_mm']=R.bounds(bb)
 A.REPORT['source_file_header']='RS_SMDCHIP_0805_L2.1W1.35T0.6B10.55B20.55.STEP'
 A.REPORT['evidence_class']='Manufacturer shared package model explicitly linked by each of 13 exact-MPN spec sheets; identical source hashes.'
 A.REPORT['normalized_envelope_mm']=[(bb.maxPoint.x-bb.minPoint.x)*10,(bb.maxPoint.z-bb.minPoint.z)*10,(bb.maxPoint.y-bb.minPoint.y)*10]
 names=('Ceramic','Termination_1','Termination_2','Resistive_coating','Marking_1','Marking_2','Marking_3','Marking_4','Marking_5')
 used=set()
 for row in rows:
  mat,parent,xyz,az=pose(row)
  candidates=[o for o in A.ROOT.allOccurrences if o.isVisible and o.fullPathName.startswith(parent+'+') and o.component.name.startswith('R_0805_2012Metric') and max(abs(center(o.preciseBoundingBox)[i]-xyz[i]) for i in (0,1))<1e-5]
  if len(candidates)!=1 or candidates[0].fullPathName in used:raise RuntimeError('Ambiguous native resistor '+row['component_id'])
  old=candidates[0];oldbb=old.preciseBoundingBox
  expected_long=1 if int(round(az))%180 else 0
  dims=[(getattr(oldbb.maxPoint,k)-getattr(oldbb.minPoint,k))*10 for k in ('x','y')]
  if dims[expected_long]<dims[1-expected_long]:raise RuntimeError('Native orientation mismatch '+row['component_id'])
  used.add(old.fullPathName);E.hide([old.fullPathName])
  _,c=A.component(PREFIX+row['component_id'].replace(':','_')+'_YAGEO','MANUFACTURER_SHARED_PACKAGE_EXACT_MPN_LINK')
  c.attributes.add('AgentDock','MPN',row['mpn']);c.attributes.add('AgentDock','PCB_reference',row['component_id']);c.attributes.add('AgentDock','source_file','vendor/r10-passives/'+row['mpn']+'.STEP')
  pieces=[]
  for name,(_,_,b) in zip(names,raw):
   t=M.copy(b)
   if not M.transform(t,norm) or not M.transform(t,mat):raise RuntimeError('Resistor placement failed')
   placed=C.writebody(c,name,t,'gray' if name.startswith('Termination') else 'light' if name.startswith('Marking') else 'black')
   pieces.append({'name':name,'bounds_mm':R.bounds(placed.preciseBoundingBox),'volume_mm3':placed.volume*1000})
  A.REPORT['resistors'].append({'reference':row['component_id'],'mpn':row['mpn'],'seat_mm':xyz,'rotation_deg':az,'source':str((A.CAD/'vendor/r10-passives'/f'{row["mpn"]}.STEP').relative_to(A.CAD)),'old_path':old.fullPathName,'parts':pieces})
  if len(used)%10==0:A.checkpoint('R10 resistor '+str(len(used))+'/86')
 capture()
 exp=A.DESIGN.exportManager
 A.REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
 A.REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
 for project in A.APP.data.dataProjects:
  if project.name=='AgentDock':
   A.REPORT['cloud_save_requested']=doc.saveAs(NAME,project.rootFolder,'R10: manufacturer-linked Yageo RC0805 models for 86 fitted instances and 13 exact BOM MPNs. Review assembly; physical, harness and acoustic interfaces remain open.','');break
 A.REPORT['status']='exported_pending_reopen_check';(A.OUTPUT/'r10-integration.json').write_text(json.dumps(A.REPORT,indent=2))

def capture():
 R.views('R10',A.OUTPUT)
 state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
 try:
  for board,parts in [('main',('AD-PCB-MAIN',PREFIX+'mainboard','AD-EC-HEADER_mainboard','AD-EC-CAP_','AD-EC-FFC_MAIN')),('voice',('AD-PCB-VOICE',PREFIX+'voice','AD-EC-HEADER_voice','AD-EC-FFC_VOICE')),('mic',('AD-PCB-MIC',PREFIX+'mic','AD-EC-MIC_','AD-EC-FFC_MIC'))]:
   for o,_ in state:o.isLightBulbOn=o.component.name.startswith(parts)
   P.saveview('R10_'+board+'_detail',core.ViewOrientations.IsoTopRightViewOrientation)
 finally:
  for o,on in state:o.isLightBulbOn=on
 P.saveview('R10_review',core.ViewOrientations.FrontViewOrientation)

def check():
 A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))));C.activate()
 rows=Q.bodies();new=[r for r in rows if r[0].startswith(PREFIX)];rest=[r for r in rows if not r[0].startswith(PREFIX)]
 source=C.step_records(A.CAD/'vendor/r10-passives/RC0805FR-0710KL.STEP')
 sr=[('source',b,b.preciseBoundingBox) for _,_,b in source]
 source_overlaps=Q.collide([sr],True)
 between=Q.collide([new],True)
 cross=[r for r in between['interferences'] if r['a'].rsplit('/',1)[0]!=r['b'].rsplit('/',1)[0]]
 report={'revision':'R10','scope':'86 manufacturer-linked resistor instances against visible assembly; source overlap classification; native placement and compact invariants','new_body_count':len(new),'other_body_count':len(rest),'new_to_rest':Q.collide([new,rest]),'new_cross_component_interferences':cross,'new_pair_check_errors':between['errors'],'source_internal_intersections':source_overlaps,'placed_internal_intersection_count':len(between['interferences'])-len(cross),'physical_validation':False}
 source_vols=sorted(i['volume_mm3'] for i in source_overlaps['interferences']);placed_vols=sorted(i['volume_mm3'] for i in between['interferences'] if i not in cross)
 target_vols=sorted(source_vols*86)
 report['internal_overlaps_match_source']=len(placed_vols)==len(target_vols) and all(abs(a-b)<1e-6 for a,b in zip(placed_vols,target_vols))
 integration=json.loads((A.OUTPUT/'r10-integration.json').read_text())
 report['placements']=[]
 for r in integration['resistors']:
  occ=next(o for o in A.ROOT.occurrences if o.component.name==PREFIX+r['reference'].replace(':','_')+'_YAGEO')
  bb=occ.preciseBoundingBox;ctr=center(bb)
  report['placements'].append({'reference':r['reference'],'xy_error_mm':max(abs(ctr[i]-r['seat_mm'][i]) for i in (0,1)),'seat_error_mm':abs(bb.minPoint.z*10-r['seat_mm'][2])})
 report['placements_pass']=len(report['placements'])==86 and all(max(r['xy_error_mm'],r['seat_error_mm'])<1e-6 for r in report['placements'])
 report['source_instance_counts_pass']=len(new)==774 and len(integration['resistors'])==86 and len(set(r['mpn'] for r in integration['resistors']))==13
 report['front_gaps_mm']=[o.preciseBoundingBox.minPoint.z*10-71 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')]
 report['visible_flap_count']=sum(1 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_'))
 report['nfc_exposure_mm']=[o.preciseBoundingBox.maxPoint.z*10-71 for o in A.ROOT.occurrences if o.isVisible and o.component.name.startswith('AD-MP-010_CARD_R05_LOW')]
 report['compact_invariants_pass']=report['visible_flap_count']==72 and len(report['front_gaps_mm'])==3 and all(abs(g-4)<1e-6 for g in report['front_gaps_mm']) and len(report['nfc_exposure_mm'])==3 and all(abs(g-12)<1e-6 for g in report['nfc_exposure_mm'])
 (A.OUTPUT/'r10-reopen-qa.json').write_text(json.dumps(report,indent=2))
 candidates=[d for d in A.APP.documents if d.name.startswith(NAME)];doc=next((d for d in reversed(candidates) if d.dataFile),candidates[-1]);doc.activate();C.activate()
 info={'document':doc.name,'saved':bool(doc.dataFile)}
 if doc.dataFile:info.update({'data_file_id':doc.dataFile.id,'version':doc.dataFile.versionNumber})
 (A.OUTPUT/'r10-active-document.json').write_text(json.dumps(info,indent=2));P.saveview('R10_review',core.ViewOrientations.FrontViewOrientation)
