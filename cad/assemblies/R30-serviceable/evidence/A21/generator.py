"""Open snap retainers for the preserved public driver reference; lot fit remains open."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,traceback,math
import adsk
import adsk.core as core
import adsk.fusion as fusion
REV='A21'
PARENT='assemblies/R30-serviceable/native/AgentDock_R30_A19_RemoteREC.f3d'
TARGET='assemblies/R30-serviceable/native/AgentDock_R30_A21_DriverMounts.f3d'

def put(n,v):(EV/n).write_text(json.dumps(v,indent=2)+'\n')
def add(n,b,color='blue'):
 assert b.isSolid and b.lumps.count==1,(n,b.lumps.count)
 _,c=A.component('AD-R30'+REV+'_'+n,'PUBLIC_REFERENCE_FIT_NOT_PRINT_RELEASE');return C.writebody(c,n,b,color)
def occ(n):return next(o for o in A.ROOT.occurrences if o.component.name==n)
def pairs(qs,rest):
 hits=[]
 for n,b,bb in qs:
  for nn,q,qb in rest:
   if n==nn or not S.overlaps(bb,qb):continue
   v=S.vol(b,q)
   if v>1e-4:hits.append({'a':n,'b':nn,'mm3':v})
 return hits

def carrier(slot,cx,release=0):
 b=H.box(cx-19.5,138.75,7,3,36,2)
 H.union(b,H.box(cx-19.5,139.8,7,39,5,2));H.union(b,H.box(cx+16.5,138.75,7,3,36,2));H.union(b,H.box(cx-19.5,169.5,7,39,5.25,2))
 for xx in (cx-21,cx+21):
  for yy in (152,169):H.union(b,H.cyl(xx,yy,3,3,6))
 for hx,hy in ((-13.3,-14.7),(13.1,-14.7),(13.3,15),(-13.6,14.7)):
  H.union(b,H.cyl(cx+hx,157+hy,7,2.4,5.4))
 # Two rear lips hold only the clear board edge. The rear wall remains 1.5 mm away.
 for x in (cx-15.25,cx+11.75):
  H.union(b,H.box(x,173.8,7,3.5,2.7,5.4))
  H.union(b,H.box(x,174.9,12.3,3.5,1.6,3.2))
  H.union(b,H.box(x,172.85,14.3,3.5,3.65,1.2))
 # Front horizontal spring arms: root fixed, prescribed release toward -Y.
 for right in (False,True):
  root=cx+16.5 if right else cx-19.5;H.union(b,H.box(root,135.9,7,3,5.9,8.5))
  xa,xb=(cx+18,cx+2) if right else (cx-18,cx-2)
  pts=[(xa,136.35),(xa,137.55),(xb,137.55-release),(xb,136.35-release)]
  H.union(b,H.polygon(pts,14,1.5))
  H.union(b,H.box(cx+1.5 if right else cx-4.5,136.35-release,14.3,3,4.45,1.2))
 return b

def base_features(b,cx,release=0):
 # Fill obsolete pilots; the old carrier was not actually bolted in this candidate.
 for xx in (cx-21,cx+21):
  for yy in (152,169):H.union(b,H.cyl(xx,yy,.8,1.26,2.2))
 # Low open L guides are accessible for filing and do not clamp by interference.
 for right in (False,True):
  xx=cx+21 if right else cx-21
  for rear in (False,True):
   yy=169 if rear else 152
   H.union(b,H.box(xx+3.4 if right else xx-5.4,yy-3.4,2.9,2,6.8,2.8))
   H.union(b,H.box(xx-3.4,yy+3.4 if rear else yy-4.6,2.9,6.8,2 if rear else 1.2,2.8))
  # Cantilever lies along Y, with a broad open underside for support cleanup.
  x=cx+25.3 if right else cx-26.5;sign=1 if right else -1
  H.union(b,H.box(x,173,2.9,1.2,4.2,7.6))
  H.union(b,H.polygon([(x,173),(x+1.2,173),(x+1.2+sign*release,151),(x+sign*release,151)],7,3.5))
  H.union(b,H.box(cx+22.9+sign*release if right else cx-26.5+sign*release,150.5,9.2,3.6,3,1.3))
 return b

def modified_bases(release=0):
 result=[]
 for name in ('AD-R30A14_BASE_L','AD-R30A15_BASE_R'):
  source=occ(name);b=M.copy(source.bRepBodies.item(0));side=name[-1]
  for cx in ((60,) if side=='L' else (180,300)):base_features(b,cx,release)
  result.append((source,side,b))
 return result

def modify():
 for source,side,b in modified_bases():add('BASE_'+side,b);source.isLightBulbOn=False
 for slot,cx in enumerate((60,180,300),1):
  add('DRIVER_CARRIER_S'+str(slot),carrier(slot,cx));occ(f'AD-MP-086_DRIVER_CARRIER_{slot}').isLightBulbOn=False
  source=occ(f'AD-EC-031_ULN2003_PUBLIC_REFERENCE_{slot}');_,c=A.component('AD-R30'+REV+'_DRIVER_S'+str(slot),'MGESTEIRO_PUBLIC_REFERENCE_NOT_AUTHENTICATED_ELEGOO')
  sources=[]
  for o in source.component.allOccurrences:
   # Source component bodies are already stored in assembly coordinates.
   for original in o.bRepBodies:
    body=H.moved(M.copy(original),0,-2,0);n=o.component.name+'_'+original.name
    new=C.writebody(c,n,body,'green' if o.component.name=='SOLID (13)' else 'gray');new.appearance=original.appearance
    sources.append({'source':o.fullPathName,'name':original.name,'volume_mm3':original.volume*1000,'copied_volume_mm3':body.volume*1000})
  assert len(sources)==16,(slot,len(sources));source.isLightBulbOn=False;put('driver-source-S'+str(slot)+'.json',sources)
 put('design.json',{'revision':'R30-'+REV,'parent':PARENT,'driver_reference':'mgesteiro public ULN2003; not authenticated ELEGOO lot','PCB_mm':[31.7,34.5,1.6],'source_module_rigid_shift_mm':[0,-2,0],'support_z_mm':12.4,'board_top_z_mm':14.0001,'rear_lip_underside_z_mm':14.3,'base_snap_release_mm':2,'board_snap_release_mm':1.8,'base_beam_mm':[22,1.2,3.5],'board_beam_length_mm':16,'board_beam_bending_thickness_mm':1.2,'carrier_floor_guide_gap_mm':.4,'front_board_removal':'release then tilt front upward about rear edge, pull forward, lift','removed_proposed_screw_positions':24,'removed_actual_screw_bodies':0,'no_new_separate_fasteners':True,'physical_validation':False,'print_release':False,'whole_objective_complete':False})

def check_static():
 rows=S.visible();new=[r for r in rows if r[0].startswith('AD-R30'+REV+'_')];support=[r for r in new if 'DRIVER_S' not in r[0]]
 hits=[]
 for r in support:hits+=pairs([r],[q for q in rows if q[0]!=r[0] and (q[0]>r[0] or not q[0].startswith('AD-R30'+REV+'_'))])
 # The source module contains preserved within-board contact geometry. Only cross-part pairs apply.
 for r in [r for r in new if 'DRIVER_S' in r[0]]:hits+=pairs([r],[q for q in rows if not q[0].startswith('AD-R30'+REV+'_')])
 put('static-check.json',{'hits':hits,'pass':not hits,'unchanged_within_vendor_module_pairs_not_reclassified':True})
 return not hits

def run(ns,mode):
 global A,C,H,M,CAD,OUT,EV,S,G
 A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'));OUT=CAD/'assemblies/R30-serviceable';EV=OUT/'evidence'/REV;EV.mkdir(parents=True,exist_ok=True)
 old=None
 try:
  put('run-status.json',{'state':'running','mode':mode});ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False);old=A.APP.activeDocument
  rec=json.loads((CAD/'registry/fusion-cloud-map.json').read_text())['files'][PARENT];assert hashlib.sha256((CAD/PARENT).read_bytes()).hexdigest()==rec['sha256']
  df=A.APP.data.findFileById(rec['file_id']);assert df and df.isComplete and df.latestVersion.versionNumber==rec['version']
  assert not (CAD/TARGET).exists(),'Preserve existing native; use new revision'
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/PARENT)))
  C.activate();A.colors();A.REPORT={};_,w=A.component('_'+REV+'_construction');H.WORK=w
  S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M
  G=ns['load']('r30_service');G.H=H
  modify();passed=check_static()
  for c in A.DESIGN.allComponents:
   for sk in c.sketches:sk.isVisible=False
  path=CAD/TARGET if passed else EV/('rejected-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d')
  assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(path)))
  put('output-inventory.json',{'revision':'R30-'+REV,'bodies':G.rows(A.ROOT)})
  (EV/'generator.py').write_bytes(Path(__file__).read_bytes())
  assert A.APP.activeDocument.close(False)
  if old and old.isValid:old.activate()
  put('run-status.json',{'state':'complete' if passed else 'rejected','path':str(path.relative_to(CAD)),'remaining_documents':A.APP.documents.count});A.APP.userInterface.messageBox(REV+' driver build '+('saved' if passed else 'rejected; raw evidence saved')+'. Own document closed.')
 except Exception:
  put('run-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
