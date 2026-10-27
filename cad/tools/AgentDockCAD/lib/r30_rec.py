"""Native REC reduction-linkage clearance study; preserved A15 parent."""
from pathlib import Path
from datetime import datetime,timezone
import json,math,hashlib,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion
PARENT='assemblies/R30-serviceable/native/AgentDock_R30_A15_FrontMic.f3d'
PX,PY=173.0625,54.6875

def put(n,v):(EV/n).write_text(json.dumps(v,indent=2)+'\n')
def hits(b,rows):
 bb=H.bounds(b);out=[]
 for n,q,bd in rows:
  if S.overlaps(bb,bd):
   v=S.vol(b,q)
   if v>1e-4:out.append({'fixed':n,'mm3':v})
 return out

def probe():
 fixed=S.visible();tests=[]
 def test(n,b):tests.append({'candidate':n,'bounds':H.bounds(b),'hits':hits(b,fixed)})
 for z in (24,26,28):test('rocker_band_z'+str(z),H.capsule((PX,PY),(229,35),8,z,3))
 test('output_post',H.cyl(184.25,50.75,18.65,1.6,8.35))
 test('input_rod',H.cyl(229,35,29,2.5,41))
 test('support_crossbar',H.box(166,58,22,74,6,5))
 test('support_column',H.box(232,56,3,8,8,26))
 test('support_second_column',H.box(208,56,3,8,8,26))
 test('fulcrum_region',H.cyl(PX,PY,23,9,6))
 test('FFC_spare_alternative',H.box(208,25,24,13,23,20))
 put('clearance-study.json',{'parent':PARENT,'tests':tests,'physical_validation':False})
 # A deliberately conservative wrench blank measures the unresolved roof clearance.
 hall=[]
 for slot in (1,2,3):
  dx=(slot-1)*120
  b=H.box(dx+109.5,150.5,111.5,5,10,9)
  H.cut(b,H.box(dx+109.4,152.6,113.1,5.2,7.5,5.8))
  rows=[r for r in fixed if r[0].startswith('AD-R30A14_FRAME_S'+str(slot)+':') or r[0].startswith('AD-R30A14_HALL_KEEPER_S'+str(slot)+':')]
  hall.append({'slot':slot,'scope':'conservative 9 mm wrench head, +Y open jaw, not an exact purchased wrench','hits':hits(b,rows)})
 put('hall-tool-precheck.json',{'checks':hall,'pass':not any(r['hits'] for r in hall)})

def run(ns,mode):
 global A,C,H,M,CAD,S,G,EV
 A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'))
 EV=CAD/'assemblies/R30-serviceable/evidence/A16';EV.mkdir(parents=True,exist_ok=True)
 try:
  put('run-status.json',{'state':'running','mode':mode})
  ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False)
  previous=A.APP.activeDocument
  rec=json.loads((CAD/'registry/fusion-cloud-map.json').read_text())['files'][PARENT]
  assert hashlib.sha256((CAD/PARENT).read_bytes()).hexdigest()==rec['sha256']
  df=A.APP.data.findFileById(rec['file_id']);assert df and df.isComplete and df.latestVersion.versionNumber==rec['version']
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/PARENT)))
  C.activate();A.colors();A.REPORT={};_,work=A.component('_REC_study_only');H.WORK=work
  S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M
  G=ns['load']('r30_service');G.H=H;G.M=M
  if mode=='r29_r30_rec_probe':probe()
  elif mode=='r29_r30_rec_interface_probe':
   rows=[]
   n,b,bb=next(r for r in S.visible() if r[0].startswith('AD-EC-ESWITCH_voice-a_SW4:'))
   for i,f in enumerate(b.faces):
    plane=core.Plane.cast(f.geometry)
    if plane and abs(plane.normal.z)>.9:
     rows.append({'face':i,'z_mm':plane.origin.z*10,'normal':[plane.normal.x,plane.normal.y,plane.normal.z],'bounds':H.bounds(f),'area_mm2':f.area*100})
   put('SW4-horizontal-faces.json',rows)
  else:raise ValueError(mode)
  assert A.APP.activeDocument.close(False)
  if previous and previous.isValid:previous.activate()
  put('run-status.json',{'state':'complete','mode':mode,'remaining_documents':A.APP.documents.count})
  A.APP.userInterface.messageBox('REC native study complete; A15 closed without modification.')
 except Exception:
  put('run-status.json',{'state':'failed','mode':mode,'error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
