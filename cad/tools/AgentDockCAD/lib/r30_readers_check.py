"""Reader service and reserved-envelope checks; nominal PCB is not lot validation."""
from pathlib import Path
import json,hashlib,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion

def run(ns,mode):
 A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'));F=ns['load']('r30_readers');out=CAD/'assemblies/R30-serviceable';ev=out/'evidence'/F.REV;pre='AD-R30'+F.REV+'_'
 def put(n,v):(ev/n).write_text(json.dumps(v,indent=2)+'\n')
 old=None
 try:
  put('check-status.json',{'state':'running','mode':mode});ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False);old=A.APP.activeDocument
  path=CAD/F.TARGET;assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(path)));C.activate();A.colors();A.REPORT={};_,w=A.component('_reader_check_only');H.WORK=w
  S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M;F.A=A;F.C=C;F.H=H;F.M=M;F.S=S
  G=ns['load']('r30_service');G.H=H;sig=ns['load']('r30_shell_check').signature
  rows=G.rows(A.ROOT);expected=json.loads((ev/'output-inventory.json').read_text())['bodies'];assert sig(rows)==sig(expected)
  put('reopen.json',{'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'body_count':len(rows),'geometry_summary_equal':True})
  parent=json.loads((out/'evidence/A21/output-inventory.json').read_text())['bodies']
  oldnames=[f'AD-R30_N3_S{i}_N3_01_open_front_slot' for i in (1,2,3)]+[f'AD-R24_RC522_{i}_PROVISIONAL' for i in (1,2,3)]
  before=[r for r in parent if not any(r['path'].startswith(n+':') for n in oldnames)];after=[r for r in rows if not r['path'].startswith(pre)]
  inherited=sig(before)==sig(after);put('inherited-comparison.json',{'body_count':len(before),'geometry_summary_equal':inherited,'exclusions':oldnames,'MIC_and_drivers_included':True});assert inherited
  fixed=S.visible();new=[r for r in fixed if r[0].startswith(pre)];stages=[]
  def sample(label,movers,rest,poses):
   rr=[]
   for xyz in poses:
    qs=[]
    for n,b,bb in movers:
     q=H.moved(M.copy(b),*xyz);qs.append((n,q,H.bounds(q)))
    rr.append({'translation_mm':xyz,'hits':F.pairs(qs,rest)})
   stages.append({'stage':label,'mover_count':len(movers),'samples':rr,'pass':not any(x['hits'] for x in rr)});put('service.json',{'state':'running','stages':stages})
  front=lambda n:n.startswith('AD-R30A14_FRONT_')
  cards=lambda n:any(n.startswith(f'AD-R30_N3_S{i}_N3_02_') for i in (1,2,3))
  for slot,cx in enumerate((60,180,300),1):
   board=lambda n:n.startswith(pre+'READER_PCB_S'+str(slot)+':')
   frame=lambda n:n.startswith(pre+'READER_FRAME_S'+str(slot)+':')
   q=F.frame(cx,2);released=('released_frame',q,H.bounds(q))
   rest=[r for r in fixed if not board(r[0]) and not frame(r[0]) and not front(r[0]) and not cards(r[0])]+[released]
   sample(f'S{slot}_PCB_up75_forward110',[r for r in fixed if board(r[0])],rest,[(0,0,i) for i in range(76)]+[(0,-i,75) for i in range(2,111,2)])
   rest=[r for r in fixed if not board(r[0]) and not frame(r[0]) and not front(r[0]) and not cards(r[0]) and not r[0].startswith('AD-R30A14_REAR_')]
   sample(f'S{slot}_dock_up11_rear6_up76_forward110',[r for r in fixed if board(r[0]) or frame(r[0])],rest,[(0,0,i) for i in range(12)]+[(0,i*.5,11) for i in range(1,13)]+[(0,6,i) for i in range(12,77)]+[(0,6-i,76) for i in range(2,111,2)])
  put('service.json',{'state':'complete','stages':stages,'pass':all(s['pass'] for s in stages),'front_cover_and_NFC_cards_removed':True,'rear_cover_retained_for_PCB_only_removed_for_dock':True,'flip_modules_retained':True,'reader_harnesses_disconnected_before_service':True,'continuous_sweep_proven':False})
  releases=[];reserves=[];topstops=[]
  for slot,cx in enumerate((60,180,300),1):
   for i in range(21):
    b=F.frame(cx,i*.1);releases.append({'slot':slot,'release_mm':i*.1,'hits':F.pairs([('released_frame',b,H.bounds(b))],[r for r in fixed if not r[0].startswith(pre+'READER_FRAME_S'+str(slot)+':')])})
   for label,b in F.reserves(cx):
    reserves.append({'slot':slot,'reserve':label,'bounds':H.bounds(b),'hits':F.pairs([(label,b,H.bounds(b))],fixed)})
   b=H.cyl(cx+27,93.2,67.5,4,17.5);reserves.append({'slot':slot,'reserve':'D8_fingertip_above_release_TAB_not_hand_validation','bounds':H.bounds(b),'hits':F.pairs([('finger',b,H.bounds(b))],[r for r in fixed if not front(r[0]) and not cards(r[0])])})
   r=next(r for r in fixed if r[0].startswith(pre+'READER_FRAME_S'+str(slot)+':'));topstops.append({'slot':slot,'frame_max_z_mm':r[2]['max'][2],'front_cover_underside_z_mm':68,'retention_free_lift_mm':68-r[2]['max'][2],'minimum_tab_clear_lift_mm':10.0})
  put('release-envelopes.json',{'samples':releases,'pass':not any(r['hits'] for r in releases),'prescribed_deformation_not_FEA':True})
  put('reserved-envelopes.json',{'samples':reserves,'pass':not any(r['hits'] for r in reserves),'PCB_edge_clearance_and_actual_connector_not_established':True})
  put('cover-retention.json',{'slots':topstops,'requires_front_cover_installed':True,'load_capacity_not_established':True})
  covers=[]
  for rear,split in ((False,121),(True,112.5)):
   label='REAR' if rear else 'FRONT';lift=1.2 if rear else 9.5;l,r,_=S.join_halves(S.shell_panel(rear,1.4),split,label)
   for xyz in [(0,0,i*lift/10) for i in range(11)]+[(0,(1 if rear else -1)*i,lift) for i in range(1,111,2)]:
    qs=[(label,H.moved(M.copy(q),*xyz),None) for q in (l,r)];qs=[(n,b,H.bounds(b)) for n,b,_ in qs];covers.append({'cover':label,'translation_mm':xyz,'hits':F.pairs(qs,new)})
  put('cover-removal.json',{'samples':covers,'pass':not any(r['hits'] for r in covers)})
  controls=[]
  for slot in (1,2,3):
   body=next(r for r in fixed if r[0].startswith(f'AD-R30_N3_S{slot}_N3_02_'))
   for d in range(51):
    q=H.moved(M.copy(body[1]),0,0,d);controls.append({'slot':slot,'NFC_card_lift_mm':d,'hits':F.pairs([('card',q,H.bounds(q))],new)})
  put('card-motion.json',{'samples':controls,'pass':not any(r['hits'] for r in controls),'existing_N3_latch_internal_motion_unchanged':True})
  additions=[]
  for slot,cx in enumerate((60,180,300),1):
   prior=next(o.bRepBodies.item(0) for o in A.ROOT.occurrences if o.component.name==f'AD-R30_N3_S{slot}_N3_01_open_front_slot');current=next(o.bRepBodies.item(0) for o in A.ROOT.occurrences if o.component.name==pre+'N3_SLOT_S'+str(slot))
   removed=M.copy(prior);assert M.booleanOperation(removed,M.copy(current),fusion.BooleanTypes.DifferenceBooleanType)
   added=M.copy(current);assert M.booleanOperation(added,M.copy(prior),fusion.BooleanTypes.DifferenceBooleanType)
   additions.append({'slot':slot,'removed_mm3':removed.volume*1000,'added_mm3':added.volume*1000,'added_bounds':H.bounds(added)})
  put('N3-additions.json',{'slots':additions,'pass_no_original_material_removed':all(abs(r['removed_mm3'])<1e-4 for r in additions)})
  states=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
  def photo(suffix,filter,eye,target,extents):
   for o,on in states:o.isLightBulbOn=on and filter(o.component.name)
   for c in A.DESIGN.allComponents:
    for sk in c.sketches:sk.isVisible=False
   cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(*eye);cam.target=A.point(*target);cam.upVector=core.Vector3D.create(0,0,1);cam.isFitView=False;cam.isSmoothTransition=False;cam.setExtents(*extents);A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/'images'/('R30_'+F.REV+'_'+suffix+'.png')),1600,1200)
  photo('reader_installed',lambda n:(n.startswith(pre) and n.endswith('S1')) or n.startswith('AD-R30_N3_S1_N3_02_'),(120,150,100),(60,88,37),(12,10.5))
  photo('reader_frame',lambda n:n==pre+'READER_FRAME_S1',(115,30,105),(60,92,35),(12,10.5))
  # Changes are only temporary visibility/camera states during verification.
  passed=all(s['pass'] for s in stages) and not any(r['hits'] for r in releases+reserves+covers+controls) and inherited and all(abs(r['removed_mm3'])<1e-4 for r in additions)
  assert A.APP.activeDocument.close(False)
  if old and old.isValid:old.activate()
  (ev/'checker.py').write_bytes(Path(__file__).read_bytes());put('check-status.json',{'state':'complete','pass':passed,'remaining_documents':A.APP.documents.count});A.APP.userInterface.messageBox(F.REV+' reader check recorded; own document closed.')
 except Exception:
  put('check-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
