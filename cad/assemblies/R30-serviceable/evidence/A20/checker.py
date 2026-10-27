"""Native checks for tool-free driver retention; preserve raw collisions and assumptions."""
from pathlib import Path
import json,math,traceback,hashlib
import adsk
import adsk.core as core

def run(ns,mode):
 A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'));F=ns['load']('r30_drivers');out=CAD/'assemblies/R30-serviceable';ev=out/'evidence'/F.REV;pre='AD-R30'+F.REV+'_'
 def put(n,v):(ev/n).write_text(json.dumps(v,indent=2)+'\n')
 old=None
 try:
  put('check-status.json',{'state':'running','mode':mode});ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False);old=A.APP.activeDocument
  path=CAD/F.TARGET if mode.endswith('_check') else CAD/json.loads((ev/'run-status.json').read_text())['path']
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(path)));C.activate();A.colors();A.REPORT={};_,w=A.component('_driver_check_only');H.WORK=w
  S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M;F.A=A;F.C=C;F.H=H;F.M=M;F.S=S
  G=ns['load']('r30_service');G.H=H
  fixed=S.visible();new=[r for r in fixed if r[0].startswith(pre)]
  if mode.endswith('_probe'):
   pairs=json.loads((ev/'static-check.json').read_text())['hits'];detail=[]
   for row in pairs:
    a=next(r[1] for r in fixed if r[0]==row['a']);b=next(r[1] for r in fixed if r[0]==row['b']);q=M.copy(a);assert M.booleanOperation(q,M.copy(b),ns['fusion'].BooleanTypes.IntersectionBooleanType)
    detail.append(dict(row,intersection_bounds=H.bounds(q)))
   put('intersection-detail.json',detail);passed=False
  else:
   sig=ns['load']('r30_shell_check').signature;expected=json.loads((ev/'output-inventory.json').read_text())['bodies'];actual=G.rows(A.ROOT);equal=sig(actual)==sig(expected);put('reopen.json',{'body_count':len(actual),'geometry_summary_equal':equal,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()});assert equal
   rear=lambda n:n.startswith('AD-R30A14_REAR_')
   bas=lambda n:n.startswith(pre+'BASE_')
   service=[]
   def sample(label,movers,rest,poses):
    rr=[]
    for label_pose,fn in poses:
     qs=[]
     for n,b,bb in movers:
      q=fn(M.copy(b));qs.append((n,q,H.bounds(q)))
     rr.append({'pose':label_pose,'hits':F.pairs(qs,rest)})
    service.append({'stage':label,'mover_count':len(movers),'samples':rr,'pass':not any(x['hits'] for x in rr)})
    put('service.json',{'state':'running','stages':service})
   released_bases=[('released_base_'+side,b,H.bounds(b)) for _,side,b in F.modified_bases(2)]
   for slot,cx in enumerate((60,180,300),1):
    carrier=lambda n:n.startswith(pre+'DRIVER_CARRIER_S'+str(slot)+':')
    board=lambda n:n.startswith(pre+'DRIVER_S'+str(slot)+':')
    module=lambda n:carrier(n) or board(n)
    movers=[r for r in fixed if module(r[0])]
    rest=[r for r in fixed if not module(r[0]) and not bas(r[0]) and not rear(r[0])]+released_bases
    poses=[({'lift_mm':i},lambda b,i=i:H.moved(b,0,0,i)) for i in range(60)]
    poses += [({'lift_mm':59,'rearward_mm':i},lambda b,i=i:H.moved(b,0,i,59)) for i in range(1,61)]
    sample('S'+str(slot)+'_whole_carrier_up59_then_rear60',movers,rest,poses)
    # Individual board service leaves its carrier fixed; the rear edge acts as a nominal pivot.
    released=F.carrier(slot,cx,1.8)
    rest=[r for r in fixed if not board(r[0]) and not carrier(r[0]) and not rear(r[0])]+[('released_carrier',released,H.bounds(released))]
    def tilt(b,degrees):
     mat=core.Matrix3D.create();mat.setToRotation(math.radians(-degrees),core.Vector3D.create(1,0,0),A.point(cx,174.25,12.4));assert M.transform(b,mat);return b
    poses=[({'tilt_deg':i*.25},lambda b,i=i:tilt(b,i*.25)) for i in range(33)]
    poses += [({'tilt_deg':8,'forward_mm':i*.1},lambda b,i=i:H.moved(tilt(b,8),0,-i*.1,0)) for i in range(1,41)]
    poses += [({'tilt_deg':8,'forward_mm':4,'lift_mm':i*.5},lambda b,i=i:H.moved(tilt(b,8),0,-4,i*.5)) for i in range(1,41)]
    sample('S'+str(slot)+'_board_release_tilt_forward_lift',[r for r in fixed if board(r[0])],rest,poses)
   put('service.json',{'state':'complete','stages':service,'pass':all(r['pass'] for r in service),'rear_cover_removed':True,'front_cover_and_flip_modules_retained':True,'all_driver_harnesses_disconnected':True,'release_shapes_not_FEA':True})
   releases=[]
   for step in range(11):
    qbase=[(side,b,H.bounds(b)) for _,side,b in F.modified_bases(step*.2)]
    hits=F.pairs(qbase,[r for r in fixed if not bas(r[0])]);releases.append({'base_release_mm':step*.2,'hits':hits})
   for slot,cx in enumerate((60,180,300),1):
    for step in range(10):
     b=F.carrier(slot,cx,step*.2);hits=F.pairs([('released_carrier',b,H.bounds(b))],[r for r in fixed if not r[0].startswith(pre+'DRIVER_CARRIER_S'+str(slot)+':')]);releases.append({'slot':slot,'board_release_mm':step*.2,'hits':hits})
   put('release-envelopes.json',{'samples':releases,'pass':not any(r['hits'] for r in releases),'not_FEA_or_force_validation':True})
   covers=[]
   for rear_cover,split in ((False,121),(True,112.5)):
    label='REAR' if rear_cover else 'FRONT';lift=1.2 if rear_cover else 9.5;l,r,_=S.join_halves(S.shell_panel(rear_cover,1.4),split,label)
    for xyz in [(0,0,i*lift/10) for i in range(11)]+[(0,(1 if rear_cover else -1)*i,lift) for i in range(1,111,2)]:
     qs=[(label,H.moved(M.copy(q),*xyz),None) for q in (l,r)];qs=[(n,b,H.bounds(b)) for n,b,_ in qs];covers.append({'cover':label,'translation_mm':xyz,'hits':F.pairs(qs,new)})
   put('cover-removal.json',{'samples':covers,'pass':not any(r['hits'] for r in covers)})
   # Connector mating is a conservative space check; actual supplied plugs still need measuring.
   plugs=[]
   for slot,cx in enumerate((60,180,300),1):
    for label,x,y,ww,dd in [('control',cx-12.1,144.2,12.5,5),('power',cx+8.8,147.5,5,13.5),('motor',cx-16.2,158.2,17,9)]:
     z=22.6 if label!='motor' else 21.1;b=H.box(x,y,z,ww,dd,15);plugs.append({'slot':slot,'interface':label,'bounds':H.bounds(b),'hits':F.pairs([(label,b,H.bounds(b))],fixed)})
   put('plug-reserves.json',{'samples':plugs,'pass_nominal_space':not any(r['hits'] for r in plugs),'actual_connectors_not_qualified':True,'wires_and_bend_space_not_modeled':True})
   states=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
   for o,on in states:o.isLightBulbOn=on and o.component.name.startswith(pre) and ('S1' in o.component.name or o.component.name.endswith('BASE_L'))
   cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(120,220,105);cam.target=A.point(60,155,10);cam.upVector=core.Vector3D.create(0,0,1);cam.isFitView=False;cam.isSmoothTransition=False;cam.setExtents(8,6);A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/'images'/('R30_'+F.REV+'_driver_mount.png')),1600,1100)
   for o,on in states:o.isLightBulbOn=on and o.component.name.startswith(pre+'DRIVER_CARRIER_S1')
   cam.eye=A.point(110,105,75);cam.target=A.point(60,155,12);cam.setExtents(6.5,4.5);A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/'images'/('R30_'+F.REV+'_driver_carrier.png')),1600,1100)
   passed=all(r['pass'] for r in service) and not any(r['hits'] for r in releases+covers+plugs)
  assert A.APP.activeDocument.close(False)
  if old and old.isValid:old.activate()
  (ev/'checker.py').write_bytes(Path(__file__).read_bytes());put('check-status.json',{'state':'complete','mode':mode,'pass':passed,'remaining_documents':A.APP.documents.count});A.APP.userInterface.messageBox(F.REV+' driver check recorded; own document closed.')
 except Exception:
  put('check-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
