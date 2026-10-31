"""Remove the rear cover and make eight populated hinge positions per display."""
import hashlib,json,math,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion
TARGET='assemblies/R31-simple/native/AgentDock_R31_A18_OpenRear_EightStates.f3d'
def run(ns,finish=False):
 A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'));out=cad/'assemblies/R31-simple/evidence/A18';(out/'stl').mkdir(parents=True,exist_ok=True)
 R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H;sig=ns['load']('r30_shell_check').signature
 S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
 F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
 def put(n,v):(out/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
 def read(n):return json.loads((out/n).read_text())
 def photo(n,eye,target,ext):
  cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(*eye);cam.target=A.point(*target);cam.upVector=core.Vector3D.create(0,0,1);cam.setExtents(*ext);cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/(n+'.png')),1800,1200)
 try:
  if finish:
   C.activate();assert A.APP.activeDocument.name.startswith('AgentDock_R31_A18_');assert read('build-status.json')['state']=='review_ready';before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT);assert sig(before)==sig(read('output-inventory.json')['bodies']);put('export.json',R.finish_revision(ns,read('transaction.json')));assert A.APP.activeDocument.close(False)
   assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/TARGET)));C.activate();assert sig(G.rows(A.ROOT))==sig(before);assert R.mesh_inventory(A.ROOT)==meshes;assert A.APP.activeDocument.close(False);put('finalize-status.json',dict(state='complete',native_reopen_equal=True,mesh_reopen_equal=True,physical_validation=False));A.APP.userInterface.messageBox('A18 saved, reopened and closed.');return
  if A.APP.activeDocument and A.APP.activeDocument.name.startswith('AgentDock_R31_A18_') and read('build-status.json')['state']=='failed':assert A.APP.activeDocument.close(False)
  tx=R.begin_revision(ns,'R31-A18',TARGET);put('transaction.json',tx);H.WORK=A.ROOT;before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT);removed=[];changed=[];leafrows=[];drumrows=[];names={o.component.name:o for o in A.ROOT.occurrences}
  def remove(o):removed.append(o.component.name);assert o.deleteMe()
  remove(names['AD-R30A14_REAR_L'])
  for o in list(A.ROOT.occurrences):
   if 'flap_24_' not in o.component.name:continue
   b=o.bRepBodies.item(0);face=max((f for f in b.faces if core.Plane.cast(f.geometry)),key=lambda f:f.area);normal=face.geometry.normal;hy,hz=normal.z,-normal.y;length=math.hypot(hy,hz);hy/=length;hz/=length;found=None
   for sign in (1,-1):
    yy,zz=hy*sign,hz*sign;ny,nz=-zz,yy;vs=[v.geometry for v in b.vertices];hp=[(p.y*yy+p.z*zz)*10 for p in vs];np=[(p.y*ny+p.z*nz)*10 for p in vs];hh=min(hp)+.25;nn=(min(np)+max(np))/2;py,pz=yy*hh+ny*nn,zz*hh+nz*nn
    if abs(math.hypot(py-128,pz-84.4)-6.5)<.04:found=(py,pz);break
   assert found,o.component.name
   angle=math.degrees(math.atan2(pz-84.4,py-128))%360;index=round(angle/15)%24;assert abs((angle-index*15+180)%360-180)<.02
   keep=index%3==0;leafrows.append(dict(path=o.fullPathName,hinge_yz_mm=list(found),angle_deg=angle,old_position=index,new_position=index//3 if keep else None,retained=keep))
   if not keep:remove(o)
  assert len(leafrows)==72 and sum(r['retained'] for r in leafrows)==24
  for o in A.ROOT.occurrences:
   if not o.component.name.startswith(('AD-R19_DRUM_L_','AD-R19_DRUM_R_')):continue
   b=o.bRepBodies.item(0);q=M.copy(b);bb=H.bounds(q);holes=[]
   for face in b.faces:
    g=core.Cylinder.cast(face.geometry)
    if not g or abs(g.radius*10-.6)>.001:continue
    y,z=g.origin.y*10,g.origin.z*10;angle=math.degrees(math.atan2(z-84.4,y-128))%360;index=round(angle/15)%24;holes.append(dict(index=index,y=y,z=z))
   assert len(holes)==24 and len({r['index'] for r in holes})==24
   for r in holes:
    if r['index']%3:H.union(q,M.createCylinderOrCone(A.point(bb['min'][0],r['y'],r['z']),.061,A.point(bb['max'][0],r['y'],r['z']),.061))
   assert q.isSolid and q.lumps.count==1
   local=M.copy(q);t=o.transform2.copy();assert t.invert();assert M.transform(local,t);new=R.replace_body_in_place(o.component.bRepBodies.item(0),local);new.name='Keyed_drum_16mm_8_hinges';changed.append(o.component.name)
   actual=[f for f in new.faces if core.Cylinder.cast(f.geometry) and abs(f.geometry.radius*10-.6)<.001];assert len(actual)==8
   drumrows.append(dict(path=o.fullPathName,retained_holes=[r for r in holes if r['index']%3==0],hole_diameter_mm=1.2,pitch_circle_radius_mm=6.5,shaft_interface_unchanged=True))
  assert len(drumrows)==6
  after=G.rows(A.ROOT);stable=lambda rows:[r for r in rows if r['path'].split(':')[0] not in changed+removed];assert sig(stable(before))==sig(stable(after));assert meshes==R.mesh_inventory(A.ROOT)
  allrows=S.visible();drums=[r for r in allrows if r[0].split(':')[0] in changed];hits=[]
  for row in drums:hits+=F.pairs([row],[r for r in allrows if r[0]!=row[0] and ('Compact_leaf' in r[0] or 'flap_24_' in r[0])])
  assert not hits,hits;put('static-interference.json',dict(drum_to_retained_leaf_hits=hits,physical_validation=False))
  parts=json.loads((cad/'assemblies/R31-simple/evidence/A17/parts.json').read_text())['parts'];parts=[r for r in parts if r['path'].split(':')[0] not in removed];colors=[]
  for r in parts:
   o=names[r['path'].split(':')[0]];b=o.bRepBodies.item(0);app=b.appearance;props=[]
   for p in app.appearanceProperties:
    c=core.ColorProperty.cast(p)
    if c and c.value:props.append(dict(id=c.id,rgba=[c.value.red,c.value.green,c.value.blue,c.value.opacity]))
   color=dict(id=r['id'],path=r['path'],appearance=app.name,colors=props);colors.append(color)
   if o.component.name in changed:
    file=out/'stl'/(r['id']+'.stl');opt=A.DESIGN.exportManager.createSTLExportOptions(b,str(file));opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh;assert A.DESIGN.exportManager.execute(opt);r.update(name=b.name,source_stl=str(file.relative_to(cad)),source_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),bounds_mm=H.bounds(b))
  assert len(parts)==76
  put('parts.json',dict(parts=parts));put('appearance-inventory.json',colors);put('output-inventory.json',dict(revision='R31-A18',bodies=after));put('mesh-inventory.json',meshes);put('design-delta.json',dict(changed_components=changed,removed_components=removed,all_other_native_solids_unchanged=True,ffc_meshes_unchanged=True,part_count=76,engraved_part_count=37,parent_evidence='assemblies/R31-simple/evidence/A17',physical_validation=False));put('eight-state-mechanism.json',dict(leaves=leafrows,drums=drumrows,states_per_module=8,leaves_per_module=8,total_leaves=24,angle_per_state_deg=45,gear_teeth=[20,24,60],motor_output_angle_per_state_deg=135,nominal_4096_halfsteps_per_motor_turn_per_state=1536,firmware_changed=False,homing_phase_and_loaded_motion_unverified=True,display='Each state combines opposite faces of two adjacent leaves; N leaves give N cyclic states, not N/2 or 2N.',physical_validation=False))
  state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
  try:
   for o,_ in state:o.isLightBulbOn=o.component.name.startswith(('AD-R19_DRUM_L_S1','AD-R19_DRUM_R_S1')) or any(r['retained'] and r['path']==o.fullPathName and '_S1_' in r['path'] for r in leafrows)
   photo('eight-leaf-drum',(100,75,111),(38,128,84.4),(10,6.67))
   for o,_ in state:o.isLightBulbOn=o.component.name.startswith('AD-R19_DRUM_L_S1')
   photo('eight-hole-disk',(-50,128,84.4),(13.5,128,84.4),(3.5,2.33))
  finally:
   for o,on in state:o.isLightBulbOn=on
  photo('assembly-iso',(370,-230,260),(123,79,55),(37,24.67));photo('open-rear',(360,370,280),(123,92,50),(36,24));R.check_current_only(A.ROOT,[]);assert sig(G.rows(A.ROOT))==sig(after);put('build-status.json',dict(state='review_ready',physical_validation=False));A.APP.userInterface.messageBox('A18 ready: open rear, eight leaves per module, eight hinge holes per disk; 76 printed parts.')
 except Exception:
  put('build-status.json',dict(state='failed',error=traceback.format_exc()));A.APP.userInterface.messageBox(traceback.format_exc())
