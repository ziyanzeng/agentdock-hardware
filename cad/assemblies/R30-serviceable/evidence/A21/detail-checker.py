"""Verify additive base edits and make an unobstructed installed-driver review view."""
from pathlib import Path
import json,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion

def run(ns,mode):
 A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'));F=ns['load']('r30_drivers');out=CAD/'assemblies/R30-serviceable';ev=out/'evidence'/F.REV;pre='AD-R30'+F.REV+'_'
 def put(n,v):(ev/n).write_text(json.dumps(v,indent=2)+'\n')
 old=None
 try:
  ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False);old=A.APP.activeDocument
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/F.TARGET)));C.activate();A.colors()
  def body(n):return next(o for o in A.ROOT.occurrences if o.component.name==n).bRepBodies.item(0)
  diff=[]
  for side,origin in [('L','AD-R30A14_BASE_L'),('R','AD-R30A15_BASE_R')]:
   before=body(origin);after=body(pre+'BASE_'+side)
   added=M.copy(after);removed=M.copy(before)
   assert M.booleanOperation(added,M.copy(before),fusion.BooleanTypes.DifferenceBooleanType)
   assert M.booleanOperation(removed,M.copy(after),fusion.BooleanTypes.DifferenceBooleanType)
   diff.append({'side':side,'added_bounds':H.bounds(added),'added_mm3':added.volume*1000,'removed_mm3':removed.volume*1000,'front_geometry_retained':abs(removed.volume)<1e-7 and H.bounds(added)['min'][1]>135})
  put('base-additions.json',{'bases':diff,'pass':all(r['front_geometry_retained'] for r in diff),'scope':'Original base material retained; added solids confined behind Y135, including filled historical driver pilots.'})
  for o in A.ROOT.occurrences:o.isLightBulbOn=o.isVisible and o.component.name.startswith(pre) and ('S1' in o.component.name or o.component.name.endswith('BASE_L'))
  cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(110,95,130);cam.target=A.point(60,155,10);cam.upVector=core.Vector3D.create(0,0,1);cam.isFitView=False;cam.isSmoothTransition=False;cam.setExtents(8,6);A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/'images'/('R30_'+F.REV+'_driver_installed.png')),1600,1100)
  assert A.APP.activeDocument.close(False)
  if old and old.isValid:old.activate()
  (ev/'detail-checker.py').write_bytes(Path(__file__).read_bytes());put('detail-status.json',{'state':'complete','pass':all(r['front_geometry_retained'] for r in diff),'remaining_documents':A.APP.documents.count});A.APP.userInterface.messageBox(F.REV+' detail checks saved; own document closed.')
 except Exception:
  put('detail-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
