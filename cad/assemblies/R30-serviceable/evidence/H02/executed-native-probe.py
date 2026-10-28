"""Check finite-radius, developable ribbon reserves against the current native."""
from pathlib import Path
import hashlib
import json
import traceback
import adsk
import adsk.core as core


def run(ns, selected=False):
    A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
    out=cad/'assemblies/R30-serviceable/evidence/H02'
    def put(name,value):
        (out/(('selected-' if selected else '')+name)).write_text(json.dumps(value,indent=2)+'\n')
    doc=None
    try:
        data=json.loads((out/('mic-selected-family.json' if selected else 'mic-candidates.json')).read_text())
        current=json.loads((cad/'registry/current-design.json').read_text())
        assert current['assembly_native']==data['source']
        source=cad/data['source']
        assert hashlib.sha256(source.read_bytes()).hexdigest()==data['source_sha256']==current['assembly_sha256']
        ns['load']('cloud_sync').close_launcher(A.APP)
        record=json.loads((cad/'registry/fusion-cloud-map.json').read_text())['files'][data['source']]
        cloud=A.APP.data.findFileById(record['file_id'])
        assert cloud.isComplete and cloud.latestVersion.versionNumber==record['version']
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(source)))
        doc=A.APP.activeDocument;C.activate()
        S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
        fixed=[r for r in S.visible() if not r[0].startswith(('AD-EC-FFC_VOICE_J9_','AD-R30A15_MIC_ELECTRONICS:1/029_FH12-'))]
        results=[]
        for route in data['candidates']:
            hits={}
            for i,b in enumerate(route['boxes']):
                q=M.createBox(core.OrientedBoundingBox3D.create(A.point(*b['center']),core.Vector3D.create(*b['d']),core.Vector3D.create(*b['w']),*[v/10 for v in b['size']]))
                bb=H.bounds(q)
                for name,body,bound in fixed:
                    if not S.overlaps(bb,bound):continue
                    volume=S.vol(q,body)
                    if volume>1e-5:
                        entry=hits.setdefault(name,{'body':name,'box_intersections':0,'sum_overlap_mm3_not_union_volume':0.,'s_min':b['s_range'][0],'s_max':b['s_range'][1]})
                        entry['box_intersections']+=1;entry['sum_overlap_mm3_not_union_volume']+=volume
                        entry['s_min']=min(entry['s_min'],b['s_range'][0]);entry['s_max']=max(entry['s_max'],b['s_range'][1])
                if i%40==0:
                    put('native-status.json',{'state':'running','route':route['id'],'box':i,'of':len(route['boxes'])})
                    adsk.doEvents()
            results.append({'id':route['id'],'developed_external_length_mm':route['length'],'box_count':len(route['boxes']),'clear':not hits,'hits':list(hits.values())})
            put('native-clearance.json',{'source':data['source'],'sha256':data['source_sha256'],'routes':results,'complete':False,'physical_validation':False})
        ns['load']('revision_copy').check_current_only(A.ROOT,current['allowed_hidden_references'])
        assert doc.close(False);doc=None
        put('native-clearance.json',{'source':data['source'],'sha256':data['source_sha256'],'routes':results,'complete':True,'physical_validation':False,'claim':'Inflated patch-box/native-solid intersections. A hit can be a conservative envelope hit, not necessarily sheet contact. No hit establishes nominal reserve clearance only.'})
        put('native-status.json',{'state':'complete','remaining_documents':A.APP.documents.count})
        (out/'executed-native-probe.py').write_bytes(Path(__file__).read_bytes())
        A.APP.userInterface.messageBox('H02 developed ribbon clearance study complete; source unchanged and scratch closed.')
    except Exception:
        put('native-status.json',{'state':'failed','error':traceback.format_exc()})
        if doc and doc.isValid:doc.close(False)
        A.APP.userInterface.messageBox(traceback.format_exc())
