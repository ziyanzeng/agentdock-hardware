"""Select a developable ribbon reserve after exact native-solid clearance checks."""
import json
import adsk
import adsk.core as core

def run(ns):
 import traceback
 A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
 out=cad/'assemblies/R31-simple/evidence/A12'
 try:
  C.activate();A.colors();H.WORK=A.ROOT
  assert A.APP.activeDocument.name.startswith('AgentDock_R31_A12_Compact246')
  for o in list(A.ROOT.occurrences):
   if len(o.meshBodies):
    assert 'FFC_REFERENCE' in o.component.name;assert o.deleteMe()
  ok=apply(ns,out)
  G=ns['load']('r30_service');G.H=H
  (out/'output-inventory.json').write_text(json.dumps({'revision':'R31-A12','bodies':G.rows(A.ROOT)},indent=2)+'\n',encoding='utf-8')
  delta=json.loads((out/'design-delta.json').read_text(encoding='utf-8'));delta['FFC_routes_complete']=ok
  (out/'design-delta.json').write_text(json.dumps(delta,indent=2)+'\n',encoding='utf-8')
  assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(out/'compact-working-candidate.f3d')))
  A.APP.userInterface.messageBox('A12 cable review complete: '+str(ok))
 except Exception:A.APP.userInterface.messageBox(traceback.format_exc())

def apply(ns,out):
 A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
 S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
 F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
 routes=json.loads((out/'cable-candidates.json').read_text(encoding='utf-8'))['routes'];fixed=S.visible();results=[];chosen=[]
 def put(n,v):(out/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
 for kind in ('main','mic'):
  accepted=None
  for route in [r for r in routes if r['kind']==kind]:
   hits=[]
   for i,b in enumerate(route['boxes']):
    q=M.createBox(core.OrientedBoundingBox3D.create(A.point(*b['center']),core.Vector3D.create(*b['d']),core.Vector3D.create(*b['w']),*[v/10 for v in b['size']]))
    rest=fixed
    if b['s_range'][0]<2:rest=[r for r in rest if not r[0].startswith('AD-EC-FFC_MAIN_J13_' if kind=='main' else 'AD-R31_VOICE_A_R31:1/')]
    if b['s_range'][1]>route['length']-2:rest=[r for r in rest if not r[0].startswith('AD-R31_VOICE_A_R31:1/' if kind=='main' else 'AD-R30A15_MIC_ELECTRONICS:1/')]
    hits.extend(F.pairs([(route['id']+':'+str(i),q,H.bounds(q))],rest))
    if i%100==0:
     put('cable-native-status.json',{'state':'running','route':route['id'],'patch':i,'count':len(route['boxes'])});adsk.doEvents()
    if len(hits)>20:break
   results.append({'id':route['id'],'clear':not hits,'hits':hits,'checked_patches':i+1,'patch_count':len(route['boxes'])})
   put('cable-native-clearance.json',{'routes':results,'physical_validation':False})
   if not hits:accepted=route;break
  if accepted:
   o,c=A.component('AD-R31_A12_'+kind.upper()+'_FFC_REFERENCE','NONPRINTABLE_ROUTED_CABLE_REFERENCE_NOT_PHYSICAL_VALIDATION')
   mesh=accepted['mesh'];b=c.meshBodies.addByTriangleMeshData([v/10 for p in mesh['vertices_mm'] for v in p],[i for t in mesh['triangles'] for i in t],[],[]);b.appearance=A.COLORS['orange']
   chosen.append({k:v for k,v in accepted.items() if k not in ('boxes','mesh','coarse_bbox_hit_paths')})
 put('selected-cables.json',{'routes':chosen,'complete':len(chosen)==2,'connector_engagement_not_tested':True,'physical_validation':False})
 put('cable-native-status.json',{'state':'complete','clear_routes':[r['id'] for r in chosen]})
 return len(chosen)==2
