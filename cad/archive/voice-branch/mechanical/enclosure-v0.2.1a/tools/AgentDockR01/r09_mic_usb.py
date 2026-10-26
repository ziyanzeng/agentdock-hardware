"""Preserve exact microphone provenance and inspect the public USB reference."""
import importlib.util
import json
import math
from pathlib import Path
import adsk
import adsk.core as core
import adsk.fusion as fusion

NAME='AgentDock_R09_Compact_ExactMicrophone'
SOURCES={'microphone':'DMM-4026-B-I2S-R_SnapMagic.STEP','usb':'USB4085-GF-A_CADLAB_REFERENCE.STEP'}


def run(api,mode):
 global A,M,C,R,Q,P,E
 A=api;M=fusion.TemporaryBRepManager.get()
 for filename,key in [('r04_tall.py','R'),('r05_compact.py','Q'),('r06_components.py','C'),('r07_interconnect.py','P'),('r08_vendor_parts.py','E')]:
  sp=importlib.util.spec_from_file_location('r09_'+key,Path(__file__).with_name(filename));mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod);globals()[key]=mod;mod.A=A;mod.M=M
 C.R=R;C.Q=Q;Q.R=R;P.C=C;P.R=R;P.Q=Q;C.activate()
 if mode=='r09_inspect':inspect()
 elif mode=='r09_build':build()
 elif mode=='r09_check':check()
 A.APP.userInterface.messageBox(mode+' completed.')


def inspect():
 data={'native':[],'sources':{}}
 for o in A.ROOT.allOccurrences:
  if not o.isVisible:continue
  if not (o.fullPathName.startswith('AD-PCB') or 'MIC_SUPPORT' in o.component.name):continue
  if not (o.fullPathName.startswith('AD-PCB-MIC') or any(s in o.component.name for s in ('USB','DMM','MIC','SW_PUSH'))):continue
  for b in o.bRepBodies:
   if b.isVisible:data['native'].append({'path':o.fullPathName,'name':b.name,'solid':b.isSolid,'bounds':R.bounds(b.preciseBoundingBox),'volume_mm3':safe_volume(b)})
 for key,filename in SOURCES.items():
  rows=C.step_records(A.CAD/'vendor'/filename)
  data['sources'][key]=[{'component':cn,'name':bn,'solid':b.isSolid,'bounds':R.bounds(b.preciseBoundingBox),'volume_mm3':safe_volume(b)} for cn,bn,b in rows]
 (A.OUTPUT/'r09-inspection.json').write_text(json.dumps(data,indent=2))


def safe_volume(body):
 try:return body.volume*1000 if body.isSolid else None
 except RuntimeError:return None


MIC_NAME='AD-EC-MIC_MIC1_DMM4026_SNAPMAGIC'
OLD_MIC='AD-PCB-MIC_R04_ACTUAL:1+Open CASCADE STEP translator 7.9 1:1'
PAD_TARGETS={1:(207.425,51.575),2:(207.425,50.925),3:(207.425,50.275),5:(209.575,50.275),6:(209.575,50.925),7:(209.575,51.575)}
PART_NAMES=('Substrate','Pad_3','Pad_5','Pad_2','Pad_6','Pad_1','Pad_7','Ground_ring','Metal_cap')


def build():
 import csv,hashlib
 row=next(r for r in csv.DictReader((A.PACKAGE/'data/component-audit.csv').open(encoding='utf-8-sig')) if r['component_id']=='mic-a:MIC1')
 pcb=A.PACKAGE.parents[1]/row['source_pcb']
 if hashlib.sha256(pcb.read_bytes()).hexdigest()!=row['source_sha256']:raise RuntimeError('MIC-A PCB audit is stale')
 if (row['mpn'],float(row['u_mm']),float(row['v_mm']),float(row['rotation_deg']))!=('DMM-4026-B-I2S-R',7.5,5.,0.):raise RuntimeError('Microphone footprint changed')
 A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(E.NAME+'.f3d'))));C.activate()
 doc=A.APP.activeDocument;A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
 A.REPORT={'revision':'R09','geometry_base':'R08','hidden_native_parts':[],'status':'building','electrical_CAD_changed':False,'BOM_changed':False,'full_acoustic_route_complete':False}
 source=C.step_records(A.CAD/'vendor'/SOURCES['microphone'])
 if len(source)!=9 or not all(t.isSolid for _,_,t in source):raise RuntimeError('Microphone source topology changed')
 E.hide([OLD_MIC])
 _,c=A.component(MIC_NAME,'EXACT_MPN_FROM_MANUFACTURER_EMBEDDED_SNAPMAGIC')
 c.attributes.add('AgentDock','MPN','DMM-4026-B-I2S-R');c.attributes.add('AgentDock','PCB_reference','mic-a:MIC1')
 c.attributes.add('AgentDock','source_file','vendor/'+SOURCES['microphone'])
 c.attributes.add('AgentDock','procurement','DigiKey CT MOQ1 stock14425 checked2026-10-25; recheck at order')
 pose=core.Matrix3D.create();pose.setWithArray([1,0,0,20.85, 0,0,-1,5., 0,1,0,1.86, 0,0,0,1])
 parts=[]
 for name,(_,_,t) in zip(PART_NAMES,source):
  p=M.copy(t)
  if not M.transform(p,pose):raise RuntimeError('Microphone placement failed')
  b=C.writebody(c,name,p,'black' if name=='Substrate' else 'gray' if name=='Metal_cap' else 'amber')
  parts.append({'name':name,'bounds_mm':R.bounds(b.preciseBoundingBox),'volume_mm3':safe_volume(b)})
 A.REPORT['microphone']={'mpn':row['mpn'],'seat_mm':[208.5,50.,18.6],'body_envelope_mm':[3,4,1],'port_axis_xy_mm':[208.5,49.],'parts':parts,'rigid_transform_only':True,'source_pad_rounding_mm':.005}
 A.REPORT['usb_candidate']={'source':SOURCES['usb'],'solid_bodies':16,'surface_bodies':233,'integrated':False,'reason':'Incomplete housing and shield surfaces; retain complete KiCad reference pending repair or better source.'}
 A.REPORT['procurement_evidence']='evidence/mic-digikey-availability-2026-10-25.json'
 A.REPORT['acoustic_open_item']='MIC-A remains at Z17; existing lid hole is not connected to the bottom port. Carrier seal, external route and acoustic validation remain open.'
 capture()
 exp=A.DESIGN.exportManager
 A.REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
 A.REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
 for project in A.APP.data.dataProjects:
  if project.name=='AgentDock':
   A.REPORT['cloud_save_requested']=doc.saveAs(NAME,project.rootFolder,'R09 exact BOM microphone from PUI embedded SnapMagic; DigiKey stock checked. Compact assembly retained. Acoustic route and FFC electrical interface remain open.','');break
 A.REPORT['status']='exported_pending_reopen_check'
 (A.OUTPUT/'r09-integration.json').write_text(json.dumps(A.REPORT,indent=2))


def capture():
 R.views('R09',A.OUTPUT)
 state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
 try:
  for o,_ in state:o.isLightBulbOn=o.component.name.startswith(('AD-PCB-MIC','AD-EC-MIC_','AD-EC-FFC_MIC'))
  P.saveview('R09_mic_detail',core.ViewOrientations.IsoTopRightViewOrientation)
  P.saveview('R09_mic_top',core.ViewOrientations.TopViewOrientation)
  for o,_ in state:o.isLightBulbOn=o.component.name==MIC_NAME
  P.saveview('R09_mic_bottom',core.ViewOrientations.BottomViewOrientation)
 finally:
  for o,on in state:o.isLightBulbOn=on
 P.saveview('R09_review',core.ViewOrientations.FrontViewOrientation)


def center(b):
 bb=b.preciseBoundingBox
 return [(getattr(bb.minPoint,k)+getattr(bb.maxPoint,k))*5 for k in ('x','y','z')]


def check():
 A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))));C.activate()
 rows=Q.bodies();new=[r for r in rows if r[0].startswith(MIC_NAME)];rest=[r for r in rows if not r[0].startswith(MIC_NAME)]
 report={'revision':'R09','scope':'Exact microphone vs visible assembly; source topology, pad and acoustic-axis alignment; compact invariants','microphone_body_count':len(new),'other_body_count':len(rest),'intersections':Q.collide([new,rest]),'physical_validation':False,'full_acoustic_route_complete':False}
 report['pads']=[]
 for _,b,_ in new:
  if b.name.startswith('Pad_'):
   pin=int(b.name.split('_')[1]);xyz=center(b);target=PAD_TARGETS[pin]
   report['pads'].append({'pin':pin,'source_center_mm':xyz,'footprint_center_xy_mm':target,'max_axis_error_mm':max(abs(xyz[i]-target[i]) for i in (0,1))})
 ring=next(b for _,b,_ in new if b.name=='Ground_ring');rc=center(ring)
 report['ground_ring_center_mm']=rc;report['port_axis_error_mm']=max(abs(rc[i]-[208.5,49][i]) for i in (0,1))
 report['pad_alignment_pass']=len(report['pads'])==6 and all(p['max_axis_error_mm']<=.005001 for p in report['pads'])
 report['port_alignment_pass']=report['port_axis_error_mm']<1e-6
 # A physical passage is tested at the PCB, independently of the drawn center marker.
 board=next(b for path,b,_ in rest if path=='AD-PCB-MIC_R04_ACTUAL:1+mic-a_PCB:1')
 probe=C.cylz(208.5,49,16.99,.24,1.53)
 q=M.copy(board);ok=M.booleanOperation(q,probe,fusion.BooleanTypes.IntersectionBooleanType)
 report['pcb_0_48mm_port_probe_overlap_mm3']=q.volume*1000 if ok else 0
 report['pcb_port_open_pass']=report['pcb_0_48mm_port_probe_overlap_mm3']<1e-7
 report['front_gaps_mm']=[o.preciseBoundingBox.minPoint.z*10-71 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')]
 report['visible_flap_count']=sum(1 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_'))
 report['nfc_exposure_mm']=[o.preciseBoundingBox.maxPoint.z*10-71 for o in A.ROOT.occurrences if o.isVisible and o.component.name.startswith('AD-MP-010_CARD_R05_LOW')]
 report['compact_invariants_pass']=report['visible_flap_count']==72 and len(report['front_gaps_mm'])==3 and all(abs(g-4)<1e-6 for g in report['front_gaps_mm']) and len(report['nfc_exposure_mm'])==3 and all(abs(g-12)<1e-6 for g in report['nfc_exposure_mm'])
 report['old_envelope_hidden']=not next(o for o in A.ROOT.allOccurrences if o.fullPathName==OLD_MIC).isVisible
 report['archive_reopened']=True
 (A.OUTPUT/'r09-reopen-qa.json').write_text(json.dumps(report,indent=2))
 candidates=[d for d in A.APP.documents if d.name.startswith(NAME)]
 doc=next((d for d in reversed(candidates) if d.dataFile),candidates[-1]);doc.activate();C.activate()
 info={'document':doc.name,'saved':bool(doc.dataFile)}
 if doc.dataFile:info.update({'data_file_id':doc.dataFile.id,'version':doc.dataFile.versionNumber})
 (A.OUTPUT/'r09-active-document.json').write_text(json.dumps(info,indent=2))
 P.saveview('R09_review',core.ViewOrientations.FrontViewOrientation)
