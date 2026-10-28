"""Export rigid print-orientation studies without modifying the assembly archive."""
from pathlib import Path
import hashlib
import json
import traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion


def run(ns):
    A, C, H, M, cad = (ns[k] for k in ('A', 'C', 'H', 'M', 'CAD'))
    out = cad/'assemblies/R30-serviceable/manufacturing/P02-frame-study'
    for folder in ('stl', 'images', 'evidence'):
        (out/folder).mkdir(parents=True, exist_ok=True)
    def put(name, value):
        (out/'evidence'/name).write_text(json.dumps(value, indent=2)+'\n')
    try:
        put('export-status.json', {'state': 'running'})
        ns['load']('cloud_sync').close_launcher(A.APP)
        current = json.loads((cad/'registry/current-design.json').read_text())
        assert current['revision'] == 'R30-A36'
        source = cad/current['assembly_native']
        digest = hashlib.sha256(source.read_bytes()).hexdigest()
        assert digest == current['assembly_sha256']
        mapped = json.loads((cad/'registry/fusion-cloud-map.json').read_text())['files'][current['assembly_native']]
        cloud = A.APP.data.findFileById(mapped['file_id'])
        assert cloud.isComplete and cloud.latestVersion.versionNumber == mapped['version']
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(source)))
        C.activate()
        frame = next(o for o in A.ROOT.occurrences if o.component.name == 'AD-R30A16_FRAME_S1')
        original = M.copy(frame.bRepBodies.item(0))
        source_volume = original.volume*1000
        assert A.APP.activeDocument.close(False)
        A.APP.documents.add(core.DocumentTypes.FusionDesignDocumentType)
        C.activate()
        A.APP.activeDocument.name = 'AgentDock_A36_frame_orientation_scratch'
        A.DESIGN.designType = fusion.DesignTypes.DirectDesignType
        A.DESIGN.unitsManager.distanceDisplayUnits = fusion.DistanceUnits.MillimeterDistanceUnits
        report = {'source': current['assembly_native'], 'source_sha256': digest,
                  'source_component': 'AD-R30A16_FRAME_S1', 'source_volume_mm3': source_volume,
                  'source_modified': False, 'scale': 1, 'physical_validation': False,
                  'generator_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), 'orientations': []}
        for name, angle, axis in [('Z_up', 0, (1,0,0)), ('Z_down', 180, (1,0,0)),
                                  ('Y_up', 90, (1,0,0)), ('Y_down', -90, (1,0,0)),
                                  ('X_up', -90, (0,1,0)), ('X_down', 90, (0,1,0))]:
            q = M.copy(original)
            H.rotated(q, angle, axis)
            bounds = H.bounds(q)
            translation = [-x for x in bounds['min']]
            H.moved(q, *translation)
            body = A.ROOT.bRepBodies.add(q)
            body.name = 'A36_FRAME_'+name
            assert body.isSolid and body.lumps.count == 1
            assert abs(body.volume*1000-source_volume) < .001
            path = out/'stl'/(name+'.stl')
            opt = A.DESIGN.exportManager.createSTLExportOptions(body, str(path))
            opt.unitType = fusion.DistanceUnits.MillimeterDistanceUnits
            opt.meshRefinement = fusion.MeshRefinementSettings.MeshRefinementHigh
            assert A.DESIGN.exportManager.execute(opt)
            cam = A.APP.activeViewport.camera
            cam.viewOrientation = core.ViewOrientations.IsoTopRightViewOrientation
            cam.isFitView = True
            cam.isSmoothTransition = False
            A.APP.activeViewport.camera = cam
            adsk.doEvents()
            A.APP.activeViewport.refresh()
            assert A.APP.activeViewport.saveAsImageFile(str(out/'images'/(name+'.png')), 1400, 1100)
            report['orientations'].append({'name': name, 'rotation_deg': angle, 'rotation_axis': axis,
                                           'translation_after_rotation_mm': translation, 'bounds_mm': H.bounds(body),
                                           'stl_sha256': hashlib.sha256(path.read_bytes()).hexdigest()})
            put('orientations.json', report)
            assert body.deleteMe()
        assert A.APP.activeDocument.close(False)
        assert hashlib.sha256(source.read_bytes()).hexdigest() == digest
        put('export-status.json', {'state': 'complete', 'remaining_documents': A.APP.documents.count,
                                   'source_modified': False, 'orientations': 6})
        A.APP.userInterface.messageBox('Six rigid frame orientations exported. Source unchanged; documents closed.')
    except Exception:
        put('export-status.json', {'state': 'failed', 'error': traceback.format_exc()})
        A.APP.userInterface.messageBox(traceback.format_exc())
