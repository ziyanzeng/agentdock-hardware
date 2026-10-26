"""R19 D shaft, bearing caps and axial hub attachment; review geometry."""
import importlib.util
import json
import math
from pathlib import Path
import adsk.core as core
import adsk.fusion as fusion

NAME='AgentDock_R19_Shaft_Bearing_Retention'
PREFIX='AD-R19_'
OFFSETS=(56.55,176.55,296.55)
AY=127.0
AZ=106.4323238031622
GX=-49.4251043766225
CACHE={}
SOURCES={'cap':'vendor/r19-hardware/Wurth_40242_6_M2x6.stp','clamp':'vendor/r13-hardware/Wurth_00972_6_M2x6.stp'}


def run(api,mode):
    global A,M,R,Q,C,P,E,K,H
    A=api;M=fusion.TemporaryBRepManager.get()
    for filename,key in [('r04_tall.py','R'),('r05_compact.py','Q'),('r06_components.py','C'),('r07_interconnect.py','P'),('r08_vendor_parts.py','E'),('r13_retention.py','K'),('r18_retention.py','H')]:
        sp=importlib.util.spec_from_file_location('r19_'+key,Path(__file__).with_name(filename))
        mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod)
        globals()[key]=mod;mod.A=A;mod.M=M
    C.R=R;C.Q=Q;Q.R=R;P.C=C;P.R=R;P.Q=Q;K.R=R;K.C=C;K.Q=Q;H.C=C;H.R=R;C.step_records=H.cached_step;C.activate()
    if mode=='r19_sources':inspect_sources()
    elif mode=='r19_build_check':build();check()
    elif mode=='r19_build':build()
    elif mode=='r19_check':check()
    elif mode=='r19_publish':publish()
    elif mode=='r19_saved_check':saved_check()
    elif mode=='r19_capture':capture()
    else:raise ValueError(mode)
    A.APP.userInterface.messageBox(mode+' completed.')


def source(kind):
    if kind not in CACHE:CACHE[kind]=H.cached_step(A.CAD/SOURCES[kind])
    return CACHE[kind]


def inspect_sources():
    out={}
    for kind in SOURCES:
        out[kind]=[{'component':cn,'body':bn,'bounds_mm':R.bounds(b.preciseBoundingBox),'volume_mm3':b.volume*1000} for cn,bn,b in source(kind)]
    (A.OUTPUT/'r19-source-inspection.json').write_text(json.dumps(out,indent=2))


def matrix(xyz,axis):
    axes={'x':((1,0,0),(0,1,0),(0,0,1)),'-x':((-1,0,0),(0,1,0),(0,0,-1)),'y':((0,1,0),(1,0,0),(0,0,-1))}[axis]
    m=core.Matrix3D.create();m.setWithCoordinateSystem(A.point(*xyz),*[core.Vector3D.create(*v) for v in axes]);return m


def copy_component(old,name,shift=(0,0,0),color='orange'):
    _,c=A.component(PREFIX+name,'PROJECT_REVIEW_GEOMETRY')
    for b in old.bRepBodies:
        q=M.copy(b);R.move(q,shift);C.writebody(c,b.name,q,color)
    A.REPORT['hidden_native_parts'].append(old.fullPathName);old.isLightBulbOn=False
    return c


def dtool(x,length,r=1.54,flat=125.95):
    t=R.cylx(x,AY,AZ,r,length)
    assert M.booleanOperation(t,C.box_tool(x-.01,AY-r-.1,AZ-r-.1,length+.02,flat-(AY-r-.1),2*r+.2),fusion.BooleanTypes.DifferenceBooleanType)
    return t


def hex_tool(xyz,af,length,axis='x'):
    o,c=A.component('TEMP_R19_HEX')
    b=K.hexprism(c,'hex',0,0,0,af,length,'x')
    t=M.copy(b);assert M.transform(t,matrix(xyz,axis));o.deleteMe();return t


def add_nut(label,xyz,axis):
    _,c=A.component(PREFIX+label,'WURTH_030092_DIMENSION_DERIVED_PROPOSED')
    t=hex_tool(xyz,4,1.6,axis)
    bore=R.cylx(-.01,0,0,1.1,1.62);M.transform(bore,matrix(xyz,axis))
    assert M.booleanOperation(t,bore,fusion.BooleanTypes.DifferenceBooleanType)
    C.writebody(c,'M2_AF4_H1_6',t,'gray');return c


def add_screw(kind,label,xyz,axis):
    _,c=A.component(PREFIX+label,'UNMODIFIED_WURTH_STEP_PROPOSED')
    mat=matrix(xyz,axis)
    for i,(_,_,b) in enumerate(source(kind)):
        q=M.copy(b);assert M.transform(q,mat);C.writebody(c,'Source_'+str(i),q,'gray')
    A.REPORT['screws'].append({'kind':kind,'component':c.name,'origin_mm':xyz,'axis':axis})
    return c


def sink(x,y,z,axis):
    t=R.cylx(-.3,0,0,2.05,.6)
    cone=M.createCylinderOrCone(A.point(.3,0,0),.19,A.point(1.2,0,0),.10)
    assert M.booleanOperation(t,cone,fusion.BooleanTypes.UnionBooleanType)
    assert M.booleanOperation(t,R.cylx(1.1,0,0,1.15,6),fusion.BooleanTypes.UnionBooleanType)
    assert M.transform(t,matrix((x,y,z),axis));return t


def cap_and_frame(frame,slot,dx,side):
    left=side=='L';sgn=-1 if left else 1
    # Recess the bearing by 0.5 and provide an outer-race-only inner lip.
    H.union(frame,R.cylx(dx+(-45.56 if left else 41),AY,AZ,5.8,4.56))
    H.union(frame,R.cylx(dx+(-41.44 if left else 40.7),AY,AZ,5.8,.74))
    C.cut(frame,R.cylx(dx+(-45.66 if left else 41.44),AY,AZ,5.1,4.22))
    C.cut(frame,R.cylx(dx-47.1,AY,AZ,4.55,94.2))
    _,cap=A.component(PREFIX+'CAP_'+side+'_S'+str(slot),'OUTER_RACE_CAP_REVIEW')
    cx=dx+(-47 if left else 45.56);thick=1.44 if left else 1.14
    C.writebody(cap,'Bearing_cap',R.cylx(cx,AY,AZ,7.5,thick),'orange')
    for j,dz in enumerate((-9.5,9.5),1):
        z=AZ+dz
        H.union(cap,R.cylx(cx,AY,z,3,thick))
        H.union(frame,R.cylx(dx+(-45.56 if left else 41),AY,z,3,4.56))
        C.cut(frame,R.cylx(dx-46 if left else dx+40.5,AY,z,1.15,6))
        nx=dx+(-43.1 if left else 41.4)
        C.cut(frame,hex_tool((nx,AY,z),4.2,1.7))
        C.cut(frame,C.box_tool(nx,AY,z-4.2/math.sqrt(3),1.7,30,8.4/math.sqrt(3)))
        head=dx+(-46.85 if left else 46.55);axis='x' if left else '-x'
        C.cut(cap,sink(head,AY,z,axis));C.cut(frame,sink(head,AY,z,axis))
        label=side+'_S'+str(slot)+'_'+str(j)
        sc=add_screw('cap','CAP_SCREW_'+label,[head,AY,z],axis)
        nc=add_nut('CAP_NUT_'+label,[dx+(-43.1 if left else 41.5),AY,z],'x')
        A.REPORT['cap_joints'].append({'slot':slot,'side':side,'index':j,'screw':sc.name,'nut':nc.name,'cap':cap.name,'head_mm':[head,AY,z],'extract_vector':[-1 if left else 1,0,0]})
    C.cut(cap,R.cylx(cx-.1,AY,AZ,4.55,thick+.2))
    return cap


def hub_clamp(c,slot,dx,label,lx):
    x=dx+lx
    # A captive nut reacts the clamp load; the head is clear of the pocket floor.
    bore=R.cylx(0,0,0,1.1,9);M.transform(bore,matrix((x,117.5,AZ),'y'));C.cut(c,bore)
    cb=R.cylx(0,0,0,2.1,30.2);M.transform(cb,matrix((x,90,AZ),'y'));C.cut(c,cb)
    C.cut(c,hex_tool((x,122.15,AZ),4.2,1.7,'y'))
    C.cut(c,C.box_tool(x-2.1,122.15,AZ,4.2,1.7,15))
    sc=add_screw('clamp',label+'_CLAMP_SCREW_S'+str(slot),[x,120,AZ],'y')
    nc=add_nut(label+'_CLAMP_NUT_S'+str(slot),[x,122.15,AZ],'y')
    A.REPORT['clamps'].append({'slot':slot,'hub':c.name,'label':label,'screw':sc.name,'nut':nc.name,'origin_mm':[x,120,AZ]})


def build():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/'AgentDock_R18_Mechanism_Retention.f3d')))
    C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    for k in SOURCES:source(k)
    A.REPORT={'revision':'R19','base':'R18','status':'building','hidden_native_parts':[],'screws':[],'cap_joints':[],'clamps':[],
              'electrical_CAD_changed':False,'BOM_changed':False,'physical_validation':False,'whole_assembly_accepted':False,
              'unresolved':['AD-ICD-FFC-001','AD-ICD-SW-001','idler hardware stack','magnet retainer fastening','full flap release motion','physical fits and torque']}
    for slot,dx in enumerate(OFFSETS,1):
        def find(prefix):return next(o for o in A.ROOT.allOccurrences if o.isVisible and o.fullPathName.startswith('AD-MA-105_COMPACT_FLIP_SLOT'+str(slot)+':') and o.component.name.startswith(prefix))
        oldframe=next(o for o in A.ROOT.occurrences if o.isVisible and o.component.name=='AD-R18_FRAME_S'+str(slot))
        frame=copy_component(oldframe,'FRAME_S'+str(slot),color='blue')
        for side in ('L','R'):cap_and_frame(frame,slot,dx,side)
        for side,prefix,delta in [('L','bearing_33',-.5),('R','bearing_34',.5)]:
            copy_component(find(prefix),'BEARING_'+side+'_S'+str(slot),(delta,0,0),'gray')
        oldshaft=find('axle_04');oldshaft.isLightBulbOn=False;A.REPORT['hidden_native_parts'].append(oldshaft.fullPathName)
        _,shaft=A.component(PREFIX+'D_SHAFT_S'+str(slot),'MACHINED_METAL_TARGET_NOT_VALIDATED')
        C.writebody(shaft,'D2_98_flat_Y126',dtool(dx-55,108,1.49,126),'gray')
        for side,prefix in [('L','flapholder_24_07'),('R','flapholder_24_08')]:
            c=copy_component(find(prefix),'DRUM_'+side+'_S'+str(slot))
            bb=c.bRepBodies.item(0).preciseBoundingBox;x=bb.minPoint.x*10;length=(bb.maxPoint.x-bb.minPoint.x)*10
            H.union(c,R.cylx(x,AY,AZ,3.2,length));C.cut(c,dtool(x-.1,length+.2))
        for label,prefix in [('MOTOR','AD-GEAR_R05_MOTOR_20T'),('IDLER','AD-GEAR_R05_IDLER_24T'),('DRUM','AD-GEAR_R05_DRUM_60T')]:
            c=copy_component(find(prefix),'GEAR_'+label+'_S'+str(slot),(-1.9,0,0),'orange')
            if label=='DRUM':
                H.union(c,R.cylx(dx-55,AY,AZ,7,GX+2+55))
                H.union(c,R.cylx(dx+GX+2,AY,AZ,1.9,-45.55-(GX+2)))
                C.cut(c,dtool(dx-55.1,10))
                hub_clamp(c,slot,dx,'DRUM',-52)
        copy_component(find('AD-HW-M5_IDLER_SHOULDER_FASTENER'),'IDLER_SHOULDER_S'+str(slot),(-1.9,0,0),'gray')
        c=copy_component(find('AD-MP-022_DRUM_SIDE_INDEX_CARRIER'),'INDEX_HUB_S'+str(slot))
        # Replace the oversized old thrust face with an inner-race neck.
        C.cut(c,C.box_tool(dx+45.2,115,94,1.8,24,25))
        H.union(c,R.cylx(dx+47,AY,AZ,7,5.6))
        H.union(c,R.cylx(dx+45.55,AY,AZ,1.9,1.45))
        H.union(c,C.cylz(dx+48,AY,AZ-6.203038133,1.26,6.3))
        C.cut(c,dtool(dx+45.45,7.25))
        hub_clamp(c,slot,dx,'INDEX',49.8)
        C.cut(c,C.cylz(dx+50.3,AY,AZ+5.296961867,1.6,4.5))
        A.checkpoint('R19 shaft and bearing caps slot '+str(slot))
    for side,oldname in [('L','AD-MP-003_LID_L'),('R','AD-MP-004_LID_R')]:
        old=next(o for o in A.ROOT.occurrences if o.isVisible and o.component.name==oldname)
        lid=copy_component(old,'LID_'+side,color='blue')
        for dx in OFFSETS:
            C.cut(lid,R.cylx(dx+GX-.6,144.5470011044985,68.2734093500658,13.6,3.2))
            C.cut(lid,R.cylx(dx-53.525,144.5470011044985,68.2734093500658,4.6,4.2))
    for c in A.DESIGN.allComponents:
        for sk in c.sketches:sk.isVisible=False
    capture();exp=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    A.REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
    A.REPORT['status']='exported_pending_review_checks'
    (A.OUTPUT/'r19-integration.json').write_text(json.dumps(A.REPORT,indent=2))


def capture():
    R.views('R19',A.OUTPUT)
    state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    try:
        for o,_ in state:
            n=o.component.name
            o.isLightBulbOn=(n.startswith(('AD-MA-105_COMPACT_FLIP_SLOT1','AD-EC-HALL_TI_FORMED_SLOT1','AD-EC-HEADER_probe1')) or (n.startswith((PREFIX,'AD-R13_','AD-R17_','AD-R18_')) and ('_S1' in n) and 'RIGHT_POST' not in n))
        P.saveview('R19_single_module',core.ViewOrientations.IsoTopRightViewOrientation)
        P.saveview('R19_motor_side',core.ViewOrientations.LeftViewOrientation)
        for o,_ in state:o.isLightBulbOn=o.component.name.startswith(PREFIX) and '_S1' in o.component.name and not o.component.name.startswith(PREFIX+'FRAME')
        P.saveview('R19_shaft_stack',core.ViewOrientations.IsoTopRightViewOrientation)
    finally:
        for o,on in state:o.isLightBulbOn=on
    P.saveview('R19_review',core.ViewOrientations.FrontViewOrientation)


def clean(q):return not q['interferences'] and not q['errors']


def check():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))));C.activate()
    rows=Q.bodies();new=[r for r in rows if r[0].startswith(PREFIX)];rest=[r for r in rows if not r[0].startswith(PREFIX)]
    pair=Q.collide([new],True)
    out={'revision':'R19','new_body_count':len(new),'other_body_count':len(rest),'new_to_rest':Q.collide([new,rest]),
         'new_pair_errors':pair['errors'],'cross_component_intersections':[r for r in pair['interferences'] if r['a'].rsplit('/',1)[0]!=r['b'].rsplit('/',1)[0]],
         'same_component_intersections':[r for r in pair['interferences'] if r['a'].rsplit('/',1)[0]==r['b'].rsplit('/',1)[0]],'physical_validation':False}
    out['parts']=[{'name':o.component.name,'bodies':o.component.bRepBodies.count,'lumps':[b.lumps.count for b in o.component.bRepBodies]} for o in A.ROOT.occurrences if o.isVisible and o.component.name.startswith(PREFIX)]
    out['connected_printed_parts_pass']=all(r['bodies']==1 and r['lumps']==[1] for r in out['parts'] if any(r['name'].startswith(PREFIX+k) for k in ('FRAME','CAP_L','CAP_R','DRUM_L','DRUM_R','GEAR_','INDEX_HUB','LID_')))
    out['front_gaps_mm']=[o.preciseBoundingBox.minPoint.z*10-71 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')]
    out['visible_flap_count']=sum(o.isVisible and o.component.name.startswith('flap_24_') for o in A.ROOT.allOccurrences)
    out['nfc_exposure_mm']=[o.preciseBoundingBox.maxPoint.z*10-71 for o in A.ROOT.occurrences if o.isVisible and o.component.name.startswith('AD-MP-010_CARD_R05_LOW')]
    out['compact_invariants_pass']=out['visible_flap_count']==72 and len(out['front_gaps_mm'])==3 and all(abs(v-4)<1e-6 for v in out['front_gaps_mm']) and len(out['nfc_exposure_mm'])==3 and all(abs(v-12)<1e-6 for v in out['nfc_exposure_mm'])
    out['nominal_review_pass']=clean(out['new_to_rest']) and not out['cross_component_intersections'] and not out['new_pair_errors'] and out['connected_printed_parts_pass'] and out['compact_invariants_pass']
    out.update(detail_checks(rows))
    out['review_check_pass']=out['nominal_review_pass'] and out['scoped_service_pass'] and out['source_preservation_pass'] and out['output_rotation_clearance_pass'] and out['hall_removed_module_service_pass'] and out['retention_contact_pass']
    (A.OUTPUT/'r19-reopen-qa.json').write_text(json.dumps(out,indent=2))


def publish():
    qa=json.loads((A.OUTPUT/'r19-reopen-qa.json').read_text());assert qa['review_check_pass'],'R19 scoped checks incomplete'
    C.activate();doc=A.APP.activeDocument
    for project in A.APP.data.dataProjects:
        if project.name=='AgentDock':
            assert doc.saveAs(NAME,project.rootFolder,'R19 REVIEW: D shaft and bearing retention; open physical fit, torque and complete assembly acceptance.','');break
    else:raise RuntimeError('AgentDock project missing')
    saved_check()


def saved_check():
    doc=A.APP.activeDocument;assert doc.name.startswith(NAME);df=doc.dataFile
    d={'document':doc.name,'saved':bool(df)}
    if df:d.update({'data_file_id':df.id,'version':df.versionNumber,'cloud_processing_complete':df.isComplete})
    (A.OUTPUT/'r19-active-document.json').write_text(json.dumps(d,indent=2))


def detail_checks(rows):
    report=json.loads((A.OUTPUT/'r19-integration.json').read_text())
    out={'source_checks':[],'service_samples':[],'output_rotation':[],
         'service_scope':'Slot1 removed from enclosure; outboard gears and index hub removed for bearing service; Hall module removal explicitly recorded where needed.',
         'rotation_scope':'Output shaft/hubs/clamps/drum plates/magnet only, 5 degree discrete samples. Meshing gears and freely pivoting leaves excluded; not full flip kinematics.',
         'full_flap_kinematics_verified':False,'physical_fit_verified':False}
    for spec in report['screws']:
        group=[r for r in rows if r[0].startswith(spec['component']+':')];mat=matrix(spec['origin_mm'],spec['axis'])
        residual=[];errs=[]
        for path,b,bb in group:
            i=int(b.name.rsplit('_',1)[1]);ref=M.copy(source(spec['kind'])[i][2]);M.transform(ref,mat)
            for target,tool in [(b,ref),(ref,b)]:
                t=M.copy(target)
                ok=M.booleanOperation(t,M.copy(tool),fusion.BooleanTypes.DifferenceBooleanType)
                residual.append(t.volume*1000 if ok else None)
        out['source_checks'].append({'component':spec['component'],'body_count':len(group),'residuals_mm3':residual,
            'pass':len(group)==len(source(spec['kind'])) and all(v is not None and abs(v)<.00001 for v in residual)})
    out['source_preservation_pass']=len(out['source_checks'])==18 and all(r['pass'] for r in out['source_checks'])
    def ismodule(r):
        p=r[0];return '_probe1_' in p or p.startswith(('AD-MA-105_COMPACT_FLIP_SLOT1:','AD-EC-HALL_TI_FORMED_SLOT1:','AD-EC-HEADER_probe1:')) or (p.startswith((PREFIX,'AD-R13_','AD-R17_','AD-R18_')) and ('_S1:' in p or '_S1_' in p))
    scope=[r for r in rows if ismodule(r)]
    def isoutboard(r):
        p=r[0];return p.startswith(tuple(PREFIX+n for n in ('GEAR_','DRUM_CLAMP_','INDEX_HUB_','INDEX_CLAMP_'))) or 'AD-EC-9098_DIAMETRIC_MAGNET' in p or 'AD-MP-023_MAGNET_POCKET_RETAINER' in p
    def ishall(r):
        return '_probe1_' in r[0] or r[0].startswith(('AD-R13_','AD-EC-HALL_','AD-EC-HEADER_probe1:')) or 'hall_probe' in r[0] or 'AD-PCB-HALL' in r[0]
    base=[r for r in scope if not isoutboard(r) and not ishall(r)]
    def selected(prefix):return [r for r in scope if r[0].startswith(prefix+':')]
    def sweep(name,moving,fixed,vector,steps,increment):
        trials=[]
        for i in range(steps):
            moved=[]
            for p,b,bb in moving:
                t=M.copy(b);R.move(t,[v*i*increment for v in vector]);moved.append((p,t,t.preciseBoundingBox))
            q=Q.collide([moved,fixed]);trials.append({'travel_mm':i*increment,**q})
        out['service_samples'].append({'name':name,'moving_bodies':len(moving),'samples':trials,'pass':bool(moving) and all(clean(q) for q in trials)})
    for joint in [r for r in report['cap_joints'] if r['slot']==1]:
        sc=selected(joint['screw']);nut=selected(joint['nut']);fixed=[r for r in base if r not in sc and r not in nut]
        sweep(joint['screw']+'_extraction',sc,fixed,joint['extract_vector'],17,.5)
        sweep(joint['nut']+'_loading',nut,fixed,(0,1,0),17,.5)
        x,y,z=joint['head_mm'];axis='-x' if joint['side']=='L' else 'x'
        driver=R.cylx(0,0,0,1.5,25);M.transform(driver,matrix((x+joint['extract_vector'][0]*.05,y,z),axis))
        q=Q.collide([[('TX6_driver_D3',driver,driver.preciseBoundingBox)],[r for r in base if r not in sc]])
        out['service_samples'].append({'name':joint['screw']+'_driver','samples':[q],'pass':clean(q)})
    hardware=[r for r in base if r[0].startswith((PREFIX+'CAP_SCREW_',PREFIX+'CAP_NUT_'))]
    for side,vec in [('L',(-1,0,0)),('R',(1,0,0))]:
        cap=selected(PREFIX+'CAP_'+side+'_S1');bearing=selected(PREFIX+'BEARING_'+side+'_S1')
        fixed=[r for r in base if r not in hardware and r not in cap]
        sweep('CAP_'+side+'_remove',cap,fixed,vec,25,.5)
        sweep('BEARING_'+side+'_remove',bearing,[r for r in fixed if r not in bearing],vec,25,.5)
    shaft=selected(PREFIX+'D_SHAFT_S1')
    for sign in (-1,1):sweep('D_SHAFT_insert_'+str(sign),shaft,[r for r in base if r not in shaft],(sign,0,0),25,5)
    for clamp in [r for r in report['clamps'] if r['slot']==1]:
        sc=selected(clamp['screw']);nut=selected(clamp['nut']);hub=selected(clamp['hub'])
        sweep(clamp['label']+'_clamp_screw',sc,hub,(0,-1,0),17,.5)
        sweep(clamp['label']+'_clamp_nut',nut,hub,(0,0,1),21,.5)
        # Confirm the screw tip meets the flat rather than relying on a floating head.
        moved=[]
        for p,b,bb in sc:
            t=M.copy(b);R.move(t,(0,.03,0));moved.append((p,t,t.preciseBoundingBox))
        contact=Q.collide([moved,shaft]);out['service_samples'].append({'name':clamp['label']+'_tip_contacts_D_flat','samples':[contact],'pass':bool(contact['interferences']) and not contact['errors']})
    rotating=[r for r in scope if r[0].startswith(tuple(PREFIX+n for n in ('D_SHAFT_','DRUM_L_','DRUM_R_','GEAR_DRUM_','INDEX_HUB_','DRUM_CLAMP_','INDEX_CLAMP_'))) or 'AD-EC-9098_DIAMETRIC_MAGNET' in r[0] or 'AD-MP-023_MAGNET_POCKET_RETAINER' in r[0]]
    fixed=[r for r in scope if r not in rotating and 'flap_24_' not in r[0] and not r[0].startswith((PREFIX+'GEAR_MOTOR_',PREFIX+'GEAR_IDLER_'))]
    for angle in range(0,360,5):
        mat=core.Matrix3D.create();mat.setToRotation(math.radians(angle),core.Vector3D.create(1,0,0),A.point(OFFSETS[0],AY,AZ))
        moved=[]
        for p,b,bb in rotating:
            t=M.copy(b);M.transform(t,mat);moved.append((p,t,t.preciseBoundingBox))
        out['output_rotation'].append({'angle_degrees':angle,**Q.collide([moved,fixed])})
    out['output_rotation_clearance_pass']=all(clean(q) for q in out['output_rotation'])
    out['scoped_service_pass']=all(r['pass'] for r in out['service_samples'])
    hall=K.detail_checks(rows);out['hall_full_assembly_checks']=hall
    out['hall_service_pass']=hall['service_extraction_pass'] and hall['head_capture_pass']
    sr=hall['service_extraction'][0]
    moving=[r for r in scope if r[0] in sr['moving_probe_paths']]
    cover=[r for r in scope if r[0].startswith('AD-R13_COVER_S1:')]
    fixed=[r for r in scope if r not in cover and not r[0].startswith('AD-R13_SCREW_COVER')]
    sweep('HALL_cover_removed_module',cover,fixed,(1,0,0),17,.5)
    sweep('HALL_probe_removed_module',moving,[r for r in fixed if r not in moving],(1,0,0),17,.5)
    out['hall_removed_module_service_pass']=hall['head_capture_pass'] and all(r['pass'] for r in out['service_samples'][-2:])
    out['scoped_service_pass']=all(r['pass'] for r in out['service_samples'])
    seats=[]
    for joint in [r for r in report['cap_joints'] if r['slot']==1]:
        moved=[]
        for path,b,bb in selected(joint['screw']):
            t=M.copy(b);R.move(t,[-v*.03 for v in joint['extract_vector']]);moved.append((path,t,t.preciseBoundingBox))
        q=Q.collide([moved,selected(joint['cap'])+selected(PREFIX+'FRAME_S1')])
        seats.append({'name':joint['screw']+'_head_seat','interferences':q['interferences'],'errors':q['errors'],'pass':bool(q['interferences']) and not q['errors']})
    for side,sgn in [('L',-1),('R',1)]:
        bearing=selected(PREFIX+'BEARING_'+side+'_S1')
        outer=max(bearing,key=lambda r:r[2].maxPoint.y-r[2].minPoint.y)
        inner=min(bearing,key=lambda r:r[2].maxPoint.y-r[2].minPoint.y)
        for direction,fixture in [(sgn,selected(PREFIX+'CAP_'+side+'_S1')),(-sgn,selected(PREFIX+'FRAME_S1'))]:
            t=M.copy(outer[1]);R.move(t,[direction*.1,0,0]);q=Q.collide([[('outer_race_advanced',t,t.preciseBoundingBox)],fixture])
            seats.append({'name':'BEARING_'+side+'_outer_stop_'+str(direction),'interferences':q['interferences'],'errors':q['errors'],'pass':bool(q['interferences']) and not q['errors']})
        hub=selected(PREFIX+('GEAR_DRUM_S1' if side=='L' else 'INDEX_HUB_S1'));moved=[]
        for path,b,bb in hub:
            t=M.copy(b);R.move(t,[-sgn*.08,0,0]);moved.append((path,t,t.preciseBoundingBox))
        q=Q.collide([moved,[inner]])
        seats.append({'name':'BEARING_'+side+'_inner_neck_contact','interferences':q['interferences'],'errors':q['errors'],'pass':bool(q['interferences']) and not q['errors']})
    out['retention_contact_checks']=seats
    out['retention_contact_pass']=all(r['pass'] for r in seats)
    out['service_and_motion_checks_complete']=False
    return out
