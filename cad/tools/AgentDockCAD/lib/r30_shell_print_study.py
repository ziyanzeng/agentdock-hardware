"""Export the six current shell parts at true scale for manufacturing assessment."""
from pathlib import Path
import hashlib
import json
import traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion


def run(ns, diagonal=False):
    A, C, H, M, cad = (ns[k] for k in ('A', 'C', 'H', 'M', 'CAD'))
    out = cad / 'assemblies/R30-serviceable/manufacturing' / ('P03-shell-diagonal' if diagonal else 'P03-shell-study')
    for folder in ('stl', 'images', 'evidence'):
        (out / folder).mkdir(parents=True, exist_ok=True)
    def put(name, value):
        (out / 'evidence' / name).write_text(json.dumps(value, indent=2) + '\n')
    scratch = None
    try:
        assert not (out / 'evidence/orientations.json').exists(), 'Preserve the previous study'
        if A.APP.activeDocument and A.APP.activeDocument.name == 'AgentDock_A37_shell_orientation_scratch':
            C.activate()
            assert A.ROOT.bRepBodies.count == 1 and A.ROOT.bRepBodies.item(0).name == 'REAR_L_Z_down'
            failed = A.ROOT.bRepBodies.item(0)
            opt = A.DESIGN.exportManager.createSTLExportOptions(failed, str(out / 'evidence/attempt01-rear-left.stl'))
            opt.unitType = fusion.DistanceUnits.MillimeterDistanceUnits
            assert A.DESIGN.exportManager.execute(opt)
            put('attempt01-scratch.json', {'body': failed.name, 'volume_mm3': failed.volume * 1000,
                                          'bounds_mm': H.bounds(failed), 'user_edits': False})
            assert A.APP.activeDocument.close(False)
        put('export-status.json', {'state': 'running'})
        ns['load']('cloud_sync').close_launcher(A.APP)
        current = json.loads((cad / 'registry/current-design.json').read_text(encoding='utf-8'))
        assert current['revision'] == 'R30-A37'
        source = cad / current['assembly_native']
        digest = hashlib.sha256(source.read_bytes()).hexdigest()
        assert digest == current['assembly_sha256']
        mapped = json.loads((cad / 'registry/fusion-cloud-map.json').read_text(encoding='utf-8'))['files'][current['assembly_native']]
        cloud = A.APP.data.findFileById(mapped['file_id'])
        assert cloud.isComplete and cloud.latestVersion.versionNumber == mapped['version']
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(source)))
        C.activate()
        ns['load']('revision_copy').check_current_only(A.ROOT, current['allowed_hidden_references'])
        parts = []
        for code, component in [('BASE_L', 'AD-R30A34_BASE_L'), ('BASE_R', 'AD-R30A34_BASE_R'),
                                ('FRONT_L', 'AD-R30A14_FRONT_L'), ('FRONT_R', 'AD-R30A29_FRONT_R'),
                                ('REAR_L', 'AD-R30A14_REAR_L'), ('REAR_R', 'AD-R30A14_REAR_R')]:
            if diagonal and code != 'REAR_R':
                continue
            occurrence = next(o for o in A.ROOT.occurrences if o.component.name == component)
            assert occurrence.bRepBodies.count == 1
            original = M.copy(occurrence.bRepBodies.item(0))
            parts.append((code, component, original))
        assert A.APP.activeDocument.close(False)
        scratch = A.APP.documents.add(core.DocumentTypes.FusionDesignDocumentType)
        C.activate()
        scratch.name = 'AgentDock_A37_shell_orientation_scratch'
        A.DESIGN.designType = fusion.DesignTypes.DirectDesignType
        A.DESIGN.unitsManager.distanceDisplayUnits = fusion.DistanceUnits.MillimeterDistanceUnits
        report = {'source': current['assembly_native'], 'source_sha256': digest,
                  'source_modified': False, 'scale': 1, 'physical_validation': False,
                  'generator_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), 'orientations': []}
        for code, component, original in parts:
            for direction, angle in ([('Z_up', 0)] if diagonal or code.startswith('BASE') else [('Z_up', 0), ('Z_down', 180)]):
                name = code + '_' + direction + ('_R45' if diagonal else '')
                q = M.copy(original)
                H.rotated(q, angle, (1, 0, 0))
                if diagonal:
                    H.rotated(q, 45, (0, 0, 1))
                translation = [-v for v in H.bounds(q)['min']]
                H.moved(q, *translation)
                body = A.ROOT.bRepBodies.add(q)
                body.name = name
                assert body.isSolid and body.lumps.count == 1
                volume_delta = (body.volume - original.volume) * 1000
                # Compare the geometry itself after the inverse rigid transform;
                # volume estimates alone are not an identity test.
                restored = M.copy(body)
                H.moved(restored, *[-v for v in translation])
                if diagonal:
                    H.rotated(restored, -45, (0, 0, 1))
                H.rotated(restored, -angle, (1, 0, 0))
                added, removed = M.copy(restored), M.copy(original)
                assert M.booleanOperation(added, M.copy(original), fusion.BooleanTypes.DifferenceBooleanType)
                assert M.booleanOperation(removed, M.copy(restored), fusion.BooleanTypes.DifferenceBooleanType)
                difference = [added.volume * 1000, removed.volume * 1000]
                put('last-identity-check.json', {'name': name, 'estimated_volume_delta_mm3': volume_delta,
                                                'inverse_transform_difference_mm3': difference})
                assert max(abs(v) for v in difference) < 1e-5
                path = out / 'stl' / (name + '.stl')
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
                assert A.APP.activeViewport.saveAsImageFile(str(out / 'images' / (name + '.png')), 1400, 1000)
                report['orientations'].append({'name': name, 'part': code, 'component': component,
                    'rotation_x_deg': angle, 'rotation_z_deg': 45 if diagonal else 0, 'translation_after_rotation_mm': translation,
                    'source_bounds_mm': H.bounds(original), 'bounds_mm': H.bounds(body),
                    'source_volume_mm3': original.volume * 1000, 'estimated_volume_delta_mm3': volume_delta,
                    'inverse_transform_difference_mm3': difference,
                    'stl_sha256': hashlib.sha256(path.read_bytes()).hexdigest()})
                put('orientations.json', report)
                assert body.deleteMe()
        assert scratch.close(False)
        scratch = None
        assert hashlib.sha256(source.read_bytes()).hexdigest() == digest
        put('export-status.json', {'state': 'complete', 'remaining_documents': A.APP.documents.count,
                                  'source_modified': False, 'parts': len(parts), 'orientations': len(report['orientations'])})
        A.APP.userInterface.messageBox('Shell orientation exports complete. Source unchanged; scratch closed.')
    except Exception:
        put('export-status.json', {'state': 'failed', 'error': traceback.format_exc()})
        A.APP.userInterface.messageBox(traceback.format_exc())
