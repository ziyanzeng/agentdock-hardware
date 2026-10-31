"""Preserve the owner's review and read mounting envelopes before the print repair."""
import json,traceback,hashlib
import adsk.core as core

def run(ns):
 A,C,H,cad=(ns[k] for k in ('A','C','H','CAD'));out=cad/'assemblies/R31-simple/evidence/A20';out.mkdir(parents=True,exist_ok=True)
 try:
  C.activate();doc=A.APP.activeDocument;assert doc.name.startswith('AgentDock_R31_A19_')
  backup=cad.parent/'.local/A20-user-review-preserved.f3d';assert not backup.exists();assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(backup)))
  G=ns['load']('r30_service');G.H=H;sig=ns['load']('r30_shell_check').signature
  state=[(o,o.isLightBulbOn) for o in A.ROOT.allOccurrences];bs=[(b,b.isLightBulbOn) for o in A.ROOT.allOccurrences for b in o.bRepBodies]
  for o,_ in state:o.isLightBulbOn=True
  for b,_ in bs:b.isLightBulbOn=True
  actual=G.rows(A.ROOT);expected=json.loads((out.parent/'A19/output-inventory.json').read_text(encoding="utf-8"))['bodies'];em={(r['path'],r['name']):r for r in expected};am={(r['path'],r['name']):r for r in actual};differences=[dict(key=k,expected=em.get(k),actual=am.get(k)) for k in sorted(em.keys()|am.keys()) if k not in em or k not in am or sig([em[k]])!=sig([am[k]])]
  selected=[r for r in actual if any(v in r['path'] for v in ('READER_','RC522_','HALL','NFC_GUIDE')) and any(v in r['path'] for v in ('S1','SLOT1','HALL1','GUIDE_1','RC522_1','SHELF_1'))]
  result=dict(document=doc.name,backup=str(backup),backup_sha256=hashlib.sha256(backup.read_bytes()).hexdigest(),differences=differences,rows=selected)
  (out/'probe.json').write_text(json.dumps(result,indent=2)+'\n')
  for b,on in bs:b.isLightBulbOn=on
  for o,on in state:o.isLightBulbOn=on
  A.APP.userInterface.messageBox('A20 review preserved; mounting datums captured. Differences: '+str(len(differences)))
 except Exception:
  (out/'probe-error.txt').write_text(traceback.format_exc());A.APP.userInterface.messageBox(traceback.format_exc())


def transforms(ns):
 A,C,cad=(ns[k] for k in ('A','C','CAD'));out=cad/'assemblies/R31-simple/evidence/A20'
 try:
  ns['load']('cloud_sync').close_launcher(A.APP)
  target=cad/'assemblies/R31-simple/native/AgentDock_R31_A20_Plate02_ServiceableMounts.f3d'
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(target)))
  C.activate();parts=json.loads((out/'parts.json').read_text(encoding='utf-8'))
  names={o.fullPathName:o for o in A.ROOT.occurrences}
  for p in parts['parts']:
   if not p.get('assembly_code','').startswith(('H-','L-','N-','P-')):continue
   t=names[p['path']].transform2.copy();assert t.invert();p['assembly_to_source_cm']=list(t.asArray())
  (out/'parts.json').write_text(json.dumps(parts,indent=2)+'\n',encoding='utf-8');assert A.APP.activeDocument.close(False)
  A.APP.userInterface.messageBox('A20 source-coordinate transforms recorded; native unchanged.')
 except Exception:A.APP.userInterface.messageBox(traceback.format_exc())
