"""Canonical AgentDock Fusion entrypoint. Millimetres; physical trial status is explicit."""
from pathlib import Path
import importlib.util,json,math,traceback
import adsk,adsk.core as core,adsk.fusion as fusion
CAD=Path(__file__).resolve().parents[2]
OUT=CAD/'prototypes/R29-integrable'
LEGACY=CAD/'archive/voice-branch/mechanical/enclosure-v0.2.1a'

def load(name):
 s=importlib.util.spec_from_file_location('r29_'+name,Path(__file__).parent/'lib'/(name+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def setup():
 global A,C,H,M
 A=load('AgentDockR01');A.APP=adsk.core.Application.get();A.CAD=CAD;A.OUTPUT=OUT/'evidence';A.PACKAGE=CAD
 M=fusion.TemporaryBRepManager.get();C=load('r06_components');C.A=A;C.M=M
 H=load('r28_trials');H.A=A;H.C=C;H.M=M

def run_mode(mode):
 setup()
 # Retain old generators as provenance, but never use their append-and-hide behavior
 # for another current assembly. New work starts through revision_copy.begin_revision.
 legacy_builds={'r29_r30_build','r29_r30_shell_build','r29_r30_mic_build',
  'r29_r30_frontmic_build','r29_r30_hall_service','r29_r30_remote_rec_build',
  'r29_r30_drivers_build','r29_r30_drivers_detail','r29_r30_readers_build',
  'r29_r30_optics_build','r29_r30_board_service_build'}
 if mode in legacy_builds:
  raise RuntimeError('Historical generator disabled: copy the current registry design with revision_copy.begin_revision, then replace bodies in place. Do not append hidden revisions.')
 if mode=='r29_status':
  A.APP.userInterface.messageBox('AgentDock CAD: '+str(CAD)+'\nOpen documents: '+str(A.APP.documents.count)+'\nChoose an explicit operation in cad/operation.txt. No design changed.');return
 if mode=='r29_r31_support_transforms':
  load('r31_support_probe').transforms(globals());return
 if mode=='r29_r31_support_probe':
  load('r31_support_probe').run(globals());return
 if mode in ('r29_r31_support_fix','r29_r31_support_fix_finish'):
  load('r31_support_fix').run(globals(),mode.endswith('_finish'));return
 if mode=='r29_r31_home_probe':
  load('r31_home_probe').run(globals());return
 if mode in ('r29_r31_twelve_home','r29_r31_twelve_home_finish'):
  load('r31_twelve_home').run(globals(),mode.endswith('_finish'));return
 if mode in ('r29_r31_eight_states','r29_r31_eight_states_finish'):
  load('r31_eight_states').run(globals(),mode.endswith('_finish'));return
 if mode in ('r29_r31_insert_beams','r29_r31_insert_beams_finish'):
  load('r31_insert_beams').run(globals(),mode.endswith('_finish'));return
 if mode in ('r29_r31_exposed_release','r29_r31_exposed_release_finish'):
  load('r31_exposed_release').run(globals(),mode.endswith('_finish'));return
 if mode in ('r29_r31_base_mount_review','r29_r31_base_mount_finish'):
  load('r31_base_mount_review').run(globals(),mode.endswith('_finish'));return
 if mode=='r29_r31_base_pcb_mount':
  load('r31_base_pcb_mount').run(globals());return
 if mode=='r29_r31_base_pcb_probe':
  load('r31_base_pcb_probe').run(globals());return
 if mode=='r29_r31_quick_release':
  load('r31_quick_release').run(globals());return
 if mode=='r29_r31_quick_release_finalize':
  load('r31_quick_release_finalize').run(globals());return
 if mode=='r29_r31_internal_nfc':
  load('r31_internal_nfc').run(globals());return
 if mode=='r29_r31_internal_nfc_finalize':
  load('r31_internal_nfc_finalize').run(globals());return
 if mode=='r29_r31_compact':
  load('r31_compact').run(globals());return
 if mode=='r29_r31_compact_cables':
  load('r31_compact_cables').run(globals());return
 if mode=='r29_r31_compact_finalize':
  load('r31_compact_finalize').run(globals());return
 if mode=='r29_r31_compact_probe':
  load('r31_compact_probe').run(globals());return
 if mode=='r29_r31_part_labels':
  load('r31_part_labels').run(globals());return
 if mode=='r29_r31_deep_card':
  load('r31_deep_card').run(globals());return
 if mode=='r29_r31_print_audit':
  load('r31_print_audit').run(globals());return
 if mode=='r29_r31_level_controls':
  load('r31_level_controls').run(globals());return
 if mode=='r29_r31_level_controls_finalize':
  load('r31_level_controls').finalize(globals());return
 if mode=='r29_r31_p07_review':
  load('r31_p07_samples').review(globals());return
 if mode=='r29_r31_p07_samples':
  load('r31_p07_samples').run(globals());return
 if mode=='r29_r31_main_ffc_probe':
  load('r31_main_ffc_probe').run(globals());return
 if mode=='r29_r31_flat_gears':
  load('r31_flat_gears').run(globals());return
 if mode=='r29_r31_flat_gears_finalize':
  load('r31_flat_gears').finalize(globals());return
 if mode=='r29_r31_integral_base':
  load('r31_integral_base').run(globals());return
 if mode=='r29_r31_integral_base_finalize':
  load('r31_integral_base').finalize(globals());return
 if mode=='r29_r31_frame_probe':
  load('r31_frame_probe').run(globals());return
 if mode=='r29_r31_simple_build':
  load('r31_simple_build').run(globals());return
 if mode=='r29_r31_simple_check':
  load('r31_simple_check').run(globals());return
 if mode=='r29_r31_button_section':
  load('r31_button_section').run(globals());return
 if mode=='r29_r31_finalize_storage':
  assert 'R31_A06_PostsBeamsPanels' in A.APP.activeDocument.name
  save_and_close_session()
  assert A.APP.documents.count==0
  load('cloud_sync').run(globals(),'r29_cloud_sync_verify_current');return
 if mode=='r29_r31_complexity_audit':
  load('r31_complexity_audit').run(globals());return
 if mode=='r29_r31_p06_samples':
  load('r31_p06_samples').run(globals());return
 if mode=='r29_r30_fill_retired_pockets':
  load('r30_fill_retired_pockets').run(globals());return
 if mode=='r29_r30_cleanup_trials':
  load('r30_cleanup_trials').run(globals());return
 if mode=='r29_r30_cleanup':
  load('r30_cleanup').run(globals());return
 if mode=='r29_r30_remove_optics':
  # Preserve any open review state before starting the separate editing copy.
  load('cloud_sync').close_launcher(A.APP,require_empty=False)
  if A.APP.documents.count:save_and_close_session()
  mod=load('r30_remove_optics');mod.run(globals());return
 if mode=='r29_r30_guide_coupon':
  mod=load('r30_guide_coupon');mod.run(globals());return
 if mode=='r29_r30_ffc_guides':
  mod=load('r30_ffc_guides');mod.run(globals());return
 if mode=='r29_r30_voice_orientation_probe':
  mod=load('r30_voice_orientation_probe');mod.run(globals());return
 if mode=='r29_r30_ffc_motion_check':
  mod=load('r30_ffc_motion_check');mod.run(globals());return
 if mode=='r29_r30_ffc_route_review':
  mod=load('r30_ffc_route_review');mod.run(globals());return
 if mode=='r29_r30_ffc_routes_selected':
  mod=load('r30_ffc_routes');mod.run(globals(),selected=True);return
 if mode=='r29_r30_ffc_routes':
  mod=load('r30_ffc_routes');mod.run(globals());return
 if mode=='r29_r30_harness_probe':
  mod=load('r30_harness_probe');mod.run(globals());return
 if mode=='r29_r30_ffc_clearance':
  mod=load('r30_ffc_clearance');mod.run(globals());return
 if mode.startswith('r29_cloud_'):
  mod=load('cloud_sync');mod.run(globals(),mode);return
 if mode=='r29_r30_shell_print_diagonal':
  mod=load('r30_shell_print_study');mod.run(globals(),diagonal=True);return
 if mode=='r29_r30_shell_print_study':
  mod=load('r30_shell_print_study');mod.run(globals());return
 if mode=='r29_r30_frame_print_study':
  mod=load('r30_frame_print_study');mod.run(globals());return
 if mode=='r29_r30_mount_coupon':
  mod=load('r30_mount_coupon');mod.run(globals());return
 if mode=='r29_r30_base_manifold':
  mod=load('r30_base_manifold');mod.run(globals());return
 if mode=='r29_r30_flip_mount_review':
  mod=load('r30_flip_mount_review');mod.run(globals());return
 if mode.startswith('r29_r30_flip_mount_'):
  mod=load('r30_flip_mount');mod.run(globals(),mode);return
 if mode=='r29_r30_verify':
  mod=load('r30_verify');mod.run(globals(),mode);return
 if mode in ('r29_r30_shell_check','r29_r30_shell_control_check'):
  mod=load('r30_shell_check');mod.run(globals(),mode);return
 if mode.startswith('r29_r30_shell_'):
  mod=load('r30_shell');mod.run(globals(),mode);return
 if mode=='r29_r30_frontmic_check':
  mod=load('r30_frontmic_check');mod.run(globals(),mode);return
 if mode=='r29_r30_frontmic_build':
  mod=load('r30_frontmic');mod.run(globals(),mode);return
 if mode.startswith('r29_r30_revision_hygiene_'):
  mod=load('r30_revision_hygiene');mod.run(globals(),mode);return
 if mode=='r29_r30_board_service_check':
  mod=load('r30_board_service_check');mod.run(globals(),mode);return
 if mode=='r29_r30_board_service_build':
  mod=load('r30_board_service');mod.run(globals(),mode);return
 if mode=='r29_r30_optics_check':
  mod=load('r30_optics_check');mod.run(globals(),mode);return
 if mode=='r29_r30_optics_build':
  mod=load('r30_optics');mod.run(globals(),mode);return
 if mode=='r29_r30_optics_probe':
  mod=load('r30_optics_probe');mod.run(globals(),mode);return
 if mode=='r29_r30_readers_build':
  mod=load('r30_readers');mod.run(globals(),mode);return
 if mode=='r29_r30_readers_check':
  mod=load('r30_readers_check');mod.run(globals(),mode);return
 if mode=='r29_r30_drivers_detail':
  mod=load('r30_drivers_detail');mod.run(globals(),mode);return
 if mode=='r29_r30_drivers_build':
  mod=load('r30_drivers');mod.run(globals(),mode);return
 if mode in ('r29_r30_drivers_check','r29_r30_drivers_probe'):
  mod=load('r30_drivers_check');mod.run(globals(),mode);return
 if mode=='r29_r30_remote_rec_check':
  mod=load('r30_remote_rec_check');mod.run(globals(),mode);return
 if mode=='r29_r30_remote_rec_build':
  mod=load('r30_remote_rec');mod.run(globals(),mode);return
 if mode=='r29_r30_hall_check':
  mod=load('r30_hall_check');mod.run(globals(),mode);return
 if mode=='r29_r30_hall_service':
  mod=load('r30_hall_service');mod.run(globals(),mode);return
 if mode.startswith('r29_r30_rec_'):
  mod=load('r30_rec');mod.run(globals(),mode);return
 if mode.startswith('r29_r30_mic_'):
  mod=load('r30_mic');mod.run(globals(),mode);return
 if mode.startswith('r29_r30_'):
  mod=load('r30_service');mod.run(globals(),mode);return
 if mode=='r29_save_close':save_and_close_session()
 elif mode=='r29_probe':probe()
 else: dispatch(mode)
 A.APP.userInterface.messageBox(mode+' completed. Local CAD: '+str(CAD))

def run(context):
 try:run_mode((CAD/'operation.txt').read_text().strip() if (CAD/'operation.txt').exists() else 'r29_status')
 except Exception:
  (OUT/'evidence/error.txt').write_text(traceback.format_exc());adsk.core.Application.get().userInterface.messageBox(traceback.format_exc())

def probe():
 docs=[]
 for i in range(A.APP.documents.count):
  d=A.APP.documents.item(i);r={'index':i,'name':d.name,'is_saved':d.isSaved,'is_modified':d.isModified}
  try:r['cloud_id']=d.dataFile.id if d.dataFile else None
  except:pass
  docs.append(r)
 (CAD/'registry/fusion-open-documents.json').write_text(json.dumps(docs,indent=2))
 A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(LEGACY/'cad/fusion/AgentDock_R26_Magnet_Retention_Review.f3d')))
 C.activate();rows=[]
 for o in A.ROOT.allOccurrences:
  if not o.isVisible:continue
  for b in o.bRepBodies:
   if b.isVisible:rows.append({'path':o.fullPathName,'name':b.name,'bounds':H.bounds(b)})
 (OUT/'evidence/r26-bounds.json').write_text(json.dumps(rows,indent=2))

def new(name):
 global PARTS,WORK
 A.APP.documents.add(core.DocumentTypes.FusionDesignDocumentType);C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType
 A.DESIGN.unitsManager.distanceDisplayUnits=fusion.DistanceUnits.MillimeterDistanceUnits
 A.ROOT.attributes.add('AgentDock','trial_name',name);A.REPORT={};A.colors();_,WORK=A.component('_construction');H.WORK=WORK;PARTS=[]

def box(*a):return H.box(*a)
def cyl(*a):return H.cyl(*a)
def union(a,b):return H.union(a,b)
def cut(a,b):return H.cut(a,b)
def move(b,*a):return H.moved(b,*a)
def poly(p,z,h):return H.polygon(p,z,h)
def cap(a,b,w,z,h):return H.capsule(a,b,w,z,h)

def add(name,b,color='blue',qty=1,printed=True,flip=False,note='',turn=None):
 assert b.isSolid and b.lumps.count==1,(name,b.lumps.count)
 _,c=A.component(name,'R29_PROTOTYPE_PHYSICAL_TEST_PENDING' if printed else 'DATASHEET_REFERENCE_NOT_PRINTABLE')
 body=C.writebody(c,name,b,color);PARTS.append(dict(name=name,body=body,qty=qty,printed=printed,flip=flip,note=note,turn=turn));return body

def hole(b,x,y,z,h,d=3.3):return cut(b,cyl(x,y,z,d/2,h))
def screw_pin(name,length,qty):
 b=union(cyl(0,0,0,2.7,1.2),cyl(0,0,1,1.65,length));cut(b,box(-.3,-1.8,3,.6,3.6,length));add(name,b,'gray',qty)

def photo(code,orientation):
 H.photograph(OUT/'images'/(code+'.png'),orientation)

def transform(b,kind,cx=60):
 m=core.Matrix3D.create()
 if kind=='N3':m.setWithCoordinateSystem(A.point(cx,86.3,38),core.Vector3D.create(1,0,0),core.Vector3D.create(0,0,1),core.Vector3D.create(0,-1,0))
 else:m.setWithCoordinateSystem(A.point(cx,29,35),core.Vector3D.create(-1,0,0),core.Vector3D.create(0,0,1),core.Vector3D.create(0,1,0))
 q=M.copy(b);assert M.transform(q,m);return q

def export_assembly(code,params):
 global PARTS
 # Separate fasteners are printed in the layout; assembly interfaces carry their own pins/holes.
 original=[dict(r,body=M.copy(r['body']),bounds_mm=H.bounds(r['body']),volume_mm3=r['body'].volume*1000) for r in PARTS]
 for o in A.ROOT.occurrences:
  if '_pin' in o.component.name:o.isLightBulbOn=False
 photo(code+'_local_open',core.ViewOrientations.TopViewOrientation)
 for r in PARTS:
  b=r['body'];q=transform(b,code);appearance=b.appearance;c=b.parentComponent;name=b.name;b.deleteMe();b=c.bRepBodies.add(q);b.name=name;b.appearance=appearance
 for sk in WORK.sketches:sk.isVisible=False
 photo(code+'_assembly',core.ViewOrientations.IsoTopRightViewOrientation)
 photo(code+'_front',core.ViewOrientations.FrontViewOrientation)
 photo(code+'_right',core.ViewOrientations.RightViewOrientation)
 exp=A.DESIGN.exportManager
 assert exp.execute(exp.createFusionArchiveExportOptions(str(OUT/'native'/(code+'_assembly.f3d'))))
 assert exp.execute(exp.createSTEPExportOptions(str(OUT/'native'/(code+'_assembly.step'))))
 params['generator_sha256']=__import__('hashlib').sha256(Path(__file__).read_bytes()).hexdigest()
 params['world_transform']='(cx+x,86.3-z,38+y)' if code=='N3' else '(cx-x,29+z,35+y)'
 params['parts']=[{k:v for k,v in r.items() if k!='body'} for r in original]
 (OUT/'evidence'/(code+'-design.json')).write_text(json.dumps(params,indent=2,ensure_ascii=False))
 # A separate flat print arrangement preserves actual-scale dimensions.
 assembly_doc=A.APP.activeDocument
 new(code+'_print_layout');assembly_doc.close(False);x=20;y=32;rowh=0;placement=[]
 for r in original:
  if not r['printed']:continue
  q=M.copy(r['body'])
  if r['flip']:H.rotated(q,180,(1,0,0))
  if r.get('turn'):H.rotated(q,r['turn'],(1,0,0))
  bb=H.bounds(q);move(q,*[-v for v in bb['min']]);dims=H.bounds(q)['max']
  for idx in range(r['qty']):
   if x+dims[0]>235:x=20;y+=rowh+5;rowh=0
   assert y+dims[1]<235,(code,r['name'],y,dims)
   _,c=A.component(r['name']+'_'+str(idx+1),'R29_PRINT_TRIAL');body=C.writebody(c,r['name'],move(M.copy(q),x,y,0),'orange' if 'card' in r['name'] or 'slider' in r['name'] or 'spring' in r['name'] else 'blue')
   placement.append({'part':r['name'],'xy_mm':[x,y],'bounds_mm':H.bounds(body)})
   if idx==0:
    _,temp=A.component('_export');tb=C.writebody(temp,r['name'],M.copy(q),'gray')
    opt=A.DESIGN.exportManager.createSTLExportOptions(tb,str(OUT/'stl'/(r['name']+'.stl')));opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh
    assert A.DESIGN.exportManager.execute(opt);tb.deleteMe()
   x+=dims[0]+5;rowh=max(rowh,dims[1])
 photo(code+'_print_layout',core.ViewOrientations.TopViewOrientation)
 exp=A.DESIGN.exportManager;assert exp.execute(exp.createFusionArchiveExportOptions(str(OUT/'native'/(code+'_print_layout.f3d'))))
 (OUT/'evidence'/(code+'-plate.json')).write_text(json.dumps(placement,indent=2))
 A.APP.activeDocument.close(False)
 return original

def nfc():
 new('R29_N3_open_front_top_release')
 guide=box(-28,-3,0,56,33,2)
 # Back panel and side-edge tongues leave the entire front face unobscured.
 for s in [-1,1]:
  union(guide,box(21.3 if s>0 else -28,0,2,6.7,30,1.4))
  union(guide,box(21.3 if s>0 else -22.4,0,2,1.1,30,2.9))
  union(guide,box(20 if s>0 else -23,0,3.7,3,30,1.2))
  union(guide,box(26.8 if s>0 else -28,0,2,1.2,36 if s>0 else 30,4.5))
 # Bottom stop, pedestal and same 46 mm mount pitch as the whole enclosure.
 union(guide,box(-28,-3,2,56,3,4.3))
 for s in [-1,1]:
  union(guide,box(s*23-2,-35,0,4,32.2,6.3))
  foot=box(s*23-5,-35,0,10,7,10);union(guide,foot)
  tool=cyl(s*23,4.3,0,1.7,8.4);H.rotated(tool,90,(1,0,0));move(tool,0,-26.8,0)
  cut(guide,tool)
  nut=poly([(s*23+3.35*math.cos(i*math.pi/3+math.pi/6),4.3+3.35*math.sin(i*math.pi/3+math.pi/6)) for i in range(6)],0,2.65);H.rotated(nut,90,(1,0,0));move(nut,0,-29.35,0);cut(guide,nut)
  cut(guide,box(s*23-2.9,-32,4.3,5.8,2.65,5.8))
 # Right latch arm has an unobstructed flexure bay and a positive release stop.
 cut(guide,box(22.4,4,1.9,4.4,30,4.8))
 cut(guide,box(19.9,25,1.9,7,7.2,4.8))
 union(guide,box(26.8,32.5,2,1.2,5.5,4.3))
 cut(guide,box(21.8,-2.2,2,6.2,6.4,4.5))
 hole(guide,25,1,-.1,2.3)
 add('N3_01_open_front_slot',guide)
 card=box(-21,0,2.3,42,45,4)
 cut(card,cyl(0,24,2.2,12.7,.5));cut(card,box(-17,35.5,5.9,34,8,.5))
 for s in [-1,1]:cut(card,box(19.5 if s>0 else -21.1,-.1,3.4,1.6,45.2,1.8))
 cut(card,box(19.2,27.1,2.2,2,3.5,4.2))
 add('N3_02_card',card,'orange',flip=True,note='42x45x4; nominal tag recess D25.4x0.4; edge grooves capture card without a front cover.')
 arm=box(22,-2,2.0,5.8,6,4.3)
 union(arm,box(23,3.8,2.3,1.2,31.2,4))
 union(arm,poly([(24.2,27.5),(20,27.5),(20,29),(22.2,31.2),(24.2,31.2)],2.3,4))
 union(arm,box(21.2,34.5,2.3,3.0,3.5,4));hole(arm,25,1,1.9,4.5)
 add('N3_03_top_release_latch',arm,'amber',note='Move top paddle outward 2.2 mm, then withdraw card. Positive shoulder; do not use forceful direct pull.')
 screw_pin('N3_04_root_pin',5.6,1)
 params={'revision':'R29','interaction':'insert to bottom stop; slide top paddle outward 2.2 mm; withdraw','card_mm':[42,45,4],'inserted_depth_mm':33,'exposure_above_lid_mm':12,'lid_global_z_mm':71,'front_face_cover_mm':0,'edge_tongue_engagement_mm':1,'nominal_latch_overlap_mm':1,'release_travel_mm':2.2,'release_stop_mm':2.6,'mount_pitch_mm':46,'maximum_moving_width_mm':56,'physical_tested':False,'tag_fit_verified':False}
 return export_assembly('N3',params)

PATH=[(-3,math.sqrt(400-9)),(-5,math.sqrt(400-25)+8),(0,25.5),(5,math.sqrt(400-25)+8),(6,math.sqrt(400-36)+2),(-3,math.sqrt(400-9))]

def spring(t=1.2):
 # Three long passes fit behind the guide instead of spreading laterally.
 p=box(-18,-1,-10,1.2,33,9.5)
 union(p,box(-18,26-t/2,-10,6.2,t,9.5))
 for y in (3,29):union(p,cyl(-15,y,-10,2.5,9.5))
 union(p,box(-17.5,26-t/2,-10,3.5,3,9.5))  # Tie the mounting boss into the fixed root; avoid tangent mesh edges.
 # Construct the serpentine before joining its upper root to the frame.
 s=box(-12,26-t/2,-10,24,t,9.5)
 union(s,H.ring_half(12,23,3,t,-10,9.5,True))
 union(s,box(-12,20-t/2,-10,24,t,9.5))
 union(s,H.ring_half(-12,17,3,t,-10,9.5,False))
 union(s,box(-12,14-t/2,-10,24,t,9.5))
 union(s,box(8.5,11,-10,3.7,3+t/2,9.5));union(s,box(5,10.8,-10,4,1.2,9.5))
 union(p,s)
 for y in (3,29):hole(p,-15,y,-10.1,9.8)
 return p

def button():
 new('R29_B3_compact_switch_linked')
 base=box(-17,-3,0,34,35.8,2)
 cut(base,box(4.7,1.7,-.1,3.6,10.7,2.2))
 for s in (-1,1):
  union(base,box(11.3 if s>0 else -14,0,2,2.7,32.8,3.6))
  # Rear/outboard standoffs also support the adjustable detector mount.
  union(base,box(12.0 if s>0 else -16,15,2,4,10,5.6))
  for yy in (3,29):hole(base,s*15,yy,-.1,2.3)
  for yy in (17,23):hole(base,s*14,yy,.3,7.5,2.0)
 union(base,cyl(0,0,2,2.8,5.7));hole(base,0,0,-.1,8,2.6)
 # Bottom and top slider stops are independent of the electrical switch.
 union(base,box(-11.3,-.2,2,22.6,2.2,3.3))
 for xx in (-20,20):
  union(base,box(xx-4.5,29,0,9,4,5.3))
  t=cyl(xx,3,0,1.0,4.3);H.rotated(t,90,(1,0,0));move(t,0,33.1,0);cut(base,t)
 cut(base,box(-12.4,26.9,3.6,24.8,6,24.8))
 add('B3_01_guide',base)
 slider=box(-11,10,2.3,22,22.8,5)
 for s in (-1,1):cut(slider,box(9.7 if s>0 else -11.1,9.9,5.3,1.4,25,2.1))
 cut(slider,box(-3.2,9.9,2.2,6.4,2.1,5.2))
 union(slider,box(5,10,-3,3,2,5.4))
 for s in (-1,1):union(slider,box(8 if s>0 else -9.5,10,7.2,1.5,25,10.7))
 union(slider,box(-12,35,4,24,6,24))
 # Cardioid groove. Raised latch-branch pad provides switch motion distinct from first press.
 for a,b in zip(PATH,PATH[1:]):cut(slider,cap(a,b,2.6,4.4,3.1))
 for i,(a,b) in enumerate(zip(PATH,PATH[1:])):
  if i in (1,2):continue
  length=math.dist(a,b);t=(length-1.3)/length;e=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
  # Local floor ridges are separate from the latch sensing rise.
  ridge=H.ramp_tool(a,e,2.55,4.4,5.05,top=5.06)
  blank=cap(a,e,2.55,4.39,.67);cut(blank,ridge);union(slider,blank)
 c=PATH[2];union(slider,M.createCylinderOrCone(A.point(c[0],c[1],4.39),.34,A.point(c[0],c[1],5.8),.12))
 add('B3_02_slider_and_cap',slider,'orange',note='24x24 cap; 8 mm downward travel; nominal latch difference 5.5 mm. Groove and force path are experimental.',turn=-90)
 for s,label in [(-1,'L'),(1,'R')]:
  k=box(9.8 if s>0 else -17,0,5.6,7.2,32.8,1.6)
  cut(k,box(11.9 if s>0 else -16.1,14.9,5.5,4.2,10.2,1.9))
  for yy in (3,29):hole(k,s*15,yy,5.5,1.9)
  cut(k,box(-12.4,26.9,3.6,24.8,6,24.8))
  add('B3_03_keeper_'+label,k,'light')
 # Pivoted follower: printed pin joint provides lateral travel, thin beam normal compliance.
 arm=union(cyl(0,0,7.7,2.8,2.7),cap((0,0),PATH[0],3.0,9.6,.8))
 hole(arm,0,0,7.6,3,2.6);hole(arm,PATH[0][0],PATH[0][1],9.5,1.1,2.2)
 add('B3_04_follower_arm',arm,'amber',flip=True)
 tip=cyl(PATH[0][0],PATH[0][1],4.2,1,5.4)
 union(tip,cyl(PATH[0][0],PATH[0][1],8.7,2.5,.9));union(tip,cyl(PATH[0][0],PATH[0][1],9.5,1.15,.9));union(tip,cyl(PATH[0][0],PATH[0][1],10.3,1.1,.9))
 cut(tip,box(PATH[0][0]-.2,PATH[0][1]-1.3,9.7,.4,2.6,1.6))
 add('B3_05_follower_pin',tip,'amber')
 # Mount spans the side posts. Standoffs and plates are separate flat printable parts.
 for s,label in [(-1,'L'),(1,'R')]:
  spacer=box(12 if s>0 else -16,15,7.6,4,10,10.9)
  for yy in (17,23):hole(spacer,s*14,yy,7.5,11.2,2.7)
  add('B3_06_detector_spacer_'+label,spacer)
 plate=box(-16,15,18.5,32,10,2)
 hole(plate,0,20,18.4,2.3,5.3)
 for xx in (-14,14):
  for yy in (17,23):cut(plate,cap((xx,yy-.7),(xx,yy+.7),2.7,18.4,2.3))
 for xx in (-6,6):hole(plate,xx,22.5,18.4,2.3,2.2)
 add('B3_07_detector_mount',plate,'blue',note='2 mm panel; NKK M5x0.5 bushing and original nut; do not print a replacement electrical switch.')
 guard=box(-7.8,21.6,11.3,15.6,1.9,1.6)
 for xx in (-6,6):
  union(guard,cyl(xx,22.5,11.3,1.8,7.2));hole(guard,xx,22.5,11.2,7.5,2.2)
 add('B3_08_switch_overtravel_guard',guard,'light',note='Guard limits follower normal lift; set shim after real switch continuity measurement. Not a button hard stop.')
 add('B3_09_printed_return_spring',spring(1.2),'orange',note='Free shape, 2 mm initial preload target; 3x24 mm runs, 1.2x9.5 section. Actual deformed shape/force not simulated.')
 # Existing detector, drawing-derived nominal solids. Purchased part, never in print plate.
 sw=union(cyl(0,20,20.5,3.5,9.1),cyl(0,20,16.5,2.5,4.1));cut(sw,cyl(0,20,16.4,1.45,5.2))
 add('EC_FB15ANEP4_body',sw,'gray',printed=False,note='Official FB drawing derived geometry, not manufacturer STEP; exact purchased-part measurement required.')
 add('EC_FB15ANEP4_plunger',cyl(0,20,11.5,1.4,5),'light',printed=False)
 for xx in (-1.27,1.27):add('EC_FB15ANEP4_terminal_'+str(xx),cyl(xx,20,29.6,.6,2.7),'amber',printed=False)
 nut=poly([(4.04*math.cos(i*math.pi/3),20+4.04*math.sin(i*math.pi/3)) for i in range(6)],17.3,1.2);hole(nut,0,20,17.2,1.5,5.15)
 add('EC_NKK_mount_nut',nut,'gray',printed=False)
 # Two schematic wire-clearance tubes extend from the turrets; actual solder/flex is tested.
 for xx in (-1.27,1.27):add('WIRE_pair_clearance_'+str(xx),cyl(xx,20,32.3,.75,5),'black',printed=False,note='Two-wire solder/strain-relief envelope, not an exact cable model.')
 screw_pin('B3_10_keeper_pin',6,4)
 screw_pin('B3_11_return_pin',11,2)
 pin=union(cyl(0,0,0,2.2,1.2),cyl(0,0,1,1.2,10));cut(pin,box(-.2,-1.3,8,.4,2.6,3.2));add('B3_12_pivot_pin',pin,'gray')
 pin=union(cyl(0,0,0,1.8,1),cyl(0,0,.9,1.15,8));cut(pin,box(-.18,-1.3,6,.36,2.6,3));add('B3_13_guard_pin',pin,'gray',2)
 coupon=box(-28,33,-6,56,3,48);cut(coupon,box(-12.4,32.9,3.6,24.8,3.2,24.8))
 for xx in (-20,20):
  t=cyl(xx,3,0,1.35,3.2);H.rotated(t,90,(1,0,0));move(t,0,36.1,0);cut(coupon,t)
 add('B3_14_lid_interface_coupon',coupon,'light',note='Test lid segment: same 3 mm thickness and 24.8 mm opening; two mount screws at x=+/-20, global Y=32. This fixture replaces the local lid region, not additional enclosure volume.',turn=90)
 params={'revision':'R29','cap_mm':[24,24,6],'stroke_mm':8,'stable_difference_mm':5.5,'lid_opening_mm':[24.8,24.8],'cap_top_global_z_mm':{'released':76,'latched':70.5,'full_press':68},'guide_low_global_z_mm':32,'main_mechanism_width_mm':35,'mount_flange_width_mm':49,'lid_coupon_mm':[56,48,3],'mount_holes_relative_cap_center_mm':[[-20,-13],[20,-13]],'depth_including_wire_reserve_mm':47.3,'nominal_NKK_travel_mm':{'pretravel':1.1,'overtravel':.57,'total':1.67,'design_depression':1.3,'mechanical_guard_limit':1.4},'detector':'NKK FB15ANEP4 gold contact NO; existing J5/J6/J7 two-wire interface unchanged','path':PATH,'physical_tested':False,'automatic_branch_choice_verified':False,'fasteners_additional':'four M2.5x20 detector screws plus two M2.5x6 lid screws into trial 2.0 mm printed pilots; confirm fit before assembly','spring_free_shape_only':True}
 return export_assembly('B3',params)

def dispatch(mode):
 if mode=='r29_nfc':nfc()
 elif mode=='r29_button':button()
 elif mode=='r29_build':nfc();button()
 elif mode=='r29_check':check()
 elif mode=='r29_review':nfc();button();check()
 elif mode=='r29_snapshot':snapshot_session()
 elif mode=='r29_finish':save_and_close_session();nfc();button();check();nfc_motion();spring_variants();presentation()
 else:raise ValueError(mode)

def archive_rows(path,keep_open=False):
 A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(path)));C.activate()
 rows=[]
 for o in A.ROOT.allOccurrences:
  if not o.isVisible:continue
  for b in o.bRepBodies:
   if b.isVisible:rows.append((o.component.name,M.copy(b)))
 if not keep_open:A.APP.activeDocument.close(False)  # The source archive remains unchanged.
 return rows

def inverse_transform(b,kind):
 m=core.Matrix3D.create()
 if kind=='N3':m.setWithCoordinateSystem(A.point(60,86.3,38),core.Vector3D.create(1,0,0),core.Vector3D.create(0,0,1),core.Vector3D.create(0,-1,0))
 else:m.setWithCoordinateSystem(A.point(60,29,35),core.Vector3D.create(-1,0,0),core.Vector3D.create(0,0,1),core.Vector3D.create(0,1,0))
 m.invert();q=M.copy(b);M.transform(q,m);return q

def intersection(a,b):
 aa=a.boundingBox;bb=b.boundingBox
 if not aa.intersects(bb):return 0.0
 q=M.copy(a)
 if not M.booleanOperation(q,M.copy(b),fusion.BooleanTypes.IntersectionBooleanType):raise RuntimeError('intersection failed')
 return q.volume*1000 if q.isValid else 0.0

def check():
 report={'revision':'R29','physical_tests_performed':False,'trials':{}}
 local={}
 for code in ('N3','B3'):
  rows=archive_rows(OUT/'native'/(code+'_assembly.f3d'));local[code]=[(n,inverse_transform(b,code)) for n,b in rows]
  rr=local[code];pairs=[]
  for i,(n,b) in enumerate(rr):
   for nn,bb in rr[i+1:]:
    v=intersection(b,bb)
    if v>1e-5:pairs.append({'parts':[n,nn],'mm3':v})
  report['trials'][code]={'body_count':len(rows),'all_single_solids':all(b.isSolid and b.lumps.count==1 for n,b in rows),'static_overlaps':pairs}
 rr=local['B3'];slider=next(b for n,b in rr if n.startswith('B3_02'))
 fixed=[(n,b) for n,b in rr if not n.startswith(('B3_02','B3_04','B3_05','B3_09'))]
 report['button_slider_sweep']=[]
 for i in range(81):
  q=i/10;b=move(M.copy(slider),0,-q,0);hits=[]
  for n,bb in fixed:
   v=intersection(b,bb)
   if v>1e-5:hits.append({'part':n,'mm3':v})
  if hits:report['button_slider_sweep'].append({'q_mm':q,'hits':hits})
 report['button_slider_poses_checked']=81
 (OUT/'evidence/geometry-qa.json').write_text(json.dumps(report,indent=2));adsk.doEvents()
 # Compute collision-free follower normal position at prescribed points, independent of a dynamics solver.
 poses=[]
 for leg,(a,b) in enumerate(zip(PATH,PATH[1:])):
  for i in range(21):
   t=i/20;x=a[0]+(b[0]-a[0])*t;y=a[1]+(b[1]-a[1])*t
   physical_y=math.sqrt(400-x*x);q=y-physical_y
   low,high=4.0,7.4
   for _ in range(15):
    z=(low+high)/2;probe=cyl(x,y,z,1,4)
    if intersection(probe,slider)>1e-7:low=z
    else:high=z
   lift=high-4.2;upper=11.2+lift
   lateral_overlap=abs(x)<2.5 and abs(physical_y-20)<2
   depression=max(0,upper-11.5) if lateral_overlap else 0
   poses.append({'leg':leg,'t':t,'q_mm':q,'x_mm':x,'follower_bottom_z_mm':high,'nominal_switch_depression_mm':depression,'guard_clear':high+5.4<=11.3+.01})
 report['prescribed_follower_path']=poses
 (OUT/'evidence/geometry-qa.json').write_text(json.dumps(report,indent=2))
 adsk.doEvents()
 # Envelope comparison in the real three-slot assembly; old mechanisms are replacement items.
 whole=archive_rows(LEGACY/'cad/fusion/AgentDock_R26_Magnet_Retention_Review.f3d',keep_open=True)
 # Candidate lid interface edits; R26 source remains byte-for-byte unchanged.
 for o in A.ROOT.occurrences:
  if o.isVisible and o.component.name.startswith('AD-R19_LID_'):
   for cx in (60,180,300):
    C.cut(o.component,box(cx+21.1,79.6,67.8,7.2,4.9,3.4))
    for xx in (cx-20,cx+20):C.cut(o.component,cyl(xx,32,67.8,1.35,3.4))
 whole=[]
 for o in A.ROOT.allOccurrences:
  if o.isVisible:
   for b in o.bRepBodies:
    if b.isVisible:whole.append((o.component.name,M.copy(b)))
 report['required_lid_changes']={'release_extension_from_card_center_mm':[21.1,28.3],'release_window_Y_mm':[79.6,84.5],'button_mount_offsets_X_mm':[-20,20],'button_mount_Y_mm':32,'mount_hole_diameter_mm':2.7}
 reject=('AD-MA-040','AD-MP-087','AD-EC-040','NKK_FB','NKK_AT','AD-R22_GUIDE','AD-MP-010_CARD','AD-EC-010_NFC')
 keep=[(n,b,H.bounds(b)) for n,b in whole if not n.startswith(reject)]
 report['integration']={}
 for code in ('N3','B3'):
  hits=[]
  for cx in (60,180,300):
   for n,b in local[code]:
    if n.startswith(('WIRE','B3_14')):continue
    bw=transform(b,code,cx)
    bounds=H.bounds(bw)
    for nn,bb,ob in keep:
     if any(bounds['max'][k]<ob['min'][k] or ob['max'][k]<bounds['min'][k] for k in range(3)):continue
     v=intersection(bw,bb)
     if v>.001:hits.append({'slot_cx':cx,'new':n,'existing':nn,'mm3':v})
  report['integration'][code]=hits
 (OUT/'evidence/geometry-qa.json').write_text(json.dumps(report,indent=2))
 # Save an explicit fit-review derivative, never overwrite the R26 baseline.
 for o in A.ROOT.occurrences:
  if o.component.name.startswith(reject):o.isLightBulbOn=False
 A.colors()
 for code in ('N3','B3'):
  for cx in (60,180,300):
   for n,b in local[code]:
    if n.startswith('B3_14'):continue
    _,c=A.component('R29_'+code+'_S'+str(cx)+'_'+n,'FIT_REVIEW_NOT_PHYSICALLY_VALIDATED');C.writebody(c,n,transform(b,code,cx),'orange' if 'slider' in n or 'card' in n or 'spring' in n else 'blue')
 exp=A.DESIGN.exportManager;exp.execute(exp.createFusionArchiveExportOptions(str(OUT/'native/R29_R26_fit_review.f3d')))
 photo('R29_fit_review',core.ViewOrientations.IsoTopRightViewOrientation)
 A.APP.activeDocument.close(False)  # Candidate native archive was exported just above.

def snapshot_session():
 import hashlib,re
 folder=CAD/'archive/live-session';folder.mkdir(parents=True,exist_ok=True);results=[];seen={}
 docs=[A.APP.documents.item(i) for i in range(A.APP.documents.count)]
 for i,d in enumerate(docs):
  try:
   d.activate();C.activate();signature=[];count=0
   for o in A.ROOT.allOccurrences:
    for b in o.bRepBodies:
     signature.append((o.component.name,b.name,[round(v,5) for v in H.bounds(b)['min']+H.bounds(b)['max']],round(b.volume,8),bool(o.isVisible and b.isVisible)));count+=1
   for b in A.ROOT.bRepBodies:signature.append(('root',b.name,[round(v,5) for v in H.bounds(b)['min']+H.bounds(b)['max']],round(b.volume,8),bool(b.isVisible)));count+=1
   record={'document_index':i,'name':d.name,'body_count':count,'saved':d.isSaved,'modified':d.isModified}
   if not count:record['status']='empty_no_design_geometry';results.append(record);continue
   digest=hashlib.sha256(json.dumps(signature,sort_keys=True).encode()).hexdigest();record['geometry_signature']=digest
   if digest in seen:record['path']=seen[digest];record['status']='same_body_signature_as_preserved_snapshot'
   else:
    attr=A.ROOT.attributes.itemByName('AgentDock','trial_name');label=attr.value if attr else d.name
    name=f'{i:03d}_'+re.sub(r'[^A-Za-z0-9_-]','_',label)[:65]+'.f3d';target=folder/name
    assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(target)))
    record.update(path=str(target.relative_to(CAD)),sha256=hashlib.sha256(target.read_bytes()).hexdigest(),status='session_snapshot_not_design_baseline');seen[digest]=record['path']
   results.append(record)
  except Exception:results.append({'document_index':i,'name':d.name,'error':traceback.format_exc()})
  (CAD/'registry/session-snapshots.json').write_text(json.dumps(results,indent=2,ensure_ascii=False));adsk.doEvents()

def nfc_motion():
 rr=archive_rows(OUT/'native/N3_assembly.f3d');r={n:inverse_transform(b,'N3') for n,b in rr}
 guide=r['N3_01_open_front_slot'];card=r['N3_02_card'];arm=r['N3_03_top_release_latch']
 # Only the locking nose's displacement is prescribed. Beam strain/contact is not solved.
 nose=M.copy(arm);M.booleanOperation(nose,box(19.8,27.4,2.2,4.7,4.0,4.2),fusion.BooleanTypes.IntersectionBooleanType)
 root=4;length=32;position=27.5-root;tip=2.2*(position**2*(3*length-position))/(2*length**3)
 unlocked=move(M.copy(nose),tip,0,0);results=[]
 for i in range(91):
  lift=i*.5;b=move(M.copy(card),0,lift,0)
  results.append({'card_lift_mm':lift,'guide_overlap_mm3':intersection(b,guide),'locked_nose_overlap_mm3':intersection(b,nose),'released_nose_overlap_mm3':intersection(b,unlocked)})
 (OUT/'evidence/N3-motion.json').write_text(json.dumps({'paddle_travel_mm':2.2,'estimated_nose_translation_mm':tip,'estimate':'small-deflection cantilever shape, lower lock shoulder; not FEA','poses':results,'physical_tested':False},indent=2))

def presentation():
 for code in ('N3','B3'):
  archive_rows(OUT/'native'/(code+'_assembly.f3d'),keep_open=True)
  for o in A.ROOT.occurrences:
   if code=='B3' and o.component.name.startswith(('B3_14','B3_02','B3_01','B3_09')):o.isLightBulbOn=False
   if code=='N3' and o.component.name.startswith('N3_02'):o.isLightBulbOn=False
  photo(code+'_internal',core.ViewOrientations.IsoTopRightViewOrientation)
  if code=='B3':photo(code+'_switch_side',core.ViewOrientations.BackViewOrientation)
  else:photo(code+'_empty_slot',core.ViewOrientations.FrontViewOrientation)
  exp=A.DESIGN.exportManager;assert exp.execute(exp.createFusionArchiveExportOptions(str(OUT/'native'/(code+'_internal_view.f3d'))))
  A.APP.activeDocument.close(False)

def spring_variants():
 for thickness,label in [(1.0,'S10'),(1.4,'S14')]:
  new('R29_'+label+'_alternative_return_spring')
  add(label+'_return_spring',spring(thickness),'orange',note='Interchangeable with B3_09; use only one return spring at a time.')
  export_assembly(label,{'revision':'R29','compatible_with':'B3','beam_thickness_mm':thickness,'other_dimensions_unchanged':True,'physical_tested':False})


def save_and_close_session():
 import hashlib,re,zipfile
 from datetime import datetime,timezone
 folder=CAD/('archive/live-session-'+datetime.now().astimezone().strftime('%Y-%m-%d'));folder.mkdir(parents=True,exist_ok=True)
 registry=CAD/'registry/session-snapshots.json'
 results=json.loads(registry.read_text()).get('files',[]) if registry.exists() else []
 docs=[A.APP.documents.item(i) for i in range(A.APP.documents.count)]
 docs.sort(key=lambda d: d.isActive)
 initial=len(docs)
 def checkpoint():
  registry.write_text(json.dumps({'captured_utc':datetime.now(timezone.utc).isoformat(),'initial_open_count':initial,'remaining_open_count':A.APP.documents.count,'files':results,'method':'Full native export before close; no geometric deduplication; source cloud versions unchanged'},indent=2,ensure_ascii=False))
 for d in docs:
  r={'name':d.name,'was_saved':d.isSaved,'was_modified':d.isModified,'closed':False}
  try:
   r['creation_id']=d.creationId
   design=fusion.Design.cast(d.products.itemByProductType('DesignProductType'))
   if not design:raise RuntimeError('Non-design document left open for manual save')
   r['external_reference_count']=d.allDocumentReferences.count
   root=design.rootComponent
   r['component_count']=design.allComponents.count;r['timeline_items']=design.timeline.count if design.designType==fusion.DesignTypes.ParametricDesignType else None
   r['body_count']=sum(c.bRepBodies.count for c in design.allComponents)
   label=re.sub(r'[^A-Za-z0-9_-]','_',d.name)[:70]
   target=folder/(f'{len(results):03d}_'+label+'.f3d')
   assert design.exportManager.execute(design.exportManager.createFusionArchiveExportOptions(str(target)))
   assert target.exists() and target.stat().st_size>100
   with zipfile.ZipFile(target) as z:
    assert 'Manifest.dat' in z.namelist()
    try:r['zip_crc_verified']=z.testzip() is None;assert r['zip_crc_verified']
    except NotImplementedError:r['zip_crc_verified']=None;r['zip_note']='Native export uses compression unsupported by Python CRC verifier'
   r['path']=str(target.relative_to(CAD));r['sha256']=hashlib.sha256(target.read_bytes()).hexdigest();r['bytes']=target.stat().st_size
   r['status']='native_export_verified_before_close';results.append(r);checkpoint()
   if r['external_reference_count']:raise RuntimeError('Linked document exported but kept open pending dependency review')
   assert d.close(False),'Document close failed after verified native export'
   r['closed']=True;r['status']='saved_locally_and_closed'
  except Exception:
   r['error']=traceback.format_exc()
   if not any(x is r for x in results):results.append(r)
  checkpoint()
 # Do not open a replacement design here. The UI may retain a new empty default tab.
