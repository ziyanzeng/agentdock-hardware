"""Check complete flip-module access before replacing the bottom-fastened interface."""
from pathlib import Path
import hashlib,json,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion

def run(ns,mode):
 global A,C,H,M,CAD,S,EV
 A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'))
 EV=CAD/'assemblies/R30-serviceable/evidence/A36';EV.mkdir(parents=True,exist_ok=True)
 if mode=='r29_r30_flip_mount_build':
  build(ns);return
 def put(n,v):(EV/n).write_text(json.dumps(v,indent=2)+'\n')
 try:
  assert mode=='r29_r30_flip_mount_probe'
  put('probe-status.json',{'state':'running'})
  ns['load']('cloud_sync').close_launcher(A.APP)
  current=json.loads((CAD/'registry/current-design.json').read_text(encoding='utf-8'));p=CAD/current['assembly_native']
  assert hashlib.sha256(p.read_bytes()).hexdigest()==current['assembly_sha256']
  mapped=json.loads((CAD/'registry/fusion-cloud-map.json').read_text(encoding='utf-8'))['files'][current['assembly_native']]
  df=A.APP.data.findFileById(mapped['file_id']);assert df.isComplete and df.latestVersion.versionNumber==mapped['version']
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(p)));C.activate()
  S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M
  G=ns['load']('r30_service');G.H=H
  assert ns['load']('r30_shell_check').signature(G.rows(A.ROOT))==ns['load']('r30_shell_check').signature(json.loads((CAD/current['inventory']).read_text(encoding='utf-8'))['bodies'])
  fixed=S.visible();family=json.loads((CAD/current['inventory']).parent.joinpath('mounting-inventory.json').read_text(encoding='utf-8'))['bodies']
  fam={r['path']+'/'+r['name']:r['audit_family'] for r in family}
  flip_families={'M30-F06','M30-F07',*[f'M30-F{i:02}' for i in range(15,22)]}
  def slot(r):return min(3,max(1,int(((r[2]['min'][0]+r[2]['max'][0])/2)/120)+1))
  def isflip(r,i):return fam[r[0]] in flip_families and slot(r)==i
  def cover(n):return n.startswith(('AD-R30A14_FRONT_','AD-R30A29_FRONT_','AD-R30A29_WINDOW_','AD-R30A14_REAR_'))
  paths=[]
  for i in (1,2,3):
   payload=[r for r in fixed if isflip(r,i) and not r[0].startswith('AD-R17_SCREW_')]
   rest=[r for r in fixed if not isflip(r,i) and not cover(r[0])]
   samples=[]
   for xyz in [(0,0,j) for j in range(0,79,3)]+[(0,j,78) for j in range(3,121,3)]:
    samples.append({'delta_mm':xyz,'hits':translated_pairs(payload,rest,xyz)})
   paths.append({'slot':i,'payload_body_count':len(payload),'samples':samples,'pass':not any(r['hits'] for r in samples)})
   put('baseline-module-extraction.json',{'stages':paths,'covers_removed':True,'four_bottom_screws_removed_per_module':True,'motor_and_Hall_harnesses_disconnected':True,'continuous_sweep_proven':False})
   adsk.doEvents()
  tools=[]
  for i,dx in enumerate((0,120,240),1):
   for y in (166,168,170):
    b=H.cyl(dx+20.55,y,10.4,3,180)
    tools.append({'slot':i,'axis_mm':[dx+20.55,y],'tool':'D6 vertical driver above Z10.4','hits':pairs([('tool',b,H.bounds(b))],[r for r in fixed if not cover(r[0])])})
  put('rear-lock-tool-candidates.json',{'candidates':tools,'covers_removed':True,'actual_tool_not_qualified':True})
  frame=next(r for r in fixed if r[0].startswith('AD-R30A16_FRAME_S1:'));sections=[]
  for z in (3.1,5.9,6.1,8.5,10.1):
   q=M.copy(frame[1]);M.booleanOperation(q,H.box(0,90,z,120,90,.2),fusion.BooleanTypes.IntersectionBooleanType)
   sections.append({'z_mm':z,'volume_mm3':q.volume*1000,'bounds':H.bounds(q) if q.volume else None})
  put('frame-foot-sections.json',sections)
  states=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
  try:
   for o,on in states:o.isLightBulbOn=on and o.component.name=='AD-R30A16_FRAME_S1'
   cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(215,235,190);cam.target=A.point(59.5,129,74);cam.upVector=core.Vector3D.create(0,0,1);cam.isSmoothTransition=False;cam.setExtents(18,18);A.APP.activeViewport.camera=cam
   A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(EV/'frame-reference.png'),1400,1400)
  finally:
   for o,on in states:o.isLightBulbOn=on
  assert A.APP.activeDocument.close(False)
  put('probe-status.json',{'state':'complete','parent':current['assembly_native'],'sha256':current['assembly_sha256'],'remaining_documents':A.APP.documents.count})
  A.APP.userInterface.messageBox('Flip-module access probe complete. Source unchanged; document closed.')
 except Exception:
  put('probe-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())

def pairs(qs,rest):
 hits=[]
 for n,b,bb in qs:
  for nn,q,qb in rest:
   if S.overlaps(bb,qb):
    v=S.vol(b,q)
    if v>1e-4:
     intersection=M.copy(b);assert M.booleanOperation(intersection,M.copy(q),fusion.BooleanTypes.IntersectionBooleanType)
     hits.append({'a':n,'b':nn,'mm3':v,'bounds':H.bounds(intersection)})
 return hits

def translated_pairs(qs,rest,xyz):
 hits=[]
 for n,b,bb in qs:
  moved_bb={k:[bb[k][j]+xyz[j] for j in range(3)] for k in ('min','max')}
  candidates=[r for r in rest if S.overlaps(moved_bb,r[2])]
  if candidates:hits+=pairs([(n,H.moved(M.copy(b),*xyz),moved_bb)],candidates)
 return hits


def build(ns):
 from datetime import datetime,timezone
 run_id=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
 source_hash=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
 def put(n,v):
  if isinstance(v,dict):v=dict(v,run_id=run_id,generator_sha256=source_hash)
  (EV/n).write_text(json.dumps(v,indent=2)+'\n')
 target='assemblies/R30-serviceable/native/AgentDock_R30_A36_FlipMount.f3d'
 R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H
 global S
 S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M
 def occurrence(name):return next(o for o in A.ROOT.occurrences if o.component.name==name)
 def prism(points,y,length):
  q=H.polygon(points,0,length);H.rotated(q,90,(1,0,0));return H.moved(q,0,y+length,0)
 def replace(name,b):
  o=occurrence(name);new=R.replace_body_in_place(o.component.bRepBodies.item(0),b)
  o.component.attributes.add('AgentDock','modified_revision','R30-A36');return new
 try:
  put('build-status.json',{'state':'running'})
  for name in ('service.json','tool-and-retention.json','reopen.json'):put(name,{'state':'not_run','pass':False})
  tx=R.begin_revision(ns,'R30-A36',target);H.WORK=A.ROOT
  before=G.rows(A.ROOT);old=S.visible();modified=[];removed=[];renamed=[]
  bases={side:M.copy(occurrence('AD-R30A34_BASE_'+side).bRepBodies.item(0)) for side in ('L','R')}
  frames=[]
  for i,dx in enumerate((0,120,240),1):
   frame_name=f'AD-R30A16_FRAME_S{i}';frame=M.copy(occurrence(frame_name).bRepBodies.item(0));base=bases['L' if i==1 else 'R']
   # Remove obsolete nut towers and fill their clearance holes in the flat foot.
   for x in (dx+20.55,dx+106.55):
    for y in (103,142):
     H.cut(frame,H.cyl(x,y,6,5.01,4.2));H.union(frame,H.cyl(x,y,3,1.71,3))
     H.union(base,H.cyl(x,y,0,2.91,3))
   # An open rear cutout clears the driver dock during module slide and lift.
   H.cut(frame,H.box(dx+30,127.5,2.9,64,19.6,3.2))
   H.cut(frame,H.box(dx+102,143.5,2.9,14.1,4,8))
   # Sloped underside clears the existing base-seam latch during rearward service.
   H.cut(frame,S.yz_prism([(138.5,2.9),(147.1,2.9),(147.1,12.8),(138.5,3)],dx+2.45,13.1))
   for x in (dx+22.55,dx+108.55):
    for y in (103,135):
     H.union(frame,H.box(x-7.4,y-5,3,14.8,11,7.5))
     key=prism([(x-2.6,2.9),(x+2.6,2.9),(x+4.5,7.4),(x-4.5,7.4)],y-3,6)
     H.union(base,key)
     groove=prism([(x-3.1,2.9),(x+3.1,2.9),(x+5,7.8),(x-5,7.8)],y-5.1,8.5)
     H.cut(frame,groove)
     if y==135:
      # Large through entries permit a 7 mm slide within the rear-wall clearance.
      H.cut(frame,H.box(x-5.5,122.5,2.9,(dx+30.1 if x<dx+60 else dx+116.05)-(x-5.5),9.5,8))
     else:H.cut(frame,H.box(x-5.5,97.9,2.9,11,2.1,8))
   x=dx+22.55;y=165
   H.union(frame,H.box(x-6,137,3,12,32.5,9.8))
   H.cut(frame,H.box(x-6.1,152,2.9,12.2,17.6,6.6))
   H.cut(frame,prism([(x-3.1,2.9),(x+3.1,2.9),(x+5,7.8),(x-5,7.8)],129.9,8.5))
   H.cut(frame,H.cyl(x,y,9.4,1.7,3.5))
   H.cut(frame,M.createCylinderOrCone(A.point(x,y,11),.15,A.point(x,y,12.25),.275))
   H.cut(frame,H.cyl(x,y,12.25,2.9,.65))
   # Broad top seating land and front-open nut channel; no thin nut-pocket roof.
   H.union(base,H.box(x-6,160,2.9,12,9.5,6.6))
   H.cut(base,H.cyl(x,y,2.4,1.7,7.3))
   H.cut(base,H.box(x-2.95,159.9,3.9,5.9,8.5,2.7))
   assert frame.isSolid and frame.lumps.count==1,(i,frame.lumps.count)
   frames.append((frame_name,frame));modified.append(frame_name)
   # Keep one existing screw/nut component per module; move its native bodies in place.
   sc=occurrence(f'AD-R17_SCREW_S{i}_1');nc=occurrence(f'AD-R17_NUT_S{i}_1')
   for body in list(sc.component.bRepBodies):
    q=H.moved(M.copy(body),-(dx+20.55),-103,0);H.rotated(q,180,(1,0,0));H.moved(q,x,y,12.8);R.replace_body_in_place(body,q)
   for body in list(nc.component.bRepBodies):
    q=H.moved(M.copy(body),2,62,-2);R.replace_body_in_place(body,q)
   for o,role in ((sc,'LOCK_SCREW'),(nc,'LOCK_NUT')):
    oldname=o.component.name;newname=f'AD-FLIP_{role}_S{i}';o.component.name=newname;o.component.attributes.add('AgentDock','modified_revision','R30-A36');renamed.append({'old':oldname,'new':newname})
   for j in (2,3,4):
    for kind in ('SCREW','NUT'):
     o=occurrence(f'AD-R17_{kind}_S{i}_{j}');removed.append(o.component.name);assert o.deleteMe()
  for name,q in frames:replace(name,q)
  for side,b in bases.items():
   assert b.isSolid and b.lumps.count==1
   name='AD-R30A34_BASE_'+side;replace(name,b);modified.append(name)
  R.check_current_only(A.ROOT,tx['allowed_hidden'])
  current=S.visible();changed=[r for r in current if r[0].split(':')[0] in modified or r[0].startswith('AD-FLIP_LOCK_')]
  hits=[];internal=[]
  for n,b,bb in changed:
   candidates=[r for r in current if r[0]!=n and (r[0]>n or r not in changed)]
   for h in pairs([(n,b,bb)],candidates):
    if n.startswith('AD-FLIP_LOCK_SCREW_') and n.split('/')[0]==h['b'].split('/')[0]:internal.append(h)
    else:hits.append(h)
  put('static-check.json',{'hits':hits,'pass':not hits,'unchanged_rigid_factory_screw_internal_pairs':internal})
  put('design.json',dict(tx,modified_components=modified,removed_components=removed,renamed_components=renamed,old_base_screws=12,new_base_screws=3,old_base_nuts=12,new_base_nuts=3,key_stations_per_module=4,key_rows_y_mm=[103,135],key_length_mm=6,receiver_length_mm=8.5,engaged_roof_length_mm=6.4,receiver_roof_mm=2.7,receiver_min_sidewall_mm=2.4,release_slide_rear_mm=7,locking_axis_y_mm=165,driver_plate_cutout_mm=[64,19.6],nut_withdrawal='forward 10 mm with module removed',physical_validation=False,print_release=False))
  assert not hits,'Changed assembly has static interference'
  # Compare every untouched body rather than assuming earlier details were retained.
  affected=set(modified+removed+[r['old'] for r in renamed])
  unchanged_before=[r for r in before if r['path'].split(':')[0] not in affected]
  after=G.rows(A.ROOT);unchanged_after=[r for r in after if r['path'].split(':')[0] not in set(modified+[r['new'] for r in renamed])]
  sig=ns['load']('r30_shell_check').signature;assert sig(unchanged_before)==sig(unchanged_after)
  put('inherited-comparison.json',{'pass':True,'body_count':len(unchanged_before),'comparison':'path/name/bounds/volume/solid/lumps'})
  # All new material/removals are low in the frame/base; upper mechanisms retain their geometry.
  differences=[]
  for name in modified:
   previous=next(r[1] for r in old if r[0].split(':')[0]==name);new=next(r[1] for r in current if r[0].split(':')[0]==name)
   for kind,a,b in [('added',new,previous),('removed',previous,new)]:
    q=M.copy(a);assert M.booleanOperation(q,M.copy(b),fusion.BooleanTypes.DifferenceBooleanType)
    differences.append({'component':name,'kind':kind,'volume_mm3':q.volume*1000,'bounds':H.bounds(q) if q.volume else None})
  put('local-differences.json',differences)
  assert all(not r['bounds'] or r['bounds']['max'][2]<12.81 for r in differences),'Upper mechanism changed'
  assert checks(ns,current,put),'Module service/retention check failed'
  put('output-inventory.json',{'revision':'R30-A36','bodies':after})
  result=R.finish_revision(ns,tx);put('export.json',result)
  assert A.APP.activeDocument.close(False)
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/target)));C.activate()
  reopened=G.rows(A.ROOT);assert sig(after)==sig(reopened)
  R.check_current_only(A.ROOT,tx['allowed_hidden']);assert A.APP.activeDocument.close(False)
  put('reopen.json',{'pass':True,'body_count':len(after),'geometry_summary_equal':True,'remaining_documents':A.APP.documents.count})
  (EV/'executed-builder.py').write_bytes(Path(__file__).read_bytes());put('build-status.json',{'state':'complete','path':target,'sha256':result['sha256'],'remaining_documents':A.APP.documents.count})
  A.APP.userInterface.messageBox('A36 flip mount saved, reopened and closed. Nominal checks passed; physical trial pending.')
 except Exception:
  error=traceback.format_exc();record={'state':'failed','error':error}
  if A.APP.activeDocument and A.APP.activeDocument.name==Path(target).stem:
   stamp=datetime.now(timezone.utc).strftime('%H%M%S');p=EV/('rejected-'+stamp+'.f3d')
   assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(p)))
   (EV/('builder-'+stamp+'.py')).write_bytes(Path(__file__).read_bytes());record['preserved']=str(p.relative_to(CAD));assert A.APP.activeDocument.close(False)
  put('build-status.json',record);A.APP.userInterface.messageBox(error)


def checks(ns,fixed,put):
 def cover(n):return n.startswith(('AD-R30A14_FRONT_','AD-R30A29_FRONT_','AD-R30A29_WINDOW_','AD-R30A14_REAR_'))
 prior=json.loads((CAD/'registry/current-design.json').read_text(encoding='utf-8'))
 family=json.loads((CAD/prior['inventory']).parent.joinpath('mounting-inventory.json').read_text(encoding='utf-8'))['bodies'];fam={r['path']+'/'+r['name']:r['audit_family'] for r in family}
 flip_families={'M30-F06','M30-F07',*[f'M30-F{i:02}' for i in range(15,22)]}
 def module(r,i):
  # The locking screw is removed first; the captive nut stays in the base.
  return not r[0].startswith('AD-FLIP_LOCK_') and fam.get(r[0]) in flip_families and min(3,max(1,int(((r[2]['min'][0]+r[2]['max'][0])/2)/120)+1))==i
 stages=[]
 def sample(label,payload,rest,poses):
  result=[]
  for xyz in poses:result.append({'translation_mm':xyz,'hits':translated_pairs(payload,rest,xyz)})
  stages.append({'stage':label,'mover_count':len(payload),'samples':result,'pass':not any(r['hits'] for r in result)});put('service.json',{'state':'running','stages':stages});adsk.doEvents()
  if not stages[-1]['pass']:
   put('service.json',{'state':'failed','failed_stage':label,'stages':stages,'remaining_stages_not_run':True})
   raise AssertionError('Service path collision: '+label)
 for i,dx in enumerate((0,120,240),1):
  payload=[r for r in fixed if module(r,i)]
  screw=[r for r in fixed if r[0].startswith(f'AD-FLIP_LOCK_SCREW_S{i}:')]
  sample(f'S{i}_locking_screw_up20',screw,[r for r in fixed if r not in screw and not cover(r[0])],[(0,0,j*.5) for j in range(41)])
  rest=[r for r in fixed if not module(r,i) and r not in screw and not cover(r[0])]
  poses=[(0,j*.5,0) for j in range(15)]+[(0,7,j) for j in range(1,81)]+[(0,7+j,80) for j in range(2,121,2)]
  sample(f'S{i}_rear7_up80_rear120',payload,rest,poses)
  # Nut replacement occurs with the module and screw removed; channel opens forward.
  nut=[r for r in fixed if r[0].startswith(f'AD-FLIP_LOCK_NUT_S{i}:')]
  sample(f'S{i}_nut_forward10',nut,[r for r in rest if r not in nut],[(0,-j*.5,0) for j in range(21)])
  # Driver service must remain possible with the complete flip assembly seated.
  drivers=[r for r in fixed if r[0].startswith((f'AD-R30A21_DRIVER_CARRIER_S{i}:',f'AD-R30A21_DRIVER_S{i}:'))]
  driver_rest=[r for r in fixed if r not in drivers and not cover(r[0])]
  F=ns['load']('r30_drivers');F.A=A;F.C=C;F.H=H;F.M=M;F.S=S
  released=[];cx=60+dx
  for n,b,bb in driver_rest:
   if n.startswith('AD-R30A34_BASE_') and (i==1)==('_L:' in n):
    q=M.copy(b)
    for x in (cx-26.6,cx+22.8):H.cut(q,H.box(x,150.4,6.9,3.9,26.9,3.7))
    F.base_features(q,cx,2);released.append((n,q,H.bounds(q)))
   else:released.append((n,b,bb))
  sample(f'S{i}_driver_clips_released2_lift59_rear60',drivers,released,[(0,0,j) for j in range(60)]+[(0,j,59) for j in range(2,61,2)])
 tools=[];retention=[]
 for i,dx in enumerate((0,120,240),1):
  b=H.cyl(dx+22.55,165,12.8,3,150);rest=[r for r in fixed if not cover(r[0]) and not r[0].startswith(f'AD-FLIP_LOCK_SCREW_S{i}:')]
  tools.append({'slot':i,'hits':pairs([('D6_driver',b,H.bounds(b))],rest)})
  frame=next(r for r in fixed if r[0].startswith(f'AD-R30A16_FRAME_S{i}:'));base=[r for r in fixed if r[0].startswith('AD-R30A34_BASE_')]
  lifted=translated_pairs([frame],base,(0,0,1));forward=translated_pairs([frame],base,(0,-.6,0));rear=translated_pairs([frame],[r for r in fixed if r[0].startswith(f'AD-FLIP_LOCK_SCREW_S{i}:')],(0,1.8,0))
  retention.append({'slot':i,'lift1_key_hits':lifted,'forward0_6_stop_hits':forward,'rear1_8_screw_hits':rear,'positive_constraints_present':bool(lifted and forward and rear)})
 passed=all(s['pass'] for s in stages) and not any(t['hits'] for t in tools) and all(r['positive_constraints_present'] for r in retention)
 put('service.json',{'state':'complete','stages':stages,'pass':all(s['pass'] for s in stages),'covers_removed':True,'adjacent_modules_and_drivers_retained':True,'all_serviced_wires_disconnected':True,'continuous_sweep_proven':False})
 put('tool-and-retention.json',{'tools':tools,'retention':retention,'pass':not any(t['hits'] for t in tools) and all(r['positive_constraints_present'] for r in retention),'fixed_axis_nominal_geometry_only':True,'force_strength_creep_and_print_fit_unqualified':True})
 return passed
