"""Compare complete Voice PCB orientations using temporary solids only."""
from pathlib import Path
import hashlib
import json
import math
import traceback
import adsk
import adsk.core as core


def is_voice(path):
    root = path.split('+')[0]
    return root.startswith(('AD-PCB-VOICE_R04_ACTUAL:', 'AD-EC-FFC_VOICE_')) or (
        root.startswith('AD-EC-') and '_voice-a_' in root)


def run(ns):
    A, C, H, M, cad = (ns[k] for k in ('A', 'C', 'H', 'M', 'CAD'))
    out = cad/'assemblies/R30-serviceable/evidence/H03'
    out.mkdir(parents=True, exist_ok=True)
    def put(name, value):
        (out/name).write_text(json.dumps(value, indent=2)+'\n')
    doc = None
    try:
        put('orientation-status.json', {'state': 'running'})
        ns['load']('cloud_sync').close_launcher(A.APP)
        current = json.loads((cad/'registry/current-design.json').read_text())
        assert current['revision'] == 'R30-A40', 'Rebase the H03 probe before testing another revision.'
        source = cad/current['assembly_native']
        digest = hashlib.sha256(source.read_bytes()).hexdigest()
        assert digest == current['assembly_sha256']
        mapped = json.loads((cad/'registry/fusion-cloud-map.json').read_text())['files'][current['assembly_native']]
        cloud = A.APP.data.findFileById(mapped['file_id'])
        assert cloud.isComplete and cloud.latestVersion.versionNumber == mapped['version']
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(source)))
        doc = A.APP.activeDocument
        C.activate()
        ns['load']('revision_copy').check_current_only(A.ROOT, current['allowed_hidden_references'])
        S = ns['load']('r30_shell')
        S.A, S.C, S.H, S.M = A, C, H, M
        F = ns['load']('r30_flip_mount')
        F.A, F.C, F.H, F.M, F.S = A, C, H, M, S
        bodies = S.visible()
        payload = [r for r in bodies if is_voice(r[0])]
        rest = [r for r in bodies if not is_voice(r[0])]
        put('voice-payload-index.json', [{'path':n, 'bounds':b} for n,q,b in payload])
        assert len(payload) == 679, len(payload)
        # The square mounting pattern is invariant under quarter turns. Existing
        # nuts and screws remain fixed; only the PCB and fitted electronics move.
        connectors = [
            ('VOICE_J1', 'AD-EC-FFC_VOICE_J1_', [167,11.6,14.7], [0,-1,0], [1,0,0],16,19.1),
            ('VOICE_J9', 'AD-EC-FFC_VOICE_J9_', [196.4,38,14.7], [1,0,0], [0,1,0],6,9.1),
        ]
        rows = []
        cover = lambda n: n.startswith(('AD-R30A14_FRONT_', 'AD-R30A29_FRONT_', 'AD-R30A14_REAR_'))
        for angle in (0,-90,90,180):
            put('orientation-status.json', {'state':'running', 'angle_deg':angle})
            matrix = core.Matrix3D.create()
            assert matrix.setToRotation(math.radians(angle), core.Vector3D.create(0,0,1), A.point(167,41,0))
            moved = []
            for n,b,bb in payload:
                q = M.copy(b)
                assert M.transform(q,matrix)
                moved.append((n,q,H.bounds(q)))
            row = {'angle_deg':angle, 'static_hits':F.pairs(moved,rest), 'connectors':[]}
            for name,prefix,origin,d,w,width,conn_width in connectors:
                frame = core.Matrix3D.create()
                assert frame.setWithCoordinateSystem(A.point(*origin),core.Vector3D.create(*d),core.Vector3D.create(*w),core.Vector3D.create(0,0,1))
                def reserve(lo,size):
                    q=H.box(*lo,*size)
                    assert M.transform(q,frame)
                    assert M.transform(q,matrix)
                    return ('reserve',q,H.bounds(q))
                tail=reserve([.05,-width/2,-.175],[8,width,.35])
                finger=reserve([-3.2,-conn_width/2-1,1.1],[10,conn_width+2,18])
                obstacles=[r for r in rest+moved if not cover(r[0]) and not r[0].startswith(prefix)]
                point=A.point(*origin);assert point.transformBy(matrix)
                directions=[]
                for v in (d,w):
                    vec=core.Vector3D.create(*v);assert vec.transformBy(matrix)
                    directions.append([round(k,7) for k in vec.asArray()])
                row['connectors'].append({'connector':name, 'mouth_mm':[round(k*10,7) for k in point.asArray()],
                    'outward':directions[0], 'width_vector':directions[1],
                    'tail_hits':F.pairs([tail],obstacles), 'finger_hits_covers_removed':F.pairs([finger],obstacles)})
            rows.append(row)
            put('voice-orientations.json', {'source':current['assembly_native'], 'source_sha256':digest,
                'cloud_version':mapped['version'], 'payload_bodies':len(payload), 'orientations':rows,
                'superseded_mic_ribbon_excluded':True, 'source_modified':False, 'physical_validation':False,
                'scope':'Static BRep intersections and nominal tail/finger reservations only. No harness, actuator sweep, rotation-in-place or printed-fit acceptance.'})
            adsk.doEvents()
        assert doc.close(False)
        doc=None
        assert hashlib.sha256(source.read_bytes()).hexdigest()==digest
        (out/'executed-orientation-probe.py').write_bytes(Path(__file__).read_bytes())
        put('orientation-status.json', {'state':'complete', 'remaining_documents':A.APP.documents.count, 'source_modified':False})
        A.APP.userInterface.messageBox('H03 Voice orientation probes complete. Source unchanged; scratch document closed.')
    except Exception:
        put('orientation-status.json', {'state':'failed','error':traceback.format_exc()})
        if doc and doc.isValid:
            doc.close(False)
        A.APP.userInterface.messageBox(traceback.format_exc())
