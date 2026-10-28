"""Removable open-stop selector supports and explicit mainboard retention."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,math,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion
REV='A34'
PARENT='assemblies/R30-serviceable/native/AgentDock_R30_A29_LightGuides.f3d'
TARGET='assemblies/R30-serviceable/native/AgentDock_R30_A34_BoardService.f3d'

def put(n,v):(EV/n).write_text(json.dumps(v,indent=2)+'\n')
def occ(n):return next(o for o in A.ROOT.occurrences if o.component.name==n)
def add(n,b,color='blue'):
 assert b.isSolid and b.lumps.count==1,(n,b.lumps.count)
 _,c=A.component('AD-R30'+REV+'_'+n,'NOMINAL_REMOVABLE_MODULE_PHYSICAL_TEST_PENDING');return C.writebody(c,n,b,color)
def pairs(qs,rest):
 hits=[]
 for n,b,bb in qs:
  for nn,q,qb in rest:
   if n==nn or not S.overlaps(bb,qb):continue
   v=S.vol(b,q)
   if v>1e-4:hits.append({'a':n,'b':nn,'mm3':v})
 return hits

def hexprism(x,y,z,af,h,angle=30):
 rr=af/math.sqrt(3);return H.polygon([(x+rr*math.cos(math.radians(angle)+i*math.pi/3),y+rr*math.sin(math.radians(angle)+i*math.pi/3)) for i in range(6)],z,h)
def nut(x,y,z,af,h,d,angle=30):
 b=hexprism(x,y,z,af,h,angle);H.cut(b,H.cyl(x,y,z-.1,d/2,h+.2));return b
def capbolt(x,y,z,length,d,head_d,head_h,key):
 b=H.cyl(x,y,z-length,d/2,length);H.union(b,H.cyl(x,y,z,head_d/2,head_h));H.cut(b,hexprism(x,y,z+head_h-1.5,key,1.6));return b
def flatbolt(x,y):
 # Westfield M2.5 maximum head envelope: D5.08, k1.69; 90-degree cone plus rim.
 b=H.cyl(x,y,57.7,1.25,8.31)
 H.union(b,M.createCylinderOrCone(A.point(x,y,66.01),.125,A.point(x,y,67.3),.254))
 H.union(b,H.cyl(x,y,67.3,2.54,.4));H.cut(b,hexprism(x,y,66.65,1.5,1.2));return b

def base(side):
 name='AD-R30A21_BASE_L' if side=='L' else 'AD-R30A29_BASE_R'
 b=M.copy(occ(name).bRepBodies.item(0))
 if side=='L':
  for x in (13,103):
   for y in (15,65):
    H.union(b,H.box(x-4.2,y-4.2,2.9,8.4,8.4,5.6));H.cut(b,H.cyl(x,y,3,1.7,7.1))
    if (x,y)==(103,15):H.cut(b,H.box(x-4.3,y-2.95,4.8,7.6,5.9,2.8))
    else:H.cut(b,H.box(x-2.95,y-3.3,4.8,5.9,7.6,2.8))
 for cx in ((60,) if side=='L' else (180,300)):
  for sign in (-1,1):
   xx=cx+sign*22.5
   for y in (7,73.75):
    H.union(b,H.box(xx-1.8,y-1.3,1.9,3.6,2.6,1.1))
   # Short open floor stops replace shallow narrow pockets; all mating faces are exposed.
   H.union(b,H.box(xx-4.3,2.3,2.9,8.6,2.4,3.3))
   H.union(b,H.box(xx-4.3,9.3,2.9,8.6,2,3.3))
   x=xx-6.3 if sign<0 else xx+4.3
   H.union(b,H.box(x,4.7,2.9,2,4.6,3.3))
   H.union(b,H.box(x,71.45,2.9,2,4.5,3.3))
 return name,b

def bridge(slot,cx,side):
 name='AD-R30A19_REC_SUPPORT_BRIDGE' if slot==2 and side=='R' else f'AD-R30_BUTTON_BRIDGE_{side}_S{slot}'
 b=M.copy(occ(name).bRepBodies.item(0));sign=-1 if side=='L' else 1;xx=cx+sign*22.5;x=cx+sign*20
 for y in (7,73.75):
  H.cut(b,H.box(xx-6,y-4,1.5,12,8,1.5));H.union(b,H.box(xx-4,y-2,3,8,4,.3))
 # Reinforced, open nut seat replaces the unqualified printed M2 pilot.
 H.union(b,H.box(x-4.1,10.5,56,8.2,8.2,8));H.cut(b,H.cyl(x,14,56,1.4,8.2))
 H.cut(b,H.box(x-5.1 if side=='L' else x-2.9,11.3,59,8.0,5.4,2.4))
 return name,b

def guide(slot,cx):
 name=f'AD-R30_B3_S{slot}_B3_01_guide';b=M.copy(occ(name).bRepBodies.item(0))
 for x in (cx-20,cx+20):
  H.union(b,H.cyl(x,32,64,2.6,4));H.union(b,H.box(x-4.5,10.5,64,9,8.2,3.7));H.union(b,H.box(x-4.5 if x<cx else x-1.2,18,64,5.7,15,3.7));H.cut(b,H.box(x-4.6,10.4,67.7,9.2,26.5,.4))
  H.cut(b,H.cyl(x,14,63.9,1.4,4.2))
  H.cut(b,M.createCylinderOrCone(A.point(x,14,66.16),.14,A.point(x,14,67.3),.254))
  H.cut(b,H.cyl(x,14,67.3,2.64,.5))
 return name,b

def modify():
 replaced=[]
 for side in ('L','R'):
  old,b=base(side);add('BASE_'+side,b);occ(old).isLightBulbOn=False;replaced.append(old)
 for x in (13,103):
  for y in (15,65):
   add(f'MAIN_NUT_{x}_{y}',nut(x,y,5,5.5,2.4,3,0 if (x,y)==(103,15) else 30),'gray');add(f'MAIN_SCREW_{x}_{y}',capbolt(x,y,11.51,8,3,5.5,3,2.5),'gray')
 for slot,cx in enumerate((60,180,300),1):
  old,b=guide(slot,cx);add(f'GUIDE_S{slot}',b);occ(old).isLightBulbOn=False;replaced.append(old)
  for side,sgn in (('L',-1),('R',1)):
   old,b=bridge(slot,cx,side);add(f'BRIDGE_{side}_S{slot}',b);occ(old).isLightBulbOn=False;replaced.append(old);x=cx+sgn*20
   add(f'GUIDE_NUT_{side}_S{slot}',nut(x,14,59.2,5,2,2.5,0),'gray');add(f'GUIDE_SCREW_{side}_S{slot}',flatbolt(x,14),'gray')
 put('design.json',{'revision':'R30-'+REV,'parent':PARENT,'replaced_components':replaced,'mainboard_holes_world_mm':[[x,y] for x in (13,103) for y in (15,65)],'mainboard_fasteners':'four M3x8 socket heads; AF5.5x2.4 nuts in 5.9x2.8 channels: three rear-open, (103,15) left-open to avoid base seam','mainboard_model_top_z_mm':11.51,'PCB_nominal_thickness_mm':1.6,'source_model_thickness_mm':1.51,'selector_support':'broad open floor stops and four dry floor-bearing feet per module; NO permanent glue; guide and bridges stay together via two M2.5x10 flat-head/nut pairs; front cover captures guide flanges','floor_stop_engagement_mm':3.2,'floor_side_clearance_mm':.3,'cover_retention_gap_mm':.3,'selector_guide_flange_top_z_mm':67.7,'cap_and_latch_travel_unchanged':True,'guide_screw_axis_y_mm':14,'old_guide_mount_holes_y32_filled':True,'glue_retired':'six bridge-to-floor adhesive joints; original narrow floor pockets filled; bridge keys removed','added_print_count':0,'selector_fasteners':'six previously proposed M2.5 guide screws now represented plus open-captive nuts; head D5.08 max/h1.69 dimension-derived reference','physical_validation':False,'print_release':False,'whole_objective_complete':False})

def run(ns,mode):
 global A,C,H,M,CAD,EV,S
 A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'));out=CAD/'assemblies/R30-serviceable';EV=out/'evidence'/REV;EV.mkdir(parents=True,exist_ok=True);old=None
 try:
  put('build-status.json',{'state':'running'});ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False);old=A.APP.activeDocument
  rec=json.loads((CAD/'registry/fusion-cloud-map.json').read_text())['files'][PARENT];assert hashlib.sha256((CAD/PARENT).read_bytes()).hexdigest()==rec['sha256'];df=A.APP.data.findFileById(rec['file_id']);assert df.isComplete and df.latestVersion.versionNumber==rec['version'];assert not (CAD/TARGET).exists()
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/PARENT)));C.activate();A.colors();A.REPORT={};_,w=A.component('_board_service_construction');H.WORK=w
  S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M;G=ns['load']('r30_service');G.H=H
  modify();rows=S.visible();pre='AD-R30'+REV+'_';new=[r for r in rows if r[0].startswith(pre)];hits=[]
  for r in new:hits+=pairs([r],[q for q in rows if q[0]!=r[0] and (q[0]>r[0] or not q[0].startswith(pre))])
  put('static-check.json',{'hits':hits,'pass':not hits})
  for c in A.DESIGN.allComponents:
   for sk in c.sketches:sk.isVisible=False
  path=CAD/TARGET if not hits else EV/('rejected-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d');assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(path)))
  put('output-inventory.json',{'revision':'R30-'+REV,'bodies':G.rows(A.ROOT)});(EV/'generator.py').write_bytes(Path(__file__).read_bytes());assert A.APP.activeDocument.close(False)
  if old and old.isValid:old.activate()
  put('build-status.json',{'state':'complete' if not hits else 'rejected','path':str(path.relative_to(CAD)),'remaining_documents':A.APP.documents.count});A.APP.userInterface.messageBox(REV+' board-service build recorded; own document closed.')
 except Exception:
  put('build-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
