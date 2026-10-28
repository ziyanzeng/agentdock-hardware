"""Fill enclosed, unused attachment holes exposed by the printable-mesh check."""
from pathlib import Path
import json,traceback
import adsk

def run(ns):
 A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'));ev=cad/'assemblies/R30-serviceable/evidence/A43';ev.mkdir(parents=True,exist_ok=True)
 def put(n,v):(ev/n).write_text(json.dumps(v,indent=2)+'\n')
 R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H;sig=ns['load']('r30_shell_check').signature
 target='assemblies/R30-serviceable/native/AgentDock_R30_A43_PrintCleanSupports.f3d'
 try:
  put('build-status.json',{'state':'running'});tx=R.begin_revision(ns,'R30-A43',target);assert 'A42_' in tx['parent']
  before=G.rows(A.ROOT);mesh=R.mesh_inventory(A.ROOT);changed=[];fills=[]
  for i,cx in enumerate((60,180,300),1):
   o=next(o for o in A.ROOT.occurrences if o.component.name==f'AD-R30A34_GUIDE_S{i}');old=o.component.bRepBodies.item(0);b=M.copy(old)
   for x in (cx-20,cx+20):H.union(b,H.cyl(x,32,57.99,1,6.02))
   diff=M.copy(b);H.cut(diff,M.copy(old));bounds=H.bounds(diff)
   assert 37<diff.volume*1000<39,(i,diff.volume*1000)
   assert bounds['min'][2]>57.9 and bounds['max'][2]<64.1 and H.bounds(b)==H.bounds(old)
   assert b.isSolid and b.lumps.count==1;R.replace_body_in_place(old,b);changed.append(o.fullPathName);fills.append({'slot':i,'added_volume_mm3':diff.volume*1000,'bounds':bounds})
  after=G.rows(A.ROOT);assert sig([r for r in before if r['path'] not in changed])==sig([r for r in after if r['path'] not in changed]);assert R.mesh_inventory(A.ROOT)==mesh
  put('geometry-check.json',{'pass':True,'closed_retired_pockets_filled':6,'new_components':0,'external_bounds_unchanged':True,'fills':fills,'physical_validation':False,'reason':'A42 export had two enclosed legacy pilot cavities per support; fill material instead of retaining unused internal features.'})
  put('output-inventory.json',{'revision':'R30-A43','bodies':after,'meshes':mesh});ex=R.finish_revision(ns,tx);put('export.json',ex);assert A.APP.activeDocument.close(False)
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/target)));C.activate();assert sig(after)==sig(G.rows(A.ROOT));R.check_current_only(A.ROOT,[]);assert A.APP.activeDocument.close(False)
  put('reopen.json',{'pass':True,'remaining_documents':A.APP.documents.count});(ev/'executed-builder.py').write_bytes(Path(__file__).read_bytes());put('build-status.json',{'state':'complete','remaining_documents':A.APP.documents.count});A.APP.userInterface.messageBox('A43 saved: six enclosed obsolete holes filled, no new parts or exterior shape changes.')
 except Exception:
  error=traceback.format_exc()
  if A.APP.activeDocument and A.APP.activeDocument.name==Path(target).stem:A.APP.activeDocument.close(False)
  put('build-status.json',{'state':'failed','error':error});A.APP.userInterface.messageBox(error)
