"""A19 base-supported remote REC via existing Voice A J8; no PCB/net edit."""
from pathlib import Path
from datetime import datetime,timezone
import json,math,hashlib,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion
REV='A19'
PARENT='assemblies/R30-serviceable/native/AgentDock_R30_A16_HallService.f3d'
TARGET='assemblies/R30-serviceable/native/AgentDock_R30_A19_RemoteREC.f3d'
CX,CY=229,35

def put(n,v):(EV/n).write_text(json.dumps(v,indent=2)+'\n')
def add(n,b,color='blue'):
 assert b.isSolid and b.lumps.count==1,(n,b.lumps.count)
 _,c=A.component('AD-R30A19_'+n,'REVIEW_NOT_PRINT_RELEASE');return C.writebody(c,n,b,color)
def occ(n):return next(o for o in A.ROOT.occurrences if o.isVisible and o.component.name==n)
def pairs(qs,rest):
 hits=[]
 for n,b,bb in qs:
  for nn,q,qb in rest:
   if n==nn or not S.overlaps(bb,qb):continue
   v=S.vol(b,q)
   if v>1e-4:hits.append({'a':n,'b':nn,'mm3':v})
 return hits

def xz(points,y,depth):
 b=H.polygon(points,0,depth);m=core.Matrix3D.create();m.setWithCoordinateSystem(A.point(0,y+depth,0),core.Vector3D.create(1,0,0),core.Vector3D.create(0,0,1),core.Vector3D.create(0,-1,0));assert M.transform(b,m);return b

def yz(points,x,width):
 b=H.polygon(points,0,width);m=core.Matrix3D.create();m.setWithCoordinateSystem(A.point(x,0,0),core.Vector3D.create(0,1,0),core.Vector3D.create(0,0,1),core.Vector3D.create(1,0,0));assert M.transform(b,m);return b

def frame(release=0,switch_release=0):
 f=M.copy(next(o for o in A.ROOT.occurrences if o.component.name=='AD-R30_BUTTON_BRIDGE_R_S2').bRepBodies.item(0))
 H.union(f,H.box(204.5,40,56,36.5,6,4))
 box=H.box(217,23,52,24,24,10.2)
 H.cut(box,H.box(219,25,53,20,20,9.3));H.union(f,box)
 # Short front/rear housing guides and actual underside support strips; open terminal exits.
 for x in (226.1,230.4):H.union(f,H.box(x,32.1,52.8,1.5,5.8,6.25))
 for y in (30.65,38.35):H.union(f,H.box(225.5,y,53,7,1,7.5))
 # Open front/back switch retainers, with accessible relief around their elastic stems.
 for front in (True,False):
  y=31.1 if front else 38.0
  H.cut(f,H.box(225.7,y-.4,53.5,6.6,1.6,8.8))
  # Prescribed sloped release holds the root fixed; this is not FEA.
  d=-switch_release if front else switch_release
  H.union(f,yz([(y,53),(y+.9,53),(y+.9+d,62.4),(y+d,62.4)],227,4))
  H.union(f,H.box(227,31.5+d if front else 37.9+d,62.55,4,.65,.65))
  H.union(f,H.box(227,y+d,62.3,4,.9,.9))
 # Keeper release arms lie horizontally, leaving 2.5 mm for support removal / filing.
 for right in (False,True):
  x=240.3 if right else 216.5;sgn=1 if right else -1
  H.union(f,H.box(x,13,58,1.2,12,1.5))
  H.union(f,H.box(x,13,59.4,1.2,4.1,5.6))
  H.cut(f,H.box(239 if right else 216.9,25,59.5,2.2,15,2.8))
  # A sloped beam keeps the root attached when a release envelope is requested.
  pts=[(x,17),(x+1.2,17),(x+1.2+sgn*release,38),(x+sgn*release,38)]
  H.union(f,H.polygon(pts,62,3))
  pts=[(239.8,64.2),(238,64.2),(238,64.5),(239.8,65.5),(241.5,65.5),(241.5,64.2)] if right else [(216.5,64.2),(220,64.2),(220,64.5),(218.2,65.5),(216.5,65.5)]
  hook=xz(pts,35,3);H.moved(hook,sgn*release,0,0);H.union(f,hook)
 # Two independent M3 adjustable stop heads carry press overload to the support, not the switch.
 for y in (28,42):
  H.union(f,H.box(225, y-3.5,53,8,7,5.2))
  H.cut(f,H.box(226.05,20 if y==28 else 38.4,54.3,5.9,11.6,2.8))
  H.cut(f,H.cyl(229,y,45.5,1.8,16))
  H.cut(f,H.cyl(229,y,57.3,3,4.5))
 # Broad terminal/wire access on the right; no long closed tunnel.
 H.cut(f,H.box(238.9,29,54,2.2,12,6))
 return f

def keeper():
 b=H.box(219,24,62.2,20,22,2)
 H.union(b,H.cyl(CX,CY,64.1,7.2,1.3));H.union(b,H.cyl(CX,CY,65.3,6,4.2))
 H.cut(b,H.cyl(CX,CY,62.1,6.4,3.1));H.cut(b,H.cyl(CX,CY,65.2,4.4,4.4))
 # The footprint is deliberately simple; print broad lower face down, neck upward.
 return b

def cap():
 b=H.cyl(CX,CY,61,6,4.2);H.union(b,H.cyl(CX,CY,61,8,1))
 H.cut(b,H.cyl(CX,CY,60.9,4.8,4.1))
 H.union(b,H.cyl(CX,CY,65,4,5.2));H.union(b,H.cyl(CX,CY,70,6,4.5))
 H.union(b,M.createCylinderOrCone(A.point(CX,CY,74.5),.6,A.point(CX,CY,75),.55))
 H.union(b,H.cyl(CX,CY,64.05,1.5,1.2))
 return b

def modify():
 oldcap=next(o for o in A.ROOT.occurrences if o.isVisible and 'REC_CAP_LINKAGE_TBD' in o.component.name)
 old=occ('AD-R30_BUTTON_BRIDGE_R_S2');f=frame();add('REC_SUPPORT_BRIDGE',f);old.isLightBulbOn=False
 add('REC_GUIDE_KEEPER',keeper());add('REC_CAP',cap(),'orange');oldcap.isLightBulbOn=False
 sw=occ('AD-EC-ESWITCH_voice-a_SW4');b=M.copy(sw.bRepBodies.item(0));v=b.volume;H.moved(b,44.75,-15.75,45.45);add('REC_REMOTE_TL1105AF100Q',b,'gray')
 for y in (28,42):
  # Nominal head top =60.75; cap flange bottom=61, so the mechanical stop gap is 0.25.
  screw=H.cyl(229,y,45.75,1.5,12);H.union(screw,H.cyl(229,y,57.75,2.75,3));H.cut(screw,H.box(226.9,y-.45,59.75,4.2,.9,1.1));add('REC_STOP_M3x12_'+str(y),screw,'gray')
  nut=H.polygon([(229+3.175*math.cos(i*math.pi/3+math.pi/6),y+3.175*math.sin(i*math.pi/3+math.pi/6)) for i in range(6)],54.5,2.4);H.cut(nut,H.cyl(229,y,54.4,1.6,2.6));add('REC_STOP_NUT_'+str(y),nut,'gray')
 put('design.json',{'revision':'R30-A19','parent':PARENT,'remote_switch':'additional TL1105AF100Q same model as board SW4; no part bought','SW4_on_board_retained':True,'electrical_interface':'existing Voice A J8 pad1 KEY4_CONTACT, pad2 GND; parallel to board SW4; use dry contact only','switch_support_z_mm':59.05,'switch_top_z_mm':64.05,'actuator_axis_xy_mm':[229,35],'cap_top_z_mm':75,'nominal_adjustable_stop_gap_mm':.25,'switch_nominal_travel_mm':.25,'switch_travel_tolerance_mm':.1,'stop_calibration_required':True,'stop_screws':'2 M3x12, M3 nuts, dimensions-derived unthreaded references; threads not modeled','M3_pitch_mm':.5,'keeper_release_envelope_mm':2.3,'switch_clip_release_envelope_mm':.7,'switch_body_source_volume_delta_mm3':(b.volume-v)*1000,'physical_validation':False,'print_release':False,'whole_objective_complete':False,'return':'switch internal dome; printed cup mass/friction and return are test items','harness':'two insulated soldered wires at J8 DNP through-hole pads; service disconnect type and detailed wire geometry pending'})

def checks():
 fixed=S.visible();changed=[r for r in fixed if r[0].startswith('AD-R30A19_')];static=[]
 for r in changed:static+=pairs([r],[q for q in fixed if q[0]!=r[0] and (not q[0].startswith('AD-R30A19_') or q[0]>r[0])])
 put('static-check.json',{'hits':static,'pass':not static})
 # The fused vendor actuator cannot move independently. Record, never suppress, contact penetration.
 n,b,bb=next(r for r in changed if r[0].startswith('AD-R30A19_REC_CAP:'));press=[]
 for j in range(26):
  q=H.moved(M.copy(b),0,0,-j*.01);raw=pairs([(n,q,H.bounds(q))],[r for r in fixed if r[0]!=n])
  press.append({'travel_mm':j*.01,'all_raw_hits':raw,'non_switch_hits':[r for r in raw if not r['b'].startswith('AD-R30A19_REC_REMOTE_TL1105AF100Q:')]})
 put('press-motion.json',{'samples':press,'pass_no_unintended_static_hits':not any(r['non_switch_hits'] for r in press),'source_actuator_fused':True,'actuator_collision_is_NOT_an_actuation_or_force_simulation':True})
 # Release keeper clips with prescribed deflection, then lift the keeper and captured cap together.
 # Regenerate using the hidden inherited bridge reference, without altering the maintained frame.
 return not static and not any(r['non_switch_hits'] for r in press)

def run(ns,mode):
 global A,C,H,M,CAD,OUT,EV,S,G
 A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'));OUT=CAD/'assemblies/R30-serviceable';EV=OUT/'evidence/A19';EV.mkdir(parents=True,exist_ok=True)
 try:
  put('run-status.json',{'state':'running','mode':mode})
  for d0 in [A.APP.documents.item(i) for i in range(A.APP.documents.count)]:
   model=fusion.Design.cast(d0.products.itemByProductType('DesignProductType'))
   if model and not d0.isSaved and any(o.component.name=='_A19_construction' for o in model.rootComponent.occurrences):
    recovery=EV/('interrupted-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d');assert model.exportManager.execute(model.exportManager.createFusionArchiveExportOptions(str(recovery)));assert d0.close(False)
  ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False);old=A.APP.activeDocument
  # Preserve a current review before native work. It stays open, and no cloud document is overwritten.
  if old and old.isModified and not (OUT/'evidence/A17/preserved-review.json').exists() and not (EV/'preserved-review.json').exists():
   d=fusion.Design.cast(old.products.itemByProductType('DesignProductType'));folder=CAD/'archive/review-session-2026-10-27';folder.mkdir(parents=True,exist_ok=True)
   path=folder/('review-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d');assert d.exportManager.execute(d.exportManager.createFusionArchiveExportOptions(str(path)))
   put('preserved-review.json',{'name':old.name,'path':str(path.relative_to(CAD)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'left_open':True,'overwrote_cloud':False})
  assert not (CAD/TARGET).exists(),'Preserve maintained revision'
  rec=json.loads((CAD/'registry/fusion-cloud-map.json').read_text())['files'][PARENT];assert hashlib.sha256((CAD/PARENT).read_bytes()).hexdigest()==rec['sha256']
  df=A.APP.data.findFileById(rec['file_id']);assert df and df.isComplete and df.latestVersion.versionNumber==rec['version']
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/PARENT)))
  C.activate();A.colors();A.REPORT={};_,work=A.component('_A19_construction');H.WORK=work
  S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M
  G=ns['load']('r30_service');G.H=H;G.M=M
  modify();passed=checks()
  for c in A.DESIGN.allComponents:
   for sk in c.sketches:sk.isVisible=False
  path=CAD/TARGET if passed else EV/('rejected-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d')
  assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(path)))
  if passed:put('output-inventory.json',{'revision':'R30-A19','bodies':G.rows(A.ROOT)})
  assert A.APP.activeDocument.close(False)
  if old and old.isValid:old.activate()
  (EV/('generator.py' if passed else 'rejected-generator-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.py')).write_bytes(Path(__file__).read_bytes())
  put('run-status.json',{'state':'complete' if passed else 'rejected','path':str(path.relative_to(CAD)),'remaining_documents':A.APP.documents.count});A.APP.userInterface.messageBox('A19 REC build '+('saved' if passed else 'rejected; evidence retained')+'; own document closed.')
 except Exception:
  put('run-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
