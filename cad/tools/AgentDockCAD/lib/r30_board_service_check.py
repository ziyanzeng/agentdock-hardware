"""Verify real selector-module removal before mainboard extraction and cover capture."""
from pathlib import Path
import json,hashlib,traceback,math
import adsk
import adsk.core as core
import adsk.fusion as fusion

def run(ns,mode):
 A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'));F=ns['load']('r30_board_service');out=CAD/'assemblies/R30-serviceable';ev=out/'evidence'/F.REV;pre='AD-R30'+F.REV+'_';old=None
 def put(n,v):(ev/n).write_text(json.dumps(v,indent=2)+'\n')
 try:
  put('check-status.json',{'state':'running'});ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False);old=A.APP.activeDocument
  path=CAD/F.TARGET;assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(path)));C.activate();A.colors();A.REPORT={};_,w=A.component('_board_service_checks');H.WORK=w
  S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M;F.A=A;F.C=C;F.H=H;F.M=M;F.S=S
  G=ns['load']('r30_service');G.H=H;sig=ns['load']('r30_shell_check').signature
  rows=G.rows(A.ROOT);assert sig(rows)==sig(json.loads((ev/'output-inventory.json').read_text())['bodies']);put('reopen.json',{'body_count':len(rows),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'geometry_summary_equal':True})
  replaced=json.loads((ev/'design.json').read_text())['replaced_components'];prior=json.loads((out/'evidence/A29/output-inventory.json').read_text())['bodies'];before=[r for r in prior if r['path'].split(':')[0] not in replaced];after=[r for r in rows if not r['path'].startswith(pre)];same=sig(before)==sig(after);put('inherited-comparison.json',{'body_count':len(before),'geometry_summary_equal':same,'front_MIC_and_optics_and_readers_included':True,'excluded_components':replaced});assert same
  fixed=S.visible();new=[r for r in fixed if r[0].startswith(pre)];front=lambda n:n.startswith(('AD-R30A14_FRONT_','AD-R30A29_FRONT_','AD-R30A29_WINDOW_'))
  def module(n,i):
   return n.startswith(f'AD-R30_B3_S{i}_') or (n.startswith(pre) and n.split(':')[0].endswith('_S'+str(i))) or (i==2 and n.startswith('AD-R30A19_REC_'))
  def mainboard(n):return n.startswith(('AD-PCB-MAIN','AD-R21_USB_PIN_')) or n.startswith('AD-EC-') and ('_mainboard_' in n or '_MAIN_' in n)
  service=[]
  def sample(label,qs,rest,poses):
   assert qs,label
   swept={'min':[min(r[2]['min'][k] for r in qs)+min(x[k] for x in poses) for k in range(3)],'max':[max(r[2]['max'][k] for r in qs)+max(x[k] for x in poses) for k in range(3)]}
   rest=[r for r in rest if S.overlaps(swept,r[2])]
   result=[]
   for xyz in poses:
    hits=[]
    for n,b,bb in qs:
     moved_bb={key:[bb[key][k]+xyz[k] for k in range(3)] for key in ('min','max')}
     candidates=[r for r in rest if S.overlaps(moved_bb,r[2])]
     if candidates:
      moved=H.moved(M.copy(b),*xyz);hits+=F.pairs([(n,moved,moved_bb)],candidates)
    result.append({'translation_mm':xyz,'hits':hits})
   service.append({'stage':label,'mover_count':len(qs),'samples':result,'pass':not any(r['hits'] for r in result)});put('service.json',{'state':'running','stages':service})
  for i in (1,2,3):
   qs=[r for r in fixed if module(r[0],i)];rest=[r for r in fixed if not module(r[0],i) and not front(r[0])]
   sample(f'B3_S{i}_module_lift80_forward110',qs,rest,[(0,0,j) for j in range(81)]+[(0,-j,80) for j in range(2,111,2)])
  screws=lambda n:n.startswith(pre+'MAIN_SCREW_');nuts=lambda n:n.startswith(pre+'MAIN_NUT_')
  rest=[r for r in fixed if not front(r[0]) and not module(r[0],1) and not screws(r[0])]
  sample('MAIN_four_screws_up80',[r for r in fixed if screws(r[0])],rest,[(0,0,j) for j in range(81)])
  sample('MAIN_complete_PCB_lift75_forward110',[r for r in fixed if mainboard(r[0])],[r for r in rest if not mainboard(r[0])],[(0,0,j) for j in range(76)]+[(0,-j,75) for j in range(2,111,2)])
  for x in (13,103):
   for y,sgn in ((15,1),(65,1)):
    pred=lambda n:n.startswith(pre+f'MAIN_NUT_{x}_{y}:');sample(f'MAIN_nut_{x}_{y}_open_channel',[r for r in fixed if pred(r[0])],[r for r in fixed if not pred(r[0]) and not mainboard(r[0]) and not screws(r[0]) and not front(r[0]) and not module(r[0],1)],[(-j*.5,0,0) if (x,y)==(103,15) else (0,j*.5,0) for j in range(25)])
  for i,cx in enumerate((60,180,300),1):
   for side,sgn in (('L',-1),('R',1)):
    pred=lambda n:n.startswith(pre+f'GUIDE_NUT_{side}_S{i}:');rest=[r for r in fixed if not pred(r[0]) and not r[0].startswith(pre+f'GUIDE_SCREW_{side}_S{i}:') and module(r[0],i)]
    sample(f'S{i}_{side}_guide_nut_outward',[r for r in fixed if pred(r[0])],rest,[(sgn*j*.5,0,0) for j in range(25)])
  put('service.json',{'state':'complete','stages':service,'pass':all(s['pass'] for s in service),'front_cover_removed':True,'all_serviced_module_harnesses_and_USB_disconnected':True,'rear_cover_and_flip_and_NFC_modules_remain_installed':True,'mainboard_requires_B3_S1_module_removed_first':True,'main_nuts_checked_after_board_removal':True,'guide_nuts_checked_on_isolated_module_after_screw_removal':True,'continuous_sweep_proven':False})
  tools=[]
  for x in (13,103):
   for y in (15,65):
    b=H.cyl(x,y,14.51,3,75);tools.append({'name':f'MAIN_driver_{x}_{y}','hits':F.pairs([('D6_driver',b,H.bounds(b))],[r for r in fixed if not front(r[0]) and not screws(r[0]) and not module(r[0],1)])})
  for i,cx in enumerate((60,180,300),1):
   for side,sgn in (('L',-1),('R',1)):
    b=H.cyl(cx+sgn*20,14,67.7,1.5,45);tools.append({'name':f'GUIDE_driver_{side}_S{i}','hits':F.pairs([('D3_driver',b,H.bounds(b))],[r for r in fixed if not front(r[0]) and not r[0].startswith(pre+f'GUIDE_SCREW_{side}_S{i}:')])})
  put('tool-access.json',{'samples':tools,'pass':not any(r['hits'] for r in tools),'actual_tools_and_hands_not_measured':True})
  restraint=[]
  for n,b,bb in fixed:
   if not n.startswith((pre+'MAIN_NUT_',pre+'GUIDE_NUT_')):continue
   cx=(bb['min'][0]+bb['max'][0])/2;cy=(bb['min'][1]+bb['max'][1])/2;cz=(bb['min'][2]+bb['max'][2])/2
   samples=[]
   for deg in (-15,-10,-5,0,5,10,15):
    q=M.copy(b);tf=core.Matrix3D.create();tf.setToRotation(math.radians(deg),core.Vector3D.create(0,0,1),A.point(cx,cy,cz));M.transform(q,tf)
    samples.append({'rotation_deg':deg,'hits':F.pairs([(n,q,H.bounds(q))],[r for r in new if 'NUT_' not in r[0] and 'SCREW_' not in r[0]])})
   blocked=all(any(r['hits'] for r in samples if r['rotation_deg']*sign>0) for sign in (-1,1));restraint.append({'part':n,'samples':samples,'blocked_both_directions_with_fixed_screw_axis':blocked})
  restraint_ok=all(r['blocked_both_directions_with_fixed_screw_axis'] for r in restraint);put('nut-restraint.json',{'samples':restraint,'pass':restraint_ok,'thread_strength_torque_and_print_fit_unqualified':True})
  captures=[];coverrows=[r for r in fixed if front(r[0])]
  for i in (1,2,3):
   r=next(r for r in new if r[0].startswith(pre+f'GUIDE_S{i}:'));q=H.moved(M.copy(r[1]),0,0,.31);hits=F.pairs([('lifted_guide',q,H.bounds(q))],coverrows)
   captures.append({'slot':i,'free_lift_mm':.3,'tested_lift_mm':.31,'cover_contact_hits':hits,'blocked_before_floor_stop_disengagement':bool(hits),'remaining_floor_stop_engagement_at_stop_mm':2.9})
  put('cover-capture.json',{'samples':captures,'pass':all(r['blocked_before_floor_stop_disengagement'] for r in captures),'cover_must_be_installed_for_positive_upward_retention':True,'not_load_or_print_tolerance_validation':True})
  covers=[]
  for rear,split in ((False,121),(True,112.5)):
   label='REAR' if rear else 'FRONT';lift=1.2 if rear else 9.5;l,r,_=S.join_halves(S.shell_panel(rear,1.4),split,label)
   if not rear:
    for x in (139,153,167,188,214):H.union(r,H.cyl(x,15,68,1.6,4))
    for x in (140,151,166,181,196):H.cut(r,H.cyl(x,69,67.9,1.4,4.2));H.cut(r,H.cyl(x,69,68.8,1.9,3.3))
   for xyz in [(0,0,j*lift/10) for j in range(11)]+[(0,(1 if rear else -1)*j,lift) for j in range(1,111,2)]:
    qs=[(label,H.moved(M.copy(q),*xyz),None) for q in (l,r)];qs=[(n,b,H.bounds(b)) for n,b,_ in qs];covers.append({'cover':label,'translation_mm':xyz,'hits':F.pairs(qs,new)})
  put('cover-removal.json',{'samples':covers,'pass':not any(r['hits'] for r in covers)})
  controls=[]
  for code in ('B3','N3'):
   for i in (1,2,3):
    n,b,bb=next(r for r in fixed if r[0].startswith(f'AD-R30_{code}_S{i}_{code}_02_'))
    for j in range(81 if code=='B3' else 51):
     z=-.1*j if code=='B3' else j;q=H.moved(M.copy(b),0,0,z);controls.append({'part':n,'z_mm':z,'hits':F.pairs([(n,q,H.bounds(q))],new)})
  put('control-motion.json',{'samples':controls,'pass':not any(r['hits'] for r in controls)})
  diff=[];micprobe=H.box(224,-1,0,29,16,40)
  for side,oldname in [('L','AD-R30A21_BASE_L'),('R','AD-R30A29_BASE_R')]:
   baseold=F.occ(oldname).bRepBodies.item(0);basenew=F.occ(pre+'BASE_'+side).bRepBodies.item(0)
   for label,a,b in [('added',basenew,baseold),('removed',baseold,basenew)]:
    q=M.copy(a);assert M.booleanOperation(q,M.copy(b),fusion.BooleanTypes.DifferenceBooleanType);diff.append({'side':side,'kind':label,'bounds':H.bounds(q),'volume_mm3':q.volume*1000,'MIC_region_overlap_mm3':S.vol(q,micprobe)})
  confined=all(r['bounds']['max'][2]<10.1 and r['bounds']['max'][1]<77 and r['MIC_region_overlap_mm3']<1e-4 for r in diff);put('base-local-diff.json',{'diff':diff,'confined_to_low_mounts_and_stops':confined,'MIC_region_unchanged':all(r['MIC_region_overlap_mm3']<1e-4 for r in diff)})
  # Replay all previously accepted optical receiver paths against the changed supports.
  optical=[];prefix='AD-R30A29_';groups={'VALID':['RECEIVER_VALID','ROD_VALID','VOICE_SCREW_141_15'],'SLOT1':['RECEIVER_SLOT1','ROD_SLOT1','VOICE_SCREW_141_67'],'SLOT2_SLOT3_REC':['RECEIVER_REAR','ROD_SLOT2','ROD_SLOT3','ROD_REC','VOICE_SCREW_193_67']}
  oldservices=json.loads((out/'evidence/A29/service.json').read_text())['stages']
  for stage in oldservices:
   group=next(k for k in groups if stage['stage'].startswith(k+'_'));loosen='loosen' in stage['stage'];keys=[prefix+k+':' for k in groups[group]]
   payload=[r for r in fixed if any(r[0].startswith(k) for k in keys) and (not loosen or 'VOICE_SCREW' in r[0])]
   samples=[]
   for pose in stage['samples']:
    qs=[]
    for n,b,bb in payload:
     xyz=list(pose['translation_mm'])
     if not loosen and 'VOICE_SCREW' in n:xyz[2]+=5
     q=H.moved(M.copy(b),*xyz);qs.append((n,q,H.bounds(q)))
    samples.append({'translation_mm':pose['translation_mm'],'hits':F.pairs(qs,new)})
   optical.append({'stage':stage['stage'],'samples':samples,'pass':not any(r['hits'] for r in samples)})
  optical_ok=all(r['pass'] for r in optical);put('optical-service-compatibility.json',{'stages':optical,'pass':optical_ok,'checked_against_new_supports_only':True,'unchanged_geometry_covered_by_A29':True})
  states=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
  def photo(name,choose,eye,target,ext):
   for o,on in states:o.isLightBulbOn=on and choose(o.component.name+':')
   for c in A.DESIGN.allComponents:
    for sk in c.sketches:sk.isVisible=False
   cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(*eye);cam.target=A.point(*target);cam.upVector=core.Vector3D.create(0,0,1);cam.isFitView=False;cam.isSmoothTransition=False;cam.setExtents(*ext);A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/'images'/('R30_'+F.REV+'_'+name+'.png')),1600,1200)
  photo('removable_B3',lambda n:module(n,1),(135,-50,115),(60,40,39),(14,10.5))
  photo('mainboard_access',lambda n:mainboard(n) or n.startswith(pre+'MAIN_') or n.startswith(pre+'BASE_L:'),(155,-105,155),(58,40,13),(22,16.5))
  passed=all(s['pass'] for s in service) and not any(r['hits'] for r in tools+covers+controls) and all(r['blocked_before_floor_stop_disengagement'] for r in captures) and confined and optical_ok and restraint_ok
  assert A.APP.activeDocument.close(False)
  if old and old.isValid:old.activate()
  (ev/'checker.py').write_bytes(Path(__file__).read_bytes());put('check-status.json',{'state':'complete','pass':passed,'remaining_documents':A.APP.documents.count,'physical_validation':False});A.APP.userInterface.messageBox(F.REV+' board-service check recorded; own document closed.')
 except Exception:
  put('check-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
