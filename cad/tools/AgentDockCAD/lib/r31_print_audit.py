"""Export every current printable body for orientation review without changing A06."""
from pathlib import Path
from collections import Counter
import hashlib
import json
import traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion


def run(ns):
    A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
    out=cad/'assemblies/R31-simple/manufacturing/A06-orientation-review'
    for folder in ('source-stl','evidence'):(out/folder).mkdir(parents=True,exist_ok=True)
    def put(name,data):(out/'evidence'/name).write_text(json.dumps(data,indent=2)+'\n')
    doc=None
    try:
        put('export-status.json',{'state':'running','stage':'open_current'})
        ns['load']('cloud_sync').close_launcher(A.APP,require_empty=True)
        assert A.APP.documents.count==0,'Preserve any open design before running the print audit'
        current=json.loads((cad/'registry/current-design.json').read_text())
        assert current['revision']=='R31-A06'
        source=cad/current['assembly_native'];digest=hashlib.sha256(source.read_bytes()).hexdigest()
        assert digest==current['assembly_sha256']
        mapping=json.loads((cad/'registry/fusion-cloud-map.json').read_text())['files'][current['assembly_native']]
        cloud=A.APP.data.findFileById(mapping['file_id'])
        assert cloud.isComplete and cloud.latestVersion.versionNumber==mapping['version']
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(source)))
        C.activate();doc=A.APP.activeDocument
        ns['load']('revision_copy').check_current_only(A.ROOT,[])
        old=json.loads((cad/'assemblies/R31-simple/evidence/part-review.json').read_text())
        printed={(r['path'],r['name']):r for r in old['bodies'] if r['classification']=='printed_candidate'}
        members=json.loads((cad/'assemblies/R31-simple/evidence/A06/printed-members.json').read_text())
        current_names={r['name'] if r['name'].startswith('AD-') else 'AD-R31_'+r['name'] for r in members}
        copies=[];rows=[]
        for o in A.ROOT.allOccurrences:
            if not o.isVisible:continue
            for b in o.bRepBodies:
                if not b.isVisible:continue
                key=(o.fullPathName,b.name)
                root=o.fullPathName.split('+')[0].split(':')[0]
                if key not in printed and root not in current_names:continue
                q=M.copy(b);assert q.isSolid and q.lumps.count==1
                planes=[];surfaces=Counter()
                for face in q.faces:
                    surfaces[face.geometry.objectType]+=1
                    plane=core.Plane.cast(face.geometry)
                    if plane:
                        sign=-1 if face.isParamReversed else 1;n=plane.normal
                        planes.append({'area_mm2':face.area*100,'normal':[sign*n.x,sign*n.y,sign*n.z]})
                rec={'id':f'R31-P{len(rows)+1:03d}','path':key[0],'name':key[1],
                     'changed':root in current_names,'old_family':printed.get(key,{}).get('family'),
                     'source_bounds_mm':H.bounds(q),'volume_mm3':q.volume*1000,
                     'faces':q.faces.count,'surfaces':dict(surfaces),'planes':planes}
                copies.append(q);rows.append(rec)
        assert len(rows)==143,len(rows)
        assert sum(x['changed'] for x in rows)==56
        assert doc.close(False);doc=None
        A.APP.documents.add(core.DocumentTypes.FusionDesignDocumentType);C.activate();doc=A.APP.activeDocument
        doc.name='AgentDock_A06_print_audit_scratch'
        A.DESIGN.designType=fusion.DesignTypes.DirectDesignType
        A.DESIGN.unitsManager.distanceDisplayUnits=fusion.DistanceUnits.MillimeterDistanceUnits
        for q,row in zip(copies,rows):
            shift=[-x for x in H.bounds(q)['min']];H.moved(q,*shift)
            b=A.ROOT.bRepBodies.add(q);b.name=row['id']
            path=out/'source-stl'/(row['id']+'.stl')
            opt=A.DESIGN.exportManager.createSTLExportOptions(b,str(path))
            opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits
            opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh
            assert A.DESIGN.exportManager.execute(opt)
            row.update({'source_translation_mm':shift,'mesh_bounds_mm':H.bounds(b),'stl':str(path.relative_to(out)),
                        'stl_sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
            assert b.deleteMe()
            put('export-status.json',{'state':'running','stage':'export','completed':int(row['id'][-3:]),'total':len(rows)})
            adsk.doEvents()
        assert doc.close(False);doc=None
        assert hashlib.sha256(source.read_bytes()).hexdigest()==digest
        put('native-bodies.json',{'source':current['assembly_native'],'source_sha256':digest,
            'bodies':rows,'source_unchanged':True,'physical_validation':False,'print_release':False})
        (out/'evidence/executed-exporter.py').write_bytes(Path(__file__).read_bytes())
        put('export-status.json',{'state':'complete','body_count':len(rows),'changed_body_count':56,
            'source_unchanged':True,'remaining_documents':A.APP.documents.count})
        A.APP.userInterface.messageBox('A06: 143 printable bodies exported for orientation review; source unchanged, documents closed.')
    except Exception:
        put('export-status.json',{'state':'failed','error':traceback.format_exc()})
        if doc:doc.close(False)
        A.APP.userInterface.messageBox(traceback.format_exc())
