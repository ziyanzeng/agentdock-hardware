"""Support-free candidate coupons; keep the unvalidated full assembly unchanged."""
from pathlib import Path
import hashlib
import json
import traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion


def run(ns):
    A, C, H, M, cad = (ns[k] for k in ('A', 'C', 'H', 'M', 'CAD'))
    out = cad/'prototypes/P06-simple'
    for directory in ('native', 'stl', 'images', 'evidence'):
        (out/directory).mkdir(parents=True, exist_ok=True)
    R = ns['load']('revision_copy')
    G = ns['load']('r30_service')
    G.H = H
    signature = ns['load']('r30_shell_check').signature
    natives = []
    solids = []

    def put(name, value):
        (out/'evidence'/name).write_text(json.dumps(value, indent=2)+'\n')

    def new(name):
        A.APP.documents.add(core.DocumentTypes.FusionDesignDocumentType)
        C.activate()
        A.DESIGN.designType = fusion.DesignTypes.DirectDesignType
        A.DESIGN.unitsManager.distanceDisplayUnits = fusion.DistanceUnits.MillimeterDistanceUnits
        A.APP.activeDocument.name = name
        A.REPORT = {}
        A.colors()

    def add(name, shape, color='blue'):
        assert shape.isSolid and shape.lumps.count == 1, name
        _, component = A.component(name, 'P06_UNVALIDATED_COUPON_NOT_FULL_ASSEMBLY')
        return C.writebody(component, name, shape, color)

    def photo(name):
        camera = A.APP.activeViewport.camera
        camera.viewOrientation = core.ViewOrientations.IsoTopRightViewOrientation
        camera.isFitView = True
        camera.isSmoothTransition = False
        A.APP.activeViewport.camera = camera
        adsk.doEvents()
        A.APP.activeViewport.refresh()
        assert A.APP.activeViewport.saveAsImageFile(str(out/'images'/(name+'.png')), 1600, 1100)

    def save(name):
        path = out/'native'/(name+'.f3d')
        assert not path.exists(), 'Create a new named revision, never overwrite a native'
        rows = G.rows(A.ROOT)
        assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(path)))
        record = {'path': str(path.relative_to(cad)), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'bytes': path.stat().st_size}
        assert A.APP.activeDocument.close(False)
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(path)))
        C.activate()
        assert signature(rows) == signature(G.rows(A.ROOT))
        R.check_current_only(A.ROOT, [])
        assert A.APP.activeDocument.close(False)
        record['reopen_geometry_equal'] = True
        natives.append(record)

    try:
        put('build-status.json', {'state': 'running'})
        ns['load']('cloud_sync').close_launcher(A.APP, require_empty=False)
        if A.APP.documents.count:
            ns['save_and_close_session']()
        assert A.APP.documents.count == 0
        source = json.loads((cad/'registry/current-design.json').read_text())
        assert hashlib.sha256((cad/source['assembly_native']).read_bytes()).hexdigest() == source['assembly_sha256']

        # Channel opens upward during printing; its front is a separately flat-printed U plate.
        back = H.box(0, 0, 0, 38.8, 53, 2.4)
        H.union(back, H.box(0, 0, 2.3, 3, 53, 3.9))
        H.union(back, H.box(35.8, 0, 2.3, 3, 53, 3.9))
        H.union(back, H.box(0, 0, 2.3, 38.8, 3, 3.9))
        front = H.box(0, 0, 0, 38.8, 53, 2.4)
        H.cut(front, H.box(6.4, 5.4, -.1, 26, 48, 2.6))
        card = H.box(0, 0, 0, 32, 60, 3)
        H.cut(card, H.cyl(16, 25, 2.4, 13, .8))

        # Outside face on the bed. Both integral rectangular standoffs grow vertically.
        panel = H.box(0, 0, 0, 44, 36, 2.4)
        for x in (10, 34):
            H.union(panel, H.box(x-3, 15, 2.3, 6, 6, 6.1))
            H.cut(panel, H.cyl(x, 18, -.1, 1.4, 8.6))
        H.cut(panel, H.box(17.2, 10.7, -.1, 9.6, 9.6, 2.6))
        for x in (16, 28):
            H.cut(panel, H.cyl(x, 25.5, -.1, 1.8, 2.6))

        # This is an alignment gauge, never a solderable PCB or a strength surrogate for FR4.
        gauge = H.box(0, 0, 0, 30, 25, 1.6)
        for x in (3, 27):
            H.cut(gauge, H.cyl(x, 12.5, -.1, 1.4, 1.8))
        for y in (7.3, 12.7):
            for x in (12.5, 15, 17.5):
                H.cut(gauge, H.cyl(x, y, -.1, .5, 1.8))
        for x in (9, 21):
            for lead_x in (x-1.27, x+1.27):
                H.cut(gauge, H.cyl(lead_x, 20, -.1, .5, 1.8))
        bond = H.box(0, 0, 0, 25, 15, 2.4)
        parts = [('P06_N1_back', back, (0, 0), 'blue'),
                 ('P06_N2_front', front, (45, 0), 'blue'),
                 ('P06_N3_card', card, (90, 0), 'orange'),
                 ('P06_P1_panel', panel, (0, 65), 'blue'),
                 ('P06_P2_alignment_gauge_NO_SOLDER', gauge, (50, 65), 'green'),
                 ('P06_G1_lap_A', bond, (90, 65), 'gray'),
                 ('P06_G2_lap_B', M.copy(bond), (90, 86), 'gray')]

        new('AgentDock_P06_V1_PrintParts')
        for name, shape, xy, color in parts:
            body = add(name, M.copy(shape), color)
            options = A.DESIGN.exportManager.createSTLExportOptions(body, str(out/'stl'/(name+'.stl')))
            options.unitType = fusion.DistanceUnits.MillimeterDistanceUnits
            options.meshRefinement = fusion.MeshRefinementSettings.MeshRefinementHigh
            assert A.DESIGN.exportManager.execute(options)
            solids.append({'name': name, 'bounds_mm': H.bounds(shape), 'volume_mm3': shape.volume*1000,
                           'faces': shape.faces.count, 'solid': shape.isSolid, 'lumps': shape.lumps.count,
                           'print_rotation_deg': [0, 0, 0], 'print_xy_mm': list(xy), 'qty': 1})
            R.replace_body_in_place(body, H.moved(M.copy(shape), *xy, 0))
        photo('P06_V1_print_parts')
        save('AgentDock_P06_V1_PrintParts')

        new('AgentDock_P06_V1_NFC_Assembly')
        add('P06_N1_back', M.copy(back))
        add('P06_N2_front', H.moved(M.copy(front), 0, 0, 6.2))
        # Pocket faces the reader behind the back wall; the other card face stays flat.
        installed_card = H.rotated(M.copy(card), 180, (0, 1, 0))
        H.moved(installed_card, 35.4, 3, 5.8)
        add('P06_N3_card', installed_card, 'orange')
        photo('P06_V1_NFC_assembly')
        save('AgentDock_P06_V1_NFC_Assembly')

        new('AgentDock_P06_V1_Panel_Assembly')
        add('P06_P1_panel', M.copy(panel))
        add('P06_P2_alignment_gauge_NO_SOLDER', H.moved(M.copy(gauge), 7, 5.5, 8.4), 'green')
        # Datum envelopes only; exact purchased-lot feet and latched heights require measurement.
        switch = H.box(17.75, 11.25, -.1, 8.5, 8.5, 8.5)
        add('REF_TL2201_body_nominal_NO_PRINT', switch, 'gray')
        add('REF_TL2201_released_plunger_NO_PRINT', H.box(20.35, 13.85, -5.8, 3.3, 3.3, 5.7), 'orange')
        for x, label in ((16, 'A'), (28, 'B')):
            add('REF_LED_'+label+'_envelope_NO_PRINT', H.cyl(x, 25.5, -1, 1.6, 5.4), 'light')
        photo('P06_V1_panel_assembly')
        save('AgentDock_P06_V1_Panel_Assembly')

        put('design.json', {'revision': 'P06-V1', 'source_geometry_baseline': source['assembly_native'],
                           'source_sha256': source['assembly_sha256'], 'full_assembly_modified': False,
                           'native_files': natives, 'parts': solids, 'printed_instances': 7,
                           'nfc': {'card_mm': [32, 60, 3], 'channel_mm': [32.8, 50, 3.8], 'tag_pocket_diameter_mm': 26,
                                   'tag_pocket_depth_mm': .6, 'side_clearance_each_mm': .4, 'thickness_clearance_total_mm': .8,
                                   'exposed_card_height_mm': 10, 'reader_mount': 'external test fixture; no unverified RC522 lot holes',
                                   'assembly_bond': 'flat front U plate to three rear U-channel lands; mask channel against adhesive'},
                           'panel': {'board_mm': [30, 25, 1.6], 'board_origin_xy_mm': [7, 5.5],
                                     'mount_centers_board_mm': [[3, 12.5], [27, 12.5]], 'mount_hole_mm': 2.8,
                                     'cover_to_component_side_mm': 8.4, 'cover_thickness_mm': 2.4,
                                     'switch_center_board_mm': [15, 10], 'switch_aperture_mm': 9.6,
                                     'led_centers_board_mm': [[9, 20], [21, 20]], 'led_aperture_mm': 3.6,
                                     'led_body_base_height_above_board_mm': 4, 'proposed_fasteners': 'two accessible M2.5 through bolts, washers and metal nuts; no printed threads',
                                     'gauge_limit': '1 mm lead holes are a loose PLA alignment aid; no soldering, powered wiring or FR4 stiffness claim'},
                           'glue': {'coupon_each_mm': [25, 15, 2.4], 'overlap_mm': 10, 'bond_area_mm2': 150},
                           'claim_limit': 'Native solids and reopen equality only. Slicing, actual stock, tactile function, NFC read, glue strength and electrical validation remain separate.',
                           'physical_validation': False, 'remaining_documents': A.APP.documents.count})
        (out/'evidence/executed-builder.py').write_bytes(Path(__file__).read_bytes())
        put('build-status.json', {'state': 'complete', 'native_count': len(natives), 'remaining_documents': A.APP.documents.count})
        A.APP.userInterface.messageBox('P06 V1: seven sample parts, three native views saved/reopened/closed. Physical tests pending.')
    except Exception:
        put('build-status.json', {'state': 'failed', 'error': traceback.format_exc()})
        A.APP.userInterface.messageBox(traceback.format_exc())
