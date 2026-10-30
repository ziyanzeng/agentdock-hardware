"""Read the actual moving-part interfaces before compacting the assembly."""
from pathlib import Path
import json,traceback
import adsk.core as core
import adsk.fusion as fusion

def run(ns):
 A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
 out=cad/'assemblies/R31-simple/evidence/A12';out.mkdir(parents=True,exist_ok=True)
 def put(n,v):(out/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
 try:
  ns['load']('cloud_sync').close_launcher(A.APP,require_empty=True)
  tx=ns['load']('revision_copy').begin_revision(ns,'R31-A12-PROBE','assemblies/R31-simple/evidence/A12/probe-only.f3d')
  rows=[]
  for o in A.ROOT.allOccurrences:
   if not any(t in o.fullPathName for t in ('flap_24_10','GEAR_MOTOR_S1','GEAR_DRUM_S1','GEAR_IDLER_S1','DRUM_L_S1','FLIP_LEFT_PLATE_1','28BYJ-48-stepper')):continue
   if 'SLOT2' in o.fullPathName or 'SLOT3' in o.fullPathName:continue
   for b in o.bRepBodies:
    faces=[]
    for f in b.faces:
     g=f.geometry
     if isinstance(g,core.Cylinder):faces.append({'kind':'cylinder','radius_mm':g.radius*10,'origin_mm':[v*10 for v in (g.origin.x,g.origin.y,g.origin.z)],'axis':[g.axis.x,g.axis.y,g.axis.z]})
     elif isinstance(g,core.Plane) and f.area>2:faces.append({'kind':'plane','area_mm2':f.area*100,'normal':[g.normal.x,g.normal.y,g.normal.z],'reversed':f.isParamReversed})
    rows.append({'path':o.fullPathName,'name':b.name,'bounds':H.bounds(b),'matrix':list(o.transform2.asArray()),'faces':faces})
  q=H.box(0,0,0,10,10,10);mat=core.Matrix3D.create();mat.setCell(0,0,.7)
  try:scaled=M.transform(q,mat);scale={'return':scaled,'bounds':H.bounds(q),'volume_mm3':q.volume*1000}
  except Exception as e:scale={'error':str(e)}
  put('interfaces.json',{'input':tx,'temporary_nonuniform_scale':scale,'parts':rows})
  assert A.APP.activeDocument.close(False);put('probe-status.json',{'state':'complete'})
  A.APP.userInterface.messageBox('Compact interface probe complete. No saved design changed.')
 except Exception:
  put('probe-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
