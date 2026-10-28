"""Inspect current FFC service spaces without changing or publishing an assembly."""
from pathlib import Path
import hashlib
import json
import traceback
import adsk
import adsk.core as core


def run(ns):
    A, C, H, M, cad = (ns[k] for k in ('A', 'C', 'H', 'M', 'CAD'))
    out = cad/'assemblies/R30-serviceable/evidence/H01'
    out.mkdir(parents=True, exist_ok=True)
    def put(name, value):
        (out/name).write_text(json.dumps(value, indent=2)+'\n')
    doc = None
    try:
        put('native-probe-status.json', {'state': 'running'})
        ns['load']('cloud_sync').close_launcher(A.APP)
        current = json.loads((cad/'registry/current-design.json').read_text())
        source = cad/current['assembly_native']
        digest = hashlib.sha256(source.read_bytes()).hexdigest()
        assert digest == current['assembly_sha256']
        record = json.loads((cad/'registry/fusion-cloud-map.json').read_text())['files'][current['assembly_native']]
        cloud = A.APP.data.findFileById(record['file_id'])
        assert cloud.isComplete and cloud.latestVersion.versionNumber == record['version']
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(source)))
        doc = A.APP.activeDocument
        C.activate()
        ns['load']('revision_copy').check_current_only(A.ROOT, current['allowed_hidden_references'])
        S = ns['load']('r30_shell')
        S.A, S.C, S.H, S.M = A, C, H, M
        bodies = S.visible()
        # Entry planes are conservative outer bounds of the exact manufacturer STEP.
        # These are clearance probes, not measurements of socket insertion depth.
        connectors = [
            ('MAIN_J13', 'AD-EC-FFC_MAIN_J13_', [107.4,40,12.7], [1,0,0], [0,1,0], [0,0,1],16,19.1),
            ('VOICE_J1', 'AD-EC-FFC_VOICE_J1_', [167,11.6,14.7], [0,-1,0], [1,0,0], [0,0,1],16,19.1),
            ('VOICE_J9', 'AD-EC-FFC_VOICE_J9_', [196.4,38,14.7], [1,0,0], [0,1,0], [0,0,1],6,9.1),
            ('MIC_J1', 'AD-R30A15_MIC_ELECTRONICS:1/029_FH12-', [228.9,5.6,21.5], [-1,0,0], [0,0,1], [0,1,0],6,9.1),
        ]
        def probe(origin, d, w, n, extents):
            lo, size = extents
            q = H.box(*lo, *size)
            mat = core.Matrix3D.create()
            mat.setWithCoordinateSystem(A.point(*origin), core.Vector3D.create(*d),
                                        core.Vector3D.create(*w), core.Vector3D.create(*n))
            assert M.transform(q, mat)
            return q
        def hits(q, exclude):
            bb = H.bounds(q)
            found = []
            for name, body, bound in bodies:
                if exclude(name) or not S.overlaps(bb, bound):
                    continue
                v = S.vol(q, body)
                if v > 1e-4:
                    found.append({'body': name, 'intersection_mm3': v})
            return found
        rows = []
        cover = lambda name: name.startswith(('AD-R30A14_FRONT_', 'AD-R30A14_REAR_'))
        for name, prefix, origin, d, w, n, width, conn_width in connectors:
            own = [r for r in bodies if r[0].startswith(prefix)]
            assert len(own) == 1, (name, len(own))
            # Eight millimetres straight accommodates the drawing's maximum stiffener
            # from the outer mouth; deliberately no guessed insertion subtraction.
            tail = probe(origin,d,w,n,([.05,-width/2,-.175],[8,width,.35]))
            # Rectangular finger approach is a design reservation, not human validation.
            finger = probe(origin,d,w,n,([-3.2,-conn_width/2-1,1.1],[10,conn_width+2,18]))
            exclusions = lambda s: cover(s) or s.startswith(prefix)
            row = {'connector':name, 'body':own[0][0], 'native_bounds_mm':own[0][2],
                   'entry_reference_mm':origin, 'outward_vector':d, 'width_vector':w,
                   'board_outward_normal':n, 'straight_tail_reserve_mm':8,
                   'tail_envelope_width_mm':width, 'tail_hits':hits(tail,exclusions),
                   'finger_reserve_bounds_mm':H.bounds(finger),
                   'finger_hits_covers_removed':hits(finger,exclusions)}
            if name == 'MIC_J1':
                row['finger_hits_after_keeper_removal'] = hits(finger, lambda s:
                    exclusions(s) or s.startswith(('AD-R30A15_MIC_KEEPER:', 'AD-R30A15_MIC_EDGE_PAD_',
                                                  'AD-R30A15_MIC_M3x8')))
            rows.append(row)
        put('ffc-access.json', {'source':current['assembly_native'], 'source_sha256':digest,
            'cloud_version':record['version'], 'connectors':rows,
            'claims':'Static native-solid intersections for stated nominal reserves only; no actuator sweep, insertion-depth or finger-fit acceptance.',
            'source_modified':False, 'physical_validation':False})
        put('connector-body-index.json', [{'path':n,'bounds_mm':b} for n,q,b in bodies
            if any(token in n.lower() for token in ('ffc_', 'fh12-', 'header', 'jst', 'connector'))])
        assert doc.close(False)
        doc = None
        assert hashlib.sha256(source.read_bytes()).hexdigest() == digest
        put('native-probe-status.json', {'state':'complete', 'source_modified':False,
            'remaining_documents':A.APP.documents.count, 'connector_count':len(rows)})
        (out/'executed-native-probe.py').write_bytes(Path(__file__).read_bytes())
        A.APP.userInterface.messageBox('H01 FFC access probes recorded. Source unchanged; scratch document closed.')
    except Exception:
        put('native-probe-status.json', {'state':'failed', 'error':traceback.format_exc()})
        if doc and doc.isValid:
            doc.close(False)
        A.APP.userInterface.messageBox(traceback.format_exc())
