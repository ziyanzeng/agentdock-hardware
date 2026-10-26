"""R06 external module references and selector interfaces; source qualifications remain explicit."""
import importlib.util
import json
import math
from pathlib import Path
import adsk
import adsk.core as core
import adsk.fusion as fusion

NAME='AgentDock_R06_Boards_SelectorInterfaces'
DRIVER_Y=159
DRIVER_Z=14
NKK_Y=40
NKK_Z=51
HOLES=[(-13.3,-14.7),(13.1,-14.7),(13.3,15),(-13.6,14.7)]


def run(api,mode):
    global A,M,R,Q
    A=api;M=fusion.TemporaryBRepManager.get()
    for filename,key in [('r04_tall.py','R'),('r05_compact.py','Q')]:
        sp=importlib.util.spec_from_file_location('r06_'+key,Path(__file__).with_name(filename));mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod)
        globals()[key]=mod;mod.A=A;mod.M=M
    Q.R=R;Q.OUT=A.CAD/'reference/iz2k-flip-clock/derived'
    if mode=='r06_build':build()
    elif mode=='r06_check':check()
    elif mode=='r06_present':present()
    elif mode=='r06_details':details()
    A.APP.userInterface.messageBox(mode+' completed; source and fit qualifications remain in the evidence.')


def activate():
    A.DESIGN=fusion.Design.cast(A.APP.activeProduct);A.ROOT=A.DESIGN.rootComponent


def translated(body,xyz):
    q=M.copy(body);R.move(q,xyz);return q


def writebody(c,name,t,key):
    b=c.bRepBodies.add(t);b.name=name;b.appearance=A.COLORS[key];return b


def step_records(path):
    active=A.APP.activeDocument
    A.APP.importManager.importToNewDocument(A.APP.importManager.createSTEPImportOptions(str(path)))
    doc=A.APP.activeDocument;design=fusion.Design.cast(A.APP.activeProduct)
    rows=[(o.component.name,b.name,M.copy(b)) for o in design.rootComponent.allOccurrences if o.isVisible for b in o.bRepBodies if b.isVisible]
    rows += [(design.rootComponent.name,b.name,M.copy(b)) for b in design.rootComponent.bRepBodies if b.isVisible]
    active.activate();activate();doc.close(False)
    return rows


def cut(c,tool):
    for b in list(c.bRepBodies):
        q=M.copy(b);bn=b.name;app=b.appearance
        if M.booleanOperation(q,M.copy(tool),fusion.BooleanTypes.DifferenceBooleanType):
            b.deleteMe();b=c.bRepBodies.add(q);b.name=bn;b.appearance=app


def box_tool(x,y,z,w,d,h):
    return M.createBox(core.OrientedBoundingBox3D.create(A.point(x+w/2,y+d/2,z+h/2),core.Vector3D.create(1,0,0),core.Vector3D.create(0,1,0),w/10,d/10,h/10))


def cylz(x,y,z,r,h):
    return M.createCylinderOrCone(A.point(x,y,z),r/10,A.point(x,y,z+h),r/10)


def nkk_library():
    assembly=A.APP.activeDocument
    A.APP.documents.add(core.DocumentTypes.FusionDesignDocumentType);activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    _,c=A.component('NKK_FB15ANEP4_HOUSING_NOMINAL','NKK_FB_PDF_C41_ENVELOPE_DERIVED_NOT_FACTORY_CAD')
    A.cylinder_x(c,'Body_maximum_D7_rear_length9_1',0,0,0,7,9.1)
    A.cylinder_x(c,'M5_P0_5_bushing_nominal_unthreaded',-4,0,0,5,4,A.JOIN)
    A.cylinder_x(c,'Plunger_internal_clearance',-4.1,0,0,2.9,5.6,A.CUT);A.color(c,'gray')
    _,c=A.component('NKK_FB15ANEP4_PLUNGER','NKK_FB_PDF_BARE_D2_8_PROJECTION5')
    A.cylinder_x(c,'Bare_plunger_rest',-9,0,0,2.8,5);A.color(c,'light')
    _,c=A.component('NKK_FB15ANEP4_TERMINALS','NKK_FB_PDF_PITCH2_54_PROJECTION2_7_ENVELOPE')
    for y in (-1.27,1.27):A.cylinder_x(c,'Turret_nominal',9.1,y,0,1.2,2.7)
    A.color(c,'amber')
    _,c=A.component('NKK_AT536_NUT_NOMINAL','NKK_FB_PDF_ACCESSORY_UNTHREADED')
    inp=c.constructionPlanes.createInput();inp.setByOffset(c.yZConstructionPlane,A.value(-3.2));plane=c.constructionPlanes.add(inp);plane.isLightBulbOn=False
    sk=c.sketches.add(plane);rad=7/math.sqrt(3)
    pts=[sk.modelToSketchSpace(A.point(-3.2,rad*math.cos(i*math.pi/3),rad*math.sin(i*math.pi/3))) for i in range(6)]
    for a,b in zip(pts,pts[1:]+pts[:1]):sk.sketchCurves.sketchLines.addByTwoPoints(a,b)
    A.extrude(c,sk,'Hex_nut_AF7_h1_2',1.2);A.cylinder_x(c,'Nut_nominal_bore',-3.21,0,0,5.15,1.22,A.CUT);A.color(c,'gray')
    rows=[(o.component.name,b.name,M.copy(b)) for o in A.ROOT.occurrences for b in o.bRepBodies]
    export=A.DESIGN.exportManager
    export.execute(export.createSTEPExportOptions(str(A.CAD/'library/FB15ANEP4_DATASHEET_NOMINAL.step')))
    export.execute(export.createFusionArchiveExportOptions(str(A.CAD/'library/FB15ANEP4_DATASHEET_NOMINAL.f3d')))
    doc=A.APP.activeDocument;assembly.activate();activate();doc.close(False);A.colors()
    return rows


def carrier(i,cx):
    _,c=A.component(f'AD-MP-086_DRIVER_CARRIER_{i}','PUBLIC_BOARD_HOLES_NOT_PURCHASED_LOT_VERIFIED')
    A.box(c,'Left_rail',cx-19.5,140.75,7,3,36,2)
    A.box(c,'Front_bridge',cx-19.5,141.8,7,39,5,2,A.JOIN)
    A.box(c,'Right_rail',cx+16.5,140.75,7,3,36,2,A.JOIN)
    A.box(c,'Rear_bridge',cx-19.5,171.5,7,39,5.25,2,A.JOIN)
    for hx,hy in HOLES:
        A.cylinder(c,'PCB_corner_boss',cx+hx,DRIVER_Y+hy,7,4.8,5.4,A.JOIN)
        A.cylinder(c,'M2_5_pilot_UNQUALIFIED',cx+hx,DRIVER_Y+hy,6.9,2.1,5.6,A.CUT)
    for x in (cx-21,cx+21):
        for y in (152,169):
            A.cylinder(c,'Base_mount_foot',x,y,3,6,6,A.JOIN)
            A.cylinder(c,'M3_mount_clearance',x,y,2.9,3.4,6.2,A.CUT)
    A.color(c,'blue');return c


def detector_bracket(i,cx):
    _,c=A.component(f'AD-MP-087_NKK_BRACKET_{i}','M5_PANEL_MOUNT_TARGET_2MM')
    A.box(c,'Switch_mount_plate',cx+18.5,34,47,2,12,8)
    A.cylinder_x(c,'NKK_panel_hole_D5_3',cx+18.4,NKK_Y,NKK_Z,5.3,2.2,A.CUT)
    for y in (34,44):A.box(c,'Hanging_rib',cx+18.5,y,54.9,4,2,13.1,A.JOIN)
    A.box(c,'Lid_attachment_flange',cx+14,32,65.5,14,16,2.5,A.JOIN)
    for y in (35,45):A.cylinder(c,'M2_5_bracket_clearance',cx+25,y,65.4,2.7,2.7,A.CUT)
    A.color(c,'blue');return c


def selector(i,cx):
    guide=next(o.component for o in A.ROOT.occurrences if o.component.name.startswith(f'AD-MA-040_VOICE_SELECTOR_{i}_'))
    slider=next(o.component for o in A.ROOT.occurrences if o.component.name.startswith(f'AD-MA-040_SELECTOR_SLIDER_{i}'))
    cut(guide,box_tool(cx-11.3,33.7,37.5,22.6,22.6,3))
    cut(guide,box_tool(cx-12.3,32.7,61.5,24.6,24.6,7))
    cut(guide,box_tool(cx+10.9,37.8,46.5,3.4,4.4,16.7))
    inp=slider.constructionPlanes.createInput();inp.setByOffset(slider.xZConstructionPlane,A.value(-38));p=slider.constructionPlanes.add(inp);p.isLightBulbOn=False
    sk=slider.sketches.add(p);sk.name='Detector_ramp_1_3mm_plateau'
    points=[(cx+11,38,55),(cx+12.8,38,56.5),(cx+12.8,38,62.5),(cx+11,38,62.5)]
    pts=[sk.modelToSketchSpace(A.point(*p)) for p in points]
    for a,b in zip(pts,pts[1:]+pts[:1]):sk.sketchCurves.sketchLines.addByTwoPoints(a,b)
    A.extrude(slider,sk,'NKK_side_ramp_with_overtravel_plateau',4,A.JOIN);A.color(slider,'orange')
    return guide,slider


def build():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/'AgentDock_R05_CompactFlip_4mmGap.f3d')));activate();doc=A.APP.activeDocument
    A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.REPORT={'revision':'R06','status':'building','prior_height_revision':'R05','source_qualifications':{'ULN2003':'public reference, not authenticated ELEGOO lot','NKK':'official drawing nominal derivative, not downloaded manufacturer CAD'},'hidden_superseded':[],'drivers':[],'detectors':[]};A.colors()
    for o in A.ROOT.occurrences:
        if o.component.name.startswith(('AD-EC-031_ULN2003_MODULE','AD-EC-040_FB15ANEP4','AD-MA-040_CAM_AND_SPRING_RESERVE')):
            o.isLightBulbOn=False;A.REPORT['hidden_superseded'].append(o.component.name)
    driver=step_records(A.CAD/'reference/module-models/ULN2003_PUBLIC_REFERENCE.step')
    if len(driver)!=16:raise RuntimeError('Unexpected public driver body count '+str(len(driver)))
    nkk=nkk_library();A.REPORT['nkk_library_bodies']=len(nkk)
    for i,cx in enumerate((60,180,300),1):
        wrapper,c=A.component(f'AD-EC-031_ULN2003_PUBLIC_REFERENCE_{i}','MGESTEIRO_PUBLIC_REFERENCE_NOT_AUTHENTICATED_ELEGOO')
        for cn,bn,t in driver:
            o=c.occurrences.addNewComponent(core.Matrix3D.create());sub=o.component;sub.name=cn
            key='green' if 'pcb' in cn.lower() else 'light' if 'JST' in cn else 'amber' if 'led' in cn.lower() else 'gray' if 'Pin' in cn else 'black'
            writebody(sub,bn,translated(t,(cx,DRIVER_Y,DRIVER_Z)),key)
        A.REPORT['drivers'].append({'path':wrapper.fullPathName,'bodies':len(driver),'board_origin_mm':[cx,DRIVER_Y,DRIVER_Z],'bounds_mm':R.bounds(wrapper.preciseBoundingBox)})
        carrier(i,cx)
        wrapper,c=A.component(f'AD-EC-040_NKK_FB15ANEP4_DERIVED_{i}','NKK_FB_DRAWING_NOMINAL_NOT_FACTORY_CAD')
        for cn,bn,t in nkk:
            o=c.occurrences.addNewComponent(core.Matrix3D.create());sub=o.component;sub.name=cn
            writebody(sub,bn,translated(t,(cx+20.5,NKK_Y,NKK_Z)),'light' if 'PLUNGER' in cn else 'amber' if 'TERMINAL' in cn else 'gray')
        A.REPORT['detectors'].append({'path':wrapper.fullPathName,'bodies':len(nkk),'bounds_mm':R.bounds(wrapper.preciseBoundingBox)})
        detector_bracket(i,cx);selector(i,cx)
        for o in A.ROOT.occurrences:
            if o.component.name.startswith(('AD-MP-003','AD-MP-004')):
                cut(o.component,box_tool(cx-12.4,32.6,67.5,24.8,24.8,5))
                for y in (35,45):cut(o.component,cylz(cx+25,y,67.5,1.35,5))
            if o.component.name.startswith(('AD-MP-001','AD-MP-002')):
                for x in (cx-21,cx+21):
                    for y in (152,169):cut(o.component,cylz(x,y,.8,1.25,2.3))
        A.checkpoint('R06 driver and selector interfaces '+str(i))
    A.REPORT['selector_interface_targets']={'total_stroke_mm':8,'latched_stroke_mm':6,'switch_depression_mm':1.3,'cap_mm':24,'lid_opening_mm':24.8,'guide_floor_z_mm':37.5,'full_press_slider_min_z_mm':38,'cam_follower_spring_complete':False}
    export=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=export.execute(export.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    A.REPORT['step_export_ok']=export.execute(export.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
    R.views('R06',A.OUTPUT)
    shells=[o for o in A.ROOT.occurrences if o.component.name.startswith(('AD-MP-001','AD-MP-002','AD-MP-003','AD-MP-004'))]
    for o in shells:o.isLightBulbOn=False
    cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;A.APP.activeViewport.camera=cam
    adsk.doEvents();A.APP.activeViewport.refresh();adsk.doEvents();A.APP.activeViewport.saveAsImageFile(str(A.OUTPUT/'R06_internal.png'),1800,1100)
    for o in shells:o.isLightBulbOn=True
    A.REPORT['status']='exported_pending_interface_check'
    for project in A.APP.data.dataProjects:
        if project.name=='AgentDock':A.REPORT['cloud_save_requested']=doc.saveAs(NAME,project.rootFolder,'R06 external module references, removable driver carriers and selector detector interfaces. Public/derived source qualifications remain open.','');break
    (A.OUTPUT/'r06-integration.json').write_text(json.dumps(A.REPORT,indent=2))


def check():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))));activate()
    rows=Q.bodies();new_prefix=('AD-EC-031_ULN2003_PUBLIC_REFERENCE','AD-MP-086','AD-EC-040_NKK','AD-MP-087')
    new=[r for r in rows if r[0].startswith(new_prefix)];old=[r for r in rows if not r[0].startswith(new_prefix)]
    report={'revision':'R06','scope':'new external modules and mounts against existing assembly; separate imported-board/mount and selector displacement checks','interfaces':Q.collide([new,old]),'new_body_count':len(new),'other_body_count':len(old),'physical_validation':False}
    report['driver_carriers']=Q.collide([[r for r in new if r[0].startswith('AD-MP-086')],[r for r in new if r[0].startswith('AD-EC-031')]])
    report['detector_brackets']=Q.collide([[r for r in new if r[0].startswith('AD-MP-087')],[r for r in new if r[0].startswith('AD-EC-040')]])
    report['selector_poses']=[]
    for i in (1,2,3):
        slider=[r for r in rows if r[0].startswith(f'AD-MA-040_SELECTOR_SLIDER_{i}')]
        plunger=[r for r in rows if r[0].startswith(f'AD-EC-040_NKK_FB15ANEP4_DERIVED_{i}') and 'PLUNGER' in r[0]]
        fixed=[r for r in rows if r[0].startswith((f'AD-MA-040_VOICE_SELECTOR_{i}_',f'AD-MP-087_NKK_BRACKET_{i}','AD-MP-003','AD-MP-004')) or r[0].startswith(f'AD-EC-040_NKK_FB15ANEP4_DERIVED_{i}') and 'PLUNGER' not in r[0]]
        if not slider or not plunger:raise RuntimeError('Missing selector moving parts')
        for k in range(17):
            stroke=k*.5
            # The flat circular plunger tip contacts the highest ramp position within its 1.4 mm radius.
            ramp_z=NKK_Z+1.4+stroke
            depression=max(0,min(1.3,1.8*(ramp_z-55)/1.5-.5))
            moving=[]
            for path,b,bb in slider+plunger:
                t=translated(b,(depression,0,0) if 'PLUNGER' in path else (0,0,-stroke));moving.append((path,t,t.boundingBox))
            qa=Q.collide([moving,fixed]);contact=Q.collide([moving],True)
            report['selector_poses'].append({'slot':i,'stroke_mm':stroke,'switch_depression_mm':depression,'fixed_intersections':qa['interferences'],'moving_intersections':contact['interferences'],'errors':qa['errors']+contact['errors']})
    report['visible_flap_count']=sum(1 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_'))
    report['front_gaps_mm']=[o.preciseBoundingBox.minPoint.z*10-71 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')]
    (A.OUTPUT/'r06-reopen-qa.json').write_text(json.dumps(report,indent=2))
    present()


def present():
    candidates=[]
    for doc in A.APP.documents:
        if not doc.name.startswith(NAME):continue
        d=fusion.Design.cast(doc.products.itemByProductType('DesignProductType'))
        if d and any(o.component.name.startswith('AD-EC-031_ULN2003_PUBLIC_REFERENCE_1') for o in d.rootComponent.occurrences):candidates.append(doc)
    if not candidates:raise RuntimeError('Saved R06 assembly not found')
    doc=candidates[-1];doc.activate();activate()
    report={'document':doc.name,'saved':bool(doc.dataFile)}
    if doc.dataFile:report.update({'data_file_id':doc.dataFile.id,'version':doc.dataFile.versionNumber})
    (A.OUTPUT/'r06-active-document.json').write_text(json.dumps(report,indent=2))
    cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;A.APP.activeViewport.camera=cam
    adsk.doEvents();A.APP.activeViewport.refresh();adsk.doEvents()


def details():
    present()
    state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    groups={
        'R06_driver_detail':('AD-EC-031_ULN2003_PUBLIC_REFERENCE_1','AD-MP-086_DRIVER_CARRIER_1'),
        'R06_selector_detail':('AD-MA-040_VOICE_SELECTOR_1_','AD-MA-040_SELECTOR_SLIDER_1','AD-EC-040_NKK_FB15ANEP4_DERIVED_1','AD-MP-087_NKK_BRACKET_1'),
    }
    try:
        for filename,prefixes in groups.items():
            for o,_ in state:o.isLightBulbOn=o.component.name.startswith(prefixes)
            cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;A.APP.activeViewport.camera=cam
            adsk.doEvents();A.APP.activeViewport.refresh();adsk.doEvents()
            A.APP.activeViewport.saveAsImageFile(str(A.OUTPUT/(filename+'.png')),1400,1000)
    finally:
        for o,on in state:o.isLightBulbOn=on
        present()
