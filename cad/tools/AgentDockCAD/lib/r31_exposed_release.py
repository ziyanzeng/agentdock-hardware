"""Expose the front cover's upper spring paddles; preserve the lower catches."""
import hashlib,json,traceback
from datetime import datetime,timezone
import adsk
import adsk.core as core
import adsk.fusion as fusion
TARGET='assemblies/R31-simple/native/AgentDock_R31_A16_ExposedUpperPaddles.f3d'

def run(ns,finish=False):
 A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'));out=cad/'assemblies/R31-simple/evidence/A16';(out/'stl').mkdir(parents=True,exist_ok=True)
 R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H;sig=ns['load']('r30_shell_check').signature
 S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
 F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
 def put(n,v):(out/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
 def read(n):return json.loads((out/n).read_text())
 def progress(s):put('build-status.json',dict(state='running',stage=s));adsk.doEvents()
 def side(q,right):
  if right:
   t=core.Matrix3D.create();t.setCell(0,0,-1);t.setCell(0,3,24.6);assert M.transform(q,t)
  return q
 def clip(right,d=0,paddle=True):
  pts=[(3+d*(i/30)**2*(3-i/30)/2,45+i) for i in range(31)]
  q=H.polygon(pts+[(x+1.2,y) for x,y in reversed(pts)],57,4)
  H.union(q,H.box(3,44.6,57,1.2,.8,4));H.union(q,H.box(3+d,74.9,51.8,1.2,6.1,9.2))
  profile=[(3+d,51.8),(1.2+d,53.6),(1.2+d,55),(2+d,55),(3+d,56),(3.1+d,56),(3.1+d,51.8)]
  hook=H.polygon(profile,0,6);t=core.Matrix3D.create();t.setWithCoordinateSystem(A.point(0,75,0),core.Vector3D.create(1,0,0),core.Vector3D.create(0,0,1),core.Vector3D.create(0,1,0));assert M.transform(hook,t);H.union(q,hook)
  if paddle:H.union(q,H.box(d,72,57.4,4.2,12,3.6))
  return side(q,right)
 def photo(name,eye,target,ext):
  cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(*eye);cam.target=A.point(*target);cam.upVector=core.Vector3D.create(0,0,1);cam.setExtents(*ext);cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/(name+'.png')),1800,1200)
 try:
  if finish:
   C.activate();assert A.APP.activeDocument.name.startswith('AgentDock_R31_A16_');assert read('build-status.json')['state']=='review_ready'
   before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT);put('export.json',R.finish_revision(ns,read('transaction.json')));assert A.APP.activeDocument.close(False)
   assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/TARGET)));C.activate();assert sig(G.rows(A.ROOT))==sig(before);assert R.mesh_inventory(A.ROOT)==meshes;R.check_current_only(A.ROOT,[]);assert A.APP.activeDocument.close(False)
   put('finalize-status.json',dict(state='complete',native_reopen_equal=True,mesh_reopen_equal=True,physical_validation=False));A.APP.userInterface.messageBox('A16 upper paddles saved, reopened, compared and closed.');return
  progress('copy A15; reject lower-catch pressure-pad candidate per owner clarification')
  if A.APP.documents.count:
   C.activate()
   if A.APP.activeDocument.name.startswith('AgentDock_R31_A16_'):
    recovery=cad.parent/'.local/A16-candidates';recovery.mkdir(parents=True,exist_ok=True)
    assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(recovery/(datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')+'.f3d'))));assert A.APP.activeDocument.close(False)
  if A.APP.documents.count:
   C.activate()
   if A.ROOT.occurrences.count:
    d=A.APP.activeDocument;assert d.name.startswith('AgentDock_R31_A15_'), 'Unrelated open document'
    recovery=cad.parent/'.local/A16-user-review-preserved';recovery.mkdir(parents=True,exist_ok=True);file=recovery/(datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')+'.f3d')
    assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(file)))
    same=sig(G.rows(A.ROOT))==sig(json.loads((cad/'assemblies/R31-simple/evidence/A15/output-inventory.json').read_text())['bodies'])
    put('user-review-preserved.json',dict(path=str(file.relative_to(cad.parent)),sha256=hashlib.sha256(file.read_bytes()).hexdigest(),geometry_matches_registered=same));assert same;assert d.close(False)
  tx=R.begin_revision(ns,'R31-A16',TARGET);put('transaction.json',tx);H.WORK=A.ROOT;names={o.component.name:o for o in A.ROOT.occurrences};before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT)
  key='AD-R30A14_FRONT_L';o=names[key];bare=M.copy(o.bRepBodies.item(0))
  for right in (False,True):
   H.cut(bare,clip(right,paddle=False))
   # Open the long slot to the outside: remove its outer rail and widen the tip bay.
   H.cut(bare,side(H.box(-.1,45.4,56.9,6.1,39,4.2),right))
  q=M.copy(bare)
  for right in (False,True):H.union(q,clip(right))
  assert q.isSolid and q.lumps.count==1
  local=M.copy(q);t=o.transform2.copy();assert t.invert();assert M.transform(local,t);R.replace_body_in_place(o.component.bRepBodies.item(0),local);o.component.attributes.add('AgentDock','modified_revision','R31-A16')
  progress('check upper-paddle finger access and original 1.2 mm catch release')
  fixed=S.visible();own=key+':';rest=[r for r in fixed if not r[0].startswith(own)];row=next(r for r in fixed if r[0].startswith(own));hits=F.pairs([row],rest);put('static-interference.json',dict(hits=hits));assert not hits
  checks=[];finger=[]
  for right in (False,True):
   for d in (0,.2,.4,.6,.8,1,1.2):
    q=clip(right,d);checks.append(dict(name=f'FRONT_{right}_upper_paddle_press_{d}',hits=F.pairs([('clip',q,H.bounds(q))],rest)))
   gauge=side(H.box(-8,74,58.4,9.2,8,4),right);finger.append(dict(name=f'FRONT_{right}_finger_contact',hits=F.pairs([('finger',gauge,H.bounds(gauge))],rest)))
  q=M.copy(bare)
  for right in (False,True):H.union(q,clip(right,1.2))
  rest=[r for r in rest if not r[0].startswith(('AD-R31_NFC_CARD_','AD-R31_A12_NFC_CARD_'))]
  for delta in [(0,0,z) for z in range(0,21,2)]+[(0,-4*i,20) for i in range(1,31)]:checks.append(dict(name=f'FRONT_withdraw_{delta}',hits=F.translated_pairs([('cover',q,H.bounds(q))],rest,delta)))
  put('cover-release.json',dict(pass_all=not any(r['hits'] for r in checks+finger),checks=checks,finger_contact_checks=finger,press_mm=1.2,front_paddle_face_mm=[12,3.6],paddle_z_mm=[57.4,61],face_x_mm=[0,246],overall_length_mm=246,front_lift_mm=20,rear_lift_mm=20,rear_release_unchanged_from_A15=True,lower_hooks_and_base_unchanged=True,reader_unplug_required_for_cover_removal=False,force_and_fatigue_verified=False,physical_validation=False));assert not any(r['hits'] for r in checks+finger)
  after=G.rows(A.ROOT);stable=lambda rows:[r for r in rows if not r['path'].startswith(own)];assert sig(stable(before))==sig(stable(after));assert meshes==R.mesh_inventory(A.ROOT)
  parts=json.loads((cad/'assemblies/R31-simple/evidence/A15/parts.json').read_text())['parts'];row=next(r for r in parts if r['path']==o.fullPathName);b=o.bRepBodies.item(0);file=out/'stl'/(row['id']+'.stl');opt=A.DESIGN.exportManager.createSTLExportOptions(b,str(file));opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh;assert A.DESIGN.exportManager.execute(opt);row.update(source_stl=str(file.relative_to(cad)),source_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),bounds_mm=H.bounds(b))
  put('parts.json',dict(parts=parts));put('output-inventory.json',dict(revision='R31-A16',bodies=after));put('mesh-inventory.json',meshes);put('design-delta.json',dict(changed_components=[key],all_other_native_solids_unchanged=True,base_and_rear_cover_unchanged=True,lower_catches_unchanged=True,ffc_meshes_unchanged=True,part_count=125,engraved_part_count=38,parent_evidence='assemblies/R31-simple/evidence/A15',physical_validation=False))
  A.APP.userInterface.activeSelections.clear();state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
  try:
   for o,_ in state:o.isLightBulbOn=o.component.name in ('AD-R30A34_BASE_L',key,'AD-R30A14_REAR_L')
   photo('upper-paddle-close',(-70,20,105),(2,70,57),(8.4,5.6));photo('side-release',(-170,75,85),(2,79,51),(18,12))
  finally:
   for o,on in state:o.isLightBulbOn=on
  photo('assembly-iso',(370,-230,260),(123,79,55),(37,24.67));R.check_current_only(A.ROOT,[])
  put('build-status.json',dict(state='review_ready',physical_validation=False));A.APP.userInterface.messageBox('A16 upper paddles ready: outer rail removed, original lower catches retained.')
 except Exception:
  put('build-status.json',dict(state='failed',error=traceback.format_exc()));A.APP.userInterface.messageBox(traceback.format_exc())
