"""Twelve keyed hinge positions, thicker leaves and a gravity-aware home reference."""
import hashlib,json,math,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion

TARGET='assemblies/R31-simple/native/AgentDock_R31_A19_TwelveLeaf_GravityHome.f3d'
THICKNESS=.68
HOME_UPPER_DEG=92
CATCH_Y=121.5+20.15*math.cos(math.radians(HOME_UPPER_DEG))-.34*math.sin(math.radians(HOME_UPPER_DEG))
def run(ns,finish=False):
 A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'));out=cad/'assemblies/R31-simple/evidence/A19';(out/'stl').mkdir(parents=True,exist_ok=True)
 R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H;sig=ns['load']('r30_shell_check').signature
 S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
 F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
 def put(n,v):(out/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
 def read(n):return json.loads((out/n).read_text())
 def photo(n,eye,target,ext):
  cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(*eye);cam.target=A.point(*target);cam.upVector=core.Vector3D.create(0,0,1);cam.setExtents(*ext);cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/(n+'.png')),1800,1200)
 def replace(o,q,name):
  t=o.transform2.copy();assert t.invert();assert M.transform(q,t);b=R.replace_body_in_place(o.component.bRepBodies.item(0),q);b.name=name;return b
 try:
  if finish:
   C.activate();assert A.APP.activeDocument.name.startswith('AgentDock_R31_A19_');assert read('build-status.json')['state']=='review_ready';before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT);assert sig(before)==sig(read('output-inventory.json')['bodies']);put('export.json',R.finish_revision(ns,read('transaction.json')));assert A.APP.activeDocument.close(False)
   assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/TARGET)));C.activate();assert sig(G.rows(A.ROOT))==sig(before);assert R.mesh_inventory(A.ROOT)==meshes;assert A.APP.activeDocument.close(False);put('finalize-status.json',dict(state='complete',native_reopen_equal=True,mesh_reopen_equal=True,physical_validation=False));A.APP.userInterface.messageBox('A19 saved, reopened and closed.');return
  if A.APP.activeDocument and A.APP.activeDocument.name.startswith('AgentDock_R31_A19_'):
   assert not (cad/TARGET).exists();assert A.APP.activeDocument.close(False)
  if A.APP.activeDocument and A.APP.activeDocument.name.startswith('AgentDock_R31_A18_'):
   C.activate();assert not A.APP.activeDocument.isModified;assert sig(G.rows(A.ROOT))==sig(json.loads((out.parent/'A18/output-inventory.json').read_text())['bodies']);assert A.APP.activeDocument.close(False)
  tx=R.begin_revision(ns,'R31-A19',TARGET);put('transaction.json',tx);H.WORK=A.ROOT;A.colors();before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT);removed=[];changed=[];newparts=[];poses=[];drums=[]
  names={o.component.name:o for o in A.ROOT.occurrences};parts=json.loads((out.parent/'A18/parts.json').read_text())['parts'];colors=json.loads((out.parent/'A18/appearance-inventory.json').read_text())
  oldleaves=[o for o in A.ROOT.occurrences if 'flap_24_' in o.component.name];assert len(oldleaves)==24
  source=M.copy(oldleaves[0].bRepBodies.item(0));face=max((f for f in source.faces if core.Plane.cast(f.geometry)),key=lambda f:f.area);normal=face.geometry.normal;hy,hz=normal.z,-normal.y;ll=math.hypot(hy,hz);hy/=ll;hz/=ll;found=None
  for sign in (1,-1):
   yy,zz=hy*sign,hz*sign;ny,nz=-zz,yy;vs=[v.geometry for v in source.vertices];hh=min((p.y*yy+p.z*zz)*10 for p in vs)+.25;ns2=[(p.y*ny+p.z*nz)*10 for p in vs];nn=(min(ns2)+max(ns2))/2;py,pz=yy*hh+ny*nn,zz*hh+nz*nn
   if abs(math.hypot(py-128,pz-84.4)-6.5)<.04:found=(yy,zz,ny,nz,py,pz);break
  assert found;yy,zz,ny,nz,py,pz=found;t=core.Matrix3D.create();t.setWithCoordinateSystem(A.point(0,py,pz),core.Vector3D.create(1,0,0),core.Vector3D.create(0,yy,zz),core.Vector3D.create(0,ny,nz));assert t.invert();assert M.transform(source,t)
  t=core.Matrix3D.create();t.setCell(2,2,THICKNESS/.5);assert M.transform(source,t)
  assert abs(H.bounds(source)['max'][2]-H.bounds(source)['min'][2]-THICKNESS)<1e-5
  for o in oldleaves:removed.append(o.component.name);assert o.deleteMe()
  parts=[r for r in parts if r['path'].split(':')[0] not in removed];colors=[r for r in colors if r['path'].split(':')[0] not in removed]
  for slot in (1,2,3):
   dx=82*(slot-1)
   for index in range(12):
    theta=index*30;rad=math.radians(theta);py=128+6.5*math.cos(rad);pz=84.4+6.5*math.sin(rad);phi=HOME_UPPER_DEG if theta==180 else theta-90 if 0<theta<180 else -90;ph=math.radians(phi);yy,zz=math.cos(ph),math.sin(ph);ny,nz=-zz,yy
    q=M.copy(source);t=core.Matrix3D.create();t.setWithCoordinateSystem(A.point(dx,py,pz),core.Vector3D.create(1,0,0),core.Vector3D.create(0,yy,zz),core.Vector3D.create(0,ny,nz));assert M.transform(q,t)
    o,c=A.component(f'AD-R31_A19_S{slot}_LEAF_{index:02d}','R31_A19_GRAVITY_HOME');b=C.writebody(c,'Compact_leaf_52x20.4x0.68',q,'light');c.attributes.add('AgentDock','hinge_position',str(index));c.attributes.add('AgentDock','home_role','upper_display' if index==6 else 'lower_display' if index==7 else 'stack')
    rid=f'R31-P{147+(slot-1)*12+index:03d}';newparts.append(dict(id=rid,path=o.fullPathName,name=b.name,assembly_code='',quantity=1,orientation=dict(matrix=[[1,0,0],[0,yy,zz],[0,ny,nz]])))
    colors.append(dict(id=rid,path=o.fullPathName,appearance='AD_light',colors=[]));poses.append(dict(slot=slot,index=index,theta_deg=theta,leaf_direction_deg=phi,hinge_yz_mm=[py,pz],center_of_mass_mm=[v*10 for v in b.physicalProperties.centerOfMass.asArray()],front_display=index in (6,7),gravity_down=index==0 or index>=7))
   for side in ('L','R'):
    o=names[f'AD-R19_DRUM_{side}_S{slot}'];b=o.bRepBodies.item(0);q=M.copy(b);bb=H.bounds(q);holes=[core.Cylinder.cast(f.geometry) for f in b.faces if core.Cylinder.cast(f.geometry) and abs(f.geometry.radius*10-.6)<.001];assert len(holes)==8
    for h in holes:H.union(q,M.createCylinderOrCone(A.point(bb['min'][0],h.origin.y*10,h.origin.z*10),.061,A.point(bb['max'][0],h.origin.y*10,h.origin.z*10),.061))
    for index in range(12):
     rad=math.radians(index*30);y,z=128+6.5*math.cos(rad),84.4+6.5*math.sin(rad);H.cut(q,M.createCylinderOrCone(A.point(bb['min'][0]-.1,y,z),.06,A.point(bb['max'][0]+.1,y,z),.06))
    new=replace(o,q,'Keyed_drum_16mm_12_hinges');assert len([f for f in new.faces if core.Cylinder.cast(f.geometry) and abs(f.geometry.radius*10-.6)<.001])==12;changed.append(o.component.name);drums.append(dict(path=o.fullPathName,hole_diameter_mm=1.2,pitch_radius_mm=6.5,angles_deg=list(range(0,360,30)),D_bore_unchanged=True))
   o=names[f'AD-R31_FLIP_TOP_BEAM_{slot}'];q=M.copy(o.bRepBodies.item(0));H.cut(q,H.box(dx+35.3,119,100,6.2,2.5,12));H.union(q,H.box(dx+35.4,119.1,103.5,6,CATCH_Y-119.1,8.6));replace(o,q,'Top_beam_G_with_vertical_home_catch');changed.append(o.component.name)
  parts+=newparts;assert len(parts)==88
  names={o.component.name:o for o in A.ROOT.occurrences}
  for r in parts:
   if r['path'].split(':')[0] not in changed and r not in newparts:continue
   b=names[r['path'].split(':')[0]].bRepBodies.item(0);file=out/'stl'/(r['id']+'.stl');opt=A.DESIGN.exportManager.createSTLExportOptions(b,str(file));opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh;assert A.DESIGN.exportManager.execute(opt);r.update(name=b.name,source_stl=str(file.relative_to(cad)),source_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),bounds_mm=H.bounds(b))
  after=G.rows(A.ROOT);stable=lambda rows:[r for r in rows if r['path'].split(':')[0] not in changed+removed and not r['path'].startswith('AD-R31_A19_')];assert sig(stable(before))==sig(stable(after));assert meshes==R.mesh_inventory(A.ROOT)
  frozen=read('frozen-plates.json');locked={r['path'] for r in frozen['parts']};assert sig([r for r in before if r['path'] in locked])==sig([r for r in after if r['path'] in locked]);assert not (locked & {r['path'] for r in newparts});assert all(hashlib.sha256((cad/f).read_bytes()).hexdigest()==sha for f,sha in frozen['files_sha256'].items())
  allrows=S.visible();leaves=[r for r in allrows if r[0].startswith('AD-R31_A19_')];fixed=[r for r in allrows if not r[0].startswith('AD-R31_A19_')];hits=F.pairs(leaves,fixed)+[h for i,r in enumerate(leaves) for h in F.pairs([r],leaves[i+1:])];put('static-interference.json',dict(hits=hits,physical_validation=False));assert not hits,hits[:12]
  release=[]
  for tenth in range(301):
   delta=tenth/10;theta=math.radians(180+delta);py,pz=128+6.5*math.cos(theta),84.4+6.5*math.sin(theta);phi=math.acos((CATCH_Y-py)/math.hypot(20.15,.34))-math.atan2(.34,20.15);top=pz+20.15*math.sin(phi)+.34*math.cos(phi);release.append(dict(rotor_advance_deg=delta,leaf_angle_deg=math.degrees(phi),top_front_z_mm=top))
  first=next(r for r in release if r['top_front_z_mm']<103.5);assert 5<first['rotor_advance_deg']<15
  sweep=[];delta=first['rotor_advance_deg']+1;theta=math.radians(180+delta);py,pz=128+6.5*math.cos(theta),84.4+6.5*math.sin(theta);start=math.degrees(math.acos((CATCH_Y-py)/math.hypot(20.15,.34))-math.atan2(.34,20.15))
  sweepfixed=[r for r in fixed if 'AD-R19_DRUM_' not in r[0]]
  for slot in (1,2,3):
   for k in range(61):
    deg=start+(270-start)*k/60;ph=math.radians(deg);q=M.copy(source);t=core.Matrix3D.create();t.setWithCoordinateSystem(A.point(82*(slot-1),py,pz),core.Vector3D.create(1,0,0),core.Vector3D.create(0,math.cos(ph),math.sin(ph)),core.Vector3D.create(0,-math.sin(ph),math.cos(ph)));assert M.transform(q,t);hh=F.pairs([('falling_leaf',q,H.bounds(q))],sweepfixed);sweep.append(dict(slot=slot,leaf_deg=deg,hits=hh))
  put('release-sweep.json',dict(release_first_clear=first,forward_sweep_rotor_advance_deg=delta,samples=sweep,pass_all=not any(r['hits'] for r in sweep),scope='Prescribed single-leaf forward fall against fixed solids; rotating disks and other moving leaves excluded. Not a contact/friction/dynamic simulation.',physical_validation=False));assert not any(r['hits'] for r in sweep),[r for r in sweep if r['hits']][:3]
  put('parts.json',dict(parts=parts));put('appearance-inventory.json',colors);put('output-inventory.json',dict(revision='R31-A19',bodies=after));put('mesh-inventory.json',meshes)
  put('home-mechanism.json',dict(leaves=poses,drums=drums,leaves_per_module=12,total_leaves=36,states_per_module=12,angle_per_state_deg=30,thickness_mm=THICKNESS,pin_cross_section_mm=[.5,THICKNESS],pin_diagonal_mm=math.hypot(.5,THICKNESS),lower_neighbor_min_gap_mm=6.5*(1-math.cos(math.pi/6))-THICKNESS,catch=dict(y_front=119.1,y_contact=CATCH_Y,z_bottom=103.5,z_top=112.1,home_tip_z=84.4+20.15*math.sin(math.radians(HOME_UPPER_DEG))+.34*math.cos(math.radians(HOME_UPPER_DEG)),home_forward_bias_deg=2),home_reference=dict(shaft_center_yz_mm=[128,84.4],upper_hinge_angle_deg=180,lower_hinge_angle_deg=210,magnet_center_yz_mm=[128,91.146961867],magnet_radial_angle_deg=90,Hall_package_center_yz_mm=[128,91.146961867],magnet_and_hall_unchanged=True,phase_locked_by_D_bores=True,upper_forward_bias_deg=2,lower_gravity_vertical=True,magnet_pole='Diametric 9098: set S toward +X Hall face; round magnet is not pole keyed.'),motor_output_angle_per_state_deg=90,nominal_4096_halfsteps_per_motor_turn_per_state=1024,firmware_changed=False,Hall_threshold_is_not_a_unique_home_angle=True,calibration='Find Hall active-window center, then calibrate offset to upper hinge at 180 deg and 2-degree forward upper / vertical lower displayed pair; do not stop on first Hall edge without offset.',upper_stack_poses_are_clearance_illustrations_not_contact_dynamics=True,physical_validation=False))
  put('design-delta.json',dict(changed_components=changed,removed_components=removed,new_leaf_count=36,part_count=88,frozen_plates=[1,2],frozen_part_count=20,frozen_parts_equal=True,frozen_files_equal=True,all_other_native_solids_unchanged=True,ffc_meshes_unchanged=True,physical_validation=False))
  photo('assembly-iso',(370,-230,260),(123,79,55),(37,24.67));photo('home-front',(123,-300,86),(123,128,86),(26,17.33))
  state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
  try:
   for o,_ in state:o.isLightBulbOn=o.component.name.startswith(('AD-R31_A19_S1_','AD-R19_DRUM_L_S1','AD-R19_DRUM_R_S1','AD-R26_INDEX_HUB_S1','AD-R25_9098_S1','AD-EC-HALL_TI_FORMED_SLOT1','AD-R31_FLIP_TOP_BEAM_1'))
   photo('home-side',(200,128,84.4),(38,128,84.4),(8,5.33));photo('home-detail',(100,50,120),(38,128,84.4),(12,8))
  finally:
   for o,on in state:o.isLightBulbOn=on
  photo('assembly-iso',(370,-230,260),(123,79,55),(37,24.67));R.check_current_only(A.ROOT,[]);put('build-status.json',dict(state='review_ready',physical_validation=False));A.APP.userInterface.messageBox('A19 ready: twelve leaves, 0.68mm thickness, upright home reference; plates 01/02 unchanged.')
 except Exception:
  put('build-status.json',dict(state='failed',error=traceback.format_exc()));A.APP.userInterface.messageBox(traceback.format_exc())
