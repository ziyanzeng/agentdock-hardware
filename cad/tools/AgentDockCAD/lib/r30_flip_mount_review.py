"""Inspect the saved candidate, document retained interfaces, and capture review views."""
from pathlib import Path
import json,hashlib,math,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion

def run(ns):
 A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'));out=CAD/'assemblies/R30-serviceable';ev=out/'evidence/A36'
 def put(n,v):(ev/n).write_text(json.dumps(v,indent=2)+'\n')
 def image(name,eye,target,extents):
  cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(*eye);cam.target=A.point(*target);cam.upVector=core.Vector3D.create(0,0,1);cam.isSmoothTransition=False;cam.setExtents(*extents);A.APP.activeViewport.camera=cam
  adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/'images'/name),1600,1100)
 try:
  put('review-status.json',{'state':'running'});ns['load']('cloud_sync').close_launcher(A.APP)
  exported=json.loads((ev/'export.json').read_text());p=CAD/exported['target'];assert hashlib.sha256(p.read_bytes()).hexdigest()==exported['sha256']
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(p)));C.activate();A.REPORT={};A.colors()
  S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M
  F=ns['load']('r30_flip_mount');F.A=A;F.C=C;F.H=H;F.M=M;F.S=S
  G=ns['load']('r30_service');G.H=H;sig=ns['load']('r30_shell_check').signature
  rows=G.rows(A.ROOT);assert sig(rows)==sig(json.loads((ev/'output-inventory.json').read_text())['bodies'])
  fixed=S.visible();base=[r for r in fixed if r[0].startswith('AD-R30A34_BASE_')]
  restraint=[]
  for i,dx in enumerate((0,120,240),1):
   n,b,bb=next(r for r in fixed if r[0].startswith(f'AD-FLIP_LOCK_NUT_S{i}:'));samples=[]
   for deg in (-15,-10,-5,0,5,10,15):
    q=M.copy(b);tf=core.Matrix3D.create();tf.setToRotation(math.radians(deg),core.Vector3D.create(0,0,1),A.point(dx+22.55,165,5.2));assert M.transform(q,tf)
    samples.append({'angle_deg':deg,'hits':F.pairs([(n,q,H.bounds(q))],base)})
   restraint.append({'slot':i,'samples':samples,'blocked_both_directions':all(any(r['hits'] for r in samples if r['angle_deg']*sgn>0) for sgn in (-1,1))})
  assert all(r['blocked_both_directions'] for r in restraint)
  put('nut-restraint.json',{'pass':True,'nuts':restraint,'fixed_axis_geometric_contact_only':True,'torque_not_verified':True})
  ref=next(r[1] for r in fixed if r[0].startswith('AD-R30A16_FRAME_S1:'));same=[]
  for i,dx in ((2,120),(3,240)):
   b=H.moved(M.copy(next(r[1] for r in fixed if r[0].startswith(f'AD-R30A16_FRAME_S{i}:'))),-dx,0,0)
   a_minus_b=M.copy(ref);b_minus_a=M.copy(b)
   assert M.booleanOperation(a_minus_b,M.copy(b),fusion.BooleanTypes.DifferenceBooleanType)
   assert M.booleanOperation(b_minus_a,M.copy(ref),fusion.BooleanTypes.DifferenceBooleanType)
   same.append({'slot':i,'translation_removed_mm':dx,'S1_minus_slot_mm3':a_minus_b.volume*1000,'slot_minus_S1_mm3':b_minus_a.volume*1000})
  assert all(abs(r['S1_minus_slot_mm3'])<1e-4 and abs(r['slot_minus_S1_mm3'])<1e-4 for r in same)
  put('frame-reuse.json',{'pass':True,'checks':same,'one_nominal_frame_geometry_for_three_slots':True,'printed_interchangeability_not_measured':True})
  covers=[r for r in rows if r['path'].startswith(('AD-R30A14_FRONT_','AD-R30A29_FRONT_','AD-R30A29_WINDOW_','AD-R30A14_REAR_'))]
  differences=json.loads((ev/'local-differences.json').read_text());maxz=max(r['bounds']['max'][2] for r in differences if r['bounds']);cover_z=min(r['bounds']['min'][2] for r in covers)
  assert maxz<cover_z
  put('cover-compatibility.json',{'pass':True,'changed_geometry_max_z_mm':maxz,'cover_min_z_mm':cover_z,'inherited_cover_motion_has_no_downward_leg':True,'basis':'All changed material lies below every cover, and prior cover paths lift then translate horizontally. Upper frame geometry remains unchanged.'})
  states=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
  try:
   for o,on in states:o.isLightBulbOn=on and o.component.name=='AD-R30A16_FRAME_S1'
   image('R30_A36_frame.png',(215,235,190),(59.5,129,74),(20,13.75))
   for o,on in states:o.isLightBulbOn=False
   occurrence,comp=A.component('_REVIEW_ONLY_CUTAWAY','TEMPORARY_VISUALIZATION_NOT_SAVED')
   clipped=M.copy(ref);assert M.booleanOperation(clipped,H.box(0,90,0,120,88,13),fusion.BooleanTypes.IntersectionBooleanType)
   C.writebody(comp,'Frame_foot_exploded',H.moved(clipped,0,18,24),'orange')
   clipped=M.copy(next(r[1] for r in base if '_L:' in r[0]));assert M.booleanOperation(clipped,H.box(8,94,0,111,80,13),fusion.BooleanTypes.IntersectionBooleanType)
   C.writebody(comp,'Base_section',clipped,'blue')
   image('R30_A36_joint_exploded.png',(195,20,140),(62,142,18),(17,11.6875))
   assert occurrence.deleteMe()
  finally:
   for o,on in states:o.isLightBulbOn=on
  ns['load']('revision_copy').check_current_only(A.ROOT,['AD-R30A15_FFC_CORRIDOR_REFERENCE'])
  assert sig(rows)==sig(G.rows(A.ROOT));assert A.APP.activeDocument.close(False)
  put('review-status.json',{'state':'complete','pass':True,'native_not_modified':True,'remaining_documents':A.APP.documents.count})
  A.APP.userInterface.messageBox('A36 review views, frame reuse, nut restraint and cover compatibility verified. Document closed.')
 except Exception:
  put('review-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
