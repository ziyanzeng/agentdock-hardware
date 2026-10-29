"""Inspect the saved assembly without replacing it or discarding a review session."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import hashlib
import json
import traceback
import adsk
import adsk.core as core


def run(ns):
    A, C, H, cad = (ns[k] for k in ('A', 'C', 'H', 'CAD'))
    out = cad/'assemblies/R31-simple/evidence/A43-audit'
    out.mkdir(parents=True, exist_ok=True)

    def put(name, data):
        (out/name).write_text(json.dumps(data, indent=2, ensure_ascii=False)+'\n')

    doc = None
    try:
        put('build-status.json', {'state': 'running', 'stage': 'preserve_review'})
        ns['load']('cloud_sync').close_launcher(A.APP, require_empty=False)
        if A.APP.documents.count:
            ns['save_and_close_session']()
        assert A.APP.documents.count == 0, 'Unsaved/linked review remains open'
        current = json.loads((cad/'registry/current-design.json').read_text())
        source = cad/current['assembly_native']
        digest = hashlib.sha256(source.read_bytes()).hexdigest()
        assert digest == current['assembly_sha256']
        mapping = json.loads((cad/'registry/fusion-cloud-map.json').read_text())['files'][current['assembly_native']]
        cloud = A.APP.data.findFileById(mapping['file_id'])
        cloud_check = {'file_id': mapping['file_id'], 'recorded_version': mapping['version'],
                       'latest_version': cloud.latestVersion.versionNumber,
                       'complete': cloud.isComplete}
        put('cloud-version.json', cloud_check)
        assert cloud.isComplete and cloud.latestVersion.versionNumber == mapping['version'], 'Preserve newer cloud edits before continuing'
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(source)))
        C.activate()
        doc = A.APP.activeDocument
        families = json.loads((cad/'assemblies/R30-serviceable/evidence/A43/mounting-inventory.json').read_text())
        by_key = {(b['path'], b['name']): b['audit_family'] for b in families['bodies']}
        rows = []
        put('build-status.json', {'state': 'running', 'stage': 'face_inventory'})
        for occurrence in A.ROOT.allOccurrences:
            if not occurrence.isVisible:
                continue
            for body in occurrence.bRepBodies:
                if not body.isVisible:
                    continue
                key = (occurrence.fullPathName, body.name)
                family = by_key[key]
                record = {'path': key[0], 'name': key[1], 'family': family,
                          'bounds_mm': H.bounds(body), 'volume_mm3': body.volume*1000,
                          'solid': body.isSolid, 'lumps': body.lumps.count,
                          'faces': body.faces.count, 'edges': body.edges.count}
                # Electronics package detail is not printable mechanical complexity.
                if family not in ('M30-F14', 'M30-F22'):
                    surface_types = Counter()
                    planes = []
                    for face in body.faces:
                        surface_types[face.geometry.objectType] += 1
                        plane = core.Plane.cast(face.geometry)
                        if plane:
                            normal = plane.normal
                            sign = -1 if face.isParamReversed else 1
                            box = face.boundingBox
                            planes.append({'area_mm2': face.area*100,
                                           'outward_normal': [sign*normal.x, sign*normal.y, sign*normal.z],
                                           'min_mm': [box.minPoint.x*10, box.minPoint.y*10, box.minPoint.z*10],
                                           'max_mm': [box.maxPoint.x*10, box.maxPoint.y*10, box.maxPoint.z*10],
                                           'loops': face.loops.count})
                    record['surface_types'] = dict(surface_types)
                    record['planes'] = planes
                rows.append(record)
            if len(rows) % 50 == 0:
                adsk.doEvents()
        assert len(rows) == len(families['bodies'])
        ns['load']('revision_copy').check_current_only(A.ROOT, [])
        put('native-geometry.json', {
            'source': current['assembly_native'], 'source_sha256': digest,
            'captured_utc': datetime.now(timezone.utc).isoformat(),
            'body_count': len(rows), 'bodies': rows,
            'claim_limit': 'Native face inventory and orientation screening inputs; not slicing, strength, tolerance or physical acceptance.'})
        assert doc.close(False)
        doc = None
        assert hashlib.sha256(source.read_bytes()).hexdigest() == digest
        (out/'executed-auditor.py').write_bytes(Path(__file__).read_bytes())
        put('build-status.json', {'state': 'complete', 'body_count': len(rows),
                                  'source_unchanged': True, 'remaining_documents': A.APP.documents.count,
                                  'physical_validation': False})
        A.APP.userInterface.messageBox('R31 audit: review preserved, A43 inspected without alteration; documents closed.')
    except Exception:
        put('build-status.json', {'state': 'failed', 'error': traceback.format_exc()})
        if doc:
            doc.close(False)
        A.APP.userInterface.messageBox(traceback.format_exc())
