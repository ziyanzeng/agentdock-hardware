"""Reopen REC candidate; check real service sequence, control and cover motion."""
from pathlib import Path
import json,math,traceback,hashlib
import adsk
import adsk.core as core
import adsk.fusion as fusion

def run(ns,mode):
 A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'));F=ns['load']('r30_remote_rec');rev=F.REV;out=CAD/'assemblies/R30-serviceable';ev=out/'evidence'/rev
 def put(n,v):(ev/n).write_text(json.dumps(v,indent=2)+'\n')
 old=None
 try:
  put('check-status.json',{'state':'running'});ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False);old=A.APP.activeDocument
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/F.TARGET)));C.activate();A.colors();A.REPORT={};_,work=A.component('_REC_check_only');H.WORK=work
  S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M
  F.A=A;F.C=C;F.H=H;F.M=M;F.S=S
  G=ns['load']('r30_service');G.H=H;sig=ns['load']('r30_shell_check').signature
  expected=json.loads((ev/'output-inventory.json').read_text())['bodies'];actual=G.rows(A.ROOT);equal=sig(actual)==sig(expected);put('reopen.json',{'body_count':len(actual),'geometry_summary_equal':equal,'sha256':hashlib.sha256((CAD/F.TARGET).read_bytes()).hexdigest()});assert equal
  pre='AD-R30'+rev+'_';fixed=S.visible();new=[r for r in fixed if r[0].startswith(pre)];service=[]
  support=lambda n:n.startswith(pre+'REC_SUPPORT_BRIDGE:')
  cap=lambda n:n.startswith(pre+'REC_CAP:')
  keeper=lambda n:n.startswith(pre+'REC_GUIDE_KEEPER:')
  sw=lambda n:n.startswith(pre+'REC_REMOTE_TL1105AF100Q:')
  stop=lambda n:n.startswith(pre+'REC_STOP_M3x12_')
  nut=lambda n:n.startswith(pre+'REC_STOP_NUT_')
  front=lambda n:n.startswith('AD-R30A14_FRONT_')
  def move(label,choose,exclude,delta,replacement=None):
   movers=[r for r in fixed if choose(r[0])];assert movers,label
   rest=[r for r in fixed if not choose(r[0]) and not exclude(r[0]) and not front(r[0]) and not(replacement and support(r[0]))]
   if replacement:rest.append(('released_support',replacement,H.bounds(replacement)))
   samples=[]
   for i in range(41):
    xyz=[v*i/40 for v in delta];qs=[(n,H.moved(M.copy(b),*xyz),None) for n,b,bb in movers];qs=[(n,b,H.bounds(b)) for n,b,_ in qs]
    samples.append({'translation_mm':xyz,'hits':F.pairs(qs,rest)})
   service.append({'stage':label,'samples':samples,'pass':not any(r['hits'] for r in samples)})
   put('service.json',{'state':'running','stages':service})
  released=F.frame(release=2.3)
  move('release_side_arms_then_lift_keeper_and_captured_cap',lambda n:keeper(n) or cap(n),lambda n:False,(0,0,26),released)
  move('release_switch_clips_then_lift_pre_wired_switch',sw,lambda n:cap(n) or keeper(n),(0,0,16),F.frame(switch_release=.7))
  move('remove_adjusting_screws_upward',stop,lambda n:cap(n) or keeper(n) or sw(n),(0,0,22))
  for yy,sign in ((28,-1),(42,1)):
   move('nut_'+str(yy)+'_outward_open_channel',lambda n,yy=yy:n.startswith(pre+'REC_STOP_NUT_'+str(yy)+':'),lambda n:cap(n) or keeper(n) or sw(n) or stop(n),(0,sign*12,0))
  put('service.json',{'state':'complete','stages':service,'pass':all(r['pass'] for r in service),'front_cover_removed':True,'switch_harness_disconnected':True,'clip_release_is_prescribed_geometry_not_FEA':True,'actual_force_or_print_fit_accepted':False})
  # Independent stop contact: at nominal .25 travel surfaces meet; .30 must be mechanically obstructed.
  n,b,bb=next(r for r in fixed if cap(r[0]));q=H.moved(M.copy(b),0,0,-.30)
  hardhits=F.pairs([(n,q,H.bounds(q))],[r for r in fixed if stop(r[0])]);put('hardstop-witness.json',{'beyond_nominal_travel_mm':.30,'stop_hits':hardhits,'two_stops_block':len(hardhits)==2,'switch_allowable_overload_not_known':True,'not_an_actuator_force_simulation':True})
  tools=[]
  for yy in (28,42):
   tool=H.cyl(229,yy,60.75,3,40)
   hits=F.pairs([('stop_driver_'+str(yy),tool,H.bounds(tool))],[r for r in fixed if not cap(r[0]) and not keeper(r[0]) and not front(r[0]) and not stop(r[0])])
   tools.append({'axis':[229,yy],'diameter_mm':6,'length_mm':40,'hits':hits})
  put('driver-access.json',{'samples':tools,'pass':not any(r['hits'] for r in tools),'front_cover_cap_keeper_removed':True,'actual_driver_not_measured':True})
  turns=[]
  support_body=next(r[1] for r in fixed if support(r[0]))
  for yy in (28,42):
   nb=next(r[1] for r in fixed if r[0].startswith(pre+'REC_STOP_NUT_'+str(yy)+':'))
   for deg in (-9,9):
    qb=M.copy(nb);mat=core.Matrix3D.create();mat.setToRotation(math.radians(deg),core.Vector3D.create(0,0,1),A.point(229,yy,54.5));assert M.transform(qb,mat)
    turns.append({'nut_y_mm':yy,'angle_deg':deg,'intersection_mm3':S.vol(qb,support_body)})
  restrained=all(r['intersection_mm3']>1e-4 for r in turns)
  put('nut-antirotation.json',{'samples':turns,'pass_nominal_fixed_axis_restraint':restrained,'fixed_axis_assumption':'screw engaged in nut','not_strength_or_torque_validation':True})
  controls=[]
  for code in ('B3','N3'):
   for slot in (1,2,3):
    name,b,bb=next(r for r in fixed if r[0].startswith(f'AD-R30_{code}_S{slot}_{code}_02_'))
    for j in range(81 if code=='B3' else 101):
     z=-j*.1 if code=='B3' else j*.5;q=H.moved(M.copy(b),0,0,z)
     controls.append({'part':name,'travel_z_mm':z,'hits':F.pairs([(name,q,H.bounds(q))],new)})
  put('control-motion.json',{'samples':controls,'pass':not any(r['hits'] for r in controls)})
  covers=[]
  for rear,split in ((False,121),(True,112.5)):
   label='REAR' if rear else 'FRONT';lift=1.2 if rear else 9.5;l,r,_=S.join_halves(S.shell_panel(rear,1.4),split,label)
   for xyz in [(0,0,i*lift/10) for i in range(11)]+[(0,(1 if rear else -1)*i,lift) for i in range(1,111,2)]:
    qs=[(label,H.moved(M.copy(q),*xyz),None) for q in (l,r)];qs=[(n,b,H.bounds(b)) for n,b,_ in qs]
    covers.append({'cover':label,'translation_mm':xyz,'hits':F.pairs(qs,new)})
  put('cover-removal.json',{'samples':covers,'pass':not any(r['hits'] for r in covers)})
  # Keep A15 cable reserve intact; using J8 avoids a tall REC stem through that box.
  b=H.box(210,15,24,35,30,20);route=F.pairs([('A15_FFC_spare_volume',b,H.bounds(b))],new)
  put('FFC-reserve-check.json',{'hits':route,'pass':not route,'selected_FFC_route_unchanged':True})
  # Native review views, without changing the maintained archive.
  states=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
  for o,on in states:o.isLightBulbOn=on and o.component.name.startswith(pre)
  cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(286,-23,119);cam.target=A.point(225,35,57);cam.upVector=core.Vector3D.create(0,0,1);cam.isFitView=False;cam.isSmoothTransition=False;cam.setExtents(7.5,5.2);A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/'images'/('R30_'+rev+'_REC_module.png')),1600,1100)
  for o,on in states:o.isLightBulbOn=on and o.component.name.startswith(pre) and not o.component.name.startswith((pre+'REC_CAP',pre+'REC_GUIDE_KEEPER'))
  cam.eye=A.point(267,3,100);cam.target=A.point(229,35,58);cam.setExtents(4.6,3.2);A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/'images'/('R30_'+rev+'_REC_open.png')),1600,1100)
  assert A.APP.activeDocument.close(False)
  if old and old.isValid:old.activate()
  passed=restrained and not any(r['hits'] for r in tools) and all(r['pass'] for r in service) and len(hardhits)==2 and not any(r['hits'] for r in controls+covers) and not route
  put('check-status.json',{'state':'complete','pass':passed,'remaining_documents':A.APP.documents.count});A.APP.userInterface.messageBox('REC native check finished; results recorded; own document closed.')
 except Exception:
  put('check-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
