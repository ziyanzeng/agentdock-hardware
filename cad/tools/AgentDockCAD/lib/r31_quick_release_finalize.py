"""Review motion/assembly reserves, export once, and reopen the compact revision."""
import json,math,traceback,hashlib
import adsk.fusion as fusion
import adsk
import adsk.core as core

def run(ns):
 A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'));out=cad/'assemblies/R31-simple/evidence/A14'
 def read(n):return json.loads((out/n).read_text(encoding='utf-8'))
 def put(n,v):(out/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
 try:
  C.activate();H.WORK=A.ROOT
  assert A.APP.activeDocument.name.startswith('AgentDock_R31_A14_QuickRelease_RecessedUSB')
  # Plain pilot bores run through their printed seats so a hand tap can exit freely.
  # This only removes material; previously checked component clearances cannot decrease.
  R=ns['load']('revision_copy');screws=read('fasteners.json');parts=read('parts.json')['parts']
  for name in ('AD-R30A34_BASE_L','AD-R31_CONTROL_BEAM_1'):
   o=next(o for o in A.ROOT.occurrences if o.component.name==name);b=M.copy(o.bRepBodies.item(0))
   for r in screws['fasteners']:
    panel=r['board'].startswith('PANEL')
    if panel != ('CONTROL_BEAM' in name):continue
    bottom=40.4 if panel else 0;x,y=r['center_mm'];H.cut(b,H.cyl(x,y,bottom-.1,r['pilot_diameter_mm']/2,r['support_top_mm']-bottom+.2))
    r.update(pilot_bottom_mm=bottom,pilot_depth_mm=r['support_top_mm']-bottom,through_pilot=True)
   t=o.transform2.copy();assert t.invert();assert M.transform(b,t);R.replace_body_in_place(o.component.bRepBodies.item(0),b)
   row=next(r for r in parts if r['path']==o.fullPathName);file=out/'stl'/(row['id']+'.stl');opt=A.DESIGN.exportManager.createSTLExportOptions(o.bRepBodies.item(0),str(file));opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh;assert A.DESIGN.exportManager.execute(opt)
   row.update(source_stl=str(file.relative_to(cad)),source_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),bounds_mm=H.bounds(o.bRepBodies.item(0)))
  screws['pilot_policy']='Plain through-bores in printed seats; owner cuts threads after printing, before PCB installation. No hex nuts or printed threads.'
  put('fasteners.json',screws);put('parts.json',dict(parts=parts))

  assert not read('static-interference.json')['hits']
  assert read('cable-clearance.json')['unchanged_reference_meshes']
  assert not any(r['hits'] for r in read('cable-clearance.json')['changed_solids_checked'])
  def side(q,right):
   if right:
    t=core.Matrix3D.create();t.setCell(0,0,-1);t.setCell(0,3,24.6);assert M.transform(q,t)
   return q
  def rear_clip(right,release=0):
   pts=[(3+release*(i/25)**2*(3-i/25)/2,57-18*i/25) for i in range(26)]
   q=H.polygon(pts+[(x+1.2,z) for x,z in reversed(pts)],0,6)
   t=core.Matrix3D.create();t.setWithCoordinateSystem(A.point(0,149.5,0),core.Vector3D.create(1,0,0),core.Vector3D.create(0,0,1),core.Vector3D.create(0,1,0));assert M.transform(q,t)
   hook=H.polygon([(3+release,39),(1.2+release,40.8),(1.2+release,42.2),(2+release,42.2),(3+release,43.2),(3.1+release,43.2),(3.1+release,39)],0,6);assert M.transform(hook,t);H.union(q,hook);H.union(q,H.box(3,149.5,56.9,1.2,6,.2));return side(q,right)
  rear=next(o for o in A.ROOT.occurrences if o.component.name=='AD-R30A14_REAR_L');bare=M.copy(rear.bRepBodies.item(0));base=next(o for o in A.ROOT.occurrences if o.component.name=='AD-R30A34_BASE_L');b=M.copy(base.bRepBodies.item(0))
  for right in (False,True):
   H.cut(bare,side(H.box(0,149.4,31,6,6.2,26),right));H.union(b,side(H.box(0,149.1,31.6,2,6.8,4),right));H.cut(b,side(H.box(-.1,149.1,38.6,2.2,6.8,4),right))
  closed=M.copy(bare);opened=M.copy(bare)
  for right in (False,True):H.union(closed,rear_clip(right));H.union(opened,rear_clip(right,1.2))
  for o,q in ((rear,closed),(base,b)):
   t=o.transform2.copy();assert t.invert();q=M.copy(q);assert M.transform(q,t);R.replace_body_in_place(o.component.bRepBodies.item(0),q)
   row=next(r for r in parts if r['path']==o.fullPathName);file=out/'stl'/(row['id']+'.stl');opt=A.DESIGN.exportManager.createSTLExportOptions(o.bRepBodies.item(0),str(file));opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh;assert A.DESIGN.exportManager.execute(opt)
   row.update(source_stl=str(file.relative_to(cad)),source_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),bounds_mm=H.bounds(o.bRepBodies.item(0)))
  put('parts.json',dict(parts=parts))
  S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
  F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
  fixed=S.visible();release=read('cover-release.json')
  changed=[r for r in fixed if r[0].startswith(('AD-R30A34_BASE_L:','AD-R30A14_REAR_L:'))];hits=[]
  for row in changed:hits+=F.pairs([row],[r for r in fixed if r[0]!=row[0]])
  put('static-interference.json',dict(hits=hits,physical_validation=False));assert not hits
  release['checks']=[r for r in release['checks'] if not r['name'].startswith('REAR_')]
  rest=[r for r in fixed if not r[0].startswith('AD-R30A14_REAR_L:')]
  for right in (False,True):
   for i in range(13):
    d=i*.1;q=rear_clip(right,d);release['checks'].append(dict(name=f'REAR_{right}_release_{d:.1f}',hits=F.pairs([('clip',q,H.bounds(q))],rest)))
  for delta in [(0,0,z) for z in range(0,21,2)]+[(0,4*i,20) for i in range(1,31)]:release['checks'].append(dict(name=f'REAR_withdraw_{delta}',hits=F.translated_pairs([('released rear',opened,H.bounds(opened))],rest,delta)))

  # Front carriers must also clear the high button tips before moving forward.
  release['checks']=[r for r in release['checks'] if not r['name'].startswith('FRONT_withdraw_(0, -')]
  moving_prefix=('AD-R30A14_FRONT_L:','AD-R31_NFC_GUIDE_','AD-R30A25_READER_FRAME_','AD-R30A25_READER_PCB_','AD-R31_A12_RC522_','AD-R31_A13_RC522_')
  moving=[r for r in fixed if r[0].startswith(moving_prefix)]
  rest=[r for r in fixed if not r[0].startswith(moving_prefix+('AD-R31_NFC_CARD_','AD-R31_A12_NFC_CARD_'))]
  for delta in [(0,0,z) for z in (54,56,58,60)]+[(0,-4*i,60) for i in range(1,31)]:
   hits=F.translated_pairs(moving,rest,delta);release['checks'].append(dict(name=f'FRONT_withdraw_{delta}',hits=hits))
  release.update(pass_all=not any(r['hits'] for r in release['checks']),front_lift_mm=60,rear_lift_mm=20,rear_tongue_length_mm=18,removal='Release at LEFT/RIGHT windows; remove cards and disconnect readers. Raise front cover with carriers 60mm before moving forward, rear cover 20mm before moving rearward.')
  put('cover-release.json',release)
  assert release['pass_all']

  assert not read('usb-recess.json')['hits']
  installation=read('pcb-installation.json')
  main=[r for r in fixed if r[0].startswith(('AD-PCB-MAIN_','AD-R21_USB_')) or r[0].startswith('AD-EC-') and ('mainboard' in r[0] or '_MAIN_' in r[0])]
  main_names={r[0] for r in main};rest=[r for r in fixed if r[0] not in main_names and not r[0].startswith(('AD-R31_A14_MAIN_SCREW_','AD-R30A14_FRONT_L:','AD-R31_PANEL_','AD-R31_CONTROL_BEAM_1:','AD-R31_A14_PANEL'))]
  checks=[]
  for delta in [(.9,0,z) for z in (52,25,2,0)]+[(x,0,0) for x in (.6,.3,0)]:checks.append(dict(offset_mm=delta,hits=F.translated_pairs(main,rest,delta)))
  installation.update(main_slide_x_mm=.9,checks=checks,pass_all=not any(r['hits'] for r in checks));put('pcb-installation.json',installation);assert installation['pass_all']

  prior=cad/'assemblies/R31-simple/evidence/A12'
  def inherited(n):return json.loads((prior/n).read_text())
  S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
  F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
  G=ns['load']('r30_service');G.H=H;R=ns['load']('revision_copy');sig=ns['load']('r30_shell_check').signature
  fixed=S.visible();checks=[]
  def check(name,q,rest):
   hits=F.pairs([(name,q,H.bounds(q))],rest);checks.append(dict(name=name,hits=hits));return hits
  def cx(x,y,z,r,l):return M.createCylinderOrCone(A.point(x,y,z),r/10,A.point(x+l,y,z),r/10)
  paths={p['path'] for p in read('parts.json')['parts']}
  structural=[r for r in fixed if r[0].rsplit('/',1)[0] in paths and not any(k in r[0] for k in ('_GEAR_','_DRUM_','INDEX_HUB','_flap_'))]
  for j,(name,b,bb) in enumerate(structural):
   if name.startswith('AD-R31_FLIP_TOP_BEAM_'):
    n=int(name.split(':')[0].rsplit('_',1)[1])-1;q=M.copy(b);H.cut(q,H.box(35.399+82*n,119.099,101.1,6.01,2.31,10.5));structural[j]=(name,q,H.bounds(q))
  readers=[r for r in fixed if r[0].startswith(('AD-R30A25_READER_PCB_','AD-R31_A12_RC522_','AD-R31_A13_RC522_'))]
  for n in range(3):
   i=n+1;leaves=[r for r in fixed if r[0].startswith(f'AD-R31_A12_S{i}_flap_')]
   radius=max(math.hypot(v.geometry.y*10-128,v.geometry.z*10-84.4) for _,b,_ in leaves for v in b.vertices)
   check(f'S{i}_leaf_rotation',cx(12.2+82*n,128,84.4,radius+.3,52.4),structural+readers)
   for kind in ('MOTOR','DRUM','IDLER'):
    row=next(r for r in fixed if f'_GEAR_{kind}_S{i}:' in r[0]);bb=row[2];y=(bb['min'][1]+bb['max'][1])/2;z=(bb['min'][2]+bb['max'][2])/2;radius=max(bb['max'][1]-y,bb['max'][2]-z)+.2
    check(f'S{i}_{kind}_rotation',cx(bb['min'][0],y,z,radius,bb['max'][0]-bb['min'][0]),structural+readers)
   x=41+82*n;y=79 if n==1 else 90
   check(f'card_{i}_withdrawal',H.box(x-16,y,15,32,3.28,160),[r for r in fixed if not r[0].startswith((f'AD-R31_NFC_CARD_{i}:',f'AD-R31_A12_NFC_CARD_{i}_B:'))])
  reserves=[]
  for i,x in enumerate((41,123,205,164),1):
   q=H.box(x-8,9,26,16,9,16);reserves.append((f'panel_{i}_plug_wire_reserve',q,H.bounds(q)))
   check(f'panel_{i}_plug_wire_reserve',q,[r for r in fixed if not r[0].startswith(f'AD-R31_PANEL_{i}:')])
  selected={r['id'] for r in inherited('selected-cables.json')['routes']}
  for route in inherited('cable-candidates.json')['routes']:
   if route['id'] not in selected:continue
   hits=[]
   for b in route['boxes']:
    q=M.createBox(core.OrientedBoundingBox3D.create(A.point(*b['center']),core.Vector3D.create(*b['d']),core.Vector3D.create(*b['w']),*[v/10 for v in b['size']]))
    hits+=F.pairs([(route['id'],q,H.bounds(q))],reserves)
   checks.append(dict(name=route['id']+'_vs_panel_harness_reserves',hits=hits))
  put('motion-reserves.json',dict(pass_all=not any(c['hits'] for c in checks),checks=checks,physical_validation=False,limits='Release tongue excluded from cylindrical sweep; gear tooth timing, bonded joints, actual connectors and RF are untested.'))
  assert not any(c['hits'] for c in checks),'Review motion-reserves.json'
  enclosure=[]
  for name,b,bb in readers:
   assert all(bb['min'][k]>=v-1e-5 for k,v in enumerate((2,2,3)))
   assert all(bb['max'][k]<=v+1e-5 for k,v in enumerate((244,156,57)))
   enclosure.append(dict(name=name,bounds=bb,roof_clearance_mm=57-bb['max'][2]))
  put('reader-containment.json',dict(pass_all=True,readers=enclosure,cover_underside_z_mm=57))
  def photo(name,eye,target,ext):
   cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(*eye);cam.target=A.point(*target);cam.upVector=core.Vector3D.create(0,0,1);cam.setExtents(*ext);cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/(name+'.png')),1800,1200)
  A.APP.userInterface.activeSelections.clear();A.DESIGN.activateRootComponent()
  state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
  try:
   for o,_ in state:o.isLightBulbOn=not o.component.name.startswith(('AD-R30A34_BASE','AD-R30A14_FRONT','AD-R30A14_REAR'))
   photo('internal-wiring',(345,-230,245),(123,80,48),(34,22.67))
   for o,_ in state:o.isLightBulbOn=o.component.name=='AD-R30A34_BASE_L' or o.component.name.startswith(('AD-R31_A14_MAIN_SCREW_','AD-R31_A14_VOICE_SCREW_'))
   photo('base-fasteners',(270,-140,-230),(123,79,5),(34,22.67))
   for o,_ in state:o.isLightBulbOn=o.component.name in ('AD-R31_NFC_CARD_1','AD-R31_A12_NFC_CARD_1_B')
   b=next(o for o,_ in state if o.component.name=='AD-R31_A12_NFC_CARD_1_B');old=b.transform2.copy();t=core.Matrix3D.create();t.setCell(0,0,-1);t.setCell(1,1,-1);t.setCell(0,3,12.2);t.setCell(1,3,18.328);b.transform2=t
   try:photo('card-open-halves',(76,200,83),(61,91,44),(12,8))
   finally:b.transform2=old
  finally:
   for o,on in state:o.isLightBulbOn=on
  try:
   for o,_ in state:o.isLightBulbOn=o.component.name in ('AD-R30A34_BASE_L','AD-PCB-MAIN_R04_ACTUAL')
   photo('usb-recess',(-95,12,42),(3,39,13.315),(7.2,4.8))
   for o,_ in state:o.isLightBulbOn=o.component.name in ('AD-R30A34_BASE_L','AD-R30A14_FRONT_L','AD-R30A14_REAR_L')
   photo('cover-clips',(315,-230,220),(123,79,54),(34,22.67))
  finally:
   for o,on in state:o.isLightBulbOn=on
  photo('assembly-iso',(370,-230,260),(123,79,55),(37,24.67))
  before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT);R.check_current_only(A.ROOT,[])
  current=json.loads((cad/'registry/current-design.json').read_text(encoding='utf-8'));target='assemblies/R31-simple/native/AgentDock_R31_A14_QuickRelease_RecessedUSB.f3d'
  tx=read('transaction.json')
  put('export.json',R.finish_revision(ns,tx));put('output-inventory.json',dict(revision='R31-A14',bodies=before));put('mesh-inventory.json',meshes)
  assert A.APP.activeDocument.close(False)
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/target)))
  C.activate();assert sig(G.rows(A.ROOT))==sig(before);assert R.mesh_inventory(A.ROOT)==meshes;R.check_current_only(A.ROOT,[])
  assert A.APP.activeDocument.close(False)
  put('finalize-status.json',dict(state='complete',native_reopen_equal=True,mesh_reopen_equal=True,physical_validation=False))
  A.APP.userInterface.messageBox('A14 saved and reopened: four integral quick-release clips, recessed USB, 128 print parts.')
 except Exception:
  put('finalize-status.json',dict(state='failed',error=traceback.format_exc()));A.APP.userInterface.messageBox(traceback.format_exc())
