"""Create a separate R01 review design; never modify the electrical CAD or prior Fusion master."""
import datetime
import json
import math
from pathlib import Path
import traceback

import adsk
import adsk.core as core
import adsk.fusion as fusion

PACKAGE = Path(__file__).resolve().parents[2]
CAD = PACKAGE / "cad"
OUTPUT = CAD / "fusion"
NEW = fusion.FeatureOperations.NewBodyFeatureOperation
CUT = fusion.FeatureOperations.CutFeatureOperation
JOIN = fusion.FeatureOperations.JoinFeatureOperation
APP = None
DESIGN = None
ROOT = None
REPORT = {}
COLORS = {}


def checkpoint(stage):
    REPORT["stage"] = stage
    (OUTPUT / "build-status.json").write_text(json.dumps(REPORT, indent=2, ensure_ascii=False))
    APP.log("AgentDock R01: " + stage)
    adsk.doEvents()


def point(x, y, z=0):
    return core.Point3D.create(x / 10, y / 10, z / 10)


def value(x):
    return core.ValueInput.createByString(x if isinstance(x, str) else f"{x} mm")


def component(name, status="PROVISIONAL_DESIGN", xyz=(0, 0, 0), axis=(0, 0, 1), angle=0):
    mat = core.Matrix3D.create()
    if angle:
        mat.setToRotation(math.radians(angle), core.Vector3D.create(*axis), point(0, 0, 0))
    mat.translation = core.Vector3D.create(*(v / 10 for v in xyz))
    occ = ROOT.occurrences.addNewComponent(mat)
    occ.component.name = name
    occ.component.attributes.add("AgentDock", "evidence_class", status)
    REPORT.setdefault("components", []).append({"name": name, "evidence_class": status})
    return occ, occ.component


def plane(c, z):
    if z == 0:
        return c.xYConstructionPlane
    inp = c.constructionPlanes.createInput()
    inp.setByOffset(c.xYConstructionPlane, value(z))
    p = c.constructionPlanes.add(inp)
    p.isLightBulbOn = False
    return p


def rect_sketch(c, name, x, y, w, d, z=0, wexpr=None, dexpr=None):
    sk = c.sketches.add(plane(c, z))
    sk.name = name
    lines = sk.sketchCurves.sketchLines.addTwoPointRectangle(point(x, y), point(x + w, y + d))
    lines.item(0).startSketchPoint.isFixed = True
    hor = next(e for e in lines if abs(e.startSketchPoint.geometry.y - e.endSketchPoint.geometry.y) < 1e-8)
    ver = next(e for e in lines if abs(e.startSketchPoint.geometry.x - e.endSketchPoint.geometry.x) < 1e-8)
    dim = sk.sketchDimensions.addDistanceDimension(hor.startSketchPoint, hor.endSketchPoint,
            fusion.DimensionOrientations.HorizontalDimensionOrientation, point(x + w / 2, y - 3))
    if dim.parameter:
        dim.parameter.expression = wexpr or f"{w} mm"
    dim = sk.sketchDimensions.addDistanceDimension(ver.startSketchPoint, ver.endSketchPoint,
            fusion.DimensionOrientations.VerticalDimensionOrientation, point(x - 3, y + d / 2))
    if dim.parameter:
        dim.parameter.expression = dexpr or f"{d} mm"
    return sk


def extrude(c, sk, name, height, op=NEW, bodies=None):
    inp = c.features.extrudeFeatures.createInput(sk.profiles.item(0), op)
    inp.setOneSideExtent(fusion.DistanceExtentDefinition.create(value(height)), fusion.ExtentDirections.PositiveExtentDirection)
    if op in (CUT, JOIN):
        # Fusion otherwise cuts intersected bodies in other components as well.
        inp.participantBodies = bodies or list(c.bRepBodies)
    feat = c.features.extrudeFeatures.add(inp)
    feat.name = name
    sk.isVisible = False
    if op == NEW:
        feat.bodies.item(0).name = name
    return feat.bodies.item(0) if feat.bodies.count else None


def box(c, name, x, y, z, w, d, h, op=NEW, wexpr=None, dexpr=None):
    return extrude(c, rect_sketch(c, name + "_profile", x, y, w, d, z, wexpr, dexpr), name, h, op)


def cylinder(c, name, x, y, z, dia, h, op=NEW):
    sk = c.sketches.add(plane(c, z))
    sk.name = name + "_profile"
    circle = sk.sketchCurves.sketchCircles.addByCenterRadius(point(x, y), dia / 20)
    circle.centerSketchPoint.isFixed = True
    dim = sk.sketchDimensions.addDiameterDimension(circle, point(x + dia, y))
    if dim.parameter:
        dim.parameter.expression = f"{dia} mm"
    return extrude(c, sk, name, h, op)


def cylinder_x(c, name, x, y, z, dia, length, op=NEW):
    inp = c.constructionPlanes.createInput()
    inp.setByOffset(c.yZConstructionPlane, value(x))
    p = c.constructionPlanes.add(inp)
    p.isLightBulbOn = False
    sk = c.sketches.add(p)
    sk.name = name + "_profile"
    sk.sketchCurves.sketchCircles.addByCenterRadius(sk.modelToSketchSpace(point(x,y,z)), dia/20)
    return extrude(c, sk, name, length, op)


def color(c, key):
    if key in COLORS:
        for body in c.bRepBodies:
            body.appearance = COLORS[key]


def colors():
    for key, rgb in {"blue": (28, 87, 145), "orange": (236, 128, 35), "black": (38, 42, 47),
                     "green": (37, 114, 78), "light": (224, 229, 220), "amber": (255, 197, 43), "gray": (128, 135, 143)}.items():
        try:
            a = DESIGN.appearances.itemByName("AD_" + key)
        except RuntimeError:
            a = None
        if not a:
            a = DESIGN.appearances.add("AD_" + key, core.AppearanceSurfaceTypes.OpaqueAppearanceSurface)
        a.color = core.Color.create(*rgb, 255)
        a.roughness = 0.65
        COLORS[key] = a


def import_step(name, path, xyz=(0, 0, 0), angle=0, axis=(0, 0, 1), status="NATIVE_PCB_WITH_PACKAGE_MODELS"):
    occ, c = component(name, status, xyz, axis, angle)
    result = APP.importManager.importToTarget2(APP.importManager.createSTEPImportOptions(str(CAD / path)), c)
    if result is None:
        raise RuntimeError("STEP import failed: " + str(path))
    c.attributes.add("AgentDock", "source_file", str(path))
    return occ, c


def build_shell():
    shell = []
    for left in (True, False):
        code = "L" if left else "R"
        x, w = (0, 121) if left else (121.3, 238.7)
        occ, c = component("AD-MP-00" + ("1" if left else "2") + "_BASE_" + code)
        box(c, "Base_outer", x, 0, 0, w, 180, "base_h", wexpr="seam_x" if left else "case_w-seam_x-glue_gap", dexpr="case_d")
        px, pw = (2.4, 132) if left else (120, 237.6)
        box(c, "Open_cavity", px, 2.4, 3, pw, 175.2, 67, CUT)
        if left:
            box(c, "Permanent_floor_lap", 113, 4, 0, 21, 172, 1.2, JOIN)
            for yy in (14, 166):
                cylinder(c, "Lap_alignment_pin", 127, yy, 1.2, 4, 2.6, JOIN)
            for yy in (2.3, 175.2):
                box(c, "Wall_lap", 113, yy, 6, 21, 2.5, 54, JOIN)
        else:
            box(c, "Permanent_floor_lap_recess", 120, 3.7, 0, 14.3, 172.6, 1.5, CUT)
            for yy in (2.0, 174.9):
                box(c, "Permanent_wall_lap_recess", 120, yy, 5.7, 14.3, 3.1, 54.6, CUT)
            for yy in (14, 166):
                cylinder(c, "Lap_pin_clearance", 127, yy, 0, 4.4, 4, CUT)
        # Removable lid fastening. Screw and insert selections remain open.
        for xx in ((8, 108) if left else (144, 248, 352)):
            for yy in (5, 172):
                cylinder(c, "Lid_screw_boss", xx, yy, 0, 9, 68, JOIN)
                cylinder(c, "Lid_insert_pilot_TBD", xx, yy, 56, 4.2, 12, CUT)
        if left:
            # Mainboard bottom at z=10, four native 3.2 mm mounting holes.
            for xx in (13, 103):
                for yy in (15, 65):
                    cylinder(c, "Main_M3_standoff", xx, yy, 3, 7, 7, JOIN)
                    cylinder(c, "Main_M3_pilot", xx, yy, 3, 2.5, 7, CUT)
            box(c, "USB_LEFT_WALL_CLEARANCE_TARGET", -1, 34, 9, 6, 19, 10, CUT)
        else:
            # Voice A bottom at z=12, native 2.7 mm mounting holes.
            for xx in (141, 193):
                for yy in (15, 67):
                    cylinder(c, "Voice_M2_5_standoff", xx, yy, 3, 6.5, 9, JOIN)
                    cylinder(c, "Voice_M2_5_pilot", xx, yy, 3, 2.0, 9, CUT)
        color(c, "blue")
        shell.append(occ)
        occ, lid = component("AD-MP-00" + ("3" if left else "4") + "_LID_" + code)
        box(lid, "Lid_panel", x, 0, "base_h", w, 180, "lid_t", wexpr="seam_x" if left else "case_w-seam_x-glue_gap", dexpr="case_d")
        if left:
            box(lid, "Lid_permanent_lap", 113, 4, 68, 21, 172, 1.2, JOIN)
        else:
            box(lid, "Lid_lap_recess", 120, 3.7, 68, 14.3, 172.6, 1.5, CUT)
        for xx in ((60,) if left else (180, 300)):
            box(lid, "Card_slot", xx - 21.4, 79.6, 67.5, 42.8, 4.8, 5, CUT)
            box(lid, "Selector_opening", xx - 11.4, 33.6, 67.5, 22.8, 22.8, 5, CUT)
            for sx in (xx - 47, xx + 41):
                box(lid, "Flip_support_passage", sx, 118.6, 67.5, 6.8, 10.8, 5, CUT)
        for xx in ((8, 108) if left else (144, 248, 352)):
            for yy in (5, 172):
                cylinder(lid, "Removable_M3_clearance", xx, yy, 67.5, 3.4, 5, CUT)
                cylinder(lid, "Screw_head_recess", xx, yy, 69.8, 6.4, 2, CUT)
        if not left:
            for xx in (139, 153, 167, 188, 214):
                cylinder(lid, "User_indicator_aperture", xx, 15, 67.5, 3.2, 5, CUT)
            cylinder(lid, "REC_aperture", 229, 35, 67.5, 12.6, 5, CUT)
            cylinder(lid, "MIC_acoustic_aperture_TBD", 209, 48, 67.5, 2, 5, CUT)
        color(lid, "blue")
        shell.append(occ)
    return shell


def build_slot(i, x):
    _, card = component(f"AD-MP-010_CARD_{i}", xyz=(x - 21, 84, 38), axis=(1, 0, 0), angle=90)
    box(card, "Card_body", 0, 0, 0, 42, 70, 4)
    cylinder(card, "NFC_recess_25mm_TAG_THICKNESS_TBD", 21, 24, 0, 25.4, 0.6, CUT)
    box(card, "Paper_label_recess", 4, 46, 3.5, 34, 17, 0.6, CUT)
    for xx in (-1, 40.5):
        box(card, "Retention_notch", xx, 16, 0, 2.5, 5, 5, CUT)
    color(card, "orange")
    _, tag = component(f"AD-EC-010_NFC_B0BKZVMPCV_{i}_THICKNESS_TBD", "SELLER_DIAMETER_ONLY", (x - 21, 84, 38), (1, 0, 0), 90)
    cylinder(tag, "NFC_25mm_reference", 21, 24, 0.15, 25, 0.3)
    color(tag, "light")
    _, slot = component(f"AD-MP-041_CARD_GUIDE_{i}")
    box(slot, "Card_guide_outer", x - 25, 76, 30, 50, 12, 38)
    box(slot, "Card_guide_channel", x - 21.4, 79.6, 37.6, 42.8, 4.8, 32, CUT)
    for xx in (x - 25.1, x + 21.4):
        box(slot, "Flexure_relief", xx, 79.4, 40.5, 3.7, 5.2, 21, CUT)
    for xx in (x - 25, x + 21):
        box(slot, "Guide_floor_support", xx, 76, 3, 4, 12, 27, JOIN)
    # Discrete removable flexure concepts; material and retention force need tests.
    for side in (-1, 1):
        _, latch = component(f"AD-MP-041_CARD_FLEXURE_{i}_{side}_UNQUALIFIED")
        xx = x - 24.8 if side < 0 else x + 23.6
        box(latch, "Separate_card_retention_arm", xx, 79.8, 38, 1.2, 4.4, 22)
        box(latch, "Notch_engagement_nose", x - 24.8 if side < 0 else x + 20.5, 80.2, 54, 4.3, 3.6, 3, JOIN)
        color(latch, "orange")
    color(slot, "black")
    _, reader = component(f"AD-EC-020_RC522_{i}_EXACT_BOARD_TBD", "UNMEASURED_PURCHASED_VARIANT")
    box(reader, "Reader_envelope_NO_MOUNTING_HOLES", x - 20, 90, 19, 40, 4, 47)
    color(reader, "green")
    _, select = component(f"AD-MA-040_VOICE_SELECTOR_{i}_CAM_PATH_TBD")
    box(select, "Selector_guide", x - 14, 31, 35, 28, 28, 32)
    box(select, "Slider_channel", x - 11.3, 33.7, 40, 22.6, 22.6, 30, CUT)
    # Suspend the selector from lid lugs, keeping its support off the PCB.
    for xx in (x - 14, x + 11):
        box(select, "Selector_upper_support", xx, 56, 64, 3, 3, 4, JOIN)
    color(select, "black")
    _, slider = component(f"AD-MA-040_SELECTOR_SLIDER_{i}")
    box(slider, "Slider_8mm_travel_TARGET", x - 11, 34, 46, 22, 22, 24)
    box(slider, "Selector_cap", x - 12, 33, 70, 24, 24, 6, JOIN)
    color(slider, "orange")
    _, latch_env = component(f"AD-MA-040_CAM_AND_SPRING_RESERVE_{i}_UNRESOLVED", "FUNCTIONAL_MECHANISM_NOT_DESIGNED")
    box(latch_env, "Reserved_latch_volume", x - 8, 36, 36, 16, 18, 10)
    color(latch_env, "amber")
    # Source mechanism has not been downloaded: render an explicit layout reference.
    _, support = component(f"AD-MA-020_FLIP_SUPPORT_{i}_INTERFACE_TBD")
    for xx in (x - 46.5, x + 41.5):
        box(support, "Support_layout", xx, 119, 3, 5, 10, 149)
    sk = support.sketches.add(support.yZConstructionPlane)
    sk.name = "Axis_bearing_passage_TARGET"
    sk.sketchCurves.sketchCircles.addByCenterRadius(sk.modelToSketchSpace(point(0, 127, 134)), .31)
    extrude(support, sk, "Axis_clearance_NOT_BEARING_SEAT", 360, CUT)
    color(support, "black")
    _, flaps = component(f"AD-MA-020_FLIP_DISPLAY_{i}_REFERENCE_ENVELOPE", "MAKERWORLD_GEOMETRY_NOT_OBTAINED")
    box(flaps, "Upper_flap_reference", x - 40, 113, 134, 80, 1.2, 29)
    box(flaps, "Lower_flap_reference", x - 40, 113, 104, 80, 1.2, 29)
    color(flaps, "light")
    _, hub = component(f"AD-MA-020_FLIP_AXIS_{i}_REFERENCE", "MAKERWORLD_GEOMETRY_NOT_OBTAINED", (x - 44, 127, 134), (0, 1, 0), 90)
    cylinder(hub, "Axis_reference", 0, 0, 0, 5, 88)
    color(hub, "gray")
    _, driver = component(f"AD-EC-031_ULN2003_MODULE_{i}_EXACT_BOARD_TBD", "UNMEASURED_PURCHASED_VARIANT")
    box(driver, "Driver_module_envelope", x - 19, 150, 12, 38, 24, 8)
    color(driver, "green")
    import_step(f"AD-EC-030_MOTOR_{i}_REFERENCE_NOT_ELEGOO", "vendor/28BYJ-48_CookieRobotics_REFERENCE_NOT_ELEGOO.step", (x + 28, 125, 25), status="NON_VENDOR_REFERENCE_GEOMETRY")
    import_step(f"AD-EC-040_FB15ANEP4_{i}_CLEARANCE_ONLY", "library/FB15ANEP4_clearance_only.step", (x + 22, 45, 35), status="PROJECT_CLEARANCE_NOT_VENDOR_CAD")
    import_step(f"AD-PCB-HALL_{i}", "pcb/hall-probe_current.step", (x + 34, 143, 112), 90, (1, 0, 0))
    _, magnet = component(f"AD-MP-030_RADIAL_9098_{i}", "BOM_NOMINAL_DIAMETER_AND_LENGTH", (x + 32, 127, 134), (0, 1, 0), 90)
    cylinder(magnet, "9098_diametric_orientation_TBD", 0, 0, 0, 3, 2.5)
    color(magnet, "gray")


def build_electronics():
    import_step("AD-PCB-MAIN_v020", "pcb/mainboard_current.step", (8, 10, 10), 90)
    import_step("AD-PCB-VOICE_A_v021a", "pcb/voice-a_current.step", (137, 71, 12))
    import_step("AD-PCB-MIC_A_v021a", "pcb/mic-a_current.step", (201, 55, 17))
    # Manufacturer files are retained as hidden reference components, avoiding double solids on the PCB.
    for n in (30, 10):
        occ, _ = import_step(f"VENDOR_FH12_{n}S_REFERENCE", f"vendor/FH12-{n}S-0.5SH.stp", status="EXACT_MANUFACTURER_STEP_REFERENCE")
        occ.isLightBulbOn = False
    for k, xx in enumerate((139, 153, 167, 188, 214), 1):
        _, guide = component(f"AD-MP-050_LIGHT_GUIDE_{k}_OPTICAL_ROUTE_TBD")
        cylinder(guide, "Panel_lightpipe_stub", xx, 15, 63, 3, 9)
        color(guide, "amber")
    _, mic = component("AD-MP-060_MIC_SUPPORT_ACOUSTIC_PATH_TBD")
    box(mic, "MIC_carrier_cradle", 199.5, 33.5, 13.5, 18, 23, 3.5)
    box(mic, "Carrier_recess", 200.7, 34.7, 15.5, 15.6, 20.6, 2, CUT)
    color(mic, "black")
    _, rec = component("AD-MP-070_REC_CAP_LINKAGE_TBD")
    cylinder(rec, "REC_cap", 229, 35, 70, 12, 5)
    color(rec, "orange")
    for j, (xx, yy) in enumerate(((16, 16), (16, 164), (344, 16), (344, 164)), 1):
        _, foot = component(f"AD-MP-080_FOOT_{j}_MATERIAL_TBD")
        cylinder(foot, "Foot_pad", xx, yy, -2, 14, 2)
        color(foot, "black")


def reserve_envelopes():
    occ, c = component("REVIEW_ONLY_CLEARANCE_ENVELOPES", "DESIGN_TARGET_NOT_SOLID_PART")
    for x in (60, 180, 300):
        box(c, "Flip_motion_RESERVE", x - 47, 96, 87, 94, 55, 86)
        box(c, "Card_removal_RESERVE", x - 25, 75, 71, 50, 17, 80)
        box(c, "Selector_travel_RESERVE", x - 12, 33, 62, 24, 24, 14)
        box(c, "Buried_motor_to_flip_transmission_UNRESOLVED", x + 29, 112, 25, 14, 30, 109)
    occ.opacity = 0.16
    occ.isLightBulbOn = False


def build_harness_routes():
    """Visible centerlines are route proposals; cable width and bend limits remain open."""
    routes = [
        ("FFC30_127mm", [(103, 40, 14), (120, 40, 26), (120, 16, 26), (167, 16, 14)], 127),
        ("FFC10_30mm", [(192, 38, 16), (200, 38, 21), (208.5, 40.5, 19)], 30),
    ]
    _, c = component("AD-WH_ROUTE_CENTERLINES_NOT_CABLE_SOLIDS", "ROUTE_PROPOSAL_CONNECTOR_BENDS_NOT_VALIDATED")
    sk = c.sketches.add(c.xYConstructionPlane)
    sk.name = "FFC_centerline_paths_NOT_FLEXIBLE_CAD"
    REPORT["ffc_route_budgets"] = []
    for name, pts, nominal in routes:
        length = 0
        for a, b in zip(pts, pts[1:]):
            sk.sketchCurves.sketchLines.addByTwoPoints(point(*a), point(*b))
            length += math.dist(a, b)
        REPORT["ffc_route_budgets"].append({"name": name, "nominal_mm": nominal,
            "centerline_mm": length, "provisional_end_allowance_mm": 6,
            "remaining_mm": nominal - length - 6, "status": "BEND_AND_MATING_DIRECTION_UNVERIFIED"})
    for i, x in enumerate((60, 180, 300), 1):
        for name, pts in [
            ("NFC", [(x, 92, 23), (x, 102, 9), (110, 102, 9), (110, 70, 18)]),
            ("DRIVER", [(x, 150, 16), (x, 144, 9), (115, 144, 9), (115, 70, 18)]),
            ("HALL", [(x+40, 143, 116), (x+47, 143, 100), (x+47, 140, 9), (115, 140, 9)]),
            ("BUTTON", [(x+22, 45, 40), (x+25, 72, 25), (197, 72, 25)]),
            ("MOTOR", [(x+28, 125, 30), (x+28, 145, 24), (x, 150, 16)]),
        ]:
            for a, b in zip(pts, pts[1:]):
                sk.sketchCurves.sketchLines.addByTwoPoints(point(*a), point(*b))
    c.attributes.add("AgentDock", "warning", "Harness endpoints except FFC are corridor targets, not connector mating coordinates.")


def audit_geometry():
    REPORT["feature_health"] = []
    for item in DESIGN.timeline:
        if item.healthState != fusion.FeatureHealthStates.HealthyFeatureHealthState:
            REPORT["feature_health"].append({"name": item.name, "state": str(item.healthState),
                "message": item.errorOrWarningMessage})
    REPORT["top_level_inventory"] = []
    for occ in ROOT.occurrences:
        bb = occ.boundingBox
        REPORT["top_level_inventory"].append({"name": occ.component.name,
            "bodies": occ.component.bRepBodies.count, "visible": occ.isLightBulbOn,
            "min_mm": [10 * bb.minPoint.x, 10 * bb.minPoint.y, 10 * bb.minPoint.z],
            "max_mm": [10 * bb.maxPoint.x, 10 * bb.maxPoint.y, 10 * bb.maxPoint.z]})


def inspect_current():
    global DESIGN, ROOT
    DESIGN = fusion.Design.cast(APP.activeProduct)
    ROOT = DESIGN.rootComponent
    if not ROOT.attributes.itemByName("AgentDock", "release_status"):
        raise RuntimeError("The active design is not an AgentDock R01 build.")
    DESIGN.activateRootComponent()
    APP.userInterface.activeSelections.clear()
    data = {"document": APP.activeDocument.name, "scope": "shell and three primary PCB assemblies; static only", "interferences": []}
    chosen = [o for o in ROOT.occurrences if o.component.name.startswith(("AD-MP-001_", "AD-MP-002_", "AD-MP-003_", "AD-MP-004_", "AD-PCB-MAIN", "AD-PCB-VOICE_A", "AD-PCB-MIC_A"))]
    entities = core.ObjectCollection.create()
    for occ in chosen:
        entities.add(occ)
    def identity(entity):
        if hasattr(entity, "assemblyContext") and entity.assemblyContext:
            return entity.assemblyContext.fullPathName + "/" + entity.name
        if hasattr(entity, "fullPathName"):
            return entity.fullPathName
        return entity.name
    inp = DESIGN.createInterferenceInput(entities)
    inp.areCoincidentFacesIncluded = False
    results = DESIGN.analyzeInterference(inp)
    data["raw_result_count"] = results.count if results else 0
    if results:
        for result in results:
            a, b = identity(result.entityOne), identity(result.entityTwo)
            if a.split("+")[0] == b.split("+")[0]:
                continue
            data["interferences"].append({"a": a, "b": b, "volume_mm3": result.interferenceBody.volume * 1000})
    data["cloud_datafile"] = APP.activeDocument.dataFile.name if APP.activeDocument.dataFile else None
    data["cloud_version"] = APP.activeDocument.dataFile.versionNumber if APP.activeDocument.dataFile else None
    (OUTPUT / "geometry-qa.json").write_text(json.dumps(data, indent=2))
    APP.userInterface.messageBox("AgentDock geometric check written to cad/fusion/geometry-qa.json")


def inspect_source():
    global DESIGN, ROOT
    source = CAD / "reference/iz2k-flip-clock/3d/flip-clock.f3d"
    doc = APP.importManager.importToNewDocument(APP.importManager.createFusionArchiveImportOptions(str(source)))
    DESIGN = fusion.Design.cast(APP.activeProduct)
    ROOT = DESIGN.rootComponent
    DESIGN.activateRootComponent()
    rows = []
    for occ in ROOT.allOccurrences:
        bb = occ.boundingBox
        rows.append({"name": occ.component.name, "path": occ.fullPathName,
            "bodies": occ.component.bRepBodies.count, "visible": occ.isLightBulbOn,
            "matrix": list(occ.transform2.asArray()),
            "min_mm": [v*10 for v in (bb.minPoint.x, bb.minPoint.y, bb.minPoint.z)],
            "max_mm": [v*10 for v in (bb.maxPoint.x, bb.maxPoint.y, bb.maxPoint.z)]})
    (OUTPUT / "source-inspection.json").write_text(json.dumps({"document":doc.name,"components":rows},indent=2))
    cam = APP.activeViewport.camera
    cam.viewOrientation = core.ViewOrientations.IsoTopRightViewOrientation
    cam.isFitView = True
    APP.activeViewport.camera = cam
    APP.activeViewport.refresh()
    APP.activeViewport.saveAsImageFile(str(OUTPUT / "source-iz2k.png"),1800,1100)
    APP.userInterface.messageBox("Downloaded complete flip-clock source opened and inventoried.")


def extract_mechanism():
    global DESIGN, ROOT, REPORT
    source_design = fusion.Design.cast(APP.activeProduct)
    if not any(o.component.name == "clock-gears" for o in source_design.rootComponent.occurrences):
        raise RuntimeError("Open the downloaded iz2k source before extracting its mechanism.")
    selected = {
        "clock-structure:1+support L:1", "clock-structure:1+support R:1",
        "clock-structure:1+holder_STP:1", "clock-structure:1+bridge_24:1",
        "clock-gears:1+axle:1", "clock-gears:1+gear_axle:1", "clock-gears:1+gear-stepper:1",
        "clock-gears:1+flapholder_24:1", "clock-gears:1+flapholder_24:2",
        "clock-components:1+bearing:1", "clock-components:1+bearing:2",
        "clock-components:1+28BYJ-48-stepper:1",
    }
    manager = fusion.TemporaryBRepManager.get()
    parts = []
    for occ in source_design.rootComponent.allOccurrences:
        is_flap = occ.component.name == "flap_24" and occ.boundingBox.maxPoint.x < 7.1
        if occ.fullPathName not in selected and not is_flap:
            continue
        body_records = []
        for body in occ.bRepBodies:
            if body.isLightBulbOn:
                body_records.append((body.name, manager.copy(body)))
        parts.append((occ.component.name, occ.fullPathName, body_records))
    doc = APP.documents.add(core.DocumentTypes.FusionDesignDocumentType)
    DESIGN = fusion.Design.cast(APP.activeProduct)
    DESIGN.designType = fusion.DesignTypes.DirectDesignType
    ROOT = DESIGN.rootComponent
    REPORT = {"run_id":"AgentDock_Mechanism_Source_Adaptation", "status":"extracting", "parts":[]}
    colors()
    for index, (name, path, bodies) in enumerate(parts):
        is_motor_group = name in ("holder_STP", "28BYJ-48-stepper", "gear-stepper")
        mat = core.Matrix3D.create()
        if is_motor_group:
            mat.translation = core.Vector3D.create(-5, 9.469, -5.3)
        else:
            mat.setToRotation(math.pi/2, core.Vector3D.create(1,0,0), point(0,0,0))
            mat.translation = core.Vector3D.create(-5, 27.1, 5.869)
        _, c = component(f"{name}_{index:02d}", "IZ2K_AUTHOR_GEOMETRY_REORIENTED_FOR_BURIED_MOTOR")
        c.attributes.add("AgentDock", "source_occurrence", path)
        cylinders = []
        for body_name, temp in bodies:
            manager.transform(temp, mat)
            result = c.bRepBodies.add(temp)
            result.name = body_name
            for face in result.faces:
                cyl = core.Cylinder.cast(face.geometry)
                if cyl and abs(cyl.axis.x) > .99:
                    cylinders.append({"radius_mm":cyl.radius*10,"axis_point_mm":[cyl.origin.x*10,cyl.origin.y*10,cyl.origin.z*10]})
        color(c, "orange" if "gear" in name or "flapholder" in name else "light" if name == "flap_24" else "gray")
        REPORT["parts"].append({"name":c.name,"source":path,"visible_bodies":len(bodies),"cylinders":cylinders})
    REPORT["flap_count"] = sum(1 for n,p,b in parts if n == "flap_24")
    output = CAD / "reference/iz2k-flip-clock/derived"
    output.mkdir(parents=True,exist_ok=True)
    exp = DESIGN.exportManager
    REPORT["step_export_ok"] = exp.execute(exp.createSTEPExportOptions(str(output / "module24_buried_motor.step")))
    REPORT["archive_export_ok"] = exp.execute(exp.createFusionArchiveExportOptions(str(output / "module24_buried_motor.f3d")))
    (output / "adaptation.json").write_text(json.dumps(REPORT,indent=2))
    for c in DESIGN.allComponents:
        for sk in c.sketches: sk.isVisible=False
    cam = APP.activeViewport.camera
    cam.viewOrientation = core.ViewOrientations.IsoTopRightViewOrientation
    cam.isFitView=True
    APP.activeViewport.camera=cam
    adsk.doEvents()
    APP.activeViewport.refresh()
    adsk.doEvents()
    APP.activeViewport.saveAsImageFile(str(output / "module24.png"),1800,1100)
    APP.userInterface.messageBox("Complete 24-flap module extracted with motor and original gear pair; see derived/adaptation.json")


def correct_mechanism():
    global DESIGN, ROOT, REPORT
    source=CAD/'reference/iz2k-flip-clock/derived/module24_buried_motor.f3d'
    APP.importManager.importToNewDocument(APP.importManager.createFusionArchiveImportOptions(str(source)))
    DESIGN = fusion.Design.cast(APP.activeProduct)
    ROOT = DESIGN.rootComponent
    if not any(o.component.name == "gear_axle_05" for o in ROOT.occurrences):
        raise RuntimeError("Open the extracted module before correcting it.")
    REPORT = {"status":"correcting_module", "datum_axis_mm":[0,127,127.003038133],
              "motor_shaft_axis_mm":[0,127,55.003038133], "adjacent_axis_spacing_mm":36,
              "idler_axis_mm":[0,127,91.003038133], "transmission":"three equal gears; added idler preserves buried motor and raises display",
              "magnet":"Radial 9098, diameter 3 x 2.5, diametric magnetization toward +X",
              "hall":"DRV5023AJELPGMQ1; marked face toward -X; physical response untested",
              "hall_face_gap_target_mm":1.7, "source":"iz2k/flip-clock 02f817494826135370f09070afe1a68fa1b2915c"}
    colors()
    for occ in list(ROOT.occurrences):
        name = occ.component.name
        shift = None
        if name.startswith(("flapholder_24", "flap_24_")):
            shift = (0, .08949364, 34.502672084)
        elif name == "gear_axle_05": shift=(0,-.014942982,36.013037813)
        elif name == "gear-stepper_06": shift=(0,-.020967, -.050236)
        elif name == "28BYJ-48-stepper_35": shift=(0,.080167,-.041281)
        elif name == "holder_STP_02":
            occ.isLightBulbOn=False
            occ.component.name="REFERENCE_original_motor_holder_REPLACED_BY_MOUNT_PLATE"
        elif name.startswith(("support ","bridge_24","bearing_","axle_")):
            shift=(0,0,36)
        if shift:
            mat=occ.transform2
            mat.translation=core.Vector3D.create(*(v/10 for v in shift))
            occ.transform2=mat
        if name == "axle_04":
            cylinder_x(occ.component,"Extended_integral_index_shaft",18,127,91.003038133,2.8,9,JOIN)
    _, mount=component("AD-MP-021_MOTOR_MOUNT_AND_BEARING_PEDESTALS","DESIGNED_ADAPTER_HARDWARE_TARGETS")
    box(mount,"Module_mounting_foot",-32,98,3,79,49,3)
    box(mount,"MOTOR_FLANGE_PLATE_M4_CLEARANCE",-19,102,6,4,45,56,JOIN)
    cylinder_x(mount,"Motor_shaft_passage",-20,127,55.003038133,10,6,CUT)
    for y,z in ((108.054167,51.639719),(141.939167,42.876719)):
        cylinder_x(mount,"Motor_ear_M4_clearance",-20,y,z,4.4,6,CUT)
    for x in (-19,15):
        box(mount,"Bearing_support_pedestal",x,117,6,4,20,93,JOIN)
    # Recut the shaft passage after the left pedestal joins the flange plate.
    cylinder_x(mount,"Motor_shaft_through_pedestal",-20,127,55.003038133,10,6,CUT)
    cylinder_x(mount,"Idler_M5_support_hole",-20,127,91.003038133,5.3,6,CUT)
    for x in (-27,42):
        for y in (103,142): cylinder(mount,"Base_M3_fixing_clearance",x,y,2.5,3.4,4,CUT)
    color(mount,"blue")
    gear=next(o for o in ROOT.occurrences if o.component.name=="gear-stepper_06")
    _, idler=component("AD-MP-025_IDLER_GEAR_ROUND_BORE","SOURCE_GEAR_COPY_WITH_MODIFIED_BORE")
    mgr=fusion.TemporaryBRepManager.get()
    tm=core.Matrix3D.create();tm.translation=core.Vector3D.create(0,0,3.6)
    for body in gear.bRepBodies:
        temp=mgr.copy(body);mgr.transform(temp,tm);idler.bRepBodies.add(temp)
    cylinder_x(idler,"M5_rotating_bore",-23,127,91.003038133,5.2,5,CUT)
    color(idler,"orange")
    _, shoulder=component("AD-HW-M5_IDLER_SHOULDER_FASTENER","PROPOSED_HARDWARE_NOT_PROCURED")
    cylinder_x(shoulder,"M5_smooth_shoulder",-22.025,127,91.003038133,5,10)
    cylinder_x(shoulder,"M5_head_envelope",-25.025,127,91.003038133,8,3,JOIN)
    color(shoulder,"gray")
    _, carrier=component("AD-MP-022_DRUM_SIDE_INDEX_CARRIER","ROTATING_WITH_DRUM_SHAFT_CLAMP_TARGET")
    cylinder_x(carrier,"Index_disk",21,127,127.003038133,20,3)
    cylinder_x(carrier,"Shaft_clamp_hub",19.3,127,127.003038133,12,4.7,JOIN)
    cylinder_x(carrier,"Shaft_bore",19,127,127.003038133,2.9,6,CUT)
    cylinder(carrier,"Radial_M2_5_clamp_pilot",22,127,120.8,2.1,6.3,CUT)
    box(carrier,"Magnet_retention_boss",22,124,131.5,4,6,5,JOIN)
    cylinder(carrier,"9098_radial_insertion_pocket",24.3,127,132.3,3.2,4.5,CUT)
    color(carrier,"orange")
    _, magnet=component("AD-EC-9098_DIAMETRIC_MAGNET","BOM_NOMINAL_GEOMETRY_POLE_ORIENTATION_REQUIRED")
    cylinder(magnet,"9098_S_POLE_TOWARD_HALL_PLUS_X",24.3,127,132.5,3,2.5)
    color(magnet,"gray")
    _, retainer=component("AD-MP-023_MAGNET_POCKET_RETAINER","BOND_OR_CLIP_QUALIFICATION_REQUIRED")
    box(retainer,"Captive_top_cover",22,124,136.5,4,6,1)
    color(retainer,"orange")
    probe, pc=import_step("AD-PCB-HALL_SIDE", "pcb/hall-probe_current.step", (25.26,121,127),90)
    hidden=[]
    for occ in ROOT.allOccurrences:
        if occ.fullPathName.startswith(probe.fullPathName) and ('TO-92' in occ.component.name or 'U1' == occ.component.name):
            occ.isLightBulbOn=False
            hidden.append(occ.fullPathName)
    REPORT['hidden_generic_sensor_models']=hidden
    _, sensor=component("AD-EC-DRV5023_LPG_DIMENSIONED_BODY","TI_LPG0003A_NOMINAL_BODY_NOT_MANUFACTURER_STEP")
    box(sensor,"LPG_marked_face_X27_5",27.5,125,132.175,1.52,4,3.15)
    for yy in (125.73,127,128.27):
        box(sensor,"Formed_and_trimmed_lead_TARGET",28.04,yy-.2,126.5,.44,.4,5.675)
    color(sensor,"black")
    _, bracket=component("AD-MP-024_HALL_SLIDING_BRACKET","ADJUSTABLE_AXIAL_GAP_TARGET")
    box(bracket,"Hall_pedestal",36,119,6,7,16,118)
    box(bracket,"Hall_carrier_shelf",25,119,124,20,16,2.7,JOIN)
    for yy in (120,134):
        box(bracket,"X_adjustment_slot",34,yy-1.2,123.5,7,2.4,4,CUT)
    # Edge clips retain the no-hole probe PCB without touching the sensor face.
    for yy in (119.8,133.1): box(bracket,"Board_edge_retainer",28,yy,126.7,15,1.1,2.7,JOIN)
    color(bracket,"blue")
    REPORT['parts']=[]
    for occ in ROOT.occurrences:
        bb=occ.boundingBox
        REPORT['parts'].append({'name':occ.component.name,'visible':occ.isLightBulbOn,
            'min_mm':[bb.minPoint.x*10,bb.minPoint.y*10,bb.minPoint.z*10],
            'max_mm':[bb.maxPoint.x*10,bb.maxPoint.y*10,bb.maxPoint.z*10]})
    output=CAD/'reference/iz2k-flip-clock/derived'
    exp=DESIGN.exportManager
    REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(output/'module24_hall_motor_r02.f3d')))
    REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(output/'module24_hall_motor_r02.step')))
    (output/'r02-module.json').write_text(json.dumps(REPORT,indent=2))
    for c in DESIGN.allComponents:
        for sk in c.sketches: sk.isVisible=False
        for p in c.constructionPlanes:p.isLightBulbOn=False
    cam=APP.activeViewport.camera
    cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation
    cam.isFitView=True
    APP.activeViewport.camera=cam
    adsk.doEvents(); APP.activeViewport.refresh(); adsk.doEvents()
    APP.activeViewport.saveAsImageFile(str(output/'module24_hall_motor_r02.png'),1800,1100)
    APP.userInterface.messageBox("Side Hall, retained magnet, buried motor mount and complete drum module created. Static checks remain required.")


def check_module():
    global DESIGN, ROOT
    DESIGN=fusion.Design.cast(APP.activeProduct); ROOT=DESIGN.rootComponent
    if not any(o.component.name=="AD-MP-025_IDLER_GEAR_ROUND_BORE" for o in ROOT.occurrences):
        raise RuntimeError("Open the corrected module before its interference check.")
    adsk.doEvents()
    selected=core.ObjectCollection.create()
    for occ in ROOT.allOccurrences:
        for body in occ.bRepBodies:
            if body.isVisible: selected.add(body)
    data={"scope":"visible module B-Rep bodies, one static pose", "body_count":selected.count,
          "interferences":[], "bounds":[]}
    out=CAD/'reference/iz2k-flip-clock/derived/module-qa.json'
    out.write_text(json.dumps(data,indent=2))
    inp=DESIGN.createInterferenceInput(selected);inp.areCoincidentFacesIncluded=False
    results=DESIGN.analyzeInterference(inp)
    if results:
        for r in results:
            def label(e):
                return (e.assemblyContext.fullPathName+'/' if e.assemblyContext else '')+e.name
            data['interferences'].append({'a':label(r.entityOne),'b':label(r.entityTwo),'volume_mm3':r.interferenceBody.volume*1000, 'min_mm':[r.interferenceBody.boundingBox.minPoint.x*10,r.interferenceBody.boundingBox.minPoint.y*10,r.interferenceBody.boundingBox.minPoint.z*10], 'max_mm':[r.interferenceBody.boundingBox.maxPoint.x*10,r.interferenceBody.boundingBox.maxPoint.y*10,r.interferenceBody.boundingBox.maxPoint.z*10]})
    for occ in ROOT.occurrences:
        bb=occ.preciseBoundingBox
        if bb:
            data['bounds'].append({'name':occ.component.name,'visible':occ.isLightBulbOn,
                'min_mm':[bb.minPoint.x*10,bb.minPoint.y*10,bb.minPoint.z*10],
                'max_mm':[bb.maxPoint.x*10,bb.maxPoint.y*10,bb.maxPoint.z*10]})
    data['status']='checked_not_accepted'
    out.write_text(json.dumps(data,indent=2))
    APP.userInterface.messageBox('Module interference report written; inspect before integration.')



def wide_mechanism():
    global DESIGN, ROOT, REPORT
    output=CAD/'reference/iz2k-flip-clock/derived'
    APP.importManager.importToNewDocument(APP.importManager.createFusionArchiveImportOptions(str(output/'module24_hall_motor_r02.f3d')))
    source=fusion.Design.cast(APP.activeProduct)
    mgr=fusion.TemporaryBRepManager.get()
    skip=('AD-MP-021','AD-PCB-HALL','AD-EC-DRV5023','AD-MP-024')
    records=[]
    for occ in source.rootComponent.occurrences:
        if not occ.isVisible or occ.component.name.startswith(skip):continue
        bodies=[(b.name,mgr.copy(b)) for b in occ.bRepBodies if b.isVisible]
        records.append((occ.component.name,bodies))
    APP.documents.add(core.DocumentTypes.FusionDesignDocumentType)
    DESIGN=fusion.Design.cast(APP.activeProduct); DESIGN.designType=fusion.DesignTypes.DirectDesignType
    ROOT=DESIGN.rootComponent
    ROOT.attributes.add('AgentDock','design_name','AgentDock_R03_Wide82_RecessedHall_Review')
    REPORT={'revision':'R03','status':'building','source_flap_width_mm':30,'flap_width_target_mm':82,
            'half_span_extension_mm':26,'slot_pitch_mm':120,'nominal_hall_face_gap_mm':1.7,
            'lead_bend_angle_deg':90,'lead_bend_center_radius_target_mm':1,
            'lead_straight_before_bend_target_mm':5.175,
            'hall_board_plane':'YZ; long edge extends rearwards; connector faces inward behind drum',
            'unvalidated':['lead forming process','harness mating volume','widened flap stiffness and release','magnetic gap margin','transmission backlash and phase']}
    colors(); delta=26
    def translate(temp,dx):
        m=core.Matrix3D.create();m.translation=core.Vector3D.create(dx/10,0,0);mgr.transform(temp,m)
    def stretch(c,temp,name):
        bb=temp.boundingBox
        if bb.maxPoint.x<=-1:
            translate(temp,-delta);b=c.bRepBodies.add(temp);b.name=name;return
        if bb.minPoint.x>=1:
            translate(temp,delta);b=c.bRepBodies.add(temp);b.name=name;return
        pieces=[]
        for lo,hi,shift,scale in ((-100,-10,-delta,False),(-10,10,0,True),(10,100,delta,False)):
            clip=mgr.createBox(core.OrientedBoundingBox3D.create(point((lo+hi)/2,125,100),core.Vector3D.create(1,0,0),core.Vector3D.create(0,1,0),(hi-lo)/10,30,30))
            t=mgr.copy(temp)
            try:
                ok=mgr.booleanOperation(t,clip,fusion.BooleanTypes.IntersectionBooleanType)
            except RuntimeError:continue
            if not ok or t.volume<1e-10:continue
            if shift:translate(t,shift)
            b=c.bRepBodies.add(t);b.name=name
            if scale:
                entities=core.ObjectCollection.create();entities.add(b)
                inp=c.features.scaleFeatures.createInput(entities,c.originConstructionPoint,core.ValueInput.createByReal(1))
                inp.setToNonUniform(core.ValueInput.createByReal(3.6),core.ValueInput.createByReal(1),core.ValueInput.createByReal(1))
                c.features.scaleFeatures.add(inp)
            pieces.append(b)
        if len(pieces)>1:
            tools=core.ObjectCollection.create()
            for b in pieces[1:]:tools.add(b)
            ci=c.features.combineFeatures.createInput(pieces[0],tools);ci.operation=JOIN
            c.features.combineFeatures.add(ci)
    for name,bodies in records:
        _,c=component(name,'AUTHOR_GEOMETRY_AXIAL_SPAN_ADAPTED_82MM')
        if name.startswith(('flap_24_','bridge_24','axle_')):
            for bn,temp in bodies:stretch(c,temp,bn)
            if name.startswith('flap_24_') and c.bRepBodies.count>1:
                bs=list(c.bRepBodies);ts=core.ObjectCollection.create()
                for b in bs[1:]:ts.add(b)
                ci=c.features.combineFeatures.createInput(bs[0],ts);ci.operation=JOIN;c.features.combineFeatures.add(ci)
        else:
            dx=delta if name.startswith(('support R','flapholder_24_08','bearing_34','AD-MP-022','AD-MP-023','AD-EC-9098')) else -delta
            for bn,temp in bodies:
                translate(temp,dx)
                if name in ('gear-stepper_06','28BYJ-48-stepper_35'):
                    turn=core.Matrix3D.create();turn.setToRotation(math.radians(5),core.Vector3D.create(1,0,0),point(0,127,55.003038133));mgr.transform(temp,turn)
                b=c.bRepBodies.add(temp);b.name=bn
        color(c,'light' if name.startswith('flap_24_') else 'orange' if any(t in name for t in ('gear','flapholder','IDLER_GEAR','INDEX_CARRIER','RETAINER')) else 'gray')
        adsk.doEvents()
    _,mount=component('AD-MP-031_WIDE_MODULE_MOTOR_AND_BEARING_FRAME')
    box(mount,'Foot',-54,98,3,112,49,3)
    box(mount,'Motor_flange',-45,102,6,4,45,56,JOIN)
    for x in (-45,41):box(mount,'Bearing_pedestal',x,117,6,4,20,93.01,JOIN)
    cylinder_x(mount,'Motor_shaft_clearance',-46,127,55.003038133,10,6,CUT)
    cylinder_x(mount,'Idler_M5_clearance',-46,127,91.003038133,5.3,6,CUT)
    for y,z in ((108.054167,51.639719),(141.939167,42.876719)):
        dy=y-127;dz=z-55.003038133;t=math.radians(5)
        yy=127+dy*math.cos(t)-dz*math.sin(t);zz=55.003038133+dy*math.sin(t)+dz*math.cos(t)
        cylinder_x(mount,'Motor_ear_M4_clearance',-46,yy,zz,4.4,6,CUT)
    box(mount,'Motor_front_casing_relief',-41.65,102,6,1,45,57,CUT)
    for x in (-50,55):
        for y in (103,142):cylinder(mount,'Base_M3_clearance',x,y,2.5,3.4,4,CUT)
    color(mount,'blue')
    probe,pc=import_step('AD-PCB-HALL_VERTICAL_RECESSED','pcb/hall-probe_current.step')
    mat=core.Matrix3D.create()
    mat.setWithCoordinateSystem(point(57.3,131.75,139.75),core.Vector3D.create(0,0,-1),core.Vector3D.create(0,-1,0),core.Vector3D.create(-1,0,0))
    probe.transform2=mat
    for occ in ROOT.allOccurrences:
        if occ.fullPathName.startswith(probe.fullPathName) and ('TO-92' in occ.component.name or occ.component.name=='U1'):occ.isLightBulbOn=False
    _,sensor=component('AD-EC-DRV5023_LPG_90DEG_FORMED','TI_NOMINAL_PACKAGE_CUSTOM_FORMING_TARGET')
    box(sensor,'Marked_sensing_face_X53_5',53.5,125.425,131.75,1.52,3.15,4)
    for z in (132.48,133.75,135.02):
        sk=c_sensor=sensor.sketches.add(plane(sensor,z-.2));sk.name='90deg_lead_R1_target'
        ln=sk.sketchCurves.sketchLines;ar=sk.sketchCurves.sketchArcs
        a=point(54.04,128.575);b=point(54.48,128.575);c=point(54.48,133.75)
        d=point(55.26,134.53);e=point(59.2,134.53);f=point(59.2,134.97);g=point(55.26,134.97);h=point(54.04,133.75)
        ln.addByTwoPoints(a,b);ln.addByTwoPoints(b,c)
        ar.addByThreePoints(c,point(55.26-.78/math.sqrt(2),133.75+.78/math.sqrt(2)),d)
        ln.addByTwoPoints(d,e);ln.addByTwoPoints(e,f);ln.addByTwoPoints(f,g)
        ar.addByThreePoints(g,point(55.26-1.22/math.sqrt(2),133.75+1.22/math.sqrt(2)),h)
        ln.addByTwoPoints(h,a)
        extrude(sensor,sk,'Lead_90deg_R1',.4)
    color(sensor,'black')
    _,fixed=component('AD-MP-032_HALL_FIXED_SHELF')
    box(fixed,'Support_attachment',44,132,140.2,8.5,7,2)
    for y in (134,137):cylinder(fixed,'M2_pilot',51,y,140,1.6,3,CUT)
    color(fixed,'blue')
    _,pod=component('AD-MP-033_HALL_RECESSED_CARRIAGE','SLIDING_CARRIAGE_WITH_SEPARATE_FIXED_SHELF')
    box(pod,'Pod_shell',52.8,124.5,126,6.8,27,15.5)
    box(pod,'Board_and_lead_cavity',53.9,125.2,127.05,6.1,25.6,13.2,CUT)
    cylinder_x(pod,'Rotating_shaft_tip_clearance',52.5,127,127.003038133,4.2,2,CUT)
    box(pod,'Sensor_head_window',52.5,125.1,131.4,3,3.9,4.7,CUT)
    box(pod,'Inward_connector_window',52.5,144.5,129.3,4,4.5,9,CUT)
    box(pod,'Rear_tab_riser',58.6,132,141.5,1,7,3,JOIN)
    box(pod,'Adjustment_tab',45,132,142.5,14.6,7,2,JOIN)
    for y in (134,137):box(pod,'Axial_adjustment_slot',48,y-1.1,142.3,7,2.2,2.5,CUT)
    color(pod,'blue')
    _,cover=component('AD-MP-034_HALL_REAR_COVER')
    box(cover,'Removable_cover',59.7,124.5,126,1.2,27,15.5)
    carrier=next(o.component for o in ROOT.occurrences if o.component.name=='AD-MP-022_DRUM_SIDE_INDEX_CARRIER')
    box(carrier,'Magnet_cover_seating_relief',48,124,136.4,4,6,1.2,CUT)
    color(cover,'blue')
    # Mounting width includes the recessed cover; close this budget before shell integration.
    REPORT['nominal_mechanism_width_mm']=60.9+54
    REPORT['display_to_slot_pitch_ratio']=82/120
    REPORT['lead_neutral_length_target_mm']=5.175+math.pi/2+3.94
    REPORT['parts']=[]
    for occ in ROOT.occurrences:
        for body in occ.bRepBodies:body.name=occ.component.name+'/'+body.name
        bb=occ.preciseBoundingBox
        if bb:REPORT['parts'].append({'name':occ.component.name,'min_mm':[bb.minPoint.x*10,bb.minPoint.y*10,bb.minPoint.z*10],'max_mm':[bb.maxPoint.x*10,bb.maxPoint.y*10,bb.maxPoint.z*10]})
    for c in DESIGN.allComponents:
        for sk in c.sketches:sk.isVisible=False
        for p in c.constructionPlanes:p.isLightBulbOn=False
    exp=DESIGN.exportManager
    REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(output/'module24_wide82_recessed_hall_r03.f3d')))
    REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(output/'module24_wide82_recessed_hall_r03.step')))
    REPORT['status']='created_pending_static_and_motion_review'
    (output/'r03-module.json').write_text(json.dumps(REPORT,indent=2))
    for label,orient in [('iso',core.ViewOrientations.IsoTopRightViewOrientation),('front',core.ViewOrientations.FrontViewOrientation),('top',core.ViewOrientations.TopViewOrientation),('right',core.ViewOrientations.RightViewOrientation)]:
        cam=APP.activeViewport.camera;cam.viewOrientation=orient;cam.isFitView=True;APP.activeViewport.camera=cam
        adsk.doEvents();APP.activeViewport.refresh();adsk.doEvents()
        APP.activeViewport.saveAsImageFile(str(output/f'r03_{label}.png'),1800,1100)
    for occ in ROOT.occurrences:
        if occ.component.name in ('AD-MP-033_HALL_RECESSED_CARRIAGE','AD-MP-034_HALL_REAR_COVER'):occ.isLightBulbOn=False
    cam=APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;APP.activeViewport.camera=cam
    adsk.doEvents();APP.activeViewport.refresh();adsk.doEvents();APP.activeViewport.saveAsImageFile(str(output/'r03_hall_cutaway.png'),1800,1100)
    for occ in ROOT.occurrences:
        if occ.component.name in ('AD-MP-033_HALL_RECESSED_CARRIAGE','AD-MP-034_HALL_REAR_COVER'):occ.isLightBulbOn=True
    APP.userInterface.messageBox('R03 wide flap and vertical recessed Hall concept saved; review clearances before release.')



def integrate_r03():
    global DESIGN,ROOT,REPORT
    source=OUTPUT/'AgentDock_R01_20261025_125639.f3d'
    APP.importManager.importToNewDocument(APP.importManager.createFusionArchiveImportOptions(str(source)))
    DESIGN=fusion.Design.cast(APP.activeProduct);ROOT=DESIGN.rootComponent;doc=APP.activeDocument
    REPORT={'revision':'R03','status':'integrating','superseded':[],'module_offsets_mm':[56.55,176.55,296.55]}
    for occ in ROOT.occurrences:
        if occ.component.name.startswith(('AD-MA-020','AD-EC-030_MOTOR','AD-PCB-HALL_','AD-MP-030_RADIAL','REVIEW_ONLY_CLEARANCE','AD-WH_ROUTE')):
            occ.isLightBulbOn=False;REPORT['superseded'].append(occ.component.name)
    shells=[o for o in ROOT.occurrences if o.component.name.startswith(('AD-MP-001','AD-MP-002','AD-MP-003','AD-MP-004'))]
    for occ in shells:
        c=occ.component;left=c.name.endswith('_L')
        if 'LID' in c.name:
            for cx in ((60,) if left else (180,300)):
                for xx in (cx-47,cx+41):box(c,'Close_R01_support_passage',xx,118.6,68,6.8,10.8,3,JOIN)
                off=cx-3.45
                box(c,'R03_left_gear_and_frame_passage',off-49,111,67.5,10,32,5,CUT)
                box(c,'R03_right_bearing_frame_passage',off+40,116,67.5,6,22,5,CUT)
        if 'BASE' in c.name:
            for cx in ((60,) if left else (180,300)):
                for xx in (cx-3.45-50,cx-3.45+55):
                    for yy in (103,142):cylinder(c,'Module_fixing_pilot_TARGET',xx,yy,.8,2.5,3,CUT)
    first,comp=component('AD-MA-100_COMPLETE_WIDE_FLIP_MODULE','R03_SOURCE_DERIVATIVE_WITH_RECESSED_HALL',(0,0,0))
    src=CAD/'reference/iz2k-flip-clock/derived/module24_wide82_recessed_hall_r03.f3d'
    result=APP.importManager.importToTarget2(APP.importManager.createFusionArchiveImportOptions(str(src)),comp)
    if result is None:raise RuntimeError('Native module import returned no objects')
    tm=core.Matrix3D.create();tm.translation=core.Vector3D.create(5.655,0,0);first.transform2=tm
    if DESIGN.snapshots.hasPendingSnapshot:DESIGN.snapshots.add()
    for x in (176.55,296.55):
        tm=core.Matrix3D.create();tm.translation=core.Vector3D.create(x/10,0,0);ROOT.occurrences.addExistingComponent(comp,tm)
    for c in DESIGN.allComponents:
        for sk in c.sketches:sk.isVisible=False
        for cp in c.constructionPlanes:cp.isLightBulbOn=False
    DESIGN.activateRootComponent();adsk.doEvents()
    exp=DESIGN.exportManager
    REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(OUTPUT/'AgentDock_R03_WideFlip_RecessedHall.f3d')))
    REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(OUTPUT/'AgentDock_R03_WideFlip_RecessedHall.step')))
    for label,orient in [('assembled',core.ViewOrientations.IsoTopRightViewOrientation),('front',core.ViewOrientations.FrontViewOrientation),('top',core.ViewOrientations.TopViewOrientation),('right',core.ViewOrientations.RightViewOrientation)]:
        cam=APP.activeViewport.camera;cam.viewOrientation=orient;cam.isFitView=True;APP.activeViewport.camera=cam
        adsk.doEvents();APP.activeViewport.refresh();adsk.doEvents();APP.activeViewport.saveAsImageFile(str(OUTPUT/f'R03_{label}.png'),1800,1100)
    for occ in shells:occ.isLightBulbOn=False
    cam=APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;APP.activeViewport.camera=cam
    adsk.doEvents();APP.activeViewport.refresh();adsk.doEvents();APP.activeViewport.saveAsImageFile(str(OUTPUT/'R03_internal.png'),1800,1100)
    for occ in shells:occ.isLightBulbOn=True
    REPORT['module_occurrences']=sum(1 for o in ROOT.occurrences if o.component==comp)
    REPORT['flap_occurrences']=sum(1 for o in ROOT.allOccurrences if o.component.name.startswith('flap_24_'))
    REPORT['feature_health']=[]
    for item in DESIGN.timeline:
        if item.healthState!=fusion.FeatureHealthStates.HealthyFeatureHealthState:REPORT['feature_health'].append({'name':item.name,'message':item.errorOrWarningMessage})
    REPORT['status']='three_slot_review_assembly_created_interfaces_open'
    for project in APP.data.dataProjects:
        if project.name=='AgentDock':REPORT['cloud_save_requested']=doc.saveAs('AgentDock_R03_WideFlip_RecessedHall',project.rootFolder,'R03 review: 82 mm full flap modules, buried motors and recessed vertical Hall probes. Not a fabrication release.','');break
    (OUTPUT/'r03-integration.json').write_text(json.dumps(REPORT,indent=2))
    adsk.doEvents();APP.activeViewport.refresh();adsk.doEvents()
    APP.userInterface.messageBox('R03 three-slot review assembly saved with 72 actual flaps, three motors and recessed Hall probes.')


def capture_hall_detail():
    global DESIGN,ROOT
    DESIGN=fusion.Design.cast(APP.activeProduct);ROOT=DESIGN.rootComponent
    keep=('AD-PCB-HALL_VERTICAL','AD-EC-DRV5023','AD-MP-022','AD-MP-023','AD-EC-9098','AD-MP-032')
    visible=[(o,o.isLightBulbOn) for o in ROOT.occurrences]
    for o,v in visible:o.isLightBulbOn=o.component.name.startswith(keep)
    for label,orient in [('hall_detail',core.ViewOrientations.IsoTopRightViewOrientation),('hall_front_detail',core.ViewOrientations.IsoTopLeftViewOrientation)]:
        cam=APP.activeViewport.camera;cam.viewOrientation=orient;cam.isFitView=True;APP.activeViewport.camera=cam
        adsk.doEvents();APP.activeViewport.refresh();adsk.doEvents();APP.activeViewport.saveAsImageFile(str(CAD/f'reference/iz2k-flip-clock/derived/r03_{label}.png'),1500,1000)
    for o,v in visible:o.isLightBulbOn=v
    APP.userInterface.messageBox('Hall close-up views captured from native geometry.')


def inspect_integrated():
    global DESIGN, ROOT
    APP.importManager.importToNewDocument(APP.importManager.createFusionArchiveImportOptions(str(OUTPUT/'AgentDock_R03_WideFlip_RecessedHall.f3d')))
    DESIGN=fusion.Design.cast(APP.activeProduct);ROOT=DESIGN.rootComponent
    DESIGN.computeAll();adsk.doEvents()
    rows=[]
    for o in ROOT.allOccurrences:
        if o.component.name.startswith(('AD-MP-001','AD-MP-002','AD-MP-003','AD-MP-004','AD-PCB-MAIN','AD-PCB-VOICE','AD-PCB-MIC','AD-MA-100','28BYJ','AD-MP-031','AD-MP-033')) or o.assemblyContext and o.assemblyContext.component.name.startswith('AD-MA-100'):
            bb=o.preciseBoundingBox
            if not bb:
                rows.append({'path':o.fullPathName,'bounds':None,'visible':o.isVisible,'children':o.childOccurrences.count,'bodies':o.bRepBodies.count});continue
            rows.append({'path':o.fullPathName,'matrix':o.transform2.asArray(),'min':[bb.minPoint.x*10,bb.minPoint.y*10,bb.minPoint.z*10],'max':[bb.maxPoint.x*10,bb.maxPoint.y*10,bb.maxPoint.z*10]})
    (OUTPUT/'r03-assembly-bounds.json').write_text(json.dumps(rows,indent=2))
    groups=[[],[]]
    for o in ROOT.allOccurrences:
        for b in o.bRepBodies:
            if b.isVisible and b.preciseBoundingBox:groups[0 if o.fullPathName.startswith('AD-MA-100') else 1].append((o.fullPathName,b,b.preciseBoundingBox))
    mgr=fusion.TemporaryBRepManager.get();clashes=[];pairs=0
    for ap,a,ab in groups[0]:
        for bp,b,bb in groups[1]:
            if min(ab.maxPoint.x,bb.maxPoint.x)-max(ab.minPoint.x,bb.minPoint.x)<1e-5 or min(ab.maxPoint.y,bb.maxPoint.y)-max(ab.minPoint.y,bb.minPoint.y)<1e-5 or min(ab.maxPoint.z,bb.maxPoint.z)-max(ab.minPoint.z,bb.minPoint.z)<1e-5:continue
            pairs+=1;t=mgr.copy(a);u=mgr.copy(b)
            try:
                ok=mgr.booleanOperation(t,u,fusion.BooleanTypes.IntersectionBooleanType)
                if ok and t.volume*1000>.005:clashes.append({'module':ap+'/'+a.name,'other':bp+'/'+b.name,'volume_mm3':t.volume*1000})
            except RuntimeError as e:clashes.append({'module':ap,'other':bp,'check_error':str(e)})
    data={'scope':'reopened native archive; module bodies against visible non-module assembly bodies, single pose','broad_phase_pairs':pairs,'interferences':clashes,'module_body_count':len(groups[0]),'other_body_count':len(groups[1]),'flap_count':sum(1 for o in ROOT.allOccurrences if o.component.name.startswith('flap_24_')),'motion_validated':False}
    (OUTPUT/'r03-reopen-interface-qa.json').write_text(json.dumps(data,indent=2))
    cam=APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;APP.activeViewport.camera=cam
    adsk.doEvents();APP.activeViewport.refresh();adsk.doEvents()
    APP.userInterface.messageBox('Reopened archive and assembly-interface interference evidence saved.')


def export_review(doc, shell):
    DESIGN.activateRootComponent()
    APP.userInterface.activeSelections.clear()
    for c in DESIGN.allComponents:
        for sk in c.sketches:
            sk.isVisible = False
        for p in c.constructionPlanes:
            p.isLightBulbOn = False
    adsk.doEvents()
    root_visible = [(o, o.isLightBulbOn) for o in ROOT.occurrences]
    camera = APP.activeViewport.camera
    camera.viewOrientation = core.ViewOrientations.IsoTopRightViewOrientation
    camera.isFitView = True
    APP.activeViewport.camera = camera
    APP.activeViewport.fit()
    APP.activeViewport.refresh()
    APP.activeViewport.saveAsImageFile(str(OUTPUT / "R01_assembled.png"), 1800, 1100)
    for occ in shell:
        occ.isLightBulbOn = False
    APP.activeViewport.refresh()
    APP.activeViewport.saveAsImageFile(str(OUTPUT / "R01_internal_layout.png"), 1800, 1100)
    for occ, visible in root_visible:
        occ.isLightBulbOn = visible
    for label, orientation in (("top", core.ViewOrientations.TopViewOrientation),
                               ("front", core.ViewOrientations.FrontViewOrientation),
                               ("right", core.ViewOrientations.RightViewOrientation)):
        cam = APP.activeViewport.camera
        cam.viewOrientation = orientation
        cam.isFitView = True
        APP.activeViewport.camera = cam
        APP.activeViewport.refresh()
        APP.activeViewport.saveAsImageFile(str(OUTPUT / f"R01_{label}.png"), 1800, 1100)
    camera.isFitView = True
    APP.activeViewport.camera = camera
    exp = DESIGN.exportManager
    archive = OUTPUT / (REPORT["run_id"] + ".f3d")
    step = OUTPUT / (REPORT["run_id"] + ".step")
    REPORT["archive_export_ok"] = exp.execute(exp.createFusionArchiveExportOptions(str(archive)))
    REPORT["step_export_ok"] = exp.execute(exp.createSTEPExportOptions(str(step)))
    REPORT["archive"] = str(archive)
    REPORT["step"] = str(step)
    REPORT["timeline_features"] = DESIGN.timeline.count
    REPORT["occurrence_count"] = ROOT.allOccurrences.count
    REPORT["shell_bounds_mm"] = []
    for occ in shell:
        bb = occ.boundingBox
        REPORT["shell_bounds_mm"].append({"name": occ.component.name,
            "min": [10 * bb.minPoint.x, 10 * bb.minPoint.y, 10 * bb.minPoint.z],
            "max": [10 * bb.maxPoint.x, 10 * bb.maxPoint.y, 10 * bb.maxPoint.z]})
    for project in APP.data.dataProjects:
        if project.name == "AgentDock":
            REPORT["cloud_save_requested"] = doc.saveAs(REPORT["run_id"], project.rootFolder,
                "R01 spatial review; unresolved interfaces explicitly named. Not a manufacturing release.", "")
            break


def run(context):
    global APP, DESIGN, ROOT, REPORT
    APP = core.Application.get()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    mode = OUTPUT / "operation.txt"
    if mode.exists() and mode.read_text().strip().startswith('r29_'):
        try:
            import importlib.util, sys
            canonical = PACKAGE.parents[3] / 'agentdock-hardware' / 'cad/tools/AgentDockCAD/AgentDockCAD.py'
            spec=importlib.util.spec_from_file_location('agentdock_canonical_r29',canonical)
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run_mode(mode.read_text().strip())
        except Exception:
            (OUTPUT/'r29-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r28_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r28',Path(__file__).with_name('r28_trials.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r28-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r27_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r27',Path(__file__).with_name('r27_selector.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r27-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r26_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r26',Path(__file__).with_name('r26_magnet_retention.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r26-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r25_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r25',Path(__file__).with_name('r25_magnet.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r25-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r24_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r24',Path(__file__).with_name('r24_reader.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r24-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r23_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r23',Path(__file__).with_name('r23_st.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r23-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r22_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r22',Path(__file__).with_name('r22_cards.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r22-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r21_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r21',Path(__file__).with_name('r21_usb.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r21-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r20_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r20',Path(__file__).with_name('r20_idler.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r20-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r19_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r19',Path(__file__).with_name('r19_shaft.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r19-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r18_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r18',Path(__file__).with_name('r18_retention.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r18-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r17_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r17',Path(__file__).with_name('r17_frame.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r17-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r16_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r16',Path(__file__).with_name('r16_switches.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r16-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r15_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r15',Path(__file__).with_name('r15_kemet.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r15-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r14_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r14',Path(__file__).with_name('r14_ti_complete.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r14-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r13_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r13',Path(__file__).with_name('r13_retention.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r13-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r12_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r12',Path(__file__).with_name('r12_hall.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r12-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r11_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r11',Path(__file__).with_name('r11_ti_parts.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r11-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r10_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r10',Path(__file__).with_name('r10_resistors.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r10-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r09_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r09',Path(__file__).with_name('r09_mic_usb.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r09-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r08_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r08',Path(__file__).with_name('r08_vendor_parts.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r08-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r07_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r07',Path(__file__).with_name('r07_interconnect.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r07-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r06_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r06',Path(__file__).with_name('r06_components.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r06-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r05_'):
        try:
            import importlib.util, sys
            spec=importlib.util.spec_from_file_location('agentdock_r05',Path(__file__).with_name('r05_compact.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r05-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip().startswith('r04_'):
        try:
            import importlib.util
            spec=importlib.util.spec_from_file_location('agentdock_r04',Path(__file__).with_name('r04_tall.py'))
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            import sys
            mod.run(sys.modules[__name__],mode.read_text().strip())
        except Exception:
            (OUTPUT/'r04-error.txt').write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    if mode.exists() and mode.read_text().strip() in ("inspect", "inspect_source", "extract_mechanism", "correct_mechanism", "check_module", "wide_mechanism", "integrate_r03", "capture_hall_detail", "inspect_integrated"):
        try:
            if mode.read_text().strip() == "inspect_integrated":
                inspect_integrated()
            elif mode.read_text().strip() == "integrate_r03":
                integrate_r03()
            elif mode.read_text().strip() == "capture_hall_detail":
                capture_hall_detail()
            elif mode.read_text().strip() == "wide_mechanism":
                wide_mechanism()
            elif mode.read_text().strip() == "check_module":
                check_module()
            elif mode.read_text().strip() == "correct_mechanism":
                correct_mechanism()
            elif mode.read_text().strip() == "extract_mechanism":
                extract_mechanism()
            elif mode.read_text().strip() == "inspect_source":
                inspect_source()
            else:
                inspect_current()
        except Exception:
            (OUTPUT / "geometry-qa-error.txt").write_text(traceback.format_exc())
            APP.userInterface.messageBox(traceback.format_exc())
        return
    REPORT = {"run_id": "AgentDock_R01_" + datetime.datetime.now().strftime("%Y%m%d_%H%M%S"),
              "status": "building", "warnings": [], "source": str(Path(__file__))}
    try:
        doc = APP.documents.add(core.DocumentTypes.FusionDesignDocumentType)
        DESIGN = fusion.Design.cast(APP.activeProduct)
        DESIGN.designType = fusion.DesignTypes.ParametricDesignType
        DESIGN.unitsManager.distanceDisplayUnits = fusion.DistanceUnits.MillimeterDistanceUnits
        ROOT = DESIGN.rootComponent
        ROOT.attributes.add("AgentDock", "release_status", "R01_REVIEW_NOT_FOR_PRINT")
        for name, v, note in (("case_w", 360, "Provisional visualization width"),
            ("case_d", 180, "Provisional depth"), ("base_h", 68, "Base height from table datum"),
            ("lid_t", 3, "Lid panel thickness target"), ("wall_t", 2.4, "Wall thickness target"),
            ("seam_x", 121, "Permanent left/right seam; unequal split avoids center slot"),
            ("glue_gap", .3, "Provisional adhesive gap, material qualification required"),
            ("selector_travel", 8, "Target total stroke; cam path remains unresolved")):
            DESIGN.userParameters.add(name, value(v), "mm", note)
        colors()
        checkpoint("Creating four shell main parts")
        shell = build_shell()
        checkpoint("Importing current electrical assemblies")
        build_electronics()
        for i, x in enumerate((60, 180, 300), 1):
            checkpoint(f"Creating slot {i} and importing its motor and Hall reference")
            build_slot(i, x)
        reserve_envelopes()
        build_harness_routes()
        checkpoint("Checking native feature health and component bounds")
        audit_geometry()
        checkpoint("Exporting review views and native archive")
        export_review(doc, shell)
        REPORT["status"] = "spatial_review_created_with_unresolved_interfaces"
        checkpoint("Review assembly created; functional mechanisms and exact external models remain open")
        APP.userInterface.messageBox("AgentDock R01 spatial review created. See cad/fusion/build-status.json.\nUnresolved interfaces are named explicitly; this is not print-ready.")
    except Exception:
        REPORT["status"] = "failed_partial_design_retained"
        REPORT["error"] = traceback.format_exc()
        checkpoint("Stopped on API error; partial design retained")
        APP.userInterface.messageBox(REPORT["error"])
