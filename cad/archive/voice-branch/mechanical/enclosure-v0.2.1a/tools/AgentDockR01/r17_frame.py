"""Join the compact module frame and establish a removable base joint."""
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import adsk.core as core
import adsk.fusion as fusion

NAME='AgentDock_R17_Frame_Base_Fastening'
PREFIX='AD-R17_'
OFFSETS=(56.55,176.55,296.55)
PATTERN=((-36,103),(-36,142),(50,103),(50,142))


def run(api,mode):
    global A,M,R,Q,C,P,E,K
    A=api;M=fusion.TemporaryBRepManager.get()
    for filename,key in [('r04_tall.py','R'),('r05_compact.py','Q'),('r06_components.py','C'),
                         ('r07_interconnect.py','P'),('r08_vendor_parts.py','E'),('r13_retention.py','K')]:
        spec=importlib.util.spec_from_file_location('r17_'+key,Path(__file__).with_name(filename))
        mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
        globals()[key]=mod;mod.A=A;mod.M=M
    C.R=R;C.Q=Q;Q.R=R;P.C=C;P.R=R;P.Q=Q;K.R=R;K.C=C;K.Q=Q;C.activate()
    if mode=='r17_inspect':inspect()
    elif mode=='r17_build_check':build();check()
    elif mode=='r17_check':check()
    elif mode=='r17_details':details()
    elif mode=='r17_publish':publish()
    elif mode=='r17_saved_check':saved_check()
    else:raise ValueError(mode)
    A.APP.userInterface.messageBox(mode+' completed.')


def source():
    data=json.loads((A.CAD/'evidence/r17-hardware-sources.json').read_text())
    s=data['screw'];path=A.CAD/s['file']
    assert hashlib.sha256(path.read_bytes()).hexdigest()==s['sha256']
    return C.step_records(path)


def inspect():
    src=source();out={'source':[],'frames':[],'base':[]}
    for cn,bn,b in src:
        surfaces=[]
        for f in b.faces:
            g=f.geometry
            if g.surfaceType==core.SurfaceTypes.ConeSurfaceType:
                surfaces.append({'kind':'cone','origin_mm':[g.origin.x*10,g.origin.y*10,g.origin.z*10],
                                 'axis':[g.axis.x,g.axis.y,g.axis.z],'radius_mm':g.radius*10,
                                 'half_angle_rad':g.halfAngle,'bounds_mm':R.bounds(f.boundingBox)})
        out['source'].append({'component':cn,'body':bn,'bounds_mm':R.bounds(b.preciseBoundingBox),
                              'volume_mm3':b.volume*1000,'surfaces':surfaces})
    for o in A.ROOT.allOccurrences:
        if not o.isVisible:continue
        if o.component.name.startswith(('AD-MP-001','AD-MP-002')):
            out['base'].append({'path':o.fullPathName,'bounds_mm':R.bounds(o.preciseBoundingBox),
                                'bodies':[(b.name,b.lumps.count) for b in o.bRepBodies]})
        if (o.fullPathName.startswith('AD-MA-105_COMPACT_FLIP_SLOT1:') and o.component.name.startswith(('AD-MP-035','support L'))) or o.component.name=='AD-R13_RIGHT_POST_S1':
            out['frames'].append({'path':o.fullPathName,'bounds_mm':R.bounds(o.preciseBoundingBox),
                                  'bodies':[(b.name,b.lumps.count) for b in o.bRepBodies]})
    (A.OUTPUT/'r17-inspection.json').write_text(json.dumps(out,indent=2))


def union(c,t):
    b=c.bRepBodies.item(0);q=M.copy(b);name=b.name;appearance=b.appearance
    assert M.booleanOperation(q,t,fusion.BooleanTypes.UnionBooleanType)
    b.deleteMe();b=c.bRepBodies.add(q);b.name=name;b.appearance=appearance


def screw(slot,index,x,y,src):
    _,c=A.component(PREFIX+'SCREW_S'+str(slot)+'_'+str(index),'WURTH_40243_10_FACTORY_STEP_PROPOSED')
    mat=core.Matrix3D.create()
    mat.setWithCoordinateSystem(A.point(x,y,.15),core.Vector3D.create(0,0,1),
                                core.Vector3D.create(1,0,0),core.Vector3D.create(0,1,0))
    for n,(_,_,b) in enumerate(src):
        q=M.copy(b);assert M.transform(q,mat)
        C.writebody(c,'Wurth_source_'+str(n),q,'gray')
    c.attributes.add('AgentDock','source_file','vendor/r17-hardware/Wurth_40243_10_M3x10.stp')
    c.attributes.add('AgentDock','procurement','Proposed; not purchased')
    return c


def nut(slot,index,x,y):
    _,c=A.component(PREFIX+'NUT_S'+str(slot)+'_'+str(index),'WURTH_030093_DIMENSION_DERIVED_NOT_VENDOR_STEP')
    K.hexprism(c,'M3_AF5_5_H2_4',x,y,6,5.5,2.4,'z')
    C.cut(c,C.cylz(x,y,5.99,1.6,2.42));A.color(c,'gray')
    c.attributes.add('AgentDock','source','Wurth 030093 product table; nominal AF5.5 height2.4; thread simplified to diameter3.2')
    c.attributes.add('AgentDock','procurement','Proposed; not purchased')
    return c


def countersink(x,y):
    t=C.cylz(x,y,-.1,2.9,.65)
    cone=M.createCylinderOrCone(A.point(x,y,.55),.275,A.point(x,y,1.8),.15)
    assert M.booleanOperation(t,cone,fusion.BooleanTypes.UnionBooleanType)
    assert M.booleanOperation(t,C.cylz(x,y,-.1,1.7,3.2),fusion.BooleanTypes.UnionBooleanType)
    return t


def build():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/'AgentDock_R16_Tactile_Switches.f3d')))
    C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    src=source();assert len(src)==4
    A.REPORT={'revision':'R17','geometry_base':'R16','status':'building','hidden_native_parts':[],
              'frames':[],'fasteners':[],'electrical_CAD_changed':False,'BOM_changed':False,
              'physical_validation':False,'whole_enclosure_removal_sequence_verified':False,
              'procurement':'proposed_not_purchased','open_interfaces':['AD-ICD-FFC-001','AD-ICD-SW-001']}
    bases=[]
    for oldprefix,side in [('AD-MP-001_BASE_L','L'),('AD-MP-002_BASE_R','R')]:
        old=next(o for o in A.ROOT.occurrences if o.isVisible and o.component.name==oldprefix)
        _,base=A.component(PREFIX+'BASE_'+side,'R17_BASE_WITH_MODULE_COUNTERSINKS')
        C.writebody(base,'Base_'+side,M.copy(old.bRepBodies.item(0)),'blue')
        E.hide([old.fullPathName]);bases.append(base)
    for slot,dx in enumerate(OFFSETS,1):
        pref='AD-MA-105_COMPACT_FLIP_SLOT'+str(slot)+':'
        lower=next(o for o in A.ROOT.allOccurrences if o.isVisible and o.fullPathName.startswith(pref) and o.component.name.startswith('AD-MP-035'))
        left=next(o for o in A.ROOT.allOccurrences if o.isVisible and o.fullPathName.startswith(pref) and o.component.name.startswith('support L'))
        right=next(o for o in A.ROOT.occurrences if o.isVisible and o.component.name=='AD-R13_RIGHT_POST_S'+str(slot))
        _,frame=A.component(PREFIX+'FRAME_S'+str(slot),'ONE_PIECE_PRINTED_FRAME_TARGET')
        C.writebody(frame,'Continuous_frame',M.copy(lower.bRepBodies.item(0)),'blue')
        for x in (-50,55):
            for y in (103,142):union(frame,C.cylz(x+dx,y,3,1.71,3))
        for x,post in [(-44.8,left),(41.2,right)]:
            union(frame,C.box_tool(x+dx,118.2,77.4,3.6,2.6,3))
            union(frame,M.copy(post.bRepBodies.item(0)))
        for index,(localx,y) in enumerate(PATTERN,1):
            x=dx+localx
            union(frame,C.cylz(x,y,5.9,5,4.1))
            K.hexprism(frame,'Nut_antirotation_pocket',x,y,6,5.8,2.65,'z',A.CUT)
            C.cut(frame,C.box_tool(x-2.9,y-5.1,6,5.8,5.1,2.65))
            C.cut(frame,C.cylz(x,y,2.9,1.7,7.3))
            for base in bases:C.cut(base,countersink(x,y))
            sc=screw(slot,index,x,y,src);nc=nut(slot,index,x,y)
            A.REPORT['fasteners'].append({'slot':slot,'index':index,'xy_mm':[x,y],
                 'screw_component':sc.name,'nut_component':nc.name,'head_top_z_mm':.15,
                 'screw_tip_z_mm':10.15,'nut_bottom_z_mm':6,'nut_top_z_mm':8.4,
                 'tail_beyond_nut_mm':1.75,'nut_loading_direction':[0,1,0],
                 'nominal_bolt_clamp_stack_mm':6,'nut_pocket_AF_mm':5.8,
                 'nut_pocket_vertical_clearance_mm':.25,'thread_engagement_verified':False})
        E.hide([lower.fullPathName,left.fullPathName,right.fullPathName])
        b=frame.bRepBodies.item(0)
        A.REPORT['frames'].append({'slot':slot,'name':frame.name,'bounds_mm':R.bounds(b.preciseBoundingBox),
                                  'bodies':frame.bRepBodies.count,'lumps':b.lumps.count,
                                  'source_paths':[lower.fullPathName,left.fullPathName,right.fullPathName]})
        A.checkpoint('R17 continuous frame slot '+str(slot))
    for c in A.DESIGN.allComponents:
        for sk in c.sketches:sk.isVisible=False
    capture();exp=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    A.REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
    A.REPORT['status']='exported_pending_reopen_check'
    (A.OUTPUT/'r17-integration.json').write_text(json.dumps(A.REPORT,indent=2))


def capture():
    R.views('R17',A.OUTPUT)
    state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    try:
        for o,_ in state:
            n=o.component.name
            o.isLightBulbOn=(n.startswith('AD-MA-105_COMPACT_FLIP_SLOT1') or n.startswith('AD-EC-HALL_TI_FORMED_SLOT1')
                            or n.startswith('AD-EC-HEADER_probe1') or n.startswith(PREFIX+'FRAME_S1')
                            or n.startswith((PREFIX+'SCREW_S1',PREFIX+'NUT_S1'))
                            or (n.startswith('AD-R13_') and n.endswith('_S1') and 'RIGHT_POST' not in n))
        P.saveview('R17_single_module',core.ViewOrientations.IsoTopRightViewOrientation)
        for o,_ in state:o.isLightBulbOn=o.component.name.startswith((PREFIX+'FRAME',PREFIX+'BASE',PREFIX+'SCREW',PREFIX+'NUT'))
        P.saveview('R17_frame_base',core.ViewOrientations.IsoTopRightViewOrientation)
        P.saveview('R17_bottom',core.ViewOrientations.BottomViewOrientation)
    finally:
        for o,on in state:o.isLightBulbOn=on
    P.saveview('R17_review',core.ViewOrientations.FrontViewOrientation)


def check():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))));C.activate()
    rows=Q.bodies();new=[r for r in rows if r[0].startswith(PREFIX)];rest=[r for r in rows if not r[0].startswith(PREFIX)]
    inside=Q.collide([new],True)
    report={'revision':'R17','new_body_count':len(new),'other_body_count':len(rest),
            'new_to_rest':Q.collide([new,rest]),'new_pair_errors':inside['errors'],
            'cross_component_intersections':[r for r in inside['interferences'] if r['a'].rsplit('/',1)[0]!=r['b'].rsplit('/',1)[0]],
            'same_component_intersections':[r for r in inside['interferences'] if r['a'].rsplit('/',1)[0]==r['b'].rsplit('/',1)[0]],
            'physical_validation':False,'whole_enclosure_removal_sequence_verified':False}
    report['printed_parts']=[{'name':o.component.name,'bodies':o.component.bRepBodies.count,
                              'lumps':[b.lumps.count for b in o.component.bRepBodies]} for o in A.ROOT.occurrences
                             if o.isVisible and o.component.name.startswith((PREFIX+'FRAME',PREFIX+'BASE'))]
    report['connected_printed_parts_pass']=len(report['printed_parts'])==5 and all(r['bodies']==1 and r['lumps']==[1] for r in report['printed_parts'])
    src=source();sourceqa=Q.collide([[('supplier',b,b.preciseBoundingBox) for _,_,b in src]],True)
    report['source_internal']=sourceqa;expected=sorted(r['volume_mm3'] for r in sourceqa['interferences'])
    report['screws']=[];report['tool_access']=[];report['nut_loading']=[];report['head_seating']=[]
    data=json.loads((A.OUTPUT/'r17-integration.json').read_text())
    for bolt in data['fasteners']:
        x,y=bolt['xy_mm'];sp=bolt['screw_component']+':';np=bolt['nut_component']+':'
        group=[r for r in rows if r[0].startswith(sp)];nutrows=[r for r in rows if r[0].startswith(np)]
        qa=Q.collide([group],True);actual=sorted(r['volume_mm3'] for r in qa['interferences'])
        volumes=[abs(r[1].volume*1000-src[int(r[1].name.rsplit('_',1)[1])][2].volume*1000) for r in group]
        report['screws'].append({'component':bolt['screw_component'],'source_volume_errors_mm3':volumes,
                                'source_overlap_volumes_mm3':expected,'placed_overlap_volumes_mm3':actual,
                                'pass':len(group)==4 and max(volumes)<.0001 and len(actual)==len(expected) and not qa['errors'] and all(abs(a-b)<.001 for a,b in zip(actual,expected))})
        tool=C.cylz(x,y,-25,2,25.05);fixed=[r for r in rows if r not in group]
        tq=Q.collide([[('TX10_driver_shank_D4',tool,tool.preciseBoundingBox)],fixed])
        report['tool_access'].append({'xy_mm':[x,y],'diameter_mm':4,'z_range_mm':[-25,.05],**tq})
        fixednuts=[r for r in rows if r not in group and r not in nutrows]
        samples=[]
        for i in range(17):
            moved=[]
            for path,b,bb in nutrows:
                t=M.copy(b);R.move(t,[0,-i*.5,0]);moved.append((path,t,t.preciseBoundingBox))
            samples.append({'travel_minus_y_mm':i*.5,**Q.collide([moved,fixednuts])})
        report['nut_loading'].append({'component':bolt['nut_component'],'samples':samples,
                                     'pass':all(not s['interferences'] and not s['errors'] for s in samples)})
        # Advancing into the matching cone must meet the base; nominal placement must not intersect it.
        base=[r for r in rows if r[0].startswith(PREFIX+'BASE')]
        head=next(r for r in group if abs((r[2].maxPoint.x-r[2].minPoint.x)*10-5.5)<.00001)
        t=M.copy(head[1]);R.move(t,[0,0,.03]);seat=Q.collide([[('head_advanced_0_03',t,t.preciseBoundingBox)],base])
        report['head_seating'].append({'xy_mm':[x,y],**seat,'pass':bool(seat['interferences']) and not seat['errors']})
    report['source_preservation_pass']=len(report['screws'])==12 and all(r['pass'] for r in report['screws']) and not sourceqa['errors']
    report['bottom_tool_access_pass']=len(report['tool_access'])==12 and all(not r['interferences'] and not r['errors'] for r in report['tool_access'])
    report['nut_loading_pass']=len(report['nut_loading'])==12 and all(r['pass'] for r in report['nut_loading'])
    report['head_seating_pass']=len(report['head_seating'])==12 and all(r['pass'] for r in report['head_seating'])
    report['front_gaps_mm']=[o.preciseBoundingBox.minPoint.z*10-71 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')]
    report['visible_flap_count']=sum(o.isVisible and o.component.name.startswith('flap_24_') for o in A.ROOT.allOccurrences)
    report['nfc_exposure_mm']=[o.preciseBoundingBox.maxPoint.z*10-71 for o in A.ROOT.occurrences if o.isVisible and o.component.name.startswith('AD-MP-010_CARD_R05_LOW')]
    report['compact_invariants_pass']=report['visible_flap_count']==72 and len(report['front_gaps_mm'])==3 and all(abs(v-4)<.000001 for v in report['front_gaps_mm']) and len(report['nfc_exposure_mm'])==3 and all(abs(v-12)<.000001 for v in report['nfc_exposure_mm'])
    # Hall extraction is rechecked against the joined frame; removed-module tool reporting remains R13 scope.
    hall=K.detail_checks(rows)
    report['hall_service_extraction']=hall['service_extraction'] if 'service_extraction' in hall else hall
    report['hall_service_extraction_pass']=hall['service_extraction_pass']
    report['hall_head_capture_pass']=hall['head_capture_pass']
    report['review_check_pass']=all(report[k] for k in ('connected_printed_parts_pass','source_preservation_pass','bottom_tool_access_pass','nut_loading_pass','head_seating_pass','compact_invariants_pass','hall_service_extraction_pass','hall_head_capture_pass')) and not report['new_to_rest']['interferences'] and not report['new_to_rest']['errors'] and not report['cross_component_intersections'] and not report['new_pair_errors']
    (A.OUTPUT/'r17-reopen-qa.json').write_text(json.dumps(report,indent=2))
    P.saveview('R17_review',core.ViewOrientations.FrontViewOrientation)


def publish():
    qa=json.loads((A.OUTPUT/'r17-reopen-qa.json').read_text())
    if not qa['review_check_pass']:raise RuntimeError('R17 unresolved scoped geometry checks')
    C.activate();doc=A.APP.activeDocument
    for project in A.APP.data.dataProjects:
        if project.name=='AgentDock':
            assert doc.saveAs(NAME,project.rootFolder,'R17 REVIEW: three continuous frames, twelve bottom-access M3x10 joints, side-loaded nut pockets. Physical qualification and full mechanism completion remain open.','')
            break
    else:raise RuntimeError('AgentDock project missing')
    saved_check()


def details():
    rows=Q.bodies();original=A.APP.activeDocument;selected=[]
    for path,b,bb in rows:
        if not path.startswith((PREFIX+'FRAME_S1:',PREFIX+'BASE_L:',PREFIX+'SCREW_S1_1:',PREFIX+'NUT_S1_1:')):continue
        q=M.copy(b)
        if M.booleanOperation(q,C.box_tool(14,102.8,-.5,13,.4,11),fusion.BooleanTypes.IntersectionBooleanType) and q.volume>1e-12:
            selected.append((path,b.name,q))
    A.APP.documents.add(core.DocumentTypes.FusionDesignDocumentType);C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    for i,(path,name,b) in enumerate(selected):
        _,c=A.component('SECTION_'+str(i),'DIAGNOSTIC_CUT_COPY_NOT_PRODUCT')
        C.writebody(c,name,b,'blue' if 'FRAME' in path else 'light' if 'BASE' in path else 'orange' if 'SCREW' in path else 'gray')
    P.saveview('R17_fastener_section',core.ViewOrientations.FrontViewOrientation)
    A.APP.activeDocument.close(False);original.activate();C.activate()


def saved_check():
    doc=A.APP.activeDocument;assert doc.name.startswith(NAME)
    df=doc.dataFile;data={'document':doc.name,'saved':bool(df)}
    if df:data.update({'data_file_id':df.id,'version':df.versionNumber,'cloud_processing_complete':df.isComplete})
    (A.OUTPUT/'r17-active-document.json').write_text(json.dumps(data,indent=2))
