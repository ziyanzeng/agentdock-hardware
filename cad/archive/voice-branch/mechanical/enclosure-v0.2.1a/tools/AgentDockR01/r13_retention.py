"""Hall carriage, supported PCB edges and removable cover for the compact module."""
import importlib.util
import json
import math
from pathlib import Path
import adsk.core as core
import adsk.fusion as fusion

NAME = 'AgentDock_R13_Hall_Retention'
PREFIX = 'AD-R13_'


def run(api, mode):
    global A, M, R, Q, C, P, E
    A=api; M=fusion.TemporaryBRepManager.get()
    for filename,key in [('r04_tall.py','R'),('r05_compact.py','Q'),('r06_components.py','C'),
                         ('r07_interconnect.py','P'),('r08_vendor_parts.py','E')]:
        spec=importlib.util.spec_from_file_location('r13_'+key,Path(__file__).with_name(filename))
        mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
        globals()[key]=mod;mod.A=A;mod.M=M
    C.R=R;C.Q=Q;Q.R=R;P.C=C;P.R=R;P.Q=Q;C.activate()
    if mode=='r13_build':build()
    elif mode=='r13_build_check':build();check()
    elif mode=='r13_check':check()
    elif mode=='r13_inspect':inspect()
    elif mode=='r13_publish':publish()
    elif mode=='r13_saved_check':saved_check()
    A.APP.userInterface.messageBox(mode+' completed.')


def hexprism(c,name,x,y,z,af,length,axis='x',op=None):
    if op==A.CUT:
        o,tmp=A.component('TEMP_HEX_CUT')
        b=hexprism(tmp,name,x,y,z,af,length,axis)
        C.cut(c,M.copy(b));o.deleteMe();return
    if axis=='x':
        inp=c.constructionPlanes.createInput();inp.setByOffset(c.yZConstructionPlane,A.value(x))
        plane=c.constructionPlanes.add(inp);plane.isLightBulbOn=False
    else:plane=A.plane(c,z)
    sk=c.sketches.add(plane);sk.name=name+'_profile';r=af/math.sqrt(3)
    pts=[]
    for i in range(6):
        a=math.radians(30+i*60)
        pt=A.point(x,y+r*math.cos(a),z+r*math.sin(a)) if axis=='x' else A.point(x+r*math.cos(a),y+r*math.sin(a),z)
        pts.append(sk.modelToSketchSpace(pt))
    for i in range(6):sk.sketchCurves.sketchLines.addByTwoPoints(pts[i],pts[(i+1)%6])
    return A.extrude(c,sk,name,length,A.NEW if op is None else op)


def expanded_head(body):
    bb=body.preciseBoundingBox
    center=[(getattr(bb.minPoint,k)+getattr(bb.maxPoint,k))*5 for k in ('x','y','z')]
    o,c=A.component('TEMP_HEAD_CLEARANCE')
    q=M.copy(body);R.move(q,[-v for v in center]);b=c.bRepBodies.add(q)
    es=core.ObjectCollection.create();es.add(b)
    si=c.features.scaleFeatures.createInput(es,c.originConstructionPoint,core.ValueInput.createByReal(1.15))
    c.features.scaleFeatures.add(si);q=M.copy(c.bRepBodies.item(0));R.move(q,center);o.deleteMe()
    return q


def screw(slot,label,seat,y,z,axis,rows):
    _,c=A.component(PREFIX+'SCREW_'+label+'_S'+str(slot),'WURTH_00972_6_FACTORY_STEP_PROPOSED')
    mat=core.Matrix3D.create()
    if axis=='x':mat.setWithCoordinateSystem(A.point(seat,y,z),core.Vector3D.create(-1,0,0),core.Vector3D.create(0,1,0),core.Vector3D.create(0,0,-1))
    else:mat.setWithCoordinateSystem(A.point(seat,y,z),core.Vector3D.create(0,0,-1),core.Vector3D.create(0,1,0),core.Vector3D.create(1,0,0))
    for n,(_,_,b) in enumerate(rows):
        q=M.copy(b);M.transform(q,mat);C.writebody(c,'Wurth_source_'+str(n),q,'gray')
    c.attributes.add('AgentDock','source_file','vendor/r13-hardware/Wurth_00972_6_M2x6.stp')
    c.attributes.add('AgentDock','procurement','Proposed; not purchased')
    return c


def nut(slot,label,x,y,z,axis):
    _,c=A.component(PREFIX+'NUT_'+label+'_S'+str(slot),'ISO4032_M2_BRASS_NOMINAL_NOT_VENDOR_CAD')
    hexprism(c,'M2_AF4_H1_6',x,y,z,4,1.6,axis)
    if axis=='x':A.cylinder_x(c,'Nominal_female_thread_envelope',x-.01,y,z,2.1,1.62,A.CUT)
    else:A.cylinder(c,'Nominal_female_thread_envelope',x,y,z-.01,2.1,1.62,A.CUT)
    A.color(c,'gray');c.attributes.add('AgentDock','candidate_part','Wurth 030092; supplier drawing dimensions; thread simplified')
    return c


def build():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/'AgentDock_R12_Compact_TI_Hall.f3d')))
    C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    rows=C.step_records(A.CAD/'vendor/r13-hardware/Wurth_00972_6_M2x6.stp')
    A.REPORT={'revision':'R13','geometry_base':'R12','status':'building','hidden_native_parts':[],
              'modules':[],'electrical_BOM_changed':False,'mechanical_hardware_status':'proposed_not_purchased',
              'nut_geometry':'dimension-derived ISO4032 brass; not supplier STEP; thread simplified',
              'screw_geometry':'Wurth 00972 6 unmodified supplier STEP; source internal body overlaps retained',
              'whole_enclosure_removal_sequence_verified':False}
    report12=json.loads((A.OUTPUT/'r12-integration.json').read_text())
    for slot in range(1,4):
        pref='AD-MA-105_COMPACT_FLIP_SLOT'+str(slot)+':'
        def old(starts):return next(o for o in A.ROOT.allOccurrences if o.isVisible and o.fullPathName.startswith(pref) and o.component.name.startswith(starts))
        podold=old('AD-MP-033');coverold=old('AD-MP-034');fixedold=old('AD-MP-032');postold=old('support R')
        hall=next(o for o in A.ROOT.occurrences if o.component.name=='AD-EC-HALL_TI_FORMED_SLOT'+str(slot))
        head=next(b for b in hall.bRepBodies if b.name=='TI_LPG0003A_PACKAGE_UNMODIFIED')
        bb=R.bounds(head.preciseBoundingBox);dx=bb['min'][0]-53.5;dz=bb['min'][2]-131.75
        _,pod=A.component(PREFIX+'CARRIAGE_S'+str(slot),'PRINTED_CAPTURE_AND_EDGE_SUPPORT_TARGET')
        C.writebody(pod,'Carriage',M.copy(podold.bRepBodies.item(0)),'blue')
        def box(c,name,x,y,z,w,d,h,op=A.JOIN):
            tool=C.box_tool(x+dx,y,z+dz,w,d,h)
            if op==A.CUT:
                C.cut(c,tool);return
            b=c.bRepBodies.item(0);q=M.copy(b);bn=b.name;appearance=b.appearance
            for extra in list(c.bRepBodies)[1:]:
                if not M.booleanOperation(q,M.copy(extra),fusion.BooleanTypes.UnionBooleanType):
                    raise RuntimeError('Existing body union failed: '+name)
            if not M.booleanOperation(q,tool,fusion.BooleanTypes.UnionBooleanType):
                raise RuntimeError('Union failed: '+name)
            for oldbody in list(c.bRepBodies):oldbody.deleteMe()
            b=c.bRepBodies.add(q);b.name=bn;b.appearance=appearance
        def cyl(c,name,x,y,z,diam,length,op=A.CUT):C.cut(c,M.createCylinderOrCone(A.point(x+dx,y,z+dz),diam/20,A.point(x+dx+length,y,z+dz),diam/20))
        # Front bezel captures the package shoulders while exposing its marked face.
        box(pod,'Head_capture_bezel',52.8,124.5,131.0,3.4,5,5.5)
        C.cut(pod,expanded_head(head))
        box(pod,'Head_rear_insertion_opening',54.1,125.1,131.45,6.2,5.0,4.6,A.CUT)
        box(pod,'Marked_face_window',52.5,125.1,132.3,1.8,3.8,2.9,A.CUT)
        # Edge stops sit away from the solder pads and the front-side components.
        box(pod,'PCB_bottom_seat',55.35,137,126.2,2.3,6,1.37)
        box(pod,'PCB_bottom_front_lip',55.35,137,126.2,.2,6,2.4)
        box(pod,'PCB_top_stop',55.35,137,139.95,2.3,6,1.55)
        box(pod,'PCB_top_front_lip',55.35,137,139.0,.2,6,2.5)
        box(pod,'PCB_front_edge_stop',55.35,130.7,126.2,2.3,.85,15.3)
        box(pod,'Lead_extraction_channel',55.1,130.4,131.9,5.3,1.2,3.8,A.CUT)
        box(pod,'PCB_rear_edge_stop',55.35,149.95,126.2,2.3,1.55,15.3)
        # A wider tab corrects the old 3 mm screw-head spacing.
        box(pod,'Widen_adjustment_tab',44.9,131,142.45,14.7,10,2.05)
        for y in (133.5,138.5):
            box(pod,'M2_axial_adjustment_slot',48,y-1.15,142.3,7,2.3,2.5,A.CUT)
            box(pod,'Clamp_head_travel_recess',47.5,y-2.05,144.2,8,4.1,.5,A.CUT)
        # Cover nuts load from the rear edge of each boss before PCB insertion.
        for z in (128.8,138.5):
            box(pod,'Cover_nut_boss',53.9,126.6,z-2.5,5.7,4.7,5)
            cyl(pod,'Cover_M2_clearance',52.5,129,z,2.3,8)
            hexprism(pod,'Cover_nut_hex_pocket',55.1+dx,129,z+dz,4.3,1.8,'x',A.CUT)
            box(pod,'Cover_nut_side_loading_slot',55.1,129,z-2.5,1.8,3.5,5,A.CUT)
        # Retain the original shaft passage if a new boss approaches that envelope.
        _,cover=A.component(PREFIX+'COVER_S'+str(slot),'REMOVABLE_PRINTED_BACK_COVER')
        C.writebody(cover,'Rear_cover',M.copy(coverold.bRepBodies.item(0)),'blue')
        box(cover,'Head_backstop',55.22,126,132.75,5.68,2,2)
        for z in (127.8,138.8):box(cover,'PCB_backstop',57.54,137,z,3.36,6,.7)
        for z in (128.8,138.5):
            cyl(cover,'Cover_M2_clearance',59.5,129,z,2.3,1.7)
            cyl(cover,'Cover_head_recess',60.5,129,z,4.1,.6)
            screw(slot,'COVER_'+str(z),60.5+dx,129,z+dz,'x',rows)
            nut(slot,'COVER_'+str(z),55.1+dx,129,z+dz,'x')
        # Integrate the fixed shelf into the right support post to create a load path.
        _,post=A.component(PREFIX+'RIGHT_POST_S'+str(slot),'PRINTED_RIGHT_POST_WITH_INTEGRAL_HALL_SHELF')
        C.writebody(post,'Right_support',M.copy(postold.bRepBodies.item(0)),'blue')
        box(post,'Integral_Hall_shelf',43.5,120,140.2,9,21,2.25)
        for y in (133.5,138.5):
            box(post,'Clamp_nut_boss',47.35,y-2.6,137.9,4.9,5.2,2.4)
            C.cut(post,C.cylz(49.8+dx,y,137.7+dz,1.15,4.9))
            hexprism(post,'Clamp_nut_pocket',49.8+dx,y,137.8+dz,4.3,2.4,'z',A.CUT)
            screw(slot,'CLAMP_'+str(y),49.8+dx,y,144.2+dz,'z',rows)
            nut(slot,'CLAMP_'+str(y),49.8+dx,y,138.6+dz,'z')
        E.hide([o.fullPathName for o in (podold,coverold,fixedold,postold)])
        groups=[pod,cover,post]
        A.REPORT['modules'].append({'slot':slot,'offset_xz_mm':[dx,dz],
            'printed_parts':[{'name':c.name,'bodies':c.bRepBodies.count,'lumps':[b.lumps.count for b in c.bRepBodies]} for c in groups],
            'clamp_screw_pitch_mm':5,'cover_screw_seat_x_mm':60.5+dx,
            'cover_screw_tail_x_mm':54.5+dx,'cover_nut_front_x_mm':55.1+dx,
            'cover_tail_beyond_nut_mm':.6,'clamp_tail_beyond_nut_mm':.4,
            'head_backstop_clearance_target_mm':.2,'PCB_front_back_float_target_mm':.4,
            'new_fasteners':{'M2x6_Wurth_00972_6':4,'M2_brass_nut_nominal':4},
            'service':'Cover and sensor service on removed single-slot module; whole-device removal sequence remains open'})
        A.checkpoint('R13 Hall retention slot '+str(slot))
    for c in A.DESIGN.allComponents:
        for sk in c.sketches:sk.isVisible=False
    capture()
    exp=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    A.REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
    A.REPORT['status']='draft_exported_pending_check'
    (A.OUTPUT/'r13-integration.json').write_text(json.dumps(A.REPORT,indent=2))


def capture():
    R.views('R13',A.OUTPUT)
    state=[(o,o.isLightBulbOn) for o in A.ROOT.allOccurrences]
    try:
        for o in A.ROOT.occurrences:
            o.isLightBulbOn=o.component.name.startswith(('AD-MA-105_COMPACT_FLIP_SLOT1','AD-EC-HALL_TI_FORMED_SLOT1','AD-EC-HEADER_probe1')) or (o.component.name.startswith(PREFIX) and o.component.name.endswith('_S1'))
        P.saveview('R13_single_module',core.ViewOrientations.IsoTopRightViewOrientation)
        for o in A.ROOT.allOccurrences:
            if o.isVisible and '+' in o.fullPathName and not any(n in o.fullPathName for n in ('hall_probe','AD-PCB-HALL','AD-EC-9098','AD-MP-022','AD-MP-023')):
                o.isLightBulbOn=False
        for o in A.ROOT.occurrences:
            if o.component.name.startswith(PREFIX+'RIGHT_POST'):o.isLightBulbOn=False
        P.saveview('R13_hall_closed',core.ViewOrientations.IsoTopRightViewOrientation)
        for o in A.ROOT.occurrences:
            if o.component.name.startswith((PREFIX+'COVER',PREFIX+'SCREW_COVER')):o.isLightBulbOn=False
        P.saveview('R13_hall_open',core.ViewOrientations.IsoTopRightViewOrientation)
    finally:
        for o,on in state:o.isLightBulbOn=on
    P.saveview('R13_review',core.ViewOrientations.FrontViewOrientation)


def check():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))));C.activate()
    rows=Q.bodies();new=[r for r in rows if r[0].startswith(PREFIX)];rest=[r for r in rows if not r[0].startswith(PREFIX)]
    inter=Q.collide([new],True)
    report={'revision':'R13','new_body_count':len(new),'other_body_count':len(rest),
            'new_to_rest':Q.collide([new,rest]),
            'cross_component_intersections':[r for r in inter['interferences'] if r['a'].rsplit('/',1)[0]!=r['b'].rsplit('/',1)[0]],
            'same_component_intersections':[r for r in inter['interferences'] if r['a'].rsplit('/',1)[0]==r['b'].rsplit('/',1)[0]],
            'new_pair_errors':inter['errors'],'physical_validation':False,
            'whole_enclosure_removal_sequence_verified':False}
    report['printed_parts']=[{'name':o.component.name,'bodies':o.component.bRepBodies.count,'lumps':[b.lumps.count for b in o.component.bRepBodies],'lump_bounds':[[R.bounds(l.boundingBox) for l in b.lumps] for b in o.component.bRepBodies]} for o in A.ROOT.occurrences if o.component.name.startswith((PREFIX+'CARRIAGE',PREFIX+'COVER',PREFIX+'RIGHT_POST'))]
    report['front_gaps_mm']=[o.preciseBoundingBox.minPoint.z*10-71 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')]
    report['visible_flap_count']=sum(o.isVisible and o.component.name.startswith('flap_24_') for o in A.ROOT.allOccurrences)
    report['nfc_exposure_mm']=[o.preciseBoundingBox.maxPoint.z*10-71 for o in A.ROOT.occurrences if o.isVisible and o.component.name.startswith('AD-MP-010_CARD_R05_LOW')]
    report['compact_invariants_pass']=report['visible_flap_count']==72 and len(report['front_gaps_mm'])==3 and all(abs(x-4)<1e-6 for x in report['front_gaps_mm']) and len(report['nfc_exposure_mm'])==3 and all(abs(x-12)<1e-6 for x in report['nfc_exposure_mm'])
    report['connected_printed_parts_pass']=len(report['printed_parts'])==9 and all(p['bodies']==1 and p['lumps']==[1] for p in report['printed_parts'])
    report.update(detail_checks(rows))
    (A.OUTPUT/'r13-reopen-qa.json').write_text(json.dumps(report,indent=2))


def publish():
    q=json.loads((A.OUTPUT/'r13-reopen-qa.json').read_text())
    if not q['compact_invariants_pass'] or not q['connected_printed_parts_pass'] or q['new_to_rest']['interferences'] or q['new_to_rest']['errors'] or q['cross_component_intersections'] or q['new_pair_errors'] or not all(q.get(k) for k in ('screw_source_overlap_pass','service_extraction_pass','head_capture_pass','removed_module_tool_access_pass')):
        raise RuntimeError('R13 unresolved geometry checks; do not publish')
    C.activate();doc=A.APP.activeDocument
    for project in A.APP.data.dataProjects:
        if project.name=='AgentDock':
            doc.saveAs(NAME,project.rootFolder,'R13 Hall retention, PCB stops, removable cover, corrected clamp spacing. Nominal assembly review; physical qualification pending.','');break
    data={'document':doc.name,'saved':bool(doc.dataFile)}
    if doc.dataFile:data.update({'data_file_id':doc.dataFile.id,'version':doc.dataFile.versionNumber})
    (A.OUTPUT/'r13-active-document.json').write_text(json.dumps(data,indent=2))
    P.saveview('R13_review',core.ViewOrientations.FrontViewOrientation)


def detail_checks(rows):
    source=C.step_records(A.CAD/'vendor/r13-hardware/Wurth_00972_6_M2x6.stp')
    src=[('supplier',b,b.preciseBoundingBox) for _,_,b in source]
    srcqa=Q.collide([src],True)
    expected=sorted(r['volume_mm3'] for r in srcqa['interferences'])
    screws={p for p,b,bb in rows if p.startswith(PREFIX+'SCREW')}
    screwchecks=[]
    for path in sorted(screws):
        placed=[r for r in rows if r[0]==path];q=Q.collide([placed],True)
        actual=sorted(r['volume_mm3'] for r in q['interferences'])
        screwchecks.append({'path':path,'numerical_overlap_tolerance_mm3':.001,'source_overlap_volumes_mm3':expected,'placed_overlap_volumes_mm3':actual,
            'pass':len(placed)==len(src) and len(actual)==len(expected) and not q['errors'] and all(abs(a-b)<.001 for a,b in zip(actual,expected))})
    service=[];capture=[];tools=[]
    def moved(group,delta):
        result=[]
        for p,b,bb in group:
            t=M.copy(b);R.move(t,delta);result.append((p,t,t.preciseBoundingBox))
        return result
    for slot in range(1,4):
        suffix='_S'+str(slot)+':'
        pod=[r for r in rows if r[0].startswith(PREFIX+'CARRIAGE_S'+str(slot)+':')]
        cover=[r for r in rows if r[0].startswith(PREFIX+'COVER_S'+str(slot)+':')]
        removed_paths={r[0] for r in rows if r[0].startswith(PREFIX+'SCREW_COVER') and suffix in r[0]}
        base=[r for r in rows if r[0] not in removed_paths and r not in cover]
        cover_samples=[]
        for i in range(17):
            delta=i*.5;qa=Q.collide([moved(cover,[delta,0,0]),base]);
            cover_samples.append({'travel_mm':delta,'interferences':qa['interferences'],'errors':qa['errors']})
        pref='AD-MA-105_COMPACT_FLIP_SLOT'+str(slot)+':'
        moving=[r for r in rows if r[0].startswith(('AD-EC-HALL_TI_FORMED_SLOT'+str(slot)+':','AD-EC-HEADER_probe'+str(slot)+'_')) or (r[0].startswith(pref) and ('hall_probe' in r[0] or '+C_0805_' in r[0])) or (r[0].startswith('AD-EC-') and '_probe'+str(slot)+'_' in r[0])]
        moving_paths={r[0] for r in moving};fixed=[r for r in base if r[0] not in moving_paths]
        board_samples=[]
        for i in range(17):
            delta=i*.5;qa=Q.collide([moved(moving,[delta,0,0]),fixed]);
            board_samples.append({'travel_mm':delta,'interferences':qa['interferences'],'errors':qa['errors']})
        service.append({'slot':slot,'method':'sampled +X extraction after removing two cover screws; cover then soldered probe subassembly',
          'step_mm':.5,'travel_mm':8,'moving_probe_paths':sorted(moving_paths),'cover_samples':cover_samples,'probe_samples':board_samples,
          'pass':bool(moving) and all(not r['interferences'] and not r['errors'] for r in cover_samples+board_samples)})
        module_paths={o.fullPathName for o in A.ROOT.allOccurrences if o.isVisible and (o.fullPathName.startswith(pref) or (o.component.name.startswith(PREFIX) and o.component.name.endswith('_S'+str(slot))) or o.fullPathName in moving_paths)}
        module_rows=[r for r in rows if r[0] in module_paths]
        dx=56.55+120*(slot-1);dz=-20.57071432983777
        for y,z,axis in [(129,128.8,'x'),(129,138.5,'x'),(133.5,144.2,'z'),(138.5,144.2,'z')]:
            start=A.point(62.5+dx,y,z+dz) if axis=='x' else A.point(49.8+dx,y,146.2+dz)
            end=A.point(82.5+dx,y,z+dz) if axis=='x' else A.point(49.8+dx,y,166.2+dz)
            t=M.createCylinderOrCone(start,.2,end,.2);tr=[('tool_d4_by20',t,t.preciseBoundingBox)]
            local=Q.collide([tr,module_rows]);whole=Q.collide([tr,rows])
            tools.append({'slot':slot,'axis':axis,'diameter_mm':4,'length_mm':20,'start_mm':[start.x*10,start.y*10,start.z*10],
                'removed_module':local,'whole_device':whole,'removed_module_pass':not local['interferences'] and not local['errors']})
        head=next(r for r in moving if r[1].name=='TI_LPG0003A_PACKAGE_UNMODIFIED')
        tests=[]
        for axis in range(3):
            for sign in (-1,1):
                delta=[0,0,0];delta[axis]=.5*sign
                qa=Q.collide([moved([head],delta),pod+cover]);tests.append({'displacement_mm':delta,'contacts':qa['interferences'],'errors':qa['errors']})
        capture.append({'slot':slot,'method':'head-only 0.5 mm displacement in six directions against closed enclosure; not force/fit validation','samples':tests,
                        'bounded_within_0_5mm':all(r['contacts'] and not r['errors'] for r in tests)})
    return {'screw_source_overlap_checks':screwchecks,'screw_source_overlap_pass':len(screwchecks)==12 and all(r['pass'] for r in screwchecks),
        'service_extraction':service,'service_extraction_pass':all(r['pass'] for r in service),
        'tool_access':tools,'removed_module_tool_access_pass':all(r['removed_module_pass'] for r in tools),
        'head_capture':capture,'head_capture_pass':all(r['bounded_within_0_5mm'] for r in capture)}


def inspect():
    report=[]
    oldpost=next(o for o in A.ROOT.allOccurrences if o.fullPathName.startswith('AD-MA-105_COMPACT_FLIP_SLOT1:') and o.component.name.startswith('support R'))
    bp=M.copy(oldpost.bRepBodies.item(0));grid=[]
    for x in (41.1,41.5,42.5,43.5,44.5,44.9):
        for y in range(117,138):
            for z in (120,130,140,145):
                pc=bp.pointContainment(A.point(x+56.55,y,z))
                if pc==fusion.PointContainment.PointInsidePointContainment:grid.append([x,y,z])
    (A.OUTPUT/'r13-support-grid.json').write_text(json.dumps(grid))
    for o in A.ROOT.allOccurrences:
        if o.isVisible and (o.component.name.startswith(PREFIX+'RIGHT_POST_S1') or o.fullPathName.startswith('AD-MA-105_COMPACT_FLIP_SLOT1:') or '_probe1_' in o.component.name):
            report.append({'path':o.fullPathName,'bodies':[{'name':b.name,'bounds':R.bounds(b.preciseBoundingBox),'lumps':[R.bounds(l.boundingBox) for l in b.lumps]} for b in o.bRepBodies if b.isVisible]})
    (A.OUTPUT/'r13-inspect.json').write_text(json.dumps(report,indent=2))


def saved_check():
    doc=A.APP.activeDocument
    if not doc.name.startswith(NAME):raise RuntimeError('Unexpected active document: '+doc.name)
    df=doc.dataFile
    data={'document':doc.name,'saved':bool(df)}
    if df:data.update({'data_file_id':df.id,'version':df.versionNumber,'cloud_processing_complete':df.isComplete})
    (A.OUTPUT/'r13-active-document.json').write_text(json.dumps(data,indent=2))
