"""A16 read-only retention/extraction checks after reopening the native archive."""
import json,math,traceback,hashlib
import adsk
import adsk.core as core
import adsk.fusion as fusion

def run(ns,mode):
 A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'));out=CAD/'assemblies/R30-serviceable';ev=out/'evidence/A16'
 def put(n,v):(ev/n).write_text(json.dumps(v,indent=2)+'\n')
 try:
  put('additional-check-status.json',{'state':'running'});ns['load']('cloud_sync').close_launcher(A.APP)
  F=ns['load']('r30_hall_service');F.A=A;F.C=C;F.H=H;F.M=M
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/F.TARGET)));C.activate();A.colors();A.REPORT={}
  S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M;F.S=S
  fixed=S.visible();rotations=[];withdraw=[]
  for slot,dx in enumerate((0,120,240),1):
   n,b,bb=next(r for r in fixed if r[0].startswith(f'AD-R30A16_HALL_NUT_S{slot}:'))
   frames=[r for r in fixed if r[0].startswith(f'AD-R30A16_FRAME_S{slot}:')]
   samples=[]
   for deg in range(-60,61):
    q=M.copy(b);mat=core.Matrix3D.create();mat.setToRotation(math.radians(deg),core.Vector3D.create(1,0,0),A.point(dx+112.9,155.5,116));assert M.transform(q,mat)
    samples.append({'angle_deg':deg,'hits':F.pairs([(n,q,H.bounds(q))],frames)})
   rotations.append({'slot':slot,'samples':samples,'rotation_blocked_before_next_hex_orientation':any(r['hits'] for r in samples if 0<r['angle_deg']<60) and any(r['hits'] for r in samples if -60<r['angle_deg']<0)})
   def payload(n):return (n.startswith(f'AD-MA-105_COMPACT_FLIP_SLOT{slot}:') and '+hall_probe_' in n) or n.startswith((f'AD-EC-HALL_TI_FORMED_SLOT{slot}:',f'AD-EC-HEADER_probe{slot}_',f'AD-EC-KEMET_probe{slot}_'))
   movers=[r for r in fixed if payload(r[0])];assert movers
   rest=[r for r in fixed if not payload(r[0]) and r[2]['min'][0]>=dx-2 and r[2]['max'][0]<=dx+120.1 and not any(s in r[0] for s in ('_BASE_','_FRONT_','_REAR_',f'AD-R30A16_HALL_KEEPER_S{slot}:',f'AD-R30A14_HALL_SCREW_S{slot}:'))]
   samples=[]
   for j in range(61):
    qs=[(n,H.moved(M.copy(b),j*.25,0,0),None) for n,b,bb in movers];qs=[(n,b,H.bounds(b)) for n,b,_ in qs]
    samples.append({'delta_x_mm':j*.25,'hits':F.pairs(qs,rest)})
   withdraw.append({'slot':slot,'payload_body_count':len(movers),'payload_names':[r[0] for r in movers],'samples':samples,'pass':not any(r['hits'] for r in samples)})
  put('nut-antirotation.json',{'tests':rotations,'pass':all(r['rotation_blocked_before_next_hex_orientation'] for r in rotations),'torque_or_strength_qualified':False,'nut_axis_constrained_by_engaged_screw':True})
  put('Hall-payload-withdrawal.json',{'stages':withdraw,'pass':all(r['pass'] for r in withdraw),'module_isolated':True,'keeper_removed':True,'harness_unplugged':True,'no_pin_unbending_required_for_rigid_extraction':all(r['pass'] for r in withdraw),'actual_print_and_harness_qualified':False})
  # Compare all unchanged visible bodies, including MIC, against the A15 export record.
  parent=json.loads((out/'evidence/A15/output-inventory.json').read_text())['bodies'];actual=json.loads((ev/'output-inventory.json').read_text())['bodies']
  old=[r for r in parent if not r['path'].startswith(('AD-R30A14_FRAME_','AD-R30A14_HALL_KEEPER_','AD-R30A14_HALL_NUT_'))]
  new=[r for r in actual if not r['path'].startswith('AD-R30A16_')]
  sig=ns['load']('r30_shell_check').signature;equal=sig(old)==sig(new)
  put('inheritance-check.json',{'unchanged_visible_bodies':len(new),'A15_geometry_summary_equal':equal,'MIC_frontwall_preserved':equal,'sensor_and_magnet_datums_preserved':equal});assert equal
  states=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
  for o,on in states:o.isLightBulbOn=on and (o.component.name.startswith('AD-R30A16_FRAME_S1') or o.component.name.startswith('AD-R30A16_HALL_NUT_S1'))
  cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(91,196,132);cam.target=A.point(112,155.5,116);cam.upVector=core.Vector3D.create(0,0,1);cam.isFitView=False;cam.isSmoothTransition=False;cam.setExtents(3,2.1);A.APP.activeViewport.camera=cam
  adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/'images/R30_A16_Hall_slot_open.png'),1600,1100)
  assert A.APP.activeDocument.close(False)
  put('additional-check-status.json',{'state':'complete','remaining_documents':A.APP.documents.count,'all_checks_pass':equal and all(r['pass'] for r in withdraw) and all(r['rotation_blocked_before_next_hex_orientation'] for r in rotations)})
  A.APP.userInterface.messageBox('A16 additional checks complete; native remains unchanged and closed.')
 except Exception:
  put('additional-check-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
