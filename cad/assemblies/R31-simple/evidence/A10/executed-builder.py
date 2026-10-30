"""Create A10 with reader-facing, 2 mm deep tag pockets in the three cards."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import math
import traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion

TARGET = 'assemblies/R31-simple/native/AgentDock_R31_A10_DeepNFCCards.f3d'


def run(ns):
    A,C,H,M,cad = (ns[k] for k in ('A','C','H','M','CAD'))
    out = cad/'assemblies/R31-simple/evidence/A10'
    out.mkdir(parents=True, exist_ok=True)
    def put(name, data): (out/name).write_text(json.dumps(data, indent=2)+'\n')
    R = ns['load']('revision_copy')
    G = ns['load']('r30_service'); G.H = H
    signature = ns['load']('r30_shell_check').signature
    try:
        put('build-status.json', {'state':'running'})
        ns['load']('cloud_sync').close_launcher(A.APP, require_empty=False)
        if A.APP.documents.count:
            assert A.APP.documents.count == 1, 'Preserve unrelated open documents'
            C.activate(); doc = A.APP.activeDocument
            assert 'R31_A09_LevelControls' in doc.name, 'Preserve unrelated open design'
            if doc.isModified and not (out/'preserved-session.json').exists():
                backup = out/('preserved-A09-session-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d')
                assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(backup)))
                put('preserved-session.json', {'path':str(backup.relative_to(cad)), 'sha256':hashlib.sha256(backup.read_bytes()).hexdigest()})
            expected = json.loads((cad/'assemblies/R31-simple/evidence/A09/output-inventory.json').read_text())['bodies']
            all_rows = [{'path':o.fullPathName,'name':b.name,'bounds':H.bounds(b),
                'volume_mm3':b.volume*1000,'solid':b.isSolid,'lumps':b.lumps.count}
                for o in A.ROOT.allOccurrences for b in o.bRepBodies]
            put('open-session-inventory.json', {'bodies':all_rows, 'hidden_occurrences':[o.fullPathName for o in A.ROOT.allOccurrences if not o.isVisible]})
            assert signature(all_rows) == signature(expected), 'Reconcile changed A09 geometry before continuing'
            assert doc.close(False)
        tx = R.begin_revision(ns, 'R31-A10', TARGET)
        before = G.rows(A.ROOT); meshes = R.mesh_inventory(A.ROOT)
        records = []; changed = set()
        for i,x in enumerate((60,180,300), 1):
            occ = next(o for o in A.ROOT.occurrences if o.component.name == f'AD-R31_NFC_CARD_{i}')
            body = occ.component.bRepBodies.item(0); q = M.copy(body)
            bounds = H.bounds(body); old_volume = q.volume*1000
            # +Y faces the reader. The cutter starts 1 mm above the opposite face.
            cutter = M.createCylinderOrCone(A.point(x,81,51),1.3,A.point(x,83.1,51),1.3)
            H.cut(q,cutter)
            assert q.isSolid and q.lumps.count == 1
            assert H.bounds(q) == bounds
            assert abs(old_volume-q.volume*1000-math.pi*13**2*2) < .001
            body = R.replace_body_in_place(body,q)
            occ.component.attributes.add('AgentDock','modified_revision','R31-A10')
            path = out/f'nfc-card-{i}.stl'
            opt = A.DESIGN.exportManager.createSTLExportOptions(body,str(path))
            opt.unitType = fusion.DistanceUnits.MillimeterDistanceUnits
            opt.meshRefinement = fusion.MeshRefinementSettings.MeshRefinementHigh
            assert A.DESIGN.exportManager.execute(opt)
            changed.add(occ.fullPathName)
            records.append({'path':occ.fullPathName,'stl':str(path.relative_to(cad)),
                'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'bounds_mm':bounds,
                'volume_mm3':body.volume*1000,'pocket_diameter_mm':26,'pocket_depth_mm':2,
                'remaining_floor_mm':1,'pocket_center_mm':[x,83,51],'opening_direction':'+Y toward reader',
                'print_up':[0,1,0]})
        after = G.rows(A.ROOT)
        assert signature([r for r in before if r['path'] not in changed]) == signature([r for r in after if r['path'] not in changed])
        assert meshes == R.mesh_inventory(A.ROOT)
        put('cards.json',{'revision':'R31-A10','cards':records,'unchanged_other_geometry':True,
            'PCB_and_FFC_unchanged':True,'physical_validation':False})
        put('output-inventory.json',{'revision':'R31-A10','bodies':after})
        cam = A.APP.activeViewport.camera; cam.viewOrientation = core.ViewOrientations.IsoTopRightViewOrientation
        cam.isFitView = True; A.APP.activeViewport.camera = cam
        adsk.doEvents(); A.APP.activeViewport.refresh()
        A.APP.activeViewport.saveAsImageFile(str(out/'assembly-iso.png'),1800,1200)
        export = R.finish_revision(ns,tx); put('export.json',export)
        # Isolated views are review images only; the exported assembly retains full visibility.
        for o in A.ROOT.occurrences: o.isLightBulbOn = o.component.name == 'AD-R31_NFC_CARD_1'
        cam = A.APP.activeViewport.camera; cam.cameraType = core.CameraTypes.OrthographicCameraType
        cam.eye = A.point(105,185,105); cam.target = A.point(60,81.5,56)
        cam.upVector = core.Vector3D.create(0,0,1); cam.setExtents(5.5,8)
        cam.isSmoothTransition = False; A.APP.activeViewport.camera = cam
        adsk.doEvents(); A.APP.activeViewport.refresh()
        A.APP.activeViewport.saveAsImageFile(str(out/'nfc-pocket.png'),1100,1600)
        assert A.APP.activeDocument.close(False)
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/TARGET)))
        C.activate(); assert signature(G.rows(A.ROOT)) == signature(after)
        R.check_current_only(A.ROOT,[])
        assert A.APP.activeDocument.close(False)
        (out/'executed-builder.py').write_bytes(Path(__file__).read_bytes())
        put('build-status.json',{'state':'complete','native':TARGET,'native_reopen_equal':True})
        A.APP.userInterface.messageBox('A10 saved and reopened: three reader-facing diameter 26 mm pockets, depth 2 mm, remaining floor 1 mm. Other geometry unchanged.')
    except Exception:
        error = traceback.format_exc(); put('build-status.json',{'state':'failed','error':error})
        A.APP.userInterface.messageBox(error)
