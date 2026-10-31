"""Replace the three butt-jointed bottom beams with flat-printing end tenons."""
import hashlib,json,traceback
from datetime import datetime,timezone
import adsk
import adsk.core as core
import adsk.fusion as fusion
TARGET='assemblies/R31-simple/native/AgentDock_R31_A17_InsertBottomBeams.f3d'

def run(ns,finish=False):
 A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'));out=cad/'assemblies/R31-simple/evidence/A17';(out/'stl').mkdir(parents=True,exist_ok=True)
 R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H;sig=ns['load']('r30_shell_check').signature
 S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
 F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
 def put(n,v):(out/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
 def read(n):return json.loads((out/n).read_text(encoding='utf-8'))
 def progress(s):put('build-status.json',dict(state='running',stage=s));adsk.doEvents()
 def photo(name,eye,target,ext):
  cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(*eye);cam.target=A.point(*target);cam.upVector=core.Vector3D.create(0,0,1);cam.setExtents(*ext);cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/(name+'.png')),1800,1200)
 try:
  if finish:
   C.activate();assert A.APP.activeDocument.name.startswith('AgentDock_R31_A17_');assert read('build-status.json')['state']=='review_ready'
   before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT);assert sig(before)==sig(read('output-inventory.json')['bodies']);assert meshes==read('mesh-inventory.json');put('export.json',R.finish_revision(ns,read('transaction.json')));assert A.APP.activeDocument.close(False)
   assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/TARGET)));C.activate();assert sig(G.rows(A.ROOT))==sig(before);assert R.mesh_inventory(A.ROOT)==meshes;R.check_current_only(A.ROOT,[]);assert A.APP.activeDocument.close(False)
   put('finalize-status.json',dict(state='complete',native_reopen_equal=True,mesh_reopen_equal=True,physical_validation=False));A.APP.userInterface.messageBox('A17 saved, reopened, compared and closed.');return
  progress('preserve owner review and copy A16')
  if A.APP.documents.count:
   C.activate();d=A.APP.activeDocument
   if A.ROOT.occurrences.count:
    assert d.name.startswith(('AgentDock_R31_A16_','AgentDock_R31_A17_')), 'Unrelated open document'
    recovery=cad.parent/'.local/A17-preserved';recovery.mkdir(parents=True,exist_ok=True);file=recovery/(datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')+'.f3d')
    assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(file)))
    if d.name.startswith('AgentDock_R31_A16_'):
     visibility=[(o,o.isLightBulbOn) for o in A.ROOT.allOccurrences]+[(b,b.isLightBulbOn) for o in A.ROOT.allOccurrences for b in list(o.bRepBodies)+list(o.meshBodies)]
     try:
      for entity,_ in visibility:entity.isLightBulbOn=True
      same=sig(G.rows(A.ROOT))==sig(json.loads((cad/'assemblies/R31-simple/evidence/A16/output-inventory.json').read_text())['bodies'])
      meshes_same=R.mesh_inventory(A.ROOT)==json.loads((cad/'assemblies/R31-simple/evidence/A16/mesh-inventory.json').read_text())
     finally:
      for entity,visible in visibility:entity.isLightBulbOn=visible
     put('user-review-preserved.json',dict(path=str(file.relative_to(cad.parent)),sha256=hashlib.sha256(file.read_bytes()).hexdigest(),all_geometry_matches_registered=same,meshes_match=meshes_same));assert same and meshes_same,'Preserved owner geometry differs; reconcile before continuing'
    assert d.close(False)
  tx=R.begin_revision(ns,'R31-A17',TARGET);put('transaction.json',tx);H.WORK=A.ROOT;names={o.component.name:o for o in A.ROOT.occurrences};before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT);changed=[]
  def replace(name,q):
   assert q.isSolid and q.lumps.count==1,name
   o=names[name];local=M.copy(q);t=o.transform2.copy();assert t.invert();assert M.transform(local,t);R.replace_body_in_place(o.component.bRepBodies.item(0),local);o.component.attributes.add('AgentDock','modified_revision','R31-A17');changed.append(name)
  progress('add six flat-bottom tenons and matching through mortises')
  for n in range(3):
   dx=82*n;i=n+1;beam=f'AD-R31_FLIP_BOTTOM_BEAM_{i}';q=H.moved(M.copy(names[beam].bRepBodies.item(0)),0,0,1.2)
   # Keeping the tenons flush with the beam underside lets all of F print flat.
   H.union(q,H.polygon([(dx+8.5,113.4),(dx+8.9,113),(dx+12.1,113),(dx+12.1,116),(dx+8.9,116),(dx+8.5,115.6)],4.2,5))
   H.union(q,H.polygon([(dx+64.6,113),(dx+67.8,113),(dx+68.2,113.4),(dx+68.2,115.6),(dx+67.8,116),(dx+64.6,116)],4.2,5));replace(beam,q)
   for label,x,length in [('LEFT_PLATE',8.1,4.0),('RIGHT_COLUMN',64.6,4.05)]:
    name=f'AD-R31_FLIP_{label}_{i}';q=M.copy(names[name].bRepBodies.item(0));H.cut(q,H.box(dx+x,112.85,4.05,length,3.3,5.3));replace(name,q)
  fixed=S.visible();moving=[r for r in fixed if r[0].split(':')[0] in changed];hits=[]
  for row in moving:hits+=F.pairs([row],[r for r in fixed if r[0]!=row[0] and r[0].split('/')[0]!=row[0].split('/')[0]])
  put('static-interference.json',dict(hits=hits,physical_validation=False));assert not hits
  progress('check straight insertion before mounting the frame to the floor')
  checks=[]
  for i in (1,2,3):
   rows={kind:next(r for r in moving if r[0].startswith(f'AD-R31_FLIP_{kind}_{i}:')) for kind in ('LEFT_PLATE','RIGHT_COLUMN','BOTTOM_BEAM')}
   for kind,direction in (('LEFT_PLATE',-1),('RIGHT_COLUMN',1)):
    for travel in (0,.25,.5,1,2,3,3.5,4,5):
     checks.append(dict(station=i,member=kind,separation_mm=travel,hits=F.translated_pairs([rows[kind]],[rows['BOTTOM_BEAM']],(direction*travel,0,0))))
  assert not any(r['hits'] for r in checks)
  put('beam-joints.json',dict(pass_all=True,checks=checks,beam_body_mm=[52.7,5,5],beam_overall_length_mm=59.7,tenon_engagement_mm=3.5,tenon_cross_section_yz_mm=[3,5],mortise_cross_section_yz_mm=[3.3,5.3],nominal_clearance_each_face_mm=.15,lead_in_y_chamfer_mm=.4,beam_z_mm=[4.2,9.2],beam_raised_mm=1.2,mortise_z_mm=[4.05,9.35],lower_plate_web_mm=1.05,end_recess_left_mm=.3,end_recess_right_mm=.35,joint='rectangular slip-fit tenons in closed through mortises; no adhesive or extra joint parts',retention='D/E frame spacing is set by F shoulders and the existing G top member; F is captured after the side members are secured in their existing floor positions',assembly='Off the dock: insert F into D, install the shaft/leaf assembly, slide E onto the shaft and opposite F tenon, then install G. Install the assembled frame in the base. Do not attempt to spring apart fixed side plates.',side_member_base_attachment_unchanged=True,physical_fit_and_pullout_unmeasured=True,physical_validation=False))
  after=G.rows(A.ROOT);stable=lambda rows:[r for r in rows if r['path'].split(':')[0] not in changed];assert sig(stable(before))==sig(stable(after));assert meshes==R.mesh_inventory(A.ROOT)
  parts=json.loads((cad/'assemblies/R31-simple/evidence/A16/parts.json').read_text())['parts']
  for row in parts:
   if row['path'].split(':')[0] not in changed:continue
   o=names[row['path'].split(':')[0]];b=o.bRepBodies.item(0);file=out/'stl'/(row['id']+'.stl');opt=A.DESIGN.exportManager.createSTLExportOptions(b,str(file));opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh;assert A.DESIGN.exportManager.execute(opt);row.update(source_stl=str(file.relative_to(cad)),source_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),bounds_mm=H.bounds(b))
  put('parts.json',dict(parts=parts));put('output-inventory.json',dict(revision='R31-A17',bodies=after));put('mesh-inventory.json',meshes);put('design-delta.json',dict(changed_components=changed,all_other_native_solids_unchanged=True,ffc_meshes_unchanged=True,part_count=125,engraved_part_count=38,parent_evidence='assemblies/R31-simple/evidence/A16',physical_validation=False))
  state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences];A.APP.userInterface.activeSelections.clear()
  try:
   show={f'AD-R31_FLIP_{kind}_1' for kind in ('LEFT_PLATE','RIGHT_COLUMN','BOTTOM_BEAM','TOP_BEAM')}
   for o,_ in state:o.isLightBulbOn=o.component.name in show
   photo('frame-assembled',(150,15,100),(38,126,51),(17,11.33))
   photo('beam-joint-close',(100,40,40),(39,114.5,8),(8.4,5.6))
   originals=[]
   for kind,delta in (('LEFT_PLATE',-10),('RIGHT_COLUMN',10)):
    o=names[f'AD-R31_FLIP_{kind}_1'];old=o.transform2.copy();originals.append((o,old));t=old.copy();v=t.translation;v.x+=delta/10;t.translation=v;o.transform2=t
   names['AD-R31_FLIP_TOP_BEAM_1'].isLightBulbOn=False
   try:photo('beam-joint-exploded',(110,25,48),(39,114.5,7),(11,7.33))
   finally:
    for o,t in originals:o.transform2=t
  finally:
   for o,on in state:o.isLightBulbOn=on
  photo('assembly-iso',(370,-230,260),(123,79,55),(37,24.67));R.check_current_only(A.ROOT,[]);assert sig(G.rows(A.ROOT))==sig(after)
  put('build-status.json',dict(state='review_ready',physical_validation=False));A.APP.userInterface.messageBox('A17 ready: F1/F2/F3 end tenons into D/E mortises; no adhesive at these joints.')
 except Exception:
  put('build-status.json',dict(state='failed',error=traceback.format_exc()));A.APP.userInterface.messageBox(traceback.format_exc())
