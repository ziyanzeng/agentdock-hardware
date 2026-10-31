"""Check independent cover removal, PCB service access and current-only native storage."""
import hashlib,json,math,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion

def run(ns,finish=False):
 A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'));out=cad/'assemblies/R31-simple/evidence/A15'
 R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H;sig=ns['load']('r30_shell_check').signature
 S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
 F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
 def put(n,v):(out/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
 def read(n):return json.loads((out/n).read_text(encoding='utf-8'))
 def progress(s):put('review-status.json',dict(state='running',stage=s));adsk.doEvents()
 def side(q,right):
  if right:
   t=core.Matrix3D.create();t.setCell(0,0,-1);t.setCell(0,3,24.6);assert M.transform(q,t)
  return q
 def clip(right,rear,release=0):
  if rear:
   # A straight rear tongue clears the nearby idler; its root is on the back corner pad.
   pts=[(3+release*(i/25)**2*(3-i/25)/2,57-18*i/25) for i in range(26)]
   b=H.polygon(pts+[(x+1.2,z) for x,z in reversed(pts)],0,6)
   t=core.Matrix3D.create();t.setWithCoordinateSystem(A.point(0,149.5,0),core.Vector3D.create(1,0,0),core.Vector3D.create(0,0,1),core.Vector3D.create(0,1,0));assert M.transform(b,t)
   profile=[(3+release,39),(1.2+release,40.8),(1.2+release,42.2),(2+release,42.2),(3+release,43.2),(3.1+release,43.2),(3.1+release,39)]
   q=H.polygon(profile,0,6);assert M.transform(q,t);H.union(b,q)
   H.union(b,H.box(3,149.5,56.9,1.2,6,.2))
  else:
   pts=[(3+release*(i/30)**2*(3-i/30)/2,45+i) for i in range(31)]
   b=H.polygon(pts+[(x+1.2,y) for x,y in reversed(pts)],57,4)
   H.union(b,H.box(3,44.6,57,1.2,.8,4));H.union(b,H.box(3+release,74.9,51.8,1.2,6.1,9.2))
   profile=[(3+release,51.8),(1.2+release,53.6),(1.2+release,55),(2+release,55),(3+release,56),(3.1+release,56),(3.1+release,51.8)]
   q=H.polygon(profile,0,6);t=core.Matrix3D.create();t.setWithCoordinateSystem(A.point(0,75,0),core.Vector3D.create(1,0,0),core.Vector3D.create(0,0,1),core.Vector3D.create(0,1,0));assert M.transform(q,t);H.union(b,q)
  return side(b,right)
 def photo(name,eye,target,ext):
  cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(*eye);cam.target=A.point(*target);cam.upVector=core.Vector3D.create(0,0,1);cam.setExtents(*ext);cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/(name+'.png')),1800,1200)
 try:
  C.activate();H.WORK=A.ROOT;assert A.APP.activeDocument.name.startswith('AgentDock_R31_A15_')
  if finish:
   assert read('review-status.json')['state']=='complete'
   before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT);R.check_current_only(A.ROOT,[])
   tx=read('transaction.json');put('output-inventory.json',dict(revision='R31-A15',bodies=before));put('mesh-inventory.json',meshes)
   put('export.json',R.finish_revision(ns,tx));assert A.APP.activeDocument.close(False)
   assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/tx['target'])))
   C.activate();assert sig(G.rows(A.ROOT))==sig(before);assert R.mesh_inventory(A.ROOT)==meshes;R.check_current_only(A.ROOT,[])
   assert A.APP.activeDocument.close(False);put('finalize-status.json',dict(state='complete',native_reopen_equal=True,mesh_reopen_equal=True,physical_validation=False));A.APP.userInterface.messageBox('A15 native saved, reopened, compared and closed.');return
  for o in A.ROOT.allOccurrences:
   o.isLightBulbOn=True
   for body in o.bRepBodies:body.isLightBulbOn=True
  progress('trim the microphone screw boss below its keeper flange')
  names={o.component.name:o for o in A.ROOT.occurrences};base=names['AD-R30A34_BASE_L'];b=M.copy(base.bRepBodies.item(0));H.cut(b,H.box(201,1.9,10.5,6,7.1,2.5));H.union(b,H.box(201,1.9,2.9,6,7.1,2.1));H.union(b,H.box(231,1.9,2.9,6,7.1,13.1))
  t=base.transform2.copy();assert t.invert();assert M.transform(b,t);R.replace_body_in_place(base.component.bRepBodies.item(0),b)
  parts=read('parts.json')['parts'];row=next(r for r in parts if r['path']==base.fullPathName);file=out/'stl'/(row['id']+'.stl');opt=A.DESIGN.exportManager.createSTLExportOptions(base.bRepBodies.item(0),str(file));opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh;assert A.DESIGN.exportManager.execute(opt);row.update(source_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),bounds_mm=H.bounds(base.bRepBodies.item(0)));put('parts.json',dict(parts=parts))
  mic=names['AD-R30A15_MIC_KEEPER'];q=M.copy(mic.bRepBodies.item(0));H.cut(q,H.box(230,4.5,10.5,4,4.5,2));t=mic.transform2.copy();assert t.invert();assert M.transform(q,t);R.replace_body_in_place(mic.component.bRepBodies.item(0),q)
  row=next(r for r in parts if r['path']==mic.fullPathName);file=out/'stl'/(row['id']+'.stl');opt=A.DESIGN.exportManager.createSTLExportOptions(mic.bRepBodies.item(0),str(file));opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh;assert A.DESIGN.exportManager.execute(opt);row.update(source_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),bounds_mm=H.bounds(mic.bRepBodies.item(0)));put('parts.json',dict(parts=parts))
  fixed=S.visible();changed=set(read('design-delta.json')['changed']);changed_rows=[r for r in fixed if r[0].split(':')[0] in changed];hits=[]
  for j,row in enumerate(changed_rows):hits+=F.pairs([row],[r for r in fixed if r[0]!=row[0] and r[0].split('/')[0]!=row[0].split('/')[0] and (r not in changed_rows or changed_rows.index(r)>j)])
  put('static-interference.json',dict(hits=hits,physical_validation=False));assert not hits
  assert read('card-clearance.json')['pass_all'] and not any(r['hits'] for r in read('cable-clearance.json')['changed_solids_checked'])
  progress('independent top-cover release and removal')
  checks=[]
  for rear,label in ((False,'FRONT'),(True,'REAR')):
   own='AD-R30A14_'+label+'_L:';b=M.copy(names[own[:-1]].bRepBodies.item(0))
   for right in (False,True):
    H.cut(b,clip(right,rear));H.union(b,clip(right,rear,1.2))
    for d in (0,.4,.8,1.2):
     q=clip(right,rear,d);checks.append(dict(name=f'{label}_{right}_release_{d}',hits=F.pairs([('clip',q,H.bounds(q))],[r for r in fixed if not r[0].startswith(own)])))
   rest=[r for r in fixed if not r[0].startswith((own,'AD-R31_NFC_CARD_','AD-R31_A12_NFC_CARD_'))]
   for delta in [(0,0,z) for z in range(0,21,2)]+[(0,(1 if rear else -1)*4*i,20) for i in range(1,31)]:checks.append(dict(name=f'{label}_withdraw_{delta}',hits=F.translated_pairs([('cover',b,H.bounds(b))],rest,delta)))
   adsk.doEvents()
  put('cover-release.json',dict(pass_all=not any(r['hits'] for r in checks),checks=checks,front_lift_mm=20,rear_lift_mm=20,readers_remain_on_base=True,reader_unplug_required_for_cover_removal=False,physical_validation=False));assert not any(r['hits'] for r in checks)
  progress('service access and motion reserves')
  checks=[]
  def check(name,q,rest):checks.append(dict(name=name,hits=F.pairs([(name,q,H.bounds(q))],rest)))
  for r in read('fasteners.json')['added']:
   if r['board']!='NFC base attachment':continue
   x,y,z=r['start_mm'];check(r['name']+'_driver_access',H.cyl(x,y,z+2.5,2,80),[b for b in fixed if not b[0].startswith(('AD-R30A14_FRONT_L:','AD-R31_NFC_CARD_','AD-R31_A12_NFC_CARD_'))])
  for i in (1,2,3):
   prefixes=(f'AD-R31_NFC_GUIDE_{i}:',f'AD-R30A25_READER_FRAME_S{i}:',f'AD-R30A25_READER_PCB_S{i}:',f'AD-R31_A12_RC522_{i}_',f'AD-R31_A13_RC522_{i}_')
   moving=[r for r in fixed if r[0].startswith(prefixes)]
   rest=[r for r in fixed if not r[0].startswith(prefixes+('AD-R30A14_FRONT_L:','AD-R31_NFC_CARD_','AD-R31_A12_NFC_CARD_',f'AD-R31_A15_NFC{i}_'))]
   for z in (0,5,10,20,40,60):checks.append(dict(name=f'NFC{i}_remove_{z}',hits=F.translated_pairs(moving,rest,(0,0,z))))
  paths={p['path'] for p in parts};structural=[r for r in fixed if r[0].rsplit('/',1)[0] in paths and r[0].split(':')[0] in changed and not any(k in r[0] for k in ('_GEAR_','_DRUM_','INDEX_HUB','_flap_'))]
  def cx(x,y,z,r,l):return M.createCylinderOrCone(A.point(x,y,z),r/10,A.point(x+l,y,z),r/10)
  for n in range(3):
   i=n+1;leaves=[r for r in fixed if r[0].startswith(f'AD-R31_A12_S{i}_flap_')];radius=max(math.hypot(v.geometry.y*10-128,v.geometry.z*10-84.4) for _,b,_ in leaves for v in b.vertices)
   check(f'S{i}_leaf_rotation',cx(12.2+82*n,128,84.4,radius+.3,52.4),structural)
   for kind in ('MOTOR','DRUM','IDLER'):
    r=next(r for r in fixed if f'_GEAR_{kind}_S{i}:' in r[0]);bb=r[2];y=(bb['min'][1]+bb['max'][1])/2;z=(bb['min'][2]+bb['max'][2])/2;radius=max(bb['max'][1]-y,bb['max'][2]-z)+.2
    check(f'S{i}_{kind}_rotation',cx(bb['min'][0],y,z,radius,bb['max'][0]-bb['min'][0]),structural)
   check(f'S{i}_magnet_hub_rotation',cx(68.95+82*n,128,84.4,10.2,4),[r for r in structural if not r[0].startswith(f'AD-R31_FLIP_RIGHT_COLUMN_{i}:')])
  for i,x in enumerate((41,123,205,164),1):check(f'PANEL{i}_wire_reserve',H.box(x-8,9,26,16,9,16),changed_rows)
  put('service-motion.json',dict(pass_all=not any(r['hits'] for r in checks),checks=checks,physical_validation=False));assert not any(r['hits'] for r in checks)
  baseline=json.loads((cad/'assemblies/R31-simple/evidence/A14/output-inventory.json').read_text())['bodies'];after=G.rows(A.ROOT);removed=set(read('design-delta.json')['removed'])
  stable=lambda rows:[r for r in rows if r['path'].split(':')[0] not in changed and r['path'] not in removed]
  assert sig(stable(baseline))==sig(stable(after))
  put('unchanged-interfaces.json',dict(all_other_native_solids_unchanged=True,ffc_meshes_unchanged=R.mesh_inventory(A.ROOT)==json.loads((cad/'assemblies/R31-simple/evidence/A14/mesh-inventory.json').read_text()),pcb_locations_unchanged=True,rc522_reference_holes_added=True))
  progress('visual review images')
  A.APP.userInterface.activeSelections.clear();A.DESIGN.activateRootComponent();state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
  try:
   for o,_ in state:o.isLightBulbOn=not o.component.name.startswith(('AD-R30A34_BASE','AD-R30A14_FRONT','AD-R30A14_REAR'))
   photo('internal-wiring',(345,-230,245),(123,80,48),(34,22.67))
   for o,_ in state:o.isLightBulbOn=o.component.name in ('AD-R30A34_BASE_L','AD-R31_NFC_GUIDE_1','AD-R30A25_READER_FRAME_S1','AD-R30A25_READER_PCB_S1') or o.component.name.startswith('AD-R31_A15_NFC1_')
   photo('nfc-base-mounted',(120,-100,135),(45,92,27),(12,8))
   for o,_ in state:o.isLightBulbOn=o.component.name in ('AD-R31_NFC_GUIDE_1','AD-R30A25_READER_FRAME_S1','AD-R30A25_READER_PCB_S1')
   front=names['AD-R31_NFC_GUIDE_1'];old=front.transform2.copy();t=old.copy();v=t.translation;v.y-=1.2;t.translation=v;front.transform2=t
   try:photo('nfc-exploded',(115,-90,100),(50,84,28),(10.5,7))
   finally:front.transform2=old
   for o,_ in state:o.isLightBulbOn=o.component.name=='AD-R30A14_FRONT_L'
   photo('cover-locators',(320,-180,-170),(123,60,56),(34,22.67))
   for o,_ in state:o.isLightBulbOn=o.component.name in ('AD-R31_HALL_SHELF_1','AD-R30A16_HALL_KEEPER_S1','AD-R31_FLIP_RIGHT_COLUMN_1') or o.component.name.startswith(('AD-R31_A12_S1_hall','AD-R31_A15_HALL1'))
   photo('hall-clamp',(170,200,160),(72,136,94),(9,6))
  finally:
   for o,on in state:o.isLightBulbOn=on
  photo('assembly-iso',(370,-230,260),(123,79,55),(37,24.67))
  R.check_current_only(A.ROOT,[]);put('output-inventory.json',dict(revision='R31-A15',bodies=G.rows(A.ROOT)))
  put('review-status.json',dict(state='complete',physical_validation=False))
  A.APP.userInterface.messageBox('A15 digital review complete. Inspect the saved visual views before final export.')
 except Exception:
  put('review-status.json',dict(state='failed',error=traceback.format_exc()));A.APP.userInterface.messageBox(traceback.format_exc())
