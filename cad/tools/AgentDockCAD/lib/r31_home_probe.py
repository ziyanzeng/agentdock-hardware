"""Read the current leaf, catch and magnetic indexing geometry before changing phase."""
import json,traceback
import adsk.core as core

def run(ns):
 A,C,H,cad=(ns[k] for k in ('A','C','H','CAD'));out=cad/'assemblies/R31-simple/evidence/A19'
 try:
  C.activate();assert A.APP.activeDocument.name.startswith('AgentDock_R31_A18_')
  G=ns['load']('r30_service');G.H=H;R=ns['load']('revision_copy');sig=ns['load']('r30_shell_check').signature
  expected=json.loads((cad/'assemblies/R31-simple/evidence/A18/output-inventory.json').read_text())['bodies']
  assert sig(G.rows(A.ROOT))==sig(expected),'Preserve user geometry changes first'
  rows=[]
  for o in A.ROOT.occurrences:
   n=o.component.name
   if not (('flap_24_' in n and '_S1_' in n) or n in ('AD-R31_FLIP_TOP_BEAM_1','AD-R26_INDEX_HUB_S1','AD-R25_9098_S1','AD-R19_DRUM_L_S1')):continue
   for b in o.bRepBodies:
    faces=[]
    for f in b.faces:
     p=core.Plane.cast(f.geometry);cy=core.Cylinder.cast(f.geometry)
     faces.append(dict(area_mm2=f.area*100,bounds=H.bounds(f),normal=list(p.normal.asArray()) if p else None,origin_mm=[x*10 for x in cy.origin.asArray()] if cy else None,radius_mm=cy.radius*10 if cy else None))
    rows.append(dict(path=o.fullPathName,body=b.name,bounds=H.bounds(b),vertices_mm=[[x*10 for x in v.geometry.asArray()] for v in b.vertices],faces=faces,center_mass_mm=[x*10 for x in b.physicalProperties.centerOfMass.asArray()]))
  (out/'home-probe.json').write_text(json.dumps(dict(document=A.APP.activeDocument.name,modified=A.APP.activeDocument.isModified,geometry_matches_A18=True,rows=rows),indent=2)+'\n')
  A.APP.userInterface.messageBox('A19 home datums captured; A18 geometry unchanged.')
 except Exception:
  (out/'probe-error.txt').write_text(traceback.format_exc());A.APP.userInterface.messageBox(traceback.format_exc())
