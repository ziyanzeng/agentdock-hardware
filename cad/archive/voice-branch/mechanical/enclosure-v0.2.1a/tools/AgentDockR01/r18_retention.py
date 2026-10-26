"""Inspect and retain the motor and rotating shaft interfaces of R17."""
import importlib.util
import hashlib
import json
import math
from pathlib import Path
import adsk.core as core
import adsk.fusion as fusion

NAME='AgentDock_R18_Mechanism_Retention'
PREFIX='AD-R18_'
OFFSETS=(56.55,176.55,296.55)
SOURCE_CACHE={}
EARS=((108.419589046988,50.0011554356244),(142.939585100791,44.2244892305005))


def run(api,mode):
    global A,M,R,Q,C,P,E,K
    A=api;M=fusion.TemporaryBRepManager.get()
    for filename,key in [('r04_tall.py','R'),('r05_compact.py','Q'),('r06_components.py','C'),
                         ('r07_interconnect.py','P'),('r08_vendor_parts.py','E'),('r13_retention.py','K')]:
        sp=importlib.util.spec_from_file_location('r18_'+key,Path(__file__).with_name(filename))
        mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod)
        globals()[key]=mod;mod.A=A;mod.M=M
    C.R=R;C.Q=Q;Q.R=R;P.C=C;P.R=R;P.Q=Q;K.R=R;K.C=C;K.Q=Q;C.activate()
    if mode=='r18_inspect':inspect()
    elif mode=='r18_sources':inspect_sources()
    elif mode=='r18_build_check':build();check()
    elif mode=='r18_check':check()
    elif mode=='r18_publish':publish()
    elif mode=='r18_saved_check':saved_check()
    elif mode=='r18_capture':capture()
    else:raise ValueError(mode)
    A.APP.userInterface.messageBox(mode+' completed.')


def inspect():
    out=[]
    for o in A.ROOT.allOccurrences:
        if not o.isVisible:continue
        if not ((o.fullPathName.startswith('AD-MA-105_COMPACT_FLIP_SLOT1:') and not o.component.name.startswith(('flap_','C_','R_','Pin','hall_probe'))) or o.component.name=='AD-R17_FRAME_S1'):continue
        item={'path':o.fullPathName,'bounds_mm':R.bounds(o.preciseBoundingBox),'bodies':[]}
        for b in o.bRepBodies:
            if not b.isVisible:continue
            fs=[]
            for f in b.faces:
                g=f.geometry
                if g.surfaceType==core.SurfaceTypes.CylinderSurfaceType and abs(g.axis.x)>.999:
                    fs.append({'kind':'cylinder','origin_mm':[g.origin.x*10,g.origin.y*10,g.origin.z*10],
                               'axis':[g.axis.x,g.axis.y,g.axis.z],'radius_mm':g.radius*10,'bounds_mm':R.bounds(f.boundingBox)})
                elif g.surfaceType==core.SurfaceTypes.PlaneSurfaceType and abs(g.normal.x)>.999:
                    fs.append({'kind':'planeX','origin_x_mm':g.origin.x*10,'area_mm2':f.area*100,'bounds_mm':R.bounds(f.boundingBox)})
            item['bodies'].append({'name':b.name,'bounds_mm':R.bounds(b.preciseBoundingBox),'lumps':b.lumps.count,'faces':fs})
        out.append(item)
    (A.OUTPUT/'r18-inspection.json').write_text(json.dumps(out,indent=2))


def inspect_sources():
    out={}
    for key,path in [('motor','vendor/r18-hardware/Wurth_00973_10_M3x10.stp'),
                     ('bridge','vendor/r18-hardware/Wurth_40243_8_M3x8.stp')]:
        if not (A.CAD/path).exists():continue
        rows=C.step_records(A.CAD/path)
        out[key]=[{'component':cn,'body':bn,'bounds_mm':R.bounds(b.preciseBoundingBox),'volume_mm3':b.volume*1000} for cn,bn,b in rows]
    (A.OUTPUT/'r18-source-inspection.json').write_text(json.dumps(out,indent=2))


def source(kind):
    if kind in SOURCE_CACHE:return SOURCE_CACHE[kind]
    d=json.loads((A.CAD/'evidence/r18-hardware-sources.json').read_text())['screw' if kind=='motor' else 'bridge_screw']
    p=A.CAD/d['file'];assert hashlib.sha256(p.read_bytes()).hexdigest()==d['sha256']
    SOURCE_CACHE[kind]=cached_step(p)
    return SOURCE_CACHE[kind]


def cached_step(path):
    # Keep the tiny source documents open for this run; closing them re-enters
    # Fusion's deferred-session cleanup and stalled the long-lived session.
    active=A.APP.activeDocument
    A.APP.importManager.importToNewDocument(A.APP.importManager.createSTEPImportOptions(str(path)))
    doc=A.APP.activeDocument;design=fusion.Design.cast(A.APP.activeProduct)
    rows=[(o.component.name,b.name,M.copy(b)) for o in design.rootComponent.allOccurrences if o.isVisible for b in o.bRepBodies if b.isVisible]
    rows += [(design.rootComponent.name,b.name,M.copy(b)) for b in design.rootComponent.bRepBodies if b.isVisible]
    active.activate();C.activate()
    return rows


def union(c,t):
    b=c.bRepBodies.item(0);q=M.copy(b);name=b.name;app=b.appearance
    assert M.booleanOperation(q,t,fusion.BooleanTypes.UnionBooleanType)
    b.deleteMe();b=c.bRepBodies.add(q);b.name=name;b.appearance=app


def screw(kind,slot,index,xyz,src):
    _,c=A.component(PREFIX+kind.upper()+'_SCREW_S'+str(slot)+'_'+str(index),'UNMODIFIED_WURTH_STEP_PROPOSED')
    mat=core.Matrix3D.create()
    axes=((-1,0,0),(0,1,0),(0,0,-1)) if kind=='motor' else ((0,0,-1),(1,0,0),(0,-1,0))
    mat.setWithCoordinateSystem(A.point(*xyz),*[core.Vector3D.create(*v) for v in axes])
    for n,(_,_,b) in enumerate(src):
        q=M.copy(b);assert M.transform(q,mat);C.writebody(c,'Wurth_source_'+str(n),q,'gray')
    c.attributes.add('AgentDock','procurement','Proposed; not purchased')
    c.attributes.add('AgentDock','source_mpn','00973 10' if kind=='motor' else '40243 8')
    return c


def nut(kind,slot,index,xyz):
    _,c=A.component(PREFIX+kind.upper()+'_NUT_S'+str(slot)+'_'+str(index),'WURTH_030093_DIMENSION_DERIVED_NOT_FACTORY_STEP')
    x,y,z=xyz;axis='x' if kind=='motor' else 'z'
    K.hexprism(c,'M3_AF5_5_H2_4',x,y,z,5.5,2.4,axis)
    tool=R.cylx(x-.01,y,z,1.6,2.42) if axis=='x' else C.cylz(x,y,z-.01,1.6,2.42)
    C.cut(c,tool);A.color(c,'gray')
    c.attributes.add('AgentDock','thread','Simplified bore diameter3.2; engagement not validated')
    return c


def sink(x,y):
    t=C.cylz(x,y,145.45,2.9,.65)
    cone=M.createCylinderOrCone(A.point(x,y,145.45),.275,A.point(x,y,144.2),.15)
    assert M.booleanOperation(t,cone,fusion.BooleanTypes.UnionBooleanType)
    assert M.booleanOperation(t,C.cylz(x,y,142.9,1.7,3.2),fusion.BooleanTypes.UnionBooleanType)
    return t


def build():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/'AgentDock_R17_Frame_Base_Fastening.f3d')))
    C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    sources={k:source(k) for k in ('motor','bridge')};assert len(sources['motor'])==3 and len(sources['bridge'])==4
    A.REPORT={'revision':'R18','geometry_base':'R17','hidden_native_parts':[],'fasteners':[],
              'electrical_CAD_changed':False,'BOM_changed':False,'physical_validation':False,
              'whole_enclosure_removal_sequence_verified':False,'open_interfaces':['AD-ICD-FFC-001','AD-ICD-SW-001'],
              'status':'building','shaft_bearing_axial_retention_complete':False}
    for slot,dx in enumerate(OFFSETS,1):
        oldframe=next(o for o in A.ROOT.occurrences if o.isVisible and o.component.name=='AD-R17_FRAME_S'+str(slot))
        oldbridge=next(o for o in A.ROOT.allOccurrences if o.isVisible and o.fullPathName.startswith('AD-MA-105_COMPACT_FLIP_SLOT'+str(slot)+':') and o.component.name.startswith('bridge_24_03'))
        _,frame=A.component(PREFIX+'FRAME_S'+str(slot),'CONTINUOUS_FRAME_WITH_MOTOR_PADS_AND_BRIDGE_SHELVES')
        _,bridge=A.component(PREFIX+'BRIDGE_S'+str(slot),'SOURCE_DERIVED_BRIDGE_WITH_POSITIVE_FASTENING')
        C.writebody(frame,'Continuous_frame',M.copy(oldframe.bRepBodies.item(0)),'blue')
        C.writebody(bridge,'Bridge_with_tabs',M.copy(oldbridge.bRepBodies.item(0)),'orange')
        for index,(y,z) in enumerate(EARS,1):
            union(frame,R.cylx(dx-45,y,z,2.21,3.35))
            union(frame,R.cylx(dx-41.7,y,z,3.3,.699999165535))
            C.cut(frame,R.cylx(dx-45.1,y,z,1.7,4.2))
            xyz=[dx-40.200000834465,y,z]
            sc=screw('motor',slot,index,xyz,sources['motor']);nc=nut('motor',slot,index,[dx-47.4,y,z])
            A.REPORT['fasteners'].append({'kind':'motor','slot':slot,'index':index,'screw_component':sc.name,'nut_component':nc.name,
                'origin_mm':xyz,'tail_beyond_nut_mm':2.800000834465,'pad_diameter_mm':6.6,'unsupported_ear_gap_mm':0,
                'tool_scope':'removed single-slot module; assembled enclosure access not claimed'})
        for index,lx in enumerate((-45.3,45.3),1):
            x=dx+lx;tabx=dx+(-49 if lx<0 else 41.2)
            union(bridge,C.box_tool(tabx,121,143,7.8,8.5,3))
            union(frame,C.box_tool(tabx,120.5,138,7.8,9,5))
            # Preserve the existing clip as a locating feature; clear its volume from the shelf.
            C.cut(frame,M.copy(bridge.bRepBodies.item(0)))
            K.hexprism(frame,'Bridge_nut_pocket',x,125.5,138.6,5.8,2.65,'z',A.CUT)
            K.hexprism(bridge,'Locating_clip_nut_clearance',x,125.5,138.55,5.8,2.75,'z',A.CUT)
            C.cut(frame,C.box_tool(x-2.9,125.5,138.6,5.8,4.1,2.65))
            C.cut(frame,C.cylz(x,125.5,137.9,1.7,5.2));C.cut(bridge,sink(x,125.5))
            xyz=[x,125.5,145.85]
            sc=screw('bridge',slot,index,xyz,sources['bridge']);nc=nut('bridge',slot,index,[x,125.5,138.85])
            A.REPORT['fasteners'].append({'kind':'bridge','slot':slot,'index':index,'screw_component':sc.name,'nut_component':nc.name,
                'origin_mm':xyz,'tail_beyond_nut_mm':1.0,'nut_top_seat_z_mm':141.25,'nominal_pocket_floor_clearance_mm':.25,
                'gear_tip_z_mm':137.432323803,'screw_tip_z_mm':137.85,'axial_gear_envelope_vertical_gap_mm':.417676197})
        E.hide([oldframe.fullPathName,oldbridge.fullPathName]);A.checkpoint('R18 motor and bridge slot '+str(slot))
    for c in A.DESIGN.allComponents:
        for sk in c.sketches:sk.isVisible=False
    capture();exp=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    A.REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
    A.REPORT['status']='exported_pending_reopen_check'
    (A.OUTPUT/'r18-integration.json').write_text(json.dumps(A.REPORT,indent=2))


def capture():
    R.views('R18',A.OUTPUT)
    state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    try:
        for o,_ in state:
            n=o.component.name
            o.isLightBulbOn=(n.startswith(('AD-MA-105_COMPACT_FLIP_SLOT1','AD-EC-HALL_TI_FORMED_SLOT1','AD-EC-HEADER_probe1'))
                            or (n.startswith((PREFIX,'AD-R13_')) and ('_S1' in n) and 'RIGHT_POST' not in n)
                            or n.startswith(('AD-R17_SCREW_S1','AD-R17_NUT_S1')))
        P.saveview('R18_single_module',core.ViewOrientations.IsoTopRightViewOrientation)
        P.saveview('R18_motor_side',core.ViewOrientations.LeftViewOrientation)
        for o,_ in state:
            o.isLightBulbOn=o.component.name.startswith((PREFIX+'FRAME_S1',PREFIX+'BRIDGE_S1',PREFIX+'BRIDGE_SCREW_S1',PREFIX+'BRIDGE_NUT_S1'))
        P.saveview('R18_bridge_joint',core.ViewOrientations.IsoTopRightViewOrientation)
    finally:
        for o,on in state:o.isLightBulbOn=on
    P.saveview('R18_review',core.ViewOrientations.FrontViewOrientation)


def clean(qa):return not qa['interferences'] and not qa['errors']


def check():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))));C.activate()
    rows=Q.bodies();new=[r for r in rows if r[0].startswith(PREFIX)];rest=[r for r in rows if not r[0].startswith(PREFIX)]
    pairs=Q.collide([new],True)
    out={'revision':'R18','new_body_count':len(new),'other_body_count':len(rest),'new_to_rest':Q.collide([new,rest]),
         'new_pair_errors':pairs['errors'],'cross_component_intersections':[r for r in pairs['interferences'] if r['a'].rsplit('/',1)[0]!=r['b'].rsplit('/',1)[0]],
         'same_component_intersections':[r for r in pairs['interferences'] if r['a'].rsplit('/',1)[0]==r['b'].rsplit('/',1)[0]],
         'physical_validation':False,'whole_enclosure_removal_sequence_verified':False,'shaft_bearing_axial_retention_complete':False}
    out['printed_parts']=[{'name':o.component.name,'body_count':o.component.bRepBodies.count,'lumps':[b.lumps.count for b in o.component.bRepBodies]} for o in A.ROOT.occurrences if o.isVisible and o.component.name in [PREFIX+k+'_S'+str(n) for k in ('FRAME','BRIDGE') for n in (1,2,3)]]
    out['connected_printed_parts_pass']=len(out['printed_parts'])==6 and all(r['body_count']==1 and r['lumps']==[1] for r in out['printed_parts'])
    sources={k:source(k) for k in ('motor','bridge')};expected={}
    for k,src in sources.items():
        qa=Q.collide([[('supplier',b,b.preciseBoundingBox) for _,_,b in src]],True)
        assert not qa['errors'];expected[k]=sorted(r['volume_mm3'] for r in qa['interferences'])
    out['fasteners']=[]
    for bolt in json.loads((A.OUTPUT/'r18-integration.json').read_text())['fasteners']:
        kind=bolt['kind'];slot=bolt['slot'];x,y,z=bolt['origin_mm'];dx=OFFSETS[slot-1]
        sc=bolt['screw_component']+':';nc=bolt['nut_component']+':'
        group=[r for r in rows if r[0].startswith(sc)];nr=[r for r in rows if r[0].startswith(nc)]
        # Compare in the same coordinate frame: Fusion's default approximate
        # volume varies for a helical solid under rotation even without edits.
        mat=core.Matrix3D.create()
        axes=((-1,0,0),(0,1,0),(0,0,-1)) if kind=='motor' else ((0,0,-1),(1,0,0),(0,-1,0))
        mat.setWithCoordinateSystem(A.point(x,y,z),*[core.Vector3D.create(*v) for v in axes])
        src=[]
        for cn,bn,b in sources[kind]:
            t=M.copy(b);assert M.transform(t,mat);src.append((cn,bn,t))
        eq=Q.collide([[('reference',b,b.preciseBoundingBox) for _,_,b in src]],True)
        exp=sorted(r['volume_mm3'] for r in eq['interferences'])
        over=Q.collide([group],True);actual=sorted(r['volume_mm3'] for r in over['interferences'])
        vols=[abs(r[1].volume*1000-src[int(r[1].name.rsplit('_',1)[1])][2].volume*1000) for r in group]
        residual=[]
        for path,b,bb in group:
            ref=src[int(b.name.rsplit('_',1)[1])][2]
            for a2,b2 in [(b,ref),(ref,b)]:
                t=M.copy(a2);ok=M.booleanOperation(t,M.copy(b2),fusion.BooleanTypes.DifferenceBooleanType)
                residual.append(t.volume*1000 if ok else None)
        result={'kind':kind,'slot':slot,'index':bolt['index'],'source_volume_errors_mm3':vols,
            'same_frame_source_overlap_mm3':exp,'placed_overlap_mm3':actual,'symmetric_difference_residuals_mm3':residual,
            'source_preserved':len(group)==len(src) and max(vols)<.0001 and all(v is not None and abs(v)<.00001 for v in residual) and not over['errors'] and not eq['errors'] and len(actual)==len(exp) and all(abs(a-b)<.001 for a,b in zip(actual,exp))}
        def module_path(p):return p.startswith('AD-MA-105_COMPACT_FLIP_SLOT'+str(slot)+':') or (p.startswith((PREFIX,'AD-R13_','AD-R17_')) and ('_S'+str(slot)+':' in p or '_S'+str(slot)+'_' in p)) or p.startswith(('AD-EC-HALL_TI_FORMED_SLOT'+str(slot)+':','AD-EC-HEADER_probe'+str(slot)+':'))
        scope=[r for r in rows if module_path(r[0])] if kind=='motor' else rows
        fixed=[r for r in scope if r not in group and r not in nr]
        driver=R.cylx(x+3.05,y,z,2,25) if kind=='motor' else C.cylz(x,y,z+.05,2,25)
        result['driver_access']=Q.collide([[('driver_shank_D4',driver,driver.preciseBoundingBox)],[r for r in scope if r not in group]])
        result['scope']='removed module' if kind=='motor' else 'full assembly'
        result['screw_extraction']=[];result['nut_extraction']=[]
        for category,parts,vector in [('screw_extraction',group,(1,0,0) if kind=='motor' else (0,0,1)),('nut_extraction',nr,(-1,0,0) if kind=='motor' else (0,1,0))]:
            for i in range(25 if category=='screw_extraction' else 17):
                moved=[]
                for path,b,bb in parts:
                    t=M.copy(b);R.move(t,[v*i*.5 for v in vector]);moved.append((path,t,t.preciseBoundingBox))
                result[category].append({'travel_mm':i*.5,**Q.collide([moved,fixed])})
        head=max(group,key=lambda r: (r[2].maxPoint.y-r[2].minPoint.y))
        t=M.copy(head[1]);R.move(t,[-.03,0,0] if kind=='motor' else [0,0,-.03])
        seat=[r for r in rows if r[0].startswith('AD-MA-105_COMPACT_FLIP_SLOT'+str(slot)+':') and '28BYJ' in r[0]] if kind=='motor' else [r for r in rows if r[0].startswith(PREFIX+'BRIDGE_S'+str(slot)+':')]
        result['head_seating']=Q.collide([[('head_advanced_0_03',t,t.preciseBoundingBox)],seat])
        result['pass']=result['source_preserved'] and clean(result['driver_access']) and all(clean(r) for k in ('screw_extraction','nut_extraction') for r in result[k]) and bool(result['head_seating']['interferences']) and not result['head_seating']['errors']
        out['fasteners'].append(result)
    out['fasteners_pass']=len(out['fasteners'])==12 and all(r['pass'] for r in out['fasteners'])
    out['front_gaps_mm']=[o.preciseBoundingBox.minPoint.z*10-71 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')]
    out['visible_flap_count']=sum(o.isVisible and o.component.name.startswith('flap_24_') for o in A.ROOT.allOccurrences)
    out['nfc_exposure_mm']=[o.preciseBoundingBox.maxPoint.z*10-71 for o in A.ROOT.occurrences if o.isVisible and o.component.name.startswith('AD-MP-010_CARD_R05_LOW')]
    out['compact_invariants_pass']=out['visible_flap_count']==72 and len(out['front_gaps_mm'])==3 and all(abs(v-4)<1e-6 for v in out['front_gaps_mm']) and len(out['nfc_exposure_mm'])==3 and all(abs(v-12)<1e-6 for v in out['nfc_exposure_mm'])
    hall=K.detail_checks(rows);out['hall_service_extraction_pass']=hall['service_extraction_pass'];out['hall_head_capture_pass']=hall['head_capture_pass']
    out['review_check_pass']=all(out[k] for k in ('connected_printed_parts_pass','fasteners_pass','compact_invariants_pass','hall_service_extraction_pass','hall_head_capture_pass')) and clean(out['new_to_rest']) and not out['cross_component_intersections'] and not out['new_pair_errors']
    (A.OUTPUT/'r18-reopen-qa.json').write_text(json.dumps(out,indent=2))
    P.saveview('R18_review',core.ViewOrientations.FrontViewOrientation)


def publish():
    qa=json.loads((A.OUTPUT/'r18-reopen-qa.json').read_text());assert qa['review_check_pass'],'R18 scoped checks fail'
    C.activate();doc=A.APP.activeDocument
    for project in A.APP.data.dataProjects:
        if project.name=='AgentDock':
            assert doc.saveAs(NAME,project.rootFolder,'R18 REVIEW: six motor M3x10 and six bridge M3x8 joints; source-backed screw geometry. Shaft retention and complete assembly acceptance remain open.','');break
    else:raise RuntimeError('AgentDock project missing')
    saved_check()


def saved_check():
    doc=A.APP.activeDocument;assert doc.name.startswith(NAME);df=doc.dataFile
    d={'document':doc.name,'saved':bool(df)}
    if df:d.update({'data_file_id':df.id,'version':df.versionNumber,'cloud_processing_complete':df.isComplete})
    (A.OUTPUT/'r18-active-document.json').write_text(json.dumps(d,indent=2))
