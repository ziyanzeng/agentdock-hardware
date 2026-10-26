"""Compact R05: front display edge 4 mm above the lid, independent of rear leaf sweep."""
import importlib.util
import json
import math
from pathlib import Path
import adsk
import adsk.core as core
import adsk.fusion as fusion

OLD_Z=155.003038133
AXIS_Z=106.4323238031622
MOTOR_Z=55.003038133
D=AXIS_Z-MOTOR_Z
IDLER_Z=MOTOR_Z+(D*D+22**2-42**2)/(2*D)
IDLER_Y=127+math.sqrt(22**2-(IDLER_Z-MOTOR_Z)**2)
GEAR_X=-47.52510437662245
TOP=146.0
NAME='AgentDock_R05_CompactFlip_4mmGap'
MODULE='module24_compact82x30_hall_r05'
PHASE_I=(math.degrees(((20+24)*math.atan2(IDLER_Z-MOTOR_Z,IDLER_Y-127)-math.pi)/24))%15
PHASE_D=(math.degrees(((24+60)*math.atan2(AXIS_Z-IDLER_Z,127-IDLER_Y)-24*math.radians(PHASE_I)-math.pi)/60))%6


def run(api,mode):
    global A,M,OUT,R
    A=api;M=fusion.TemporaryBRepManager.get();OUT=A.CAD/'reference/iz2k-flip-clock/derived'
    spec=importlib.util.spec_from_file_location('r04_helpers',Path(__file__).with_name('r04_tall.py'))
    R=importlib.util.module_from_spec(spec);spec.loader.exec_module(R);R.A=A;R.M=M;R.OUT=OUT
    if mode=='r05_build':build()
    elif mode=='r05_check':check_module();gearcheck()
    elif mode=='r05_integrate':integrate();reopen()
    elif mode=='r05_present':present()
    A.APP.userInterface.messageBox('R05 '+mode+' completed; see the saved review and verification evidence.')


def activate():
    A.DESIGN=fusion.Design.cast(A.APP.activeProduct);A.ROOT=A.DESIGN.rootComponent


def read_archive(path):
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(path)))
    activate()
    return [(o.component.name,[(b.name,M.copy(b)) for b in o.bRepBodies if b.isVisible]) for o in A.ROOT.allOccurrences if o.isVisible]


def addbody(c,name,t,color=None):
    b=c.bRepBodies.add(t);b.name=name
    if color:b.appearance=A.COLORS[color]
    return b


def gear_models():
    A.APP.documents.add(core.DocumentTypes.FusionDesignDocumentType)
    design=fusion.Design.cast(A.APP.activeProduct);design.designType=fusion.DesignTypes.ParametricDesignType
    source=Path('/Users/tomzeng/Library/Application Support/Autodesk/webdeploy/production/b9041698fad88cba44b05d94f431a86999b9c5ba/Autodesk Fusion.app/Contents/Libraries/Neutron/Python/Samples/SpurGear/spurGearCreate/logic.py')
    spec=importlib.util.spec_from_file_location('autodesk_spurgear_r05',source);lib=importlib.util.module_from_spec(spec);spec.loader.exec_module(lib)
    models={}
    for key,n,hole in [('MOTOR_20T',20,11.8),('IDLER_24T',24,5.2),('DRUM_60T',60,11.8)]:
        o=design.rootComponent.occurrences.addNewComponent(core.Matrix3D.create())
        c=lib.drawGear(o,design,'{"revision":"R05","module_mm":1}',25.4,n,.2,.02,math.radians(20),.015,hole/10)
        if not c or c.bRepBodies.count!=1:raise RuntimeError('Gear generator failed '+key)
        c.name='AD-GEAR_R05_'+key;models[key]=M.copy(c.bRepBodies.item(0))
        for s in c.sketches:s.isVisible=False
        adsk.doEvents()
    exp=design.exportManager;exp.execute(exp.createFusionArchiveExportOptions(str(OUT/'R05_gearset_parametric.f3d')))
    return models


def build():
    old=read_archive(OUT/'module24_tall82x30_hall_r04.f3d')
    small=read_archive(OUT/'module24_wide82_recessed_hall_r03.f3d')
    small={n:bs for n,bs in small if n.startswith('flapholder_')}
    gear=gear_models()
    A.APP.documents.add(core.DocumentTypes.FusionDesignDocumentType);activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType
    A.REPORT={'revision':'R05','status':'building','leaf_mm':[82,30,.5],'leaf_count':24,'hinge_circle_radius_mm':6.5,'drum_outer_diameter_mm':16,
        'lid_top_z_mm':71,'front_leaf_lower_edge_target_mm':75,'front_leaf_gap_target_mm':4,'bridge_top_target_mm':TOP,
        'drum_axis_yz_mm':[127,AXIS_Z],'motor_axis_yz_mm':[127,MOTOR_Z],'idler_axis_yz_mm':[IDLER_Y,IDLER_Z],
        'gear_teeth':[20,24,60],'gear_module_mm':1,'gear_center_distances_mm':[22,42],'reduction':3,
        'motor_output_deg_per_leaf':45,'gear_phases_deg':[0,PHASE_I,PHASE_D],
        'conservative_free_leaf_radius_mm':36.25,'conservative_lowest_leaf_z_mm':AXIS_Z-36.25,'motion_validated':False,
        'notes':['Front reading-face gap and rear swept envelope are separate requirements.','Rear leaf clearance passes through a dedicated lid opening.','Complete flip release and actual motor torque remain unvalidated.']}
    A.colors();hinges={h['name']:h['new_yz_mm'] for h in json.loads((OUT/'r04-module.json').read_text())['flap_hinges']}
    cores={}
    for name,bs in old:
        if name.startswith('AD-GEAR_R04_'):
            if 'IDLER' not in name:
                z=MOTOR_Z if 'MOTOR' in name else OLD_Z
                t=M.copy(bs[0][1]);M.booleanOperation(t,R.cylx(GEAR_X,127,z,6,2),fusion.BooleanTypes.IntersectionBooleanType)
                if 'DRUM' in name:R.move(t,(0,0,AXIS_Z-OLD_Z))
                cores['MOTOR_20T' if 'MOTOR' in name else 'DRUM_60T']=t
            continue
        if name=='AD-MP-031_WIDE_MODULE_MOTOR_AND_BEARING_FRAME':continue
        _,c=A.component(name,'R05_COMPACT_REVIEW_DERIVATIVE')
        if name.startswith('flap_24_'):
            y,z=hinges[name];newy=127+(y-127)*6.5/14;newz=AXIS_Z+(z-OLD_Z)*6.5/14
            for bn,t in bs:R.move(t,(0,newy-y,newz-z));addbody(c,bn,t,'light')
        elif name.startswith('flapholder_'):
            for bn,t in small[name]:R.move(t,(0,0,AXIS_Z-127.003038133));addbody(c,'Drum_OD16_24_holes_PCD13',t,'orange')
        elif name.startswith(('support L','support R')):
            for bn,t in bs:R.stretch(c,t,bn,2,176,199,TOP-(206.0030379915237+AXIS_Z-OLD_Z))
            tm=core.Matrix3D.create();tm.translation=core.Vector3D.create(0,0,(AXIS_Z-OLD_Z)/10);R.bake_transform(c,tm);A.color(c,'gray')
        else:
            delta=(0,0,0) if name=='28BYJ-48-stepper_35' else (0,IDLER_Y-127,IDLER_Z-95.003038133) if name.startswith('AD-HW-M5') else (0,0,TOP-206.0033425821456) if name.startswith('bridge_') else (0,0,AXIS_Z-OLD_Z)
            for bn,t in bs:R.move(t,delta);addbody(c,bn,t)
            A.color(c,'black' if name.startswith('AD-EC-DRV') else 'blue' if name.startswith(('AD-MP-032','AD-MP-033','AD-MP-034')) else 'orange' if name.startswith(('AD-MP-022','AD-MP-023')) else 'green' if 'hall_probe' in name else 'gray')
        A.checkpoint('R05 compact '+name)
    _,c=A.component('AD-MP-035_COMPACT_MOTOR_BEARING_IDLER_FRAME')
    A.box(c,'Foot',-54,98,3,112,49,3)
    A.box(c,'Buried_motor_flange',-45,102,6,4,45,56,A.JOIN)
    for x in (-45,41):A.box(c,'Short_bearing_pedestal',x,117,6,4,20,AXIS_Z-28-6,A.JOIN)
    A.box(c,'Rear_offset_idler_web',-45,133,60,4,18,18,A.JOIN)
    A.cylinder_x(c,'Motor_shaft_clearance',-46,127,MOTOR_Z,10,6,A.CUT)
    A.cylinder_x(c,'Rear_idler_M5_clearance',-46,IDLER_Y,IDLER_Z,5.3,6,A.CUT)
    for y,z in ((108.054167,51.639719),(141.939167,42.876719)):
        dy=y-127;dz=z-MOTOR_Z;t=math.radians(5)
        A.cylinder_x(c,'Motor_ear_M4_clearance',-46,127+dy*math.cos(t)-dz*math.sin(t),MOTOR_Z+dy*math.sin(t)+dz*math.cos(t),4.4,6,A.CUT)
    A.box(c,'Motor_casing_relief',-41.65,102,6,1,45,57,A.CUT)
    for x in (-50,55):
        for y in (103,142):A.cylinder(c,'Base_M3_clearance',x,y,2.5,3.4,4,A.CUT)
    A.color(c,'blue')
    for key,y,z,phase in [('MOTOR_20T',127,MOTOR_Z,0),('IDLER_24T',IDLER_Y,IDLER_Z,PHASE_I),('DRUM_60T',127,AXIS_Z,PHASE_D)]:
        _,c=A.component('AD-GEAR_R05_'+key,'AUTODESK_INVOLUTE_WITH_SOURCE_SHAFT_INTERFACE')
        t=gear[key];rot=core.Matrix3D.create();rot.setToRotation(math.radians(phase),core.Vector3D.create(0,0,1),A.point(0,0,0));M.transform(t,rot)
        tm=core.Matrix3D.create();tm.setWithCoordinateSystem(A.point(GEAR_X,y,z),core.Vector3D.create(0,1,0),core.Vector3D.create(0,0,1),core.Vector3D.create(1,0,0));M.transform(t,tm)
        if key in cores:M.booleanOperation(t,cores[key],fusion.BooleanTypes.UnionBooleanType)
        addbody(c,key,t,'orange')
    # Keep R04's modest radial fit allowance on the original keyed shaft.
    axle=next(o for o in A.ROOT.occurrences if o.component.name=='axle_04')
    _,tc=A.component('TEMP_SHAFT_TOOL');t=M.copy(axle.bRepBodies.item(0))
    for b in list(axle.bRepBodies)[1:]:M.booleanOperation(t,M.copy(b),fusion.BooleanTypes.UnionBooleanType)
    R.move(t,(0,-127,-AXIS_Z));b=tc.bRepBodies.add(t);es=core.ObjectCollection.create();es.add(b)
    si=tc.features.scaleFeatures.createInput(es,tc.originConstructionPoint,core.ValueInput.createByReal(1));si.setToNonUniform(core.ValueInput.createByReal(1),core.ValueInput.createByReal(1.04),core.ValueInput.createByReal(1.04));tc.features.scaleFeatures.add(si)
    t=M.copy(b);R.move(t,(0,127,AXIS_Z))
    for o in A.ROOT.occurrences:
        if o.component.name.startswith('flapholder_'):
            for b in list(o.component.bRepBodies):
                q=M.copy(b);M.booleanOperation(q,M.copy(t),fusion.BooleanTypes.DifferenceBooleanType);b.deleteMe();addbody(o.component,'Keyed_drum_16mm',q,'orange')
    next(o for o in A.ROOT.occurrences if o.component==tc).deleteMe()
    front=next(o for o in A.ROOT.occurrences if o.component.name=='flap_24_25')
    A.REPORT['front_leaf_lower_edge_actual_mm']=front.preciseBoundingBox.minPoint.z*10
    A.REPORT['front_leaf_gap_actual_mm']=front.preciseBoundingBox.minPoint.z*10-71
    A.REPORT['parts']=[{'name':o.component.name,'bounds_mm':R.bounds(o.preciseBoundingBox),'bodies':o.bRepBodies.count} for o in A.ROOT.occurrences]
    exp=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(OUT/(MODULE+'.f3d'))))
    A.REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(OUT/(MODULE+'.step'))))
    A.REPORT['status']='built_pending_checks';(OUT/'r05-module.json').write_text(json.dumps(A.REPORT,indent=2))
    R.views('r05',OUT)


def collide(groups,same=False):
    report={'threshold_mm3':.005,'broad_phase_pairs':0,'interferences':[],'errors':[]}
    for i,(ap,a,ab) in enumerate(groups[0]):
        for bp,b,bb in (groups[0][i+1:] if same else groups[1]):
            if not ab or not bb:continue
            if any(min(getattr(ab.maxPoint,k),getattr(bb.maxPoint,k))-max(getattr(ab.minPoint,k),getattr(bb.minPoint,k))<1e-5 for k in ('x','y','z')):continue
            report['broad_phase_pairs']+=1;t=M.copy(a)
            try:
                ok=M.booleanOperation(t,M.copy(b),fusion.BooleanTypes.IntersectionBooleanType)
                if ok and t.volume*1000>.005:report['interferences'].append({'a':ap+'/'+a.name,'b':bp+'/'+b.name,'volume_mm3':t.volume*1000,'bounds_mm':R.bounds(t.boundingBox)})
            except RuntimeError as e:report['errors'].append({'a':ap,'b':bp,'error':str(e)})
    return report


def bodies():
    return [(o.fullPathName,b,b.preciseBoundingBox) for o in A.ROOT.allOccurrences if o.isVisible for b in o.bRepBodies if b.isVisible]


def check_module():
    read_archive(OUT/(MODULE+'.f3d'))
    rows=bodies();report=collide([rows],True);report.update({'scope':'compact module, static pose','body_count':len(rows),'motion_validated':False})
    (OUT/'r05-static-qa.json').write_text(json.dumps(report,indent=2))


def gearcheck():
    read_archive(OUT/(MODULE+'.f3d'))
    gears={o.component.name.split('R05_')[1]:M.copy(o.bRepBodies.item(0)) for o in A.ROOT.occurrences if o.component.name.startswith('AD-GEAR_R05_')}
    report={'scope':'one motor tooth cycle; 37 samples, 0..18 deg at 0.5 deg','samples':[],'errors':[],'continuous_motion_proven':False}
    for i in range(37):
        a=i*.5;posed={}
        for key,angle,y,z in [('MOTOR_20T',a,127,MOTOR_Z),('IDLER_24T',-a*20/24,IDLER_Y,IDLER_Z),('DRUM_60T',a/3,127,AXIS_Z)]:
            t=M.copy(gears[key]);tm=core.Matrix3D.create();tm.setToRotation(math.radians(angle),core.Vector3D.create(1,0,0),A.point(0,y,z));M.transform(t,tm);posed[key]=t
        vs=[]
        for x,y in [('MOTOR_20T','IDLER_24T'),('IDLER_24T','DRUM_60T')]:
            t=M.copy(posed[x])
            try:ok=M.booleanOperation(t,M.copy(posed[y]),fusion.BooleanTypes.IntersectionBooleanType);vs.append(t.volume*1000 if ok else 0)
            except RuntimeError as e:report['errors'].append({'phase':a,'pair':[x,y],'error':str(e)})
        report['samples'].append({'motor_deg':a,'overlap_mm3':vs})
    report['max_overlap_mm3']=max(v for s in report['samples'] for v in s['overlap_mm3']);(OUT/'r05-gear-cycle-qa.json').write_text(json.dumps(report,indent=2))


def integrate():
    for f in ('r05-static-qa.json','r05-gear-cycle-qa.json'):
        q=json.loads((OUT/f).read_text())
        if q.get('errors') or q.get('interferences') or q.get('max_overlap_mm3',0)>.005:raise RuntimeError('Resolve '+f+' before integration')
    read_archive(A.OUTPUT/'AgentDock_R04_TallFlip_82x30_3to1.f3d');doc=A.APP.activeDocument
    A.REPORT={'revision':'R05','status':'integrating','hidden_superseded':[],'module_offsets_mm':[56.55,176.55,296.55]};A.colors()
    for o in A.ROOT.occurrences:
        if o.component.name.startswith(('AD-MA-104','AD-MP-010_CARD_')):
            o.isLightBulbOn=False;A.REPORT['hidden_superseded'].append(o.component.name)
    shell=[o for o in A.ROOT.occurrences if o.component.name.startswith(('AD-MP-001','AD-MP-002','AD-MP-003','AD-MP-004'))]
    for o in shell:
        if 'LID' not in o.component.name:continue
        for dx in A.REPORT['module_offsets_mm']:
            # The shoulder head and tail cross the lid beside the thinner gear face.
            # Apply both cuts to both halves so the permanent lap is also relieved.
            for x,y,w,d in [(dx,127,84,22),(dx-44.5,IDLER_Y,16,10)]:
                tool=M.createBox(core.OrientedBoundingBox3D.create(A.point(x,y,70),core.Vector3D.create(1,0,0),core.Vector3D.create(0,1,0),w/10,d/10,.5))
                for b in list(o.component.bRepBodies):
                    t=M.copy(b);bn=b.name
                    if M.booleanOperation(t,M.copy(tool),fusion.BooleanTypes.DifferenceBooleanType):b.deleteMe();addbody(o.component,bn,t,'blue')
    for i,cx in enumerate((60,180,300),1):
        _,c=A.component(f'AD-MP-010_CARD_R05_LOW_{i}','45MM_CARD_12MM_EXPOSURE_LABEL_34x8')
        A.box(c,'Card_42x45x4',0,0,0,42,45,4)
        A.cylinder(c,'Tag_recess_25_4',21,24,0,25.4,.6,A.CUT)
        A.box(c,'Label_recess_34x8',4,34,3.5,34,8,.6,A.CUT)
        for x in (-1,40.5):A.box(c,'Retained_latch_notch',x,16,0,2.5,5,5,A.CUT)
        mat=core.Matrix3D.create();mat.setToRotation(math.pi/2,core.Vector3D.create(1,0,0),A.point(0,0,0));mat.translation=core.Vector3D.create((cx-21)/10,8.4,3.8);R.bake_transform(c,mat);A.color(c,'orange')
    records=read_archive(OUT/(MODULE+'.f3d'));moddoc=A.APP.activeDocument;doc.activate();activate()
    for i,dx in enumerate(A.REPORT['module_offsets_mm'],1):
        _,c=A.component(f'AD-MA-105_COMPACT_FLIP_SLOT{i}','R05_82x30_FRONT_GAP_4MM_REAR_IDLER')
        for cn,bs in records:
            if not bs:continue
            o=c.occurrences.addNewComponent(core.Matrix3D.create());part=o.component;part.name=cn
            key='light' if cn.startswith('flap_24_') else 'orange' if cn.startswith(('AD-GEAR','flapholder','AD-MP-022','AD-MP-023')) else 'blue' if cn.startswith(('AD-MP-035','AD-MP-032','AD-MP-033','AD-MP-034')) else 'black' if cn.startswith('AD-EC-DRV') else 'green' if 'hall_probe' in cn else 'gray'
            for bn,t in bs:
                q=M.copy(t);R.move(q,(dx,0,0));addbody(part,bn,q,key)
    moddoc.close(False)
    A.REPORT['visible_flap_count']=sum(1 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_'))
    A.REPORT['modules']=[{'path':o.fullPathName,'bounds_mm':R.bounds(o.preciseBoundingBox)} for o in A.ROOT.occurrences if o.component.name.startswith('AD-MA-105')]
    A.REPORT['cards']=[{'path':o.fullPathName,'bounds_mm':R.bounds(o.preciseBoundingBox)} for o in A.ROOT.occurrences if o.component.name.startswith('AD-MP-010_CARD_R05')]
    if A.REPORT['visible_flap_count']!=72:raise RuntimeError('Expected 72 compact leaves')
    exp=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    A.REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
    R.views('R05',A.OUTPUT)
    for o in shell:o.isLightBulbOn=False
    cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;A.APP.activeViewport.camera=cam
    adsk.doEvents();A.APP.activeViewport.refresh();adsk.doEvents();A.APP.activeViewport.saveAsImageFile(str(A.OUTPUT/'R05_internal.png'),1800,1100)
    for o in shell:o.isLightBulbOn=True
    A.REPORT['status']='saved_review_not_manufacturing_release'
    for project in A.APP.data.dataProjects:
        if project.name=='AgentDock':A.REPORT['cloud_save_requested']=doc.saveAs(NAME,project.rootFolder,'Compact correction: 4 mm front display gap, 12 mm NFC exposure, rear-offset idler. Initial review only.','');break
    (A.OUTPUT/'r05-integration.json').write_text(json.dumps(A.REPORT,indent=2))


def reopen():
    read_archive(A.OUTPUT/(NAME+'.f3d'))
    groups=[[],[]]
    for row in bodies():groups[0 if row[0].startswith(('AD-MA-105','AD-MP-010_CARD_R05')) else 1].append(row)
    q=collide(groups);q.update({'scope':'reopened R05, new compact modules/cards against remaining visible assembly','new_bodies':len(groups[0]),'other_bodies':len(groups[1]),'motion_validated':False,
        'visible_flap_count':sum(1 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_'))})
    q['front_gaps_mm']=[{'path':o.fullPathName,'lower_z_mm':o.preciseBoundingBox.minPoint.z*10,'lid_gap_mm':o.preciseBoundingBox.minPoint.z*10-71} for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')]
    (A.OUTPUT/'r05-reopen-qa.json').write_text(json.dumps(q,indent=2));present()


def present():
    ds=[]
    for d in A.APP.documents:
        if not d.name.startswith(NAME):continue
        design=fusion.Design.cast(d.products.itemByProductType('DesignProductType'))
        if design and any(o.component.name.startswith('AD-MA-105') for o in design.rootComponent.occurrences):ds.append(d)
    if not ds:raise RuntimeError('Saved R05 document unavailable')
    doc=ds[-1];doc.activate();activate()
    q={'document':doc.name,'saved':bool(doc.dataFile)}
    if doc.dataFile:q.update({'data_file_id':doc.dataFile.id,'version':doc.dataFile.versionNumber})
    (A.OUTPUT/'r05-active-document.json').write_text(json.dumps(q,indent=2))
    cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.FrontViewOrientation;cam.isFitView=True;A.APP.activeViewport.camera=cam
    adsk.doEvents();A.APP.activeViewport.refresh();adsk.doEvents()
