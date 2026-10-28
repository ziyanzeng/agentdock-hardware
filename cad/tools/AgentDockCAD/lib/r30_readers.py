"""Short open reader docks; nominal PCB and connector dimensions remain trial inputs."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, traceback
import adsk
import adsk.core as core
REV='A25'
PARENT='assemblies/R30-serviceable/native/AgentDock_R30_A21_DriverMounts.f3d'
TARGET='assemblies/R30-serviceable/native/AgentDock_R30_A25_ReaderMounts.f3d'

def put(n,v):(EV/n).write_text(json.dumps(v,indent=2)+'\n')
def occ(n):return next(o for o in A.ROOT.occurrences if o.component.name==n)
def add(n,b,color='blue'):
 assert b.isSolid and b.lumps.count==1,(n,b.lumps.count)
 _,c=A.component('AD-R30'+REV+'_'+n,'NOMINAL_READER_INTERFACE_REQUIRES_LOT_MEASUREMENT');return C.writebody(c,n,b,color)
def pairs(qs,rest):
 hits=[]
 for n,b,bb in qs:
  for nn,q,qb in rest:
   if n==nn or not S.overlaps(bb,qb):continue
   v=S.vol(b,q)
   if v>1e-4:hits.append({'a':n,'b':nn,'mm3':v})
 return hits

def tab(cx):
 side=-1 if cx%120<60 else 1;wall=cx+side*2
 pts=[(-.2,83.75),(.1,83.75),(2.7,82.8),(3,82.8),(3,86.3),(2.7,86.3),(.1,85.35),(-.2,85.35)]
 return H.polygon([(wall+side*u,y) for u,y in pts],13,8)

def socket_tool(cx):
 side=-1 if cx%120<60 else 1;wall=cx+side*2
 pts=[(-.65,83.3),(.05,83.3),(2.65,82.35),(3.45,82.35),(3.45,86.75),(2.65,86.75),(.05,85.8),(-.65,85.8)]
 return H.polygon([(wall+side*u,y) for u,y in pts],10.9,10.5)

def frame(cx,release=0):
 b=H.box(cx-30,92.7,3,60,2,3)
 for side in (-1,1):
  x=cx+side*23
  block=H.box(cx-30 if side<0 else cx+22.4,81.1,11,7.6,13.6,12)
  H.cut(block,socket_tool(x))
  H.cut(block,H.box(cx-25.35 if side<0 else cx+21.9,80.9,10.9,3.45,5.8,12.2))
  H.union(b,block)
  H.union(b,H.box(cx-30 if side<0 else cx+20.4,92.7,11,9.6,2,4))
  # Rear ribs do not form a continuous edge channel.
  H.union(b,H.box(cx-24 if side<0 else cx+20.4,91.9,6,2.6 if side<0 else 1.2,2.8,61.5 if side<0 else 48))
  H.union(b,H.box(cx-24 if side<0 else cx+20.4,91.9,6,2.6 if side<0 else 1.2,2.8,4))
  H.union(b,H.box(cx-20.4 if side<0 else cx+17.8,89.7,4,2.6,5,2))
  for z in (10,50):
   H.union(b,H.box(cx-24 if side<0 else cx+20.4,88.5,z,3.6 if side<0 else 1.2,6.2,4))
   # 1.8 mm edge overlap, with 0.3 mm nominal clearance each side of a 1.6 mm PCB.
   H.union(b,H.box(cx-20.5 if side<0 else cx+18.6,88.5,z,1.9,1.2,4))
   H.union(b,H.box(cx-20.5 if side<0 else cx+18.6,91.9,z,1.9,2.8,4))
 # Left upper pad bears against the cover only if the dock is lifted inadvertently.
 H.union(b,H.box(cx-24,91.9,65,3.6,2.8,2.5))
 # Right top latch bends outward in the frame's printable XZ plane.
 H.union(b,H.box(cx+20.4,92.7,34,3.2,1.6,3))
 p=H.polygon([(cx+22.4,36),(cx+23.6,36),(cx+23.6+release,66.3),(cx+22.4+release,66.3)],0,1.6)
 H.rotated(p,90,(1,0,0));H.moved(p,0,94.3,0);H.union(b,p)
 H.union(b,H.box(cx+18.6+release,89.7,66.3,5,4.6,1.2))
 H.union(b,H.box(cx+23.2+release,92.7,64.5,3.6,1.6,3))
 # Cut after all unions so local guides cannot refill the short docking sockets.
 for x in (cx-23,cx+23):H.cut(b,socket_tool(x))
 for side in (-1,1):H.cut(b,H.box(cx-25.35 if side<0 else cx+21.9,80.9,10.9,3.45,5.8,12.2))
 H.cut(b,H.box(cx-20.4,89.7,6,40.8,2.2,60.3))
 return b

def reserves(cx):
 return [('components',H.box(cx-18,91.6,8,36,2.4,56)),('connector_and_mating',H.box(cx-11,91.6,7,22,17,11))]

def modify():
 for slot,cx in enumerate((60,180,300),1):
  src=occ(f'AD-R30_N3_S{slot}_N3_01_open_front_slot');b=M.copy(src.bRepBodies.item(0))
  for x in (cx-23,cx+23):H.union(b,tab(x))
  add('N3_SLOT_S'+str(slot),b);src.isLightBulbOn=False
  add('READER_FRAME_S'+str(slot),frame(cx))
  add('READER_PCB_S'+str(slot),H.box(cx-20,90,6,40,1.6,60),'green')
  occ(f'AD-R24_RC522_{slot}_PROVISIONAL').isLightBulbOn=False
 put('design.json',{'revision':'R30-'+REV,'parent':PARENT,'selected_reader':'HiLetgo B07VLDSYRW; exact received lot unmeasured','outline_mm':[40,60],'outline_source':'https://hiletgo.com/ProductDetail/2152065.html search-indexed manufacturer claim; direct fetch 502','PCB_thickness_design_target_mm':1.6,'PCB_thickness_source':'assumption, not manufacturer specification','PCB_front_y_mm':90,'PCB_bottom_z_mm':6,'PCB_edge_channel_y_mm':[89.7,91.9],'PCB_side_clearance_mm':.4,'short_guide_z_mm':[[10,14],[50,54]],'board_top_stop_gap_mm':.3,'board_release_mm':2,'spring_beam_mm':[30.3,1.2,1.6],'dock_tabs_z_mm':[13,21],'dock_pocket_top_z_mm':21.4,'dock_floor_z_mm':3,'cover_retention':'frame max Z67.5, cover underside Z68; cover limits lift to 0.5 vs 10 required to clear sockets','new_separate_prints':3,'new_fasteners':0,'slot_body_changes':'two additive sideways short dovetail tabs per existing N3; original rear print plane retained, card/latch geometry retained','service':'remove front cover; disconnect reader leads; release top latch and lift PCB, or PCB-only: remove NFC card/front cover and disconnect; release, up75 then forward110. Whole dock: remove both covers, disconnect, up11/rear6/up76/forward110; flip modules retained','unknown':['module thickness and actual edge keepouts','antenna-to-tag alignment and RF read reliability','actual header and mating plug','wire routing and hand access','printed snap force, creep and fit'],'physical_validation':False,'print_release':False,'whole_objective_complete':False})

def run(ns,mode):
 global A,C,H,M,CAD,OUT,EV,S,G
 A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'));OUT=CAD/'assemblies/R30-serviceable';EV=OUT/'evidence'/REV;EV.mkdir(parents=True,exist_ok=True)
 old=None
 try:
  put('run-status.json',{'state':'running','mode':mode});ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False);old=A.APP.activeDocument
  rec=json.loads((CAD/'registry/fusion-cloud-map.json').read_text())['files'][PARENT];assert hashlib.sha256((CAD/PARENT).read_bytes()).hexdigest()==rec['sha256']
  df=A.APP.data.findFileById(rec['file_id']);assert df and df.isComplete and df.latestVersion.versionNumber==rec['version']
  assert not (CAD/TARGET).exists(),'Preserve existing native; use new revision'
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/PARENT)));C.activate();A.colors();A.REPORT={};_,w=A.component('_'+REV+'_construction');H.WORK=w
  S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M
  G=ns['load']('r30_service');G.H=H
  modify();rows=S.visible();new=[r for r in rows if r[0].startswith('AD-R30'+REV+'_')]
  hits=[]
  for r in new:hits+=pairs([r],[q for q in rows if q[0]!=r[0] and (q[0]>r[0] or not q[0].startswith('AD-R30'+REV+'_'))])
  put('static-check.json',{'hits':hits,'pass':not hits});passed=not hits
  for c in A.DESIGN.allComponents:
   for sk in c.sketches:sk.isVisible=False
  path=CAD/TARGET if passed else EV/('rejected-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d')
  assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(path)))
  put('output-inventory.json',{'revision':'R30-'+REV,'bodies':G.rows(A.ROOT)});(EV/'generator.py').write_bytes(Path(__file__).read_bytes())
  assert A.APP.activeDocument.close(False)
  if old and old.isValid:old.activate()
  put('run-status.json',{'state':'complete' if passed else 'rejected','path':str(path.relative_to(CAD)),'remaining_documents':A.APP.documents.count});A.APP.userInterface.messageBox(REV+' reader build '+('saved' if passed else 'rejected; raw evidence saved')+'. Own document closed.')
 except Exception:
  put('run-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
