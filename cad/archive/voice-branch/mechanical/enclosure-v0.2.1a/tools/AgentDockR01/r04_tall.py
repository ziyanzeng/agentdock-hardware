"""R04 geometry iteration: taller leaves and a recomputed buried-motor gear train."""
import importlib.util
import json
import math
from pathlib import Path
import adsk
import adsk.core as core
import adsk.fusion as fusion

AXIS_OLD = 127.003038133
AXIS_NEW = 155.003038133
MOTOR_Z = 55.003038133
IDLER_Z = 95.003038133
GEAR_X = -47.52510437662245


def run(api, mode):
    global A, M, OUT, FINISH
    FINISH=mode=='r04_finish'
    A=api;M=fusion.TemporaryBRepManager.get();OUT=A.CAD/'reference/iz2k-flip-clock/derived'
    if mode=='r04_finish':
        check_module()
        qa=json.loads((OUT/'r04-static-qa.json').read_text())
        if any(x.get('volume_mm3',1)>.02 for x in qa['interferences']):raise RuntimeError('Review module interferences before integration')
        gearcheck()
        qa=json.loads((OUT/'r04-gear-cycle-qa.json').read_text())
        if qa.get('errors') or qa['max_overlap_mm3']>.005:raise RuntimeError('Review gear-cycle results before integration')
        integrate();reopen()
        A.APP.userInterface.messageBox('R04 saved and re-opened: tall leaves, 3:1 gears, raised Hall and actual PCBs. Review reports remain authoritative.')
    elif mode=='r04_build':build()
    elif mode=='r04_check':check_module()
    elif mode=='r04_gearcheck':gearcheck()
    elif mode=='r04_integrate':integrate()
    elif mode=='r04_reopen':reopen()
    elif mode=='r04_present':present()


def move(body, xyz):
    tm=core.Matrix3D.create();tm.translation=core.Vector3D.create(*(x/10 for x in xyz));M.transform(body,tm)


def bounds(bb):
    return {'min':[bb.minPoint.x*10,bb.minPoint.y*10,bb.minPoint.z*10],
            'max':[bb.maxPoint.x*10,bb.maxPoint.y*10,bb.maxPoint.z*10]} if bb else None


def clip(body,lo,hi,axis):
    mid=[0,130,130];lens=[300,400,400];mid[axis]=(lo+hi)/2;lens[axis]=hi-lo
    tool=M.createBox(core.OrientedBoundingBox3D.create(A.point(*mid),core.Vector3D.create(1,0,0),core.Vector3D.create(0,1,0),*(x/10 for x in lens)))
    t=M.copy(body)
    try:ok=M.booleanOperation(t,tool,fusion.BooleanTypes.IntersectionBooleanType)
    except RuntimeError:return None
    return t if ok and t.volume>1e-10 else None


def stretch(c,body,name,axis,lo,hi,add):
    pieces=[]
    for low,high,shift,scale in ((-500,lo,0,False),(lo,hi,0,True),(hi,500,add,False)):
        t=clip(body,low,high,axis)
        if not t:continue
        xyz=[0,0,0];xyz[axis]=shift
        if scale:xyz[axis]=-lo
        move(t,xyz);b=c.bRepBodies.add(t);b.name=name
        if scale:
            es=core.ObjectCollection.create();es.add(b)
            si=c.features.scaleFeatures.createInput(es,c.originConstructionPoint,core.ValueInput.createByReal(1))
            factors=[1,1,1];factors[axis]=(hi-lo+add)/(hi-lo)
            si.setToNonUniform(*(core.ValueInput.createByReal(v) for v in factors));c.features.scaleFeatures.add(si)
            tmp=M.copy(b);b.deleteMe();xyz[axis]=lo;move(tmp,xyz);b=c.bRepBodies.add(tmp);b.name=name
        pieces.append(b)
    if len(pieces)>1:
        ts=core.ObjectCollection.create()
        for b in pieces[1:]:ts.add(b)
        ci=c.features.combineFeatures.createInput(pieces[0],ts);ci.operation=A.JOIN;c.features.combineFeatures.add(ci)


def bake_transform(c,tm):
    for b in list(c.bRepBodies):
        name=b.name;t=M.copy(b);M.transform(t,tm);b.deleteMe();q=c.bRepBodies.add(t);q.name=name


def cylx(x,y,z,r,length):
    return M.createCylinderOrCone(A.point(x,y,z),r/10,A.point(x+length,y,z),r/10)


def gears():
    app=A.APP
    app.documents.add(core.DocumentTypes.FusionDesignDocumentType)
    design=fusion.Design.cast(app.activeProduct);design.designType=fusion.DesignTypes.ParametricDesignType
    source=Path('/Users/tomzeng/Library/Application Support/Autodesk/webdeploy/production/b9041698fad88cba44b05d94f431a86999b9c5ba/Autodesk Fusion.app/Contents/Libraries/Neutron/Python/Samples/SpurGear/spurGearCreate/logic.py')
    spec=importlib.util.spec_from_file_location('autodesk_spurgear',source)
    lib=importlib.util.module_from_spec(spec);spec.loader.exec_module(lib)
    result={}
    for label,n,hole in [('MOTOR_20T',20,11.8),('IDLER_60T',60,5.2),('DRUM_60T',60,11.8)]:
        occ=design.rootComponent.occurrences.addNewComponent(core.Matrix3D.create())
        c=lib.drawGear(occ,design,'{"revision":"R04","module_mm":1}',25.4,n,.2,.02,math.radians(20),.015,hole/10)
        if not c or c.bRepBodies.count!=1:raise RuntimeError('Official gear generator failed: '+label)
        c.name='AD-GEAR_R04_'+label
        result[label]=M.copy(c.bRepBodies.item(0))
        for sk in c.sketches:sk.isVisible=False
        adsk.doEvents()
    exp=design.exportManager
    exp.execute(exp.createFusionArchiveExportOptions(str(OUT/'R04_gearset_parametric.f3d')))
    return result


def build():
    app=A.APP
    app.importManager.importToNewDocument(app.importManager.createFusionArchiveImportOptions(str(OUT/'module24_wide82_recessed_hall_r03.f3d')))
    src=fusion.Design.cast(app.activeProduct)
    records=[]
    for o in src.rootComponent.allOccurrences:
        if not o.isVisible:continue
        bs=[(b.name,M.copy(b)) for b in o.bRepBodies if b.isVisible]
        if bs:records.append((o.component.name,bs,o.fullPathName))
    gear_models=gears()
    app.documents.add(core.DocumentTypes.FusionDesignDocumentType)
    A.DESIGN=fusion.Design.cast(app.activeProduct);A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.ROOT=A.DESIGN.rootComponent
    A.REPORT={'revision':'R04','status':'building','flap_width_mm':82,'flap_height_mm':30,'flap_thickness_mm':.5,'flap_count':24,
              'pin_circle_radius_mm':14,'flapholder_outer_diameter_mm':33,'drum_axis_mm':[0,127,AXIS_NEW],
              'motor_axis_mm':[0,127,MOTOR_Z],'idler_axis_mm':[0,127,IDLER_Z],
              'gears':{'module_mm':1,'teeth':[20,60,60],'pressure_angle_deg':20,'face_width_mm':2,'backlash_generator_input_mm':.15,
                       'center_distances_mm':[40,60],'reduction_motor_to_drum':3,'direction':'same; two external meshes',
                       'motor_shaft_angle_per_page_deg':45,'drum_angle_per_page_deg':15,'source':'Autodesk installed SpurGear sample'},
              'nominal_hall_gap_mm':1.7,'hall_assembly_height_increase_mm':28,'bridge_height_increase_mm':51,
              'conservative_flap_motion_radius_mm':43.75,'conservative_bottom_z_mm':AXIS_NEW-43.75,
              'front_NFC_card_top_mm':108,'nominal_vertical_separation_from_card_mm':AXIS_NEW-43.75-108,
              'motion_validated':False,'source_leaf_geometry':'iz2k/flip-clock; hinge and edge details preserved; central leaf strip extended'}
    A.colors()
    sources={x['name']:x['source'] for x in json.loads((OUT/'adaptation.json').read_text())['parts']}
    matrices={x['path']:x['matrix'] for x in json.loads((A.OUTPUT/'source-inspection.json').read_text())['components']}
    A.REPORT['flap_hinges']=[]
    gear_core={}
    for name,bs,path in records:
        if name in ('gear_axle_05','gear-stepper_06'):
            axis=AXIS_OLD if name=='gear_axle_05' else MOTOR_Z
            t=M.copy(bs[0][1])
            for bn,q in bs[1:]:M.booleanOperation(t,M.copy(q),fusion.BooleanTypes.UnionBooleanType)
            M.booleanOperation(t,cylx(-56,127,axis,6,14),fusion.BooleanTypes.IntersectionBooleanType)
            gear_core['DRUM_60T' if name=='gear_axle_05' else 'MOTOR_20T']=t
            continue
        if name=='AD-MP-025_IDLER_GEAR_ROUND_BORE':continue
        occ,c=A.component(name,'R04_HEIGHT_ADAPTED_DERIVATIVE')
        if name.startswith('flap_24_'):
            mat=matrices[sources[name]];hy,hz=-mat[9],mat[5];norm=math.hypot(hy,hz);hy/=norm;hz/=norm;ny,nz=-hz,hy
            t=bs[0][1];v=[v.geometry for v in t.vertices]
            hp=[(p.y*hy+p.z*hz)*10 for p in v];np=[(p.y*ny+p.z*nz)*10 for p in v]
            hh=min(hp)+.25;nn=(min(np)+max(np))/2
            py,pz=hy*hh+ny*nn,hz*hh+nz*nn
            radius=math.hypot(py-127,pz-AXIS_OLD)
            if abs(radius-6.5)>.04:raise RuntimeError(f'Unexpected hinge radius {name}: {radius}')
            old=core.Matrix3D.create();old.setWithCoordinateSystem(A.point(0,py,pz),core.Vector3D.create(1,0,0),core.Vector3D.create(0,hy,hz),core.Vector3D.create(0,ny,nz))
            inv=old.copy();inv.invert();M.transform(t,inv)
            stretch(c,t,'Tall_leaf_82x30_preserved_hinge',1,2,12,15.5)
            yy=127+(py-127)*14/6.5;zz=AXIS_NEW+(pz-AXIS_OLD)*14/6.5
            tm=core.Matrix3D.create();tm.setWithCoordinateSystem(A.point(0,yy,zz),core.Vector3D.create(1,0,0),core.Vector3D.create(0,hy,hz),core.Vector3D.create(0,ny,nz));bake_transform(c,tm)
            A.REPORT['flap_hinges'].append({'name':name,'old_radius_mm':radius,'new_yz_mm':[yy,zz],'body_bounds_mm':bounds(c.bRepBodies.item(0).preciseBoundingBox)})
            A.color(c,'light')
        elif name.startswith('flapholder_24_'):
            t=bs[0][1];bb=t.boundingBox;x=bb.minPoint.x*10;length=(bb.maxPoint.x-bb.minPoint.x)*10
            holes={}
            for face in t.faces:
                g=face.geometry
                if isinstance(g,core.Cylinder) and abs(g.radius*10-.6)<.02 and abs(g.axis.x)>.99:
                    y,z=g.origin.y*10,g.origin.z*10
                    if abs(math.hypot(y-127,z-AXIS_OLD)-6.5)<.1:holes[(round(y,5),round(z,5))]=(y,z)
            if len(holes)!=24:raise RuntimeError(f'{name}: expected 24 hinge bores, got {len(holes)}')
            for y,z in holes.values():M.booleanOperation(t,cylx(x,y,z,.605,length),fusion.BooleanTypes.UnionBooleanType)
            rim=cylx(x,127,AXIS_OLD,16.5,length)
            M.booleanOperation(rim,cylx(x-.01,127,AXIS_OLD,7.8,length+.02),fusion.BooleanTypes.DifferenceBooleanType)
            M.booleanOperation(t,rim,fusion.BooleanTypes.UnionBooleanType)
            for y,z in holes.values():
                M.booleanOperation(t,cylx(x-.01,127+(y-127)*14/6.5,AXIS_OLD+(z-AXIS_OLD)*14/6.5,.6,length+.02),fusion.BooleanTypes.DifferenceBooleanType)
            move(t,(0,0,28));b=c.bRepBodies.add(t);b.name='Drum_endplate_OD33_24_holes_PCD28';A.color(c,'orange')
        elif name.startswith(('support L','support R')):
            for bn,t in bs:stretch(c,t,bn,2,139,145,23)
            tm=core.Matrix3D.create();tm.translation=core.Vector3D.create(0,0,2.8);bake_transform(c,tm);A.color(c,'gray')
        elif name=='AD-MP-031_WIDE_MODULE_MOTOR_AND_BEARING_FRAME':
            for bn,t in bs:b=c.bRepBodies.add(t);b.name=bn
            for x in (-45,41):A.box(c,'Raised_bearing_pedestal',x,117,99,4,20,28.00303811072,A.JOIN)
            A.cylinder_x(c,'Close_old_idler_hole',-45,127,91.003038133,5.31,4,A.JOIN)
            A.cylinder_x(c,'Repositioned_idler_M5_hole',-46,127,IDLER_Z,5.3,6,A.CUT);A.color(c,'blue')
        else:
            dz=0 if name=='28BYJ-48-stepper_35' else 4 if name.startswith('AD-HW-M5') else 51 if name.startswith('bridge_') else 28
            for bn,t in bs:
                move(t,(0,0,dz));b=c.bRepBodies.add(t);b.name=bn
            A.color(c,'black' if name.startswith('AD-EC-DRV') else 'blue' if name.startswith(('AD-MP-032','AD-MP-033','AD-MP-034')) else 'orange' if name.startswith(('AD-MP-022','AD-MP-023')) else 'green' if path.startswith('AD-PCB-HALL') else 'gray')
        A.checkpoint('R04 '+name)
    for label,z,phase in [('MOTOR_20T',MOTOR_Z,0),('IDLER_60T',IDLER_Z,3),('DRUM_60T',AXIS_NEW,0)]:
        _,c=A.component('AD-GEAR_R04_'+label,'AUTODESK_INVOLUTE_WITH_SOURCE_SHAFT_INTERFACE')
        t=gear_models[label]
        if phase:
            tm=core.Matrix3D.create();tm.setToRotation(math.radians(phase),core.Vector3D.create(0,0,1),A.point(0,0,0));M.transform(t,tm)
        tm=core.Matrix3D.create();tm.setWithCoordinateSystem(A.point(GEAR_X,127,z),core.Vector3D.create(0,1,0),core.Vector3D.create(0,0,1),core.Vector3D.create(1,0,0));M.transform(t,tm)
        if label in gear_core:
            b=gear_core[label]
            if label=='DRUM_60T':move(b,(0,0,28))
            if not M.booleanOperation(t,b,fusion.BooleanTypes.UnionBooleanType):raise RuntimeError('Gear core union failed')
        c.bRepBodies.add(t);A.color(c,'orange')
    # Match the source keyed axle, with a 4% radial allowance (~0.056 mm at the round shaft).
    axle=next(o for o in A.ROOT.occurrences if o.component.name=='axle_04')
    _,toolcomp=A.component('TEMP_SHAFT_FIT_TOOL')
    t=M.copy(axle.bRepBodies.item(0))
    for q in list(axle.bRepBodies)[1:]:M.booleanOperation(t,M.copy(q),fusion.BooleanTypes.UnionBooleanType)
    move(t,(0,-127,-AXIS_NEW));b=toolcomp.bRepBodies.add(t)
    es=core.ObjectCollection.create();es.add(b)
    si=toolcomp.features.scaleFeatures.createInput(es,toolcomp.originConstructionPoint,core.ValueInput.createByReal(1))
    si.setToNonUniform(core.ValueInput.createByReal(1),core.ValueInput.createByReal(1.04),core.ValueInput.createByReal(1.04));toolcomp.features.scaleFeatures.add(si)
    tool=M.copy(b);move(tool,(0,127,AXIS_NEW))
    for o in list(A.ROOT.occurrences):
        if o.component.name.startswith('flapholder_') or o.component.name=='AD-GEAR_R04_DRUM_60T':
            for body in list(o.component.bRepBodies):
                t=M.copy(body);bn=body.name;M.booleanOperation(t,M.copy(tool),fusion.BooleanTypes.DifferenceBooleanType)
                body.deleteMe();q=o.component.bRepBodies.add(t);q.name=bn
            A.color(o.component,'orange')
    next(o for o in A.ROOT.occurrences if o.component==toolcomp).deleteMe()
    bridge=next(o.component for o in A.ROOT.occurrences if o.component.name.startswith('bridge_24'))
    bs=list(bridge.bRepBodies);t=M.copy(bs[0])
    for b in bs[1:]:M.booleanOperation(t,M.copy(b),fusion.BooleanTypes.UnionBooleanType)
    for b in bs:b.deleteMe()
    bridge.bRepBodies.add(t);A.color(bridge,'gray')
    A.REPORT['shaft_radial_clearance_scale']=1.04
    A.REPORT['parts']=[{'name':o.component.name,'bounds_mm':bounds(o.preciseBoundingBox),'bodies':o.bRepBodies.count} for o in A.ROOT.occurrences]
    export_module()


def views(prefix, directory):
    for c in A.DESIGN.allComponents:
        for sk in c.sketches:sk.isVisible=False
        for p in c.constructionPlanes:p.isLightBulbOn=False
    for label,orient in [('iso',core.ViewOrientations.IsoTopRightViewOrientation),('front',core.ViewOrientations.FrontViewOrientation),('top',core.ViewOrientations.TopViewOrientation),('right',core.ViewOrientations.RightViewOrientation)]:
        cam=A.APP.activeViewport.camera;cam.viewOrientation=orient;cam.isFitView=True;A.APP.activeViewport.camera=cam
        adsk.doEvents();A.APP.activeViewport.refresh();adsk.doEvents();A.APP.activeViewport.saveAsImageFile(str(directory/f'{prefix}_{label}.png'),1800,1100)


def export_module():
    exp=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(OUT/'module24_tall82x30_hall_r04.f3d')))
    A.REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(OUT/'module24_tall82x30_hall_r04.step')))
    A.REPORT['status']='created_pending_static_and_motion_review'
    (OUT/'r04-module.json').write_text(json.dumps(A.REPORT,indent=2))
    views('r04',OUT)
    A.APP.userInterface.messageBox('R04 tall-leaf module created: 82 x 30 mm, 20/60/60 tooth gears, 3:1 reduction. Static and motion review required.')


def check_module():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(OUT/'module24_tall82x30_hall_r04.f3d')))
    A.DESIGN=fusion.Design.cast(A.APP.activeProduct);A.ROOT=A.DESIGN.rootComponent
    bodies=[(o.fullPathName,b) for o in A.ROOT.allOccurrences for b in o.bRepBodies if b.isVisible]
    data={'scope':'R04 visible bodies, single imported pose','body_count':len(bodies),'interferences':[],'motion_validated':False}
    for i,(ap,a) in enumerate(bodies):
        ab=a.preciseBoundingBox
        for bp,b in bodies[i+1:]:
            bb=b.preciseBoundingBox
            if min(ab.maxPoint.x,bb.maxPoint.x)-max(ab.minPoint.x,bb.minPoint.x)<1e-5 or min(ab.maxPoint.y,bb.maxPoint.y)-max(ab.minPoint.y,bb.minPoint.y)<1e-5 or min(ab.maxPoint.z,bb.maxPoint.z)-max(ab.minPoint.z,bb.minPoint.z)<1e-5:continue
            t=M.copy(a)
            try:
                ok=M.booleanOperation(t,M.copy(b),fusion.BooleanTypes.IntersectionBooleanType)
                if ok and t.volume*1000>.005:data['interferences'].append({'a':ap,'b':bp,'volume_mm3':t.volume*1000,'bounds_mm':bounds(t.boundingBox)})
            except RuntimeError as e:data['interferences'].append({'a':ap,'b':bp,'error':str(e)})
    (OUT/'r04-static-qa.json').write_text(json.dumps(data,indent=2))
    if not FINISH:A.APP.userInterface.messageBox('R04 static interference report written.')


def import_board(name,filename,xyz,angle):
    assembly=A.APP.activeDocument
    A.APP.importManager.importToNewDocument(A.APP.importManager.createSTEPImportOptions(str(A.CAD/'pcb'/filename)))
    pcbdoc=A.APP.activeDocument;pcb=fusion.Design.cast(A.APP.activeProduct);data=[]
    for o in pcb.rootComponent.allOccurrences:
        for b in o.bRepBodies:
            if b.isVisible:data.append((o.component.name,b.name,M.copy(b)))
    for b in pcb.rootComponent.bRepBodies:
        if b.isVisible:data.append(('PCB_ROOT',b.name,M.copy(b)))
    if not data:raise RuntimeError('No PCB solid bodies imported: '+filename)
    assembly.activate();A.DESIGN=fusion.Design.cast(A.APP.activeProduct);A.ROOT=A.DESIGN.rootComponent
    wrapper,comp=A.component(name,'CURRENT_KICAD_STEP_WITH_PACKAGE_MODELS')
    mat=core.Matrix3D.create();mat.setToRotation(math.radians(angle),core.Vector3D.create(0,0,1),A.point(0,0,0));mat.translation=core.Vector3D.create(*(v/10 for v in xyz))
    for cn,bn,t in data:
        M.transform(t,mat)
        o=comp.occurrences.addNewComponent(core.Matrix3D.create());c=o.component;c.name=cn
        b=c.bRepBodies.add(t);b.name=bn
        A.color(c,'green' if 'PCB' in cn or 'board' in bn.lower() else 'gray')
    comp.attributes.add('AgentDock','source_file',filename)
    pcbdoc.close(False)
    return {'name':name,'source':filename,'body_count':len(data),'bounds_mm':bounds(wrapper.preciseBoundingBox)}


def integrate():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/'AgentDock_R03_WideFlip_RecessedHall.f3d')))
    A.DESIGN=fusion.Design.cast(A.APP.activeProduct);A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.ROOT=A.DESIGN.rootComponent;doc=A.APP.activeDocument
    A.REPORT={'revision':'R04','module_offsets_mm':[56.55,176.55,296.55],'status':'integrating','hidden_superseded':[]}
    A.colors()
    for o in A.ROOT.occurrences:
        if o.component.name.startswith(('AD-MA-100','AD-PCB-MAIN','AD-PCB-VOICE','AD-PCB-MIC')):
            o.isLightBulbOn=False;A.REPORT['hidden_superseded'].append(o.component.name)
    shells=[o for o in A.ROOT.occurrences if o.component.name.startswith(('AD-MP-001','AD-MP-002','AD-MP-003','AD-MP-004'))]
    for o in shells:
        if 'LID' not in o.component.name:continue
        c=o.component;bb=o.preciseBoundingBox
        for x in A.REPORT['module_offsets_mm']:
            for xx,yy,w,d in [(x-49,96,10,62),(x+40,116,6,22)]:
                if xx<bb.maxPoint.x*10 and xx+w>bb.minPoint.x*10:
                    tool=M.createBox(core.OrientedBoundingBox3D.create(A.point(xx+w/2,yy+d/2,70),core.Vector3D.create(1,0,0),core.Vector3D.create(0,1,0),w/10,d/10,.5))
                    for body in list(c.bRepBodies):
                        t=M.copy(body);bn=body.name
                        if M.booleanOperation(t,M.copy(tool),fusion.BooleanTypes.DifferenceBooleanType):
                            body.deleteMe();q=c.bRepBodies.add(t);q.name=bn
                    A.color(c,'blue')
    A.REPORT['pcb_imports']=[import_board('AD-PCB-MAIN_R04_ACTUAL','mainboard_current.step',(8,10,10),90),
                             import_board('AD-PCB-VOICE_R04_ACTUAL','voice-a_current.step',(137,71,12),0),
                             import_board('AD-PCB-MIC_R04_ACTUAL','mic-a_current.step',(201,55,17),0)]
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(OUT/'module24_tall82x30_hall_r04.f3d')))
    module_doc=A.APP.activeDocument;module_design=fusion.Design.cast(A.APP.activeProduct)
    records=[(o.component.name,[(b.name,M.copy(b)) for b in o.bRepBodies if b.isVisible]) for o in module_design.rootComponent.allOccurrences if o.isVisible]
    doc.activate();A.DESIGN=fusion.Design.cast(A.APP.activeProduct);A.ROOT=A.DESIGN.rootComponent
    for idx,dx in enumerate(A.REPORT['module_offsets_mm'],1):
        wrapper,comp=A.component(f'AD-MA-104_COMPLETE_TALL_FLIP_MODULE_SLOT{idx}','R04_82x30_3TO1_WITH_RECESSED_HALL')
        for cn,bs in records:
            if not bs:continue
            o=comp.occurrences.addNewComponent(core.Matrix3D.create());c=o.component;c.name=cn
            for bn,body in bs:
                t=M.copy(body);move(t,(dx,0,0));b=c.bRepBodies.add(t);b.name=bn
            A.color(c,'light' if cn.startswith('flap_24_') else 'orange' if cn.startswith(('AD-GEAR','flapholder','AD-MP-022','AD-MP-023')) else 'blue' if cn.startswith(('AD-MP-031','AD-MP-032','AD-MP-033','AD-MP-034')) else 'black' if cn.startswith('AD-EC-DRV') else 'gray')
    module_doc.close(False)
    A.DESIGN.activateRootComponent();adsk.doEvents()
    # Re-read body bounds after insertion, not just the wrapper transform.
    A.REPORT['modules']=[{'path':o.fullPathName,'bounds_mm':bounds(o.preciseBoundingBox)} for o in A.ROOT.occurrences if o.component.name.startswith('AD-MA-104')]
    A.REPORT['visible_flap_count']=sum(1 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_'))
    if A.REPORT['visible_flap_count']!=72:raise RuntimeError('R04 expected 72 visible flaps')
    exp=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(A.OUTPUT/'AgentDock_R04_TallFlip_82x30_3to1.f3d')))
    A.REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(A.OUTPUT/'AgentDock_R04_TallFlip_82x30_3to1.step')))
    views('R04',A.OUTPUT)
    for o in shells:o.isLightBulbOn=False
    cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;A.APP.activeViewport.camera=cam
    adsk.doEvents();A.APP.activeViewport.refresh();adsk.doEvents();A.APP.activeViewport.saveAsImageFile(str(A.OUTPUT/'R04_internal.png'),1800,1100)
    for o in shells:o.isLightBulbOn=True
    cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;A.APP.activeViewport.camera=cam
    A.REPORT['status']='review_assembly_saved_not_manufacturing_release'
    for project in A.APP.data.dataProjects:
        if project.name=='AgentDock':
            A.REPORT['cloud_save_requested']=doc.saveAs('AgentDock_R04_TallFlip_82x30_3to1',project.rootFolder,'R04: 82 x 30 leaves, raised drum and Hall, 20/60/60 gear reduction. Native PCB geometry restored. Review only.','');break
    (A.OUTPUT/'r04-integration.json').write_text(json.dumps(A.REPORT,indent=2))
    adsk.doEvents();A.APP.activeViewport.refresh();adsk.doEvents()
    if not FINISH:A.APP.userInterface.messageBox('R04 three-slot assembly saved with 72 taller leaves and restored PCB geometry.')


def reopen():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/'AgentDock_R04_TallFlip_82x30_3to1.f3d')))
    A.DESIGN=fusion.Design.cast(A.APP.activeProduct);A.ROOT=A.DESIGN.rootComponent
    groups=[[],[]];report={'scope':'R04 reopened archive, module-to-rest interfaces, static pose','parts':[],'interferences':[],'motion_validated':False}
    for o in A.ROOT.allOccurrences:
        if o.isVisible:
            for b in o.bRepBodies:
                if b.isVisible:groups[0 if o.fullPathName.startswith('AD-MA-104') else 1].append((o.fullPathName,b,b.preciseBoundingBox))
    for o in A.ROOT.occurrences:
        if o.isVisible:report['parts'].append({'path':o.fullPathName,'bounds_mm':bounds(o.preciseBoundingBox)})
    for ap,a,ab in groups[0]:
        for bp,b,bb in groups[1]:
            if not ab or not bb:continue
            if min(ab.maxPoint.x,bb.maxPoint.x)-max(ab.minPoint.x,bb.minPoint.x)<1e-5 or min(ab.maxPoint.y,bb.maxPoint.y)-max(ab.minPoint.y,bb.minPoint.y)<1e-5 or min(ab.maxPoint.z,bb.maxPoint.z)-max(ab.minPoint.z,bb.minPoint.z)<1e-5:continue
            t=M.copy(a)
            try:
                ok=M.booleanOperation(t,M.copy(b),fusion.BooleanTypes.IntersectionBooleanType)
                if ok and t.volume*1000>.005:report['interferences'].append({'module':ap,'other':bp,'volume_mm3':t.volume*1000,'bounds_mm':bounds(t.boundingBox)})
            except RuntimeError as e:report['interferences'].append({'module':ap,'other':bp,'error':str(e)})
    report['module_body_count']=len(groups[0]);report['other_body_count']=len(groups[1])
    report['visible_flap_count']=sum(1 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_'))
    (A.OUTPUT/'r04-reopen-qa.json').write_text(json.dumps(report,indent=2))
    cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;A.APP.activeViewport.camera=cam
    adsk.doEvents();A.APP.activeViewport.refresh();adsk.doEvents()
    if not FINISH:A.APP.userInterface.messageBox('R04 archive re-opened; interface evidence saved.')


def gearcheck():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(OUT/'module24_tall82x30_hall_r04.f3d')))
    A.DESIGN=fusion.Design.cast(A.APP.activeProduct);A.ROOT=A.DESIGN.rootComponent
    gears={o.component.name.split('R04_')[1]:M.copy(o.bRepBodies.item(0)) for o in A.ROOT.occurrences if o.component.name.startswith('AD-GEAR_R04_')}
    result={'scope':'one tooth engagement cycle; 37 sampled motor phases 0..18 degrees; nominal rigid involute solids','samples':[],'continuous_motion_proven':False}
    for i in range(37):
        angle=i*.5;posed={}
        for label,theta,z in [('MOTOR_20T',angle,MOTOR_Z),('IDLER_60T',-angle/3,IDLER_Z),('DRUM_60T',angle/3,AXIS_NEW)]:
            t=M.copy(gears[label]);tm=core.Matrix3D.create();tm.setToRotation(math.radians(theta),core.Vector3D.create(1,0,0),A.point(0,127,z));M.transform(t,tm);posed[label]=t
        overlaps=[]
        for a,b in [('MOTOR_20T','IDLER_60T'),('IDLER_60T','DRUM_60T')]:
            t=M.copy(posed[a])
            try:
                ok=M.booleanOperation(t,M.copy(posed[b]),fusion.BooleanTypes.IntersectionBooleanType)
                overlaps.append(t.volume*1000 if ok else 0)
            except RuntimeError as error:
                result.setdefault('errors',[]).append({'phase':angle,'pair':[a,b],'error':str(error)});overlaps.append(0)
        result['samples'].append({'motor_deg':angle,'overlap_mm3':overlaps})
    result['max_overlap_mm3']=max(v for s in result['samples'] for v in s['overlap_mm3'])
    (OUT/'r04-gear-cycle-qa.json').write_text(json.dumps(result,indent=2))
    if not FINISH:A.APP.userInterface.messageBox('R04 gear-cycle sampling complete; see r04-gear-cycle-qa.json.')


def present():
    candidates=[]
    for doc in A.APP.documents:
        if not doc.name.startswith('AgentDock_R04_TallFlip_82x30_3to1'):continue
        design=fusion.Design.cast(doc.products.itemByProductType('DesignProductType'))
        if design and any(o.component.name=='AD-MA-104_COMPLETE_TALL_FLIP_MODULE_SLOT1' for o in design.rootComponent.occurrences):candidates.append(doc)
    if not candidates:raise RuntimeError('Saved R04 document with verified slot components not found')
    doc=candidates[-1];doc.activate()
    design=fusion.Design.cast(A.APP.activeProduct)
    info={'document':doc.name,'saved_data_file':bool(doc.dataFile),'slot_components':[o.component.name for o in design.rootComponent.occurrences if o.component.name.startswith('AD-MA-104')]}
    if doc.dataFile:info.update({'data_file_name':doc.dataFile.name,'data_file_id':doc.dataFile.id,'version':doc.dataFile.versionNumber})
    (A.OUTPUT/'r04-active-document.json').write_text(json.dumps(info,indent=2))
    cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;A.APP.activeViewport.camera=cam
    adsk.doEvents();A.APP.activeViewport.refresh();adsk.doEvents()
