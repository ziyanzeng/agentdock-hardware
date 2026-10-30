"""Review motion/assembly reserves, export once, and reopen the compact revision."""
import json,math,traceback
import adsk
import adsk.core as core

def run(ns):
 A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'));out=cad/'assemblies/R31-simple/evidence/A12'
 def read(n):return json.loads((out/n).read_text(encoding='utf-8'))
 def put(n,v):(out/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
 try:
  C.activate();H.WORK=A.ROOT
  assert A.APP.activeDocument.name.startswith('AgentDock_R31_A12_Compact246')
  assert not read('static-interference.json')['hits'] and read('self-and-mesh-qa.json')['pass_all']
  assert read('selected-cables.json')['complete']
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
    n=int(name.split(':')[0].rsplit('_',1)[1])-1;q=M.copy(b);H.cut(q,H.box(35.399+82*n,85.099,101.1,6.01,2.31,10.5));structural[j]=(name,q,H.bounds(q))
  readers=[r for r in fixed if r[0].startswith(('AD-R30A25_READER_PCB_','AD-R31_A12_RC522_'))]
  for n in range(3):
   i=n+1;leaves=[r for r in fixed if r[0].startswith(f'AD-R31_A12_S{i}_flap_')]
   radius=max(math.hypot(v.geometry.y*10-94,v.geometry.z*10-84.4) for _,b,_ in leaves for v in b.vertices)
   check(f'S{i}_leaf_rotation',cx(12.2+82*n,94,84.4,radius+.3,52.4),structural+readers)
   for kind in ('MOTOR','DRUM','IDLER'):
    row=next(r for r in fixed if f'_GEAR_{kind}_S{i}:' in r[0]);bb=row[2];y=(bb['min'][1]+bb['max'][1])/2;z=(bb['min'][2]+bb['max'][2])/2;radius=max(bb['max'][1]-y,bb['max'][2]-z)+.2
    check(f'S{i}_{kind}_rotation',cx(bb['min'][0],y,z,radius,bb['max'][0]-bb['min'][0]),structural+readers)
   x=41+82*n;y=54 if n==1 else 65
   check(f'card_{i}_withdrawal',H.box(x-16,y,31,32,3.28,142),[r for r in fixed if not r[0].startswith((f'AD-R31_NFC_CARD_{i}:',f'AD-R31_A12_NFC_CARD_{i}_B:'))])
  reserves=[]
  for i,x in enumerate((41,123,205,164),1):
   q=H.box(x-8,9,26,16,9,16);reserves.append((f'panel_{i}_plug_wire_reserve',q,H.bounds(q)))
   check(f'panel_{i}_plug_wire_reserve',q,[r for r in fixed if not r[0].startswith(f'AD-R31_PANEL_{i}:')])
  selected={r['id'] for r in read('selected-cables.json')['routes']}
  for route in read('cable-candidates.json')['routes']:
   if route['id'] not in selected:continue
   hits=[]
   for b in route['boxes']:
    q=M.createBox(core.OrientedBoundingBox3D.create(A.point(*b['center']),core.Vector3D.create(*b['d']),core.Vector3D.create(*b['w']),*[v/10 for v in b['size']]))
    hits+=F.pairs([(route['id'],q,H.bounds(q))],reserves)
   checks.append(dict(name=route['id']+'_vs_panel_harness_reserves',hits=hits))
  put('assembly-reserves.json',dict(pass_all=not any(c['hits'] for c in checks),checks=checks,physical_validation=False,limits='Release tongue excluded from cylindrical sweep; gear tooth timing, bonded joints, actual connectors and RF are untested.'))
  assert not any(c['hits'] for c in checks),'Review assembly-reserves.json'
  def photo(name,eye,target,ext):
   cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(*eye);cam.target=A.point(*target);cam.upVector=core.Vector3D.create(0,0,1);cam.setExtents(*ext);cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/(name+'.png')),1800,1200)
  state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
  try:
   for o,_ in state:o.isLightBulbOn=not o.component.name.startswith(('AD-R30A34_BASE','AD-R30A14_FRONT','AD-R30A14_REAR'))
   photo('internal-wiring',(345,-230,245),(123,64,54),(32,21))
   for o,_ in state:o.isLightBulbOn=o.component.name in ('AD-R31_NFC_CARD_1','AD-R31_A12_NFC_CARD_1_B')
   b=next(o for o,_ in state if o.component.name=='AD-R31_A12_NFC_CARD_1_B');old=b.transform2.copy();t=core.Matrix3D.create();t.setCell(0,0,-1);t.setCell(1,1,-1);t.setCell(0,3,12.2);t.setCell(1,3,13.328);b.transform2=t
   try:photo('card-open-halves',(76,170,88),(61,66,52),(10,6.67))
   finally:b.transform2=old
  finally:
   for o,on in state:o.isLightBulbOn=on
  photo('assembly-iso',(370,-230,260),(123,62,55),(34,22.67))
  before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT);R.check_current_only(A.ROOT,[])
  current=json.loads((cad/'registry/current-design.json').read_text(encoding='utf-8'));target='assemblies/R31-simple/native/AgentDock_R31_A12_Compact246.f3d'
  tx=dict(parent=current['assembly_native'],parent_sha256=current['assembly_sha256'],revision='R31-A12',target=target,allowed_hidden=[])
  put('export.json',R.finish_revision(ns,tx));put('output-inventory.json',dict(revision='R31-A12',bodies=before));put('mesh-inventory.json',meshes)
  assert A.APP.activeDocument.close(False)
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/target)))
  C.activate();assert sig(G.rows(A.ROOT))==sig(before);assert R.mesh_inventory(A.ROOT)==meshes;R.check_current_only(A.ROOT,[])
  assert A.APP.activeDocument.close(False)
  put('finalize-status.json',dict(state='complete',native_reopen_equal=True,mesh_reopen_equal=True,physical_validation=False))
  A.APP.userInterface.messageBox('A12 saved and reopened: 246 mm, symmetric bonded cards, explicit reader harness space, 128 print parts.')
 except Exception:
  put('finalize-status.json',dict(state='failed',error=traceback.format_exc()));A.APP.userInterface.messageBox(traceback.format_exc())
