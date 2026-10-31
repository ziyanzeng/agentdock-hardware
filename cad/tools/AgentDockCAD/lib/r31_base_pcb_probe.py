"""Preserve the owner's open review, copy A14, and inspect real PCB mounting bores."""
from datetime import datetime, timezone
import hashlib, json, traceback
import adsk
import adsk.core as core
TARGET='assemblies/R31-simple/native/AgentDock_R31_A15_BaseMountedNFC_ScrewPCBs.f3d'
def run(ns):
 A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
 out=cad/'assemblies/R31-simple/evidence/A15';out.mkdir(parents=True,exist_ok=True)
 def put(n,d):(out/n).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
 try:
  R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H
  sig=ns['load']('r30_shell_check').signature
  ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False)
  if A.APP.documents.count:
   C.activate();doc=A.APP.activeDocument
   assert doc.name.startswith('AgentDock_R31_A14_QuickRelease_RecessedUSB'),doc.name
   dest=cad.parent/'.local/A15-user-review-preserved';dest.mkdir(parents=True,exist_ok=True)
   path=dest/('A14-review-'+datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')+'.f3d')
   assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(path)))
   actual=[dict(path=o.fullPathName,name=b.name,bounds=H.bounds(b),volume_mm3=b.volume*1000,solid=b.isSolid,lumps=b.lumps.count) for o in A.ROOT.allOccurrences for b in o.bRepBodies]
   expected=json.loads((cad/'assemblies/R31-simple/evidence/A14/output-inventory.json').read_text())['bodies']
   same=sig(actual)==sig(expected);put('user-review-preserved.json',dict(path=str(path.relative_to(cad.parent)),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),geometry_equal=same))
   assert same,'Review geometry differs; preserve and reconcile before proceeding'
   assert doc.close(False)
  tx=R.begin_revision(ns,'R31-A15',TARGET);put('transaction.json',tx);H.WORK=A.ROOT
  boards=[]
  for o in A.ROOT.allOccurrences:
   if not any(k in o.component.name for k in ('READER_PCB','HALL','DRIVER_S','MIC_ELECTRONICS','probe')):continue
   for b in o.bRepBodies:
    bb=H.bounds(b);size=[bb['max'][i]-bb['min'][i] for i in range(3)]
    if not (1.4<=min(size)<=1.8 and sorted(size)[1]>=10):continue
    cylinders=[]
    for f in b.faces:
     c=core.Cylinder.cast(f.geometry)
     if c:cylinders.append(dict(origin_mm=[v*10 for v in (c.origin.x,c.origin.y,c.origin.z)],axis=[c.axis.x,c.axis.y,c.axis.z],radius_mm=c.radius*10,face_bounds=H.bounds(f)))
    boards.append(dict(path=o.fullPathName,name=b.name,bounds=bb,cylinders=cylinders))
  put('pcb-holes.json',dict(boards=boards))
  put('probe-status.json',dict(state='complete',board_count=len(boards)))
  A.APP.userInterface.messageBox('A15 working copy opened. PCB mounting bore inspection saved.')
 except Exception:
  put('probe-status.json',dict(state='failed',error=traceback.format_exc()));A.APP.userInterface.messageBox(traceback.format_exc())
