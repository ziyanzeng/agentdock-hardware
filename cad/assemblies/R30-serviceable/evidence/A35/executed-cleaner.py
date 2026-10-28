"""Preserve external version history; remove superseded geometry from a copied design."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,time,traceback,zipfile
import adsk,adsk.core as core,adsk.fusion as fusion
PARENT='assemblies/R30-serviceable/native/AgentDock_R30_A34_BoardService.f3d'
TARGET='assemblies/R30-serviceable/native/AgentDock_R30_A35_Clean.f3d'

def run(ns,mode):
 A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'));ev=CAD/'assemblies/R30-serviceable/evidence/A35';ev.mkdir(parents=True,exist_ok=True)
 def put(n,v):(ev/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
 try:
  put('operation-status.json',{'state':'running','mode':mode});ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False)
  if mode.endswith('_probe'):
   saved=[];folder=CAD/'archive/review-session-2026-10-27';folder.mkdir(exist_ok=True)
   while A.APP.documents.count:
    doc=A.APP.activeDocument;d=fusion.Design.cast(doc.products.itemByProductType('DesignProductType'));assert d,'Non-design document requires separate handling'
    stamp=datetime.now(timezone.utc).strftime('%H%M%S');p=folder/('before-cleanup-'+stamp+'.f3d');assert not p.exists()
    oldname=doc.name;modified=doc.isModified
    assert d.exportManager.execute(d.exportManager.createFusionArchiveExportOptions(str(p)));assert p.stat().st_size>0
    with zipfile.ZipFile(p) as z:assert z.testzip() is None
    saved.append({'document':oldname,'was_modified':modified,'path':str(p.relative_to(CAD)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size});put('saved-session.json',{'saved':saved})
    assert doc.close(False)
  assert A.APP.documents.count==0,'Only the requested working document should be open'
  rec=json.loads((CAD/'registry/fusion-cloud-map.json').read_text())['files'][PARENT];assert hashlib.sha256((CAD/PARENT).read_bytes()).hexdigest()==rec['sha256'];df=A.APP.data.findFileById(rec['file_id']);assert df.isComplete and df.latestVersion.versionNumber==rec['version']
  start=time.monotonic();assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/PARENT)));C.activate();opened=time.monotonic()-start
  G=ns['load']('r30_service');G.H=H;rows=G.rows(A.ROOT)
  inventory={'source':PARENT,'bytes':(CAD/PARENT).stat().st_size,'import_seconds':opened,'design_type':str(A.DESIGN.designType),'root_occurrences':[],'all_occurrences':A.ROOT.allOccurrences.count,'components':A.DESIGN.allComponents.count,'visible_bodies':len(rows),'root_bodies':A.ROOT.bRepBodies.count}
  for o in A.ROOT.occurrences:
   inventory['root_occurrences'].append({'name':o.component.name,'visible':o.isVisible,'light_on':o.isLightBulbOn,'bodies':o.component.bRepBodies.count,'child_occurrences':o.component.occurrences.count,'sketches':o.component.sketches.count,'features':o.component.features.count})
  put('source-inventory.json',inventory);put('visible-before.json',{'bodies':rows})
  if mode.endswith('_probe'):
   assert A.APP.activeDocument.close(False);put('operation-status.json',{'state':'complete','mode':mode,'remaining_documents':A.APP.documents.count});A.APP.userInterface.messageBox('A35 source inventory saved; all documents preserved and closed.');return
  assert mode.endswith('_clean')
  assert A.DESIGN.designType==fusion.DesignTypes.DirectDesignType
  keep={'AD-R30A15_FFC_CORRIDOR_REFERENCE'}
  # The only hidden object retained is the current microphone routing reserve.
  keep_rows=[]
  for o in A.ROOT.occurrences:
   if o.component.name in keep:
    keep_rows.extend({'name':b.name,'bounds':H.bounds(b),'volume_mm3':b.volume*1000} for b in o.bRepBodies)
  deleted=[]
  while True:
   targets=[o for o in A.ROOT.allOccurrences if not o.isVisible and not any(k in o.fullPathName for k in keep)]
   if not targets:break
   o=min(targets,key=lambda x:x.fullPathName.count('+'));name=o.fullPathName
   deleted.append({'path':name,'reason':'superseded_or_unfitted_hidden_occurrence','direct_bodies':o.component.bRepBodies.count});assert o.deleteMe(),name
   if len(deleted)%25==0:put('cleanup-progress.json',{'removed_occurrences':len(deleted)});adsk.doEvents()
  for o in list(A.ROOT.occurrences):
   if o.component.bRepBodies.count==0 and o.component.occurrences.count==0 and o.component.sketches.count==0:
    name=o.fullPathName;deleted.append({'path':name,'reason':'empty_import_or_construction_container'});assert o.deleteMe()
  # Preserve current component features/sketches; remove no visible hardware or package detail.
  after=G.rows(A.ROOT);sig=ns['load']('r30_shell_check').signature
  put('removed-occurrences.json',{'removed':deleted,'kept_hidden_reference':sorted(keep)})
  equal=sig(rows)==sig(after);put('geometry-check.json',{'pass':equal,'before_count':len(rows),'after_count':len(after),'comparison':'visible name/path/bounds/volume/solid/lumps','topological_equivalence_proven':False});assert equal,'Active assembly changed during cleanup'
  after_refs=[]
  for o in A.ROOT.occurrences:
   if o.component.name in keep:after_refs.extend({'name':b.name,'bounds':H.bounds(b),'volume_mm3':b.volume*1000} for b in o.bRepBodies)
  assert keep_rows==after_refs
  A.ROOT.attributes.add('AgentDock','revision','R30-A35');A.ROOT.attributes.add('AgentDock','history_policy','CURRENT_GEOMETRY_ONLY_EXTERNAL_REVISION_ARCHIVES')
  path=CAD/TARGET;assert not path.exists();assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(path)))
  put('output-inventory.json',{'revision':'R30-A35','bodies':after})
  counts={'root_occurrences':A.ROOT.occurrences.count,'all_occurrences':A.ROOT.allOccurrences.count,'components':A.DESIGN.allComponents.count,'visible_bodies':len(after),'hidden_references':sorted(keep),'removed_occurrences':len(deleted),'before_bytes':(CAD/PARENT).stat().st_size,'after_bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'parent':PARENT,'current_geometry_equal':equal,'physical_validation':False}
  assert A.APP.activeDocument.close(False)
  start=time.monotonic();assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(path)));C.activate();counts['clean_import_seconds']=time.monotonic()-start
  reopened=G.rows(A.ROOT);assert sig(reopened)==sig(after);counts['local_reopen_equal']=True
  counts['remaining_hidden_occurrences']=[o.fullPathName for o in A.ROOT.allOccurrences if not o.isVisible];assert all(any(k in n for k in keep) for n in counts['remaining_hidden_occurrences'])
  assert A.APP.activeDocument.close(False);put('cleanup-result.json',counts);(ev/'executed-cleaner.py').write_bytes(Path(__file__).read_bytes());put('operation-status.json',{'state':'complete','mode':mode,'pass':True,'remaining_documents':A.APP.documents.count});A.APP.userInterface.messageBox('A35 clean copy saved and reopened. Current geometry unchanged; all working documents closed.')
 except Exception:
  put('operation-status.json',{'state':'failed','mode':mode,'error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
