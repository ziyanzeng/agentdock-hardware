"""Two board-supported optical receivers and removable cover windows; optical trial pending."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,math,traceback
import adsk
import adsk.core as core
REV='A29'
PARENT='assemblies/R30-serviceable/native/AgentDock_R30_A25_ReaderMounts.f3d'
TARGET='assemblies/R30-serviceable/native/AgentDock_R30_A29_LightGuides.f3d'
LEDS=[('D1','SLOT1',(151,69),(151,69)),('D2','SLOT2',(166,69),(166,69)),('D3','SLOT3',(181,69),(181,69)),('D4','REC',(186,59),(196,69)),('D7','VALID',(152,28),(140,69))]
PCB_TOP=13.51

def put(n,v):(EV/n).write_text(json.dumps(v,indent=2)+'\n')
def occ(n):return next(o for o in A.ROOT.occurrences if o.component.name==n)
def add(n,b,color='blue'):
 assert b.isSolid and b.lumps.count==1,(n,b.lumps.count)
 _,c=A.component('AD-R30'+REV+'_'+n,'NOMINAL_OPTICAL_TRIAL_NOT_BRIGHTNESS_OR_PRINT_ACCEPTANCE');return C.writebody(c,n,b,color)
def pairs(qs,rest):
 hits=[]
 for n,b,bb in qs:
  for nn,q,qb in rest:
   if n==nn or not S.overlaps(bb,qb):continue
   v=S.vol(b,q)
   if v>1e-4:hits.append({'a':n,'b':nn,'mm3':v})
 return hits

def axis(row):
 ref,signal,p,q=row;p=(*p,16);v=[q[0]-p[0],q[1]-p[1],68.8-p[2]];norm=math.sqrt(sum(x*x for x in v));v=[x/norm for x in v]
 return p,v

def cyl_axis(row,t0,t1,r):
 p,v=axis(row);a=[p[i]+v[i]*t0 for i in range(3)];b=[p[i]+v[i]*t1 for i in range(3)];return P.rod(H,M,A,a,b,r)

def cup(row):
 b=cyl_axis(row,-4,8,2.8);H.cut(b,H.box(0,0,0,360,180,15.1));return b

def cup_cut(b,row):
 # Open, short reamable bore; an annular seat keeps adhesive away from the optical input.
 H.cut(b,cyl_axis(row,-5,0,1.4));H.cut(b,cyl_axis(row,0,8.1,1.9));H.cut(b,cyl_axis(row,5.5,8.2,2.2));return b

def receivers():
 b=H.box(138,68.5,17,58,2.5,3)
 for x in (141,193):
  H.union(b,H.cyl(x,67,PCB_TOP,3,2.49));H.union(b,H.box(x-1.5,66.5,15,3,4.5,5))
 for row in LEDS[:3]:
  H.union(b,cup(row));x=row[2][0];H.union(b,H.box(x-1.5,68.5,17,3,2.5,3))
 H.union(b,cup(LEDS[3]));H.union(b,H.capsule((187.3,60.3),(193,69.5),3,19,3))
 for row in LEDS[:4]:cup_cut(b,row)
 for x in (141,193):
  H.cut(b,H.cyl(x,67,13.3,1.4,10));H.cut(b,H.cyl(x,67,16,2.6,8))
 c=H.cyl(141,15,PCB_TOP,3,6.49);H.union(c,H.capsule((141,15),(150.6,32.4),3,17,3));H.union(c,cup(LEDS[4]))
 H.union(c,H.box(134.5,10.7,13.7,9.5,5.3,2.3));H.union(c,H.box(134.5,10.7,12,2.2,7,4));H.union(c,H.box(136.7,8.5,12,8,2.2,4))
 cup_cut(c,LEDS[4]);H.cut(c,H.cyl(141,15,13.3,1.4,10))
 left=M.copy(b);H.cut(left,H.box(154.2,0,0,210,180,180))
 right=M.copy(b);H.cut(right,H.box(0,0,0,161,180,180))
 for body,x in ((left,141),(right,193)):
  H.union(body,H.box(x-2,70,15,4,3.2,3));H.union(body,H.box(x-2,71.3,12,4,1.9,5))
 return left,right,c

def nut(x,y):
 rr=5/math.sqrt(3);b=H.polygon([(x+rr*math.cos(math.radians(30)+i*math.pi/3),y+rr*math.sin(math.radians(30)+i*math.pi/3)) for i in range(6)],6.2,2)
 H.cut(b,H.cyl(x,y,6.1,1.25,2.2));return b

def bolt(x,y,head_bottom,length):
 b=H.cyl(x,y,head_bottom-length,1.25,length);H.union(b,H.cyl(x,y,head_bottom,2.25,2.5))
 rr=2/math.sqrt(3);tool=H.polygon([(x+rr*math.cos(i*math.pi/3),y+rr*math.sin(i*math.pi/3)) for i in range(6)],head_bottom+1,1.6);H.cut(b,tool);return b

def base():
 b=M.copy(occ('AD-R30A21_BASE_R').bRepBodies.item(0))
 for x in (141,193):
  for y in (15,67):
   H.union(b,H.box(x-3.9,y-3.9,2.9,7.8,7.8,6.1))
   H.cut(b,H.cyl(x,y,3,1.4,9.1))
   H.cut(b,H.box(x-2.7,y-4 if y==15 else y-3.1,6,5.4,7.1,2.4))
 return b

def cover():
 b=M.copy(occ('AD-R30A14_FRONT_R').bRepBodies.item(0))
 for x in (139,153,167,188,214):H.union(b,H.cyl(x,15,68,1.6,4))
 for ref,signal,p,q in LEDS:
  H.cut(b,H.cyl(*q,67.9,1.4,4.2));H.cut(b,H.cyl(*q,68.8,1.9,3.3))
 return b

def modify():
 add('BASE_R',base());occ('AD-R30A21_BASE_R').isLightBulbOn=False
 add('FRONT_R',cover());occ('AD-R30A14_FRONT_R').isLightBulbOn=False
 left,right,front=receivers();add('RECEIVER_SLOT1',left);add('RECEIVER_REAR',right);add('RECEIVER_VALID',front)
 rods=[]
 for row in LEDS:
  ref,signal,p,q=row;_,v=axis(row);length=(66.5-16)/v[2];b=cyl_axis(row,0,length,3.175/2);add('ROD_'+signal,b,'amber');add('WINDOW_'+signal,H.cyl(*q,68.8,3.175/2,3.2),'amber')
  rods.append({'ref':ref,'signal':signal,'start_mm':[*p,16],'window_center_mm':[*q,68.8],'rod_end_center_z_mm':66.5,'rod_length_mm':length,'nominal_diameter_mm':3.175,'supplier_diameter_tolerance_mm':.254,'max_diameter_mm':3.429,'axis_unit_vector':v})
 for i in range(1,6):occ(f'AD-MP-050_LIGHT_GUIDE_{i}_OPTICAL_ROUTE_TBD').isLightBulbOn=False
 # Actual board retention is now represented; three positions also retain optical brackets.
 for x in (141,193):
  for y in (15,67):
   top=20 if (x,y)==(141,15) else 16 if y==67 else PCB_TOP
   length=16 if (x,y)==(141,15) else 12 if y==67 else 10
   add(f'VOICE_NUT_{x}_{y}',nut(x,y),'gray');add(f'VOICE_SCREW_{x}_{y}',bolt(x,y,top,length),'gray')
 put('design.json',{'revision':'R30-'+REV,'parent':PARENT,'rods':rods,'source_LED_map':{'D1':'SLOT1_LED','D2':'SLOT2_LED','D3':'SLOT3_LED','D4':'REC_LED','D7':'VALID'},'concealed':['D5 QUAL','D6 HEARTBEAT','mainboard diagnostic/power LEDs'],'receiver_count':3,'receiver_fasteners':'share Voice A original four mounting holes; rear two M2.5x12, front-left M2.5x16, front-right M2.5x10','nut':'M2.5 AF5 x 2; open-ended 5.4 x 2.4 pockets','source_CAD_PCB_top_z_mm':PCB_TOP,'nominal_PCB_thickness_mm':1.6,'CAD_substrate_thickness_mm':1.51,'original_five_front_holes_filled':True,'cover_window_seat_z_mm':68.8,'window_length_mm':3.2,'window_counterbore_mm':3.8,'through_aperture_mm':2.8,'rod_retention':'annular bottom seats; neutral-cure electronics-compatible opaque adhesive only in upper cup recess; exact adhesive not yet selected','window_retention':'bottom annular seats and small perimeter adhesive bead; cover carries only five short windows','optical_break':'rods remain base/PCB mounted; air gap to cover windows; no optical cable crosses cover','physical_validation':False,'optical_efficiency_or_crosstalk_validated':False,'print_release':False,'whole_objective_complete':False})

def run(ns,mode):
 global A,C,H,M,CAD,OUT,EV,S,G,P
 A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'));OUT=CAD/'assemblies/R30-serviceable';EV=OUT/'evidence'/REV;EV.mkdir(parents=True,exist_ok=True);old=None
 try:
  put('build-status.json',{'state':'running'});ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False);old=A.APP.activeDocument
  rec=json.loads((CAD/'registry/fusion-cloud-map.json').read_text())['files'][PARENT];assert hashlib.sha256((CAD/PARENT).read_bytes()).hexdigest()==rec['sha256'];df=A.APP.data.findFileById(rec['file_id']);assert df.isComplete and df.latestVersion.versionNumber==rec['version'];assert not (CAD/TARGET).exists()
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/PARENT)));C.activate();A.colors();A.REPORT={};_,w=A.component('_'+REV+'_construction');H.WORK=w
  S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M;G=ns['load']('r30_service');G.H=H;P=ns['load']('r30_optics_probe')
  modify();rows=S.visible();new=[r for r in rows if r[0].startswith('AD-R30'+REV+'_')];hits=[]
  for r in new:hits+=pairs([r],[q for q in rows if q[0]!=r[0] and (q[0]>r[0] or not q[0].startswith('AD-R30'+REV+'_'))])
  put('static-check.json',{'hits':hits,'pass':not hits});passed=not hits
  for c in A.DESIGN.allComponents:
   for sk in c.sketches:sk.isVisible=False
  path=CAD/TARGET if passed else EV/('rejected-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d');assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(path)))
  put('output-inventory.json',{'revision':'R30-'+REV,'bodies':G.rows(A.ROOT)});(EV/'generator.py').write_bytes(Path(__file__).read_bytes())
  assert A.APP.activeDocument.close(False)
  if old and old.isValid:old.activate()
  put('build-status.json',{'state':'complete' if passed else 'rejected','path':str(path.relative_to(CAD)),'remaining_documents':A.APP.documents.count});A.APP.userInterface.messageBox(REV+' optical build '+('saved' if passed else 'rejected; evidence saved')+'. Own document closed.')
 except Exception:
  put('build-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
