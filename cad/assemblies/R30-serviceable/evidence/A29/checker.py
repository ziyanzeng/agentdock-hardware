"""Native optical mounting/service checks; no optical or printed-fit acceptance."""
from pathlib import Path
import json,hashlib,traceback,math
import adsk
import adsk.core as core
import adsk.fusion as fusion

def run(ns,mode):
 A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'));F=ns['load']('r30_optics');out=CAD/'assemblies/R30-serviceable';ev=out/'evidence'/F.REV;pre='AD-R30'+F.REV+'_';old=None
 def put(n,v):(ev/n).write_text(json.dumps(v,indent=2)+'\n')
 try:
  put('check-status.json',{'state':'running'});ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False);old=A.APP.activeDocument
  path=CAD/F.TARGET;assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(path)));C.activate();A.colors();A.REPORT={};_,w=A.component('_optical_check_only');H.WORK=w
  S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M;F.A=A;F.C=C;F.H=H;F.M=M;F.S=S;F.P=ns['load']('r30_optics_probe')
  G=ns['load']('r30_service');G.H=H;sig=ns['load']('r30_shell_check').signature
  actual=G.rows(A.ROOT);assert sig(actual)==sig(json.loads((ev/'output-inventory.json').read_text())['bodies']);put('reopen.json',{'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'body_count':len(actual),'geometry_summary_equal':True})
  excluded=['AD-R30A21_BASE_R:','AD-R30A14_FRONT_R:']+[f'AD-MP-050_LIGHT_GUIDE_{i}_OPTICAL_ROUTE_TBD:' for i in range(1,6)]
  parent=json.loads((out/'evidence/A25/output-inventory.json').read_text())['bodies'];before=[r for r in parent if not any(r['path'].startswith(x) for x in excluded)];after=[r for r in actual if not r['path'].startswith(pre)]
  same=sig(before)==sig(after);put('inherited-comparison.json',{'geometry_summary_equal':same,'body_count':len(before),'MIC_electronics_keeper_and_all_other_mounts_included':True,'exclusions':excluded});assert same
  fixed=S.visible();new=[r for r in fixed if r[0].startswith(pre)];front=lambda n:n.startswith(('AD-R30A14_FRONT_',pre+'FRONT_',pre+'WINDOW_'));screw=lambda n:n.startswith(pre+'VOICE_SCREW_')
  def group(keys):return [r for r in fixed if any(r[0].startswith(pre+k+':') for k in keys)]
  validkeys=['RECEIVER_VALID','ROD_VALID','VOICE_SCREW_141_15'];leftkeys=['RECEIVER_SLOT1','ROD_SLOT1','VOICE_SCREW_141_67'];rightkeys=['RECEIVER_REAR','ROD_SLOT2','ROD_SLOT3','ROD_REC','VOICE_SCREW_193_67']
  stages=[]
  def sample(label,qs,rest,poses):
   samples=[]
   for xyz in poses:
    moved=[(n,H.moved(M.copy(b),*xyz),None) for n,b,bb in qs];moved=[(n,b,H.bounds(b)) for n,b,_ in moved];samples.append({'translation_mm':xyz,'hits':F.pairs(moved,rest)})
   stages.append({'stage':label,'samples':samples,'pass':not any(r['hits'] for r in samples)});put('service.json',{'state':'running','stages':stages})
  removed=set()
  for name,keys,xy in [('VALID',validkeys,(141,15)),('SLOT1',leftkeys,(141,67)),('SLOT2_SLOT3_REC',rightkeys,(193,67))]:
   qs=group(keys);names={r[0] for r in qs};rest=[r for r in fixed if not front(r[0]) and r[0] not in removed and r[0] not in names]
   sc=[r for r in qs if screw(r[0])];rest_sc=rest+[r for r in qs if not screw(r[0])]
   sample(name+'_loosen_screw_5mm',sc,rest_sc,[(0,0,i*.25) for i in range(21)])
   payload=[(n,H.moved(M.copy(b),0,0,5) if screw(n) else M.copy(b),None) for n,b,bb in qs];payload=[(n,b,H.bounds(b)) for n,b,_ in payload]
   dx,dy=(-3,0) if name=='VALID' else ((0,2.8) if name=='SLOT2_SLOT3_REC' else (0,0))
   poses=[(0,0,i*.4) for i in range(21)]+[(dx*i/14,dy*i/14,8) for i in range(1,15)]+[(dx,dy,i) for i in range(9,71)]+[(dx,dy-i,70) for i in range(2,111,2)]
   sample(name+'_lift8_offset_lift70_forward110',payload,rest,poses)
   removed.update(names)
  put('service.json',{'state':'complete','stages':stages,'pass':all(x['pass'] for x in stages),'front_cover_removed':True,'sequence':'VALID first, SLOT1 second, SLOT2/SLOT3/REC third; loosen screw 5 mm; lift bracket 8 mm, VALID left3 / rear right group rear2.8 / SLOT1 no offset; lift to70, then forward110 with rods and screw','button_and_reader_modules_retained':True,'continuous_sweep_proven':False})
  tools=[]
  for x,y,top in ((141,15,20),(141,67,16),(193,67,16),(193,15,13.51)):
   # Short end of an H2 L key; long arm points toward the open front.
   b=H.cyl(x,y,top+1,1.2,75 if y==15 else 7.5)
   if y==67:H.union(b,F.P.rod(H,M,A,(x,y,top+8),(x,y-25,top+8),1.2))
   rest=[r for r in fixed if not front(r[0]) and not screw(r[0]) and not (y==67 and any(r[0].startswith(pre+k+':') for k in validkeys))]
   tools.append({'axis':[x,y],'driver':('H2 D2.4 x 75 vertical shaft' if y==15 else 'H2 D2.4; 7.5 short/25 long arm toward front'),'hits':F.pairs([('L_key',b,H.bounds(b))],rest)})
  put('tool-access.json',{'samples':tools,'pass':not any(r['hits'] for r in tools),'actual_key_and_rotation_arc_not_qualified':True})
  maxrods=[]
  for row in F.LEDS:
   _,v=F.axis(row);length=(66.5-16)/v[2];q=F.cyl_axis(row,0,length,3.429/2);rest=[r for r in fixed if not r[0].startswith(pre+'ROD_'+row[1]+':')]
   maxrods.append({'signal':row[1],'diameter_mm':3.429,'hits':F.pairs([('maximum_diameter_rod',q,H.bounds(q))],rest)})
  put('rod-tolerance.json',{'samples':maxrods,'pass':not any(r['hits'] for r in maxrods),'does_not_include_assembly_offset_or_print_tolerance':True})
  covers=[]
  for rear,split in ((False,121),(True,112.5)):
   label='REAR' if rear else 'FRONT';lift=1.2 if rear else 9.5;l,r,_=S.join_halves(S.shell_panel(rear,1.4),split,label)
   if not rear:
    for x in (139,153,167,188,214):H.union(r,H.cyl(x,15,68,1.6,4))
    for _,_,_,q in F.LEDS:H.cut(r,H.cyl(*q,67.9,1.4,4.2));H.cut(r,H.cyl(*q,68.8,1.9,3.3))
   qs=[(label+'_L',l,H.bounds(l)),(label+'_R',r,H.bounds(r))]+([] if rear else [r for r in fixed if r[0].startswith(pre+'WINDOW_')]);rest=[r for r in new if not (not rear and front(r[0]))]
   for xyz in [(0,0,i*lift/10) for i in range(11)]+[(0,(1 if rear else -1)*i,lift) for i in range(1,111,2)]:
    moved=[(n,H.moved(M.copy(b),*xyz),None) for n,b,bb in qs];moved=[(n,b,H.bounds(b)) for n,b,_ in moved];covers.append({'cover':label,'translation_mm':xyz,'hits':F.pairs(moved,rest)})
  put('cover-removal.json',{'samples':covers,'pass':not any(r['hits'] for r in covers),'windows_move_with_cover_rods_remain_in_base':True})
  controls=[]
  for code in ('B3','N3'):
   for slot in (1,2,3):
    n,b,bb=next(r for r in fixed if r[0].startswith(f'AD-R30_{code}_S{slot}_{code}_02_'))
    for j in range(81 if code=='B3' else 51):
     z=-j*.1 if code=='B3' else j;q=H.moved(M.copy(b),0,0,z);controls.append({'part':n,'travel_z_mm':z,'hits':F.pairs([(n,q,H.bounds(q))],new)})
  put('control-motion.json',{'samples':controls,'pass':not any(r['hits'] for r in controls)})
  reserve=H.box(210,15,24,35,30,20);hits=F.pairs([('A15_MIC_FFC_spare',reserve,H.bounds(reserve))],new);put('MIC-FFC-reserve.json',{'hits':hits,'pass':not hits})
  oldbase=F.occ('AD-R30A21_BASE_R').bRepBodies.item(0);newbase=F.occ(pre+'BASE_R').bRepBodies.item(0);diffs=[]
  for label,one,two in [('added',newbase,oldbase),('removed',oldbase,newbase)]:
   b=M.copy(one);assert M.booleanOperation(b,M.copy(two),fusion.BooleanTypes.DifferenceBooleanType);diffs.append({'kind':label,'volume_mm3':b.volume*1000,'bounds':H.bounds(b)})
  local=all(r['bounds']['min'][0]>136 and r['bounds']['max'][0]<197 and r['bounds']['max'][2]<12.2 for r in diffs);put('base-local-diff.json',{'differences':diffs,'confined_to_Voice_mounts':local,'front_MIC_geometry_unchanged':local})
  oldholes=[];panel=F.occ(pre+'FRONT_R').bRepBodies.item(0)
  for x in (139,153,167,188,214):
   b=H.cyl(x,15,68.1,1.5,3.8);oldholes.append({'x':x,'probe_mm3':b.volume*1000,'solid_overlap_mm3':S.vol(b,panel)})
  filled=all(abs(r['probe_mm3']-r['solid_overlap_mm3'])<1e-4 for r in oldholes);put('old-apertures-filled.json',{'samples':oldholes,'pass':filled})
  states=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
  def photo(suffix,filter,eye,target,ext):
   for o,on in states:o.isLightBulbOn=on and filter(o.component.name)
   for c in A.DESIGN.allComponents:
    for sk in c.sketches:sk.isVisible=False
   cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(*eye);cam.target=A.point(*target);cam.upVector=core.Vector3D.create(0,0,1);cam.isFitView=False;cam.isSmoothTransition=False;cam.setExtents(*ext);A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/'images'/('R30_'+F.REV+'_'+suffix+'.png')),1600,1200)
  photo('optics',lambda n:n.startswith(pre) and not n.endswith(('BASE_R','FRONT_R')) or 'VOICE_R04' in n or 'voice-a_' in n,(240,-30,115),(165,45,40),(15,11.25))
  photo('front_mic_retained',lambda n:True,(410,-230,190),(182,80,70),(46,34.5))
  passed=all(s['pass'] for s in stages) and not any(r['hits'] for r in tools+maxrods+covers+controls) and not hits and local and filled
  assert A.APP.activeDocument.close(False)
  if old and old.isValid:old.activate()
  (ev/'checker.py').write_bytes(Path(__file__).read_bytes());put('check-status.json',{'state':'complete','pass':passed,'remaining_documents':A.APP.documents.count,'physical_validation':False});A.APP.userInterface.messageBox(F.REV+' optics checks recorded; own document closed.')
 except Exception:
  put('check-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
