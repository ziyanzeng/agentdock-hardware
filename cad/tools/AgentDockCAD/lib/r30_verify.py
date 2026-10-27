"""Reopen the saved candidate and compare geometry before rendering review views."""
from pathlib import Path
import hashlib
import json
import traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion


def run(ns, mode):
    A, C, H = ns['A'], ns['C'], ns['H']
    out = ns['CAD'] / 'assemblies/R30-serviceable'
    status = out / 'evidence/reopen-status.json'
    status.write_text(json.dumps({'state':'running'}))
    try:
        if A.APP.documents.count == 1:
            doc = A.APP.documents.item(0)
            d = fusion.Design.cast(doc.products.itemByProductType('DesignProductType'))
            if d and not doc.isModified and not doc.isSaved and not d.rootComponent.occurrences.count and not d.rootComponent.bRepBodies.count and not d.rootComponent.sketches.count:
                doc.close(False)
        assert A.APP.documents.count == 0, 'Preserve open designs before verification'
        src = out / 'native/AgentDock_R30_A04_CoverStudy.f3d'
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(src)))
        C.activate()
        helper = ns['load']('r30_service');helper.H = H
        got = helper.rows(A.ROOT)
        old = json.loads((out/'evidence/output-inventory.json').read_text())['bodies']
        def key(r):
            return (r['path'],r['name'],tuple(round(v,5) for v in r['bounds']['min']+r['bounds']['max']),round(r['volume_mm3'],4),r['lumps'],r['solid'])
        a,b=sorted(map(key,old)),sorted(map(key,got))
        result={'native_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'before_body_count':len(old),'reopened_body_count':len(got),
                'bounds_volume_topology_summary_equal':a==b,'exact_topological_equivalence_proven':False,'physical_validation':False}
        assert a==b, 'Reopened candidate differs from saved inventory'
        def photo(path,orient):
            A.APP.userInterface.activeSelections.clear()
            cam=A.APP.activeViewport.camera
            cam.cameraType=core.CameraTypes.OrthographicCameraType
            cam.isSmoothTransition=False;cam.viewOrientation=orient;cam.isFitView=True
            A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh()
            cam=A.APP.activeViewport.camera
            ok,width,height=cam.getExtents();assert ok
            assert cam.setExtents(width*1.22,height*1.22)
            cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam
            adsk.doEvents();A.APP.activeViewport.refresh()
            assert A.APP.activeViewport.saveAsImageFile(str(path),1600,1100)
        for label,orient in [('cover_study',core.ViewOrientations.IsoTopRightViewOrientation),('top',core.ViewOrientations.TopViewOrientation),('front',core.ViewOrientations.FrontViewOrientation),('side',core.ViewOrientations.RightViewOrientation)]:
            photo(out/f'images/R30_A04_{label}.png',orient)
        state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
        for o,on in state:
            if o.component.name.startswith(('AD-R30_FRONT_','AD-R30_REAR_','AD-R30_BASE_')):o.isLightBulbOn=False
        photo(out/'images/R30_A04_internal_mounts.png',core.ViewOrientations.IsoTopRightViewOrientation)
        for o,on in state:o.isLightBulbOn=on
        assert A.APP.activeDocument.close(False)
        result['remaining_documents']=A.APP.documents.count
        (out/'evidence/reopen-qa.json').write_text(json.dumps(result,indent=2)+'\n')
        status.write_text(json.dumps({'state':'complete'},indent=2)+'\n')
        A.APP.userInterface.messageBox('R30 A04 saved native reopened and checked; review views saved; document closed.')
    except Exception:
        status.write_text(json.dumps({'state':'failed','error':traceback.format_exc()},indent=2)+'\n')
        A.APP.userInterface.messageBox(traceback.format_exc())
