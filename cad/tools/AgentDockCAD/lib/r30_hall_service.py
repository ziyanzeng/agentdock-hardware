"""A16 open rear captive nuts; keep A15 front-wall MIC and native sensor datums."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,math,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion
PARENT='assemblies/R30-serviceable/native/AgentDock_R30_A15_FrontMic.f3d'
TARGET='assemblies/R30-serviceable/native/AgentDock_R30_A16_HallService.f3d'

def put(n,v):(EV/n).write_text(json.dumps(v,indent=2)+'\n')
def cx(x,y,z,r,l):return M.createCylinderOrCone(A.point(x,y,z),r/10,A.point(x+l,y,z),r/10)
def add(n,b,col='blue'):
 assert b.isSolid and b.lumps.count==1,(n,b.lumps.count)
 _,c=A.component('AD-R30A16_'+n,'REVIEW_NOT_PRINT_RELEASE');return C.writebody(c,n,b,col)
def occ(n):return next(o for o in A.ROOT.occurrences if o.isVisible and o.component.name==n)
def pairs(qs,rest):
 out=[]
 for n,b,bb in qs:
  for nn,q,qb in rest:
   if nn==n or not S.overlaps(bb,qb):continue
   v=S.vol(b,q)
   if v>1e-4:out.append({'moving':n,'fixed':nn,'mm3':v})
 return out

def modify():
 changed=[]
 for slot,dx in enumerate((0,120,240),1):
  fo=occ(f'AD-R30A14_FRAME_S{slot}');ko=occ(f'AD-R30A14_HALL_KEEPER_S{slot}');no=occ(f'AD-R30A14_HALL_NUT_S{slot}')
  frame=M.copy(fo.bRepBodies.item(0))
  H.union(frame,H.box(dx+109.5,150.8,110.5,4.7,9.2,11.5))
  # Short open-ended slot: two flat walls resist nut rotation; broad rear entrance stays file-accessible.
  H.cut(frame,H.box(dx+111.0,151.8,113.05,3.1,8.3,5.9))
  H.cut(frame,cx(dx+109.4,155.5,116,1.8,7.2))
  keeper=M.copy(ko.bRepBodies.item(0))
  H.union(keeper,H.box(dx+116.45,159.9,112.5,3.2,2.1,9.5))
  H.union(keeper,H.box(dx+109.5,160.4,112.5,10.15,1.6,8))
  nut=M.copy(no.bRepBodies.item(0));oldvol=nut.volume
  mat=core.Matrix3D.create();mat.setToRotation(math.pi/6,core.Vector3D.create(1,0,0),A.point(dx+112.9,155.5,116));assert M.transform(nut,mat)
  add(f'FRAME_S{slot}',frame);add(f'HALL_KEEPER_S{slot}',keeper);add(f'HALL_NUT_S{slot}',nut,'gray')
  for o in (fo,ko,no):o.isLightBulbOn=False
  changed.append({'slot':slot,'nut_bounds_mm':H.bounds(nut),'nut_volume_delta_mm3':(nut.volume-oldvol)*1000,'slot_bounds_mm':{'min':[dx+111,151.8,113.05],'max':[dx+114.1,160.1,118.95]},'channel_open_direction':'+Y','keeper_rear_fence_y_mm':[160.4,162],'extra_printed_parts':0,'extra_fasteners':0})
 put('design.json',{'revision':'R30-A16','parent':PARENT,'modules':changed,'nut_reference_AF_mm':5.5,'nut_reference_thickness_mm':2.4,'slot_clear_height_mm':5.9,'slot_clear_thickness_mm':3.1,'module_removal_needed_for_lateral_screw_access':True,'sensor_or_magnet_position_changed':False,'physical_validation':False,'print_release':False,'whole_objective_complete':False})

def checks():
 fixed=S.visible();changed=[r for r in fixed if r[0].startswith('AD-R30A16_')];static=[]
 for i,r in enumerate(changed):
  rest=[q for q in fixed if q[0]!=r[0] and (not q[0].startswith('AD-R30A16_') or q[0]>r[0])]
  static+=pairs([r],rest)
 put('static-check.json',{'hits':static,'pass':not static,'scope':'all A16 changed solids against all visible assembly bodies'})
 service=[];tools=[]
 for slot,dx in enumerate((0,120,240),1):
  rows=[r for r in fixed if r[2]['min'][0]>=dx-2 and r[2]['max'][0]<=dx+120.1 and not any(t in r[0] for t in ('_BASE_','_FRONT_','_REAR_'))]
  screw=lambda n:n.startswith(f'AD-R30A14_HALL_SCREW_S{slot}:')
  keeper=lambda n:n.startswith(f'AD-R30A16_HALL_KEEPER_S{slot}:')
  nut=lambda n:n.startswith(f'AD-R30A16_HALL_NUT_S{slot}:')
  def move(label,choose,exclude,axis,dist):
   movers=[r for r in rows if choose(r[0])];assert movers,label
   rest=[r for r in rows if not choose(r[0]) and not exclude(r[0])];samples=[]
   for j in range(41):
    delta=[0,0,0];delta[axis]=dist*j/40
    qs=[(n,H.moved(M.copy(b),*delta),None) for n,b,bb in movers];qs=[(n,b,H.bounds(b)) for n,b,_ in qs]
    samples.append({'delta_mm':delta,'hits':pairs(qs,rest)})
   service.append({'slot':slot,'stage':label,'samples':samples,'pass':not any(s['hits'] for s in samples)})
  # Screw lead-in intersects threaded nut by design; rigid smooth shank already clears the reference bore.
  move('remove_screw_+X',screw,lambda n:False,0,14)
  move('remove_keeper_+X',keeper,screw,0,14)
  move('withdraw_nut_+Y',nut,lambda n:screw(n) or keeper(n),1,12)
  for label,tool in [('driver_tip_D2.5x4',cx(dx+118.5,155.5,116,1.25,4)),('driver_shaft_D6x55',cx(dx+122,155.5,116,3,55))]:
   tools.append({'slot':slot,'tool':label,'hits':pairs([(label,tool,H.bounds(tool))],[r for r in rows if not screw(r[0])])})
 put('staged-service.json',{'module_isolated':True,'stages':service,'driver_envelopes':tools,'pass':all(s['pass'] for s in service) and not any(s['hits'] for s in tools),'continuous_motion_proven':False,'wrench_required':False,'actual_tool_and_print_fit_verified':False})
 # A14 cover paths against the new fixed frame/fence, preserving the front-wall microphone.
 covers=[]
 for rear,split in ((False,121),(True,112.5)):
  label='REAR' if rear else 'FRONT';lift=1.2 if rear else 9.5
  l,r,_=S.join_halves(S.shell_panel(rear,1.4),split,label)
  for xyz in [(0,0,i*lift/10) for i in range(11)]+[(0,(1 if rear else -1)*i,lift) for i in range(1,111,2)]:
   qs=[(label,H.moved(M.copy(q),*xyz),None) for q in (l,r)];qs=[(n,b,H.bounds(b)) for n,b,_ in qs]
   covers.append({'cover':label,'delta_mm':xyz,'hits':pairs(qs,changed)})
 put('cover-removal.json',{'samples':covers,'pass':not any(s['hits'] for s in covers),'scope':'A14 released cover geometry versus A16 changed parts; other checks inherited from A15'})
 return not static and all(s['pass'] for s in service) and not any(s['hits'] for s in tools+covers)

def photo():
 states=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
 for o,on in states:o.isLightBulbOn=on and (o.component.name.startswith(('AD-R30A16_FRAME_S1','AD-R30A16_HALL_','AD-R30A14_HALL_SCREW_S1')) and ('S1' in o.component.name))
 cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(164,198,150);cam.target=A.point(113,151,116);cam.upVector=core.Vector3D.create(0,0,1);cam.isSmoothTransition=False;cam.setExtents(4.8,3.3);A.APP.activeViewport.camera=cam
 adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(OUT/'images/R30_A16_Hall_captive_nut.png'),1600,1100)
 for o,on in states:o.isLightBulbOn=on

def run(ns,mode):
 global A,C,H,M,CAD,OUT,EV,S,G
 A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'));OUT=CAD/'assemblies/R30-serviceable';EV=OUT/'evidence/A16';EV.mkdir(parents=True,exist_ok=True)
 try:
  put('hall-run-status.json',{'state':'running','mode':mode});ns['load']('cloud_sync').close_launcher(A.APP)
  assert not (CAD/TARGET).exists(),'Preserve maintained revision'
  rec=json.loads((CAD/'registry/fusion-cloud-map.json').read_text())['files'][PARENT];assert hashlib.sha256((CAD/PARENT).read_bytes()).hexdigest()==rec['sha256']
  df=A.APP.data.findFileById(rec['file_id']);assert df and df.isComplete and df.latestVersion.versionNumber==rec['version']
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/PARENT)))
  C.activate();A.colors();A.REPORT={};_,work=A.component('_A16_construction');H.WORK=work
  S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M
  G=ns['load']('r30_service');G.H=H;G.M=M
  modify();passed=checks()
  if not passed:
   backup=EV/('rejected-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d');assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(backup)))
   assert A.APP.activeDocument.close(False);raise AssertionError('A16 check failed; rejected native preserved, no maintained target written')
  for c in A.DESIGN.allComponents:
   for sk in c.sketches:sk.isVisible=False
  put('output-inventory.json',{'revision':'R30-A16','bodies':G.rows(A.ROOT)})
  assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(CAD/TARGET)))
  photo();assert A.APP.activeDocument.close(False)
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/TARGET)));C.activate()
  sig=ns['load']('r30_shell_check').signature
  actual=G.rows(A.ROOT);expected=json.loads((EV/'output-inventory.json').read_text())['bodies'];equal=sig(actual)==sig(expected)
  put('reopen.json',{'sha256':hashlib.sha256((CAD/TARGET).read_bytes()).hexdigest(),'body_count':len(actual),'geometry_summary_equal':equal});assert equal
  assert A.APP.activeDocument.close(False);(EV/'hall-generator.py').write_bytes(Path(__file__).read_bytes())
  put('hall-run-status.json',{'state':'complete','remaining_documents':A.APP.documents.count});A.APP.userInterface.messageBox('A16 Hall service native checks passed, exported, reopened and closed.')
 except Exception:
  put('hall-run-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
