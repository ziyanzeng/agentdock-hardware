"""Fastened magnet cap and keyed potting volume; nominal review geometry."""
import importlib.util
import json
import math
from pathlib import Path
import adsk.core as core
import adsk.fusion as fusion

NAME='AgentDock_R26_Magnet_Retention_Review'
PREFIX='AD-R26_'
AZ=106.4323238031622
MAG_BOTTOM=111.92928567016223
SOURCE='vendor/r19-hardware/Wurth_40242_6_M2x6.stp'
CACHE=None


def run(api,mode):
    global A,M,R,Q,C,P,H,K
    A=api;M=fusion.TemporaryBRepManager.get()
    for fn,key in [('r04_tall.py','R'),('r05_compact.py','Q'),('r06_components.py','C'),('r07_interconnect.py','P'),('r18_retention.py','H'),('r13_retention.py','K')]:
        sp=importlib.util.spec_from_file_location('r26_'+key,Path(__file__).with_name(fn));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
        globals()[key]=m;m.A=A;m.M=M
    C.R=R;C.Q=Q;Q.R=R;P.C=C;P.R=R;P.Q=Q;H.C=C;H.R=R;K.C=C;K.R=R;Q.collide=collide;C.activate()
    if mode=='r26_build_check':build();check()
    elif mode=='r26_check':check()
    elif mode=='r26_publish':publish()
    elif mode=='r26_saved_check':saved_check()
    else:raise ValueError(mode)
    A.APP.userInterface.messageBox(mode+' completed.')


def source():
    global CACHE
    if CACHE is None:CACHE=H.cached_step(A.CAD/SOURCE)
    return CACHE


def matrix(xyz):
    m=core.Matrix3D.create();m.setWithCoordinateSystem(A.point(*xyz),core.Vector3D.create(0,1,0),core.Vector3D.create(1,0,0),core.Vector3D.create(0,0,-1));return m


def hex_tool(x,y,z,af,h):
    o,c=A.component('TEMP_R26_HEX');b=K.hexprism(c,'hex',0,0,0,af,h,'x');t=M.copy(b);M.transform(t,matrix((x,y,z)));o.deleteMe();return t


def sink(x,y,z):
    t=R.cylx(-10,0,0,2.05,10.3)
    assert M.booleanOperation(t,M.createCylinderOrCone(A.point(.3,0,0),.19,A.point(1.2,0,0),.10),fusion.BooleanTypes.UnionBooleanType)
    assert M.booleanOperation(t,R.cylx(1.1,0,0,1.15,5.05),fusion.BooleanTypes.UnionBooleanType)
    assert M.transform(t,matrix((x,y,z)));return t


def boolean(a,b,operation):
    assert M.booleanOperation(a,M.copy(b),operation);return a


def build():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/'AgentDock_R25_Magnet_Source_Review.f3d')))
    C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors();src=source()
    A.REPORT=dict(revision='R26',geometry_base='R25',electrical_CAD_changed=False,BOM_changed=False,physical_validation=False,hardware_status='proposed_not_purchased',hidden=[],slots=[],screw_source=SOURCE,
        magnet_pole='South toward +X at home, physical identification before curing required',
        adhesive='Unqualified target fill; EA3430 candidate only. Unknown filament and temperature prevent material acceptance.',
        cap_capture='Retains loose magnet axially; magnet polarity relies on qualified adhesive bond, not round cap geometry.')
    for slot in (1,2,3):
        dx=(slot-1)*120;x=106.85+dx;sx=106.45+dx;sy=118.6;sz=111.3
        old=next(o for o in A.ROOT.occurrences if o.isVisible and o.component.name=='AD-R19_INDEX_HUB_S'+str(slot))
        _,hub=A.component(PREFIX+'INDEX_HUB_S'+str(slot),'PRINTED_REVIEW_GEOMETRY')
        C.writebody(hub,'Index_hub_with_keyed_magnet_well',M.copy(old.bRepBodies.item(0)),'orange')
        old.isLightBulbOn=False;A.REPORT['hidden'].append(old.fullPathName)
        oldcap=next(o for o in A.ROOT.allOccurrences if o.isVisible and o.fullPathName.startswith('AD-MA-105_COMPACT_FLIP_SLOT'+str(slot)+':') and o.component.name.startswith('AD-MP-023_MAGNET_POCKET_RETAINER'))
        oldcap.isLightBulbOn=False;A.REPORT['hidden'].append(oldcap.fullPathName)
        H.union(hub,C.box_tool(103.5+dx,118.6,108.8,5.65,11.7,7))
        # The whole new hub and cover stay inside the same radial envelope.
        hb=M.copy(hub.bRepBodies.item(0));boolean(hb,R.cylx(101.9+dx,127,AZ,10.8,7.5),fusion.BooleanTypes.IntersectionBooleanType)
        hub.bRepBodies.item(0).deleteMe();C.writebody(hub,'Index_hub_with_keyed_magnet_well',hb,'orange')
        ct=R.cylx(103.5+dx,127,AZ,10.8,5.65)
        boolean(ct,R.cylx(103.4+dx,127,AZ,8,5.85),fusion.BooleanTypes.DifferenceBooleanType)
        boolean(ct,C.box_tool(103.5+dx,118.6,108.9,5.65,11.7,20),fusion.BooleanTypes.IntersectionBooleanType)
        # Remove the occupied sector before adding the cap as a separate part.
        C.cut(hub,ct)
        _,cap=A.component(PREFIX+'MAGNET_CAP_S'+str(slot),'PRINTED_REMOVABLE_CURVED_CAP')
        C.writebody(cap,'Curved_fastened_cap',ct,'blue')
        well=C.cylz(x,127,MAG_BOTTOM-.2,1.7,10);C.cut(hub,well)
        keytools=[C.box_tool(x-.4,y,MAG_BOTTOM-.2,.8,.8,114.6-(MAG_BOTTOM-.2)) for y in (124.7,128.5)]
        for t in keytools:C.cut(hub,t)
        C.cut(cap,C.cylz(x,127,MAG_BOTTOM-.3,1.7,114.85-(MAG_BOTTOM-.3)))
        for y in (124.7,128.5):C.cut(cap,C.box_tool(x-.4,y,MAG_BOTTOM-.3,.8,.8,114.85-(MAG_BOTTOM-.3)))
        for c in (hub,cap):C.cut(c,hex_tool(sx,121.5,sz,4.2,1.9))
        C.cut(hub,C.box_tool(sx-2.1,121.5,sz,4.2,1.9,20))
        for c in (hub,cap):C.cut(c,sink(sx,sy,sz))
        _,nut=A.component(PREFIX+'CAP_NUT_S'+str(slot),'WURTH_030092_DIMENSION_DERIVED_PROPOSED')
        nt=hex_tool(sx,121.65,sz,4,1.6)
        bore=R.cylx(-.1,0,0,1.1,1.8);M.transform(bore,matrix((sx,121.65,sz)));boolean(nt,bore,fusion.BooleanTypes.DifferenceBooleanType)
        C.writebody(nut,'M2_AF4_H1_6_simplified_thread',nt,'gray')
        _,sc=A.component(PREFIX+'CAP_SCREW_S'+str(slot),'UNMODIFIED_WURTH_STEP_PROPOSED');mat=matrix((sx,sy,sz))
        for i,(_,_,b) in enumerate(src):
            t=M.copy(b);assert M.transform(t,mat);C.writebody(sc,'Source_'+str(i),t,'gray')
        _,fill=A.component(PREFIX+'KEYED_RESIN_S'+str(slot),'TARGET_FILL_VOLUME_UNQUALIFIED_MATERIAL')
        t=C.cylz(x,127,MAG_BOTTOM-.2,1.7,114.6-(MAG_BOTTOM-.2))
        for k in keytools:boolean(t,k,fusion.BooleanTypes.UnionBooleanType)
        magnet=next(o for o in A.ROOT.occurrences if o.component.name=='AD-R25_9098_S'+str(slot)).bRepBodies.item(0)
        boolean(t,magnet,fusion.BooleanTypes.DifferenceBooleanType)
        C.writebody(fill,'Cured_fill_target',t,'amber')
        A.REPORT['slots'].append(dict(slot=slot,magnet_center_xy=[x,127],screw_head_xyz=[sx,sy,sz],cap_outer_radius=10.8,cap_inner_radius=8,cap_width=5.65,cap_axis='X',screw_axis='+Y',
            well_diameter=3.4,well_floor=MAG_BOTTOM-.2,radial_resin_gap=.2,nominal_bottom_resin=.2,
            nominal_top_to_plug_gap=114.85-(MAG_BOTTOM+2.5),nut_front_y=121.65,nut_rear_y=123.25,head_to_tip_length=6))
        A.checkpoint('R26 retained magnet slot '+str(slot))
    for c in A.DESIGN.allComponents:
        for sk in c.sketches:sk.isVisible=False
    capture();ex=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=ex.execute(ex.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    A.REPORT['step_export_ok']=ex.execute(ex.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
    (A.OUTPUT/'r26-integration.json').write_text(json.dumps(A.REPORT,indent=2))


def capture():
    R.views('R26',A.OUTPUT);state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    try:
        for o,on in state:o.isLightBulbOn=on and (o.component.name.startswith(PREFIX) and o.component.name.endswith('_S1') or o.component.name in ('AD-R25_9098_S1','AD-EC-HALL_TI_FORMED_SLOT1'))
        P.saveview('R26_magnet_closed',core.ViewOrientations.IsoTopRightViewOrientation)
        for o,_ in state:
            if o.component.name in (PREFIX+'MAGNET_CAP_S1',PREFIX+'CAP_SCREW_S1',PREFIX+'KEYED_RESIN_S1'):o.isLightBulbOn=False
        P.saveview('R26_magnet_open',core.ViewOrientations.IsoTopRightViewOrientation)
    finally:
        for o,on in state:o.isLightBulbOn=on
    P.saveview('R26_review',core.ViewOrientations.FrontViewOrientation)


def collide(groups,same=False):
    # Cache numerical bounds before the nested pair scan; proxy property reads
    # otherwise dominate the many whole-assembly motion samples.
    def cached(rows):
        return [(p,b,tuple(getattr(bb.minPoint,k) for k in ('x','y','z')),tuple(getattr(bb.maxPoint,k) for k in ('x','y','z'))) for p,b,bb in rows if bb]
    aa=cached(groups[0]);bb=aa if same else cached(groups[1])
    out=dict(threshold_mm3=.005,broad_phase_pairs=0,interferences=[],errors=[])
    for i,(ap,a,amin,amax) in enumerate(aa):
        for bp,b,bmin,bmax in (aa[i+1:] if same else bb):
            if any(min(amax[j],bmax[j])-max(amin[j],bmin[j])<1e-5 for j in range(3)):continue
            out['broad_phase_pairs']+=1;t=M.copy(a)
            try:
                ok=M.booleanOperation(t,M.copy(b),fusion.BooleanTypes.IntersectionBooleanType)
                if ok and t.volume*1000>.005:out['interferences'].append(dict(a=ap+'/'+a.name,b=bp+'/'+b.name,volume_mm3=t.volume*1000,bounds_mm=R.bounds(t.boundingBox)))
            except RuntimeError as e:out['errors'].append(dict(a=ap,b=bp,error=str(e)))
    return out


def clean(q):return not q['interferences'] and not q['errors']


def transformed(rows,mat):
    out=[]
    for p,b,bb in rows:
        t=M.copy(b);assert M.transform(t,mat);out.append((p,t,t.preciseBoundingBox))
    return out


def shifted(rows,xyz):
    m=core.Matrix3D.create();m.translation=core.Vector3D.create(*[v/10 for v in xyz]);return transformed(rows,m)


def check():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))));C.activate()
    rows=Q.bodies();new=[r for r in rows if r[0].startswith(PREFIX)];rest=[r for r in rows if not r[0].startswith(PREFIX)]
    pair=Q.collide([new],True)
    d=dict(revision='R26',archive_reopened=True,new_body_count=len(new),other_body_count=len(rest),new_to_rest=Q.collide([new,rest]),
        cross_component_intersections=[r for r in pair['interferences'] if r['a'].rsplit('/',1)[0]!=r['b'].rsplit('/',1)[0]],
        same_source_component_intersections=[r for r in pair['interferences'] if r['a'].rsplit('/',1)[0]==r['b'].rsplit('/',1)[0]],pair_errors=pair['errors'],
        source_checks=[],hall_gap_mm=[],parts=[],rotation=[],service=[],capture_checks=[],physical_validation=False,full_flip_kinematics_verified=False,
        rotation_scope='All three output shaft/drums/index stacks/clamps relative to all visible fixed geometry, 5 degree samples. Excludes free leaves and motor/idler gear mesh. Not continuous or full flip validation.',
        service_scope='90-degree drum service index (six pages, motor270 degrees); downward screw removal, frontward cap/magnet access and nut loading after cap removal; all fixed assembly geometry included. Full leaf transition to service pose remains unverified.')
    for o in A.ROOT.occurrences:
        if o.isVisible and o.component.name.startswith(PREFIX):d['parts'].append(dict(name=o.component.name,bodies=o.component.bRepBodies.count,lumps=[b.lumps.count for b in o.component.bRepBodies]))
    d['printed_connected_pass']=all(p['bodies']==1 and p['lumps']==[1] for p in d['parts'] if p['name'].startswith((PREFIX+'INDEX_HUB_',PREFIX+'MAGNET_CAP_')))
    def sel(name):return [r for r in rows if r[0].startswith(name+':')]
    def sweep(label,moving,fixed,vec,n=21,step=.5):
        trials=[]
        for i in range(n):trials.append(dict(travel_mm=i*step,**Q.collide([shifted(moving,[v*i*step for v in vec]),fixed])))
        d['service'].append(dict(name=label,moving_count=len(moving),samples=trials,passed=bool(moving) and all(clean(q) for q in trials)))
    rotating=[r for r in rows if r[0].startswith((PREFIX,'AD-R25_9098_')) or r[0].startswith(tuple('AD-R19_'+n for n in ('D_SHAFT_','DRUM_L_','DRUM_R_','GEAR_DRUM_','DRUM_CLAMP_','INDEX_CLAMP_')))]
    service_mat=core.Matrix3D.create();service_mat.setToRotation(math.pi/2,core.Vector3D.create(1,0,0),A.point(0,127,AZ))
    service_rows=transformed(rotating,service_mat)+[r for r in rows if r not in rotating]
    def ssel(name):return [r for r in service_rows if r[0].startswith(name+':')]
    for slot in (1,2,3):
        dx=(slot-1)*120;sc=sel(PREFIX+'CAP_SCREW_S'+str(slot));cap=sel(PREFIX+'MAGNET_CAP_S'+str(slot));nut=sel(PREFIX+'CAP_NUT_S'+str(slot));hub=sel(PREFIX+'INDEX_HUB_S'+str(slot));resin=sel(PREFIX+'KEYED_RESIN_S'+str(slot));mag=sel('AD-R25_9098_S'+str(slot))
        mat=matrix((106.45+dx,118.6,111.3));residual=[]
        for p,b,bb in sc:
            ref=M.copy(source()[int(b.name.rsplit('_',1)[1])][2]);M.transform(ref,mat)
            for x,y in ((ref,b),(b,ref)):
                q=M.copy(x);ok=M.booleanOperation(q,M.copy(y),fusion.BooleanTypes.DifferenceBooleanType);residual.append(abs(q.volume)*1000 if ok else None)
        d['source_checks'].append(dict(slot=slot,body_count=len(sc),residuals_mm3=residual,passed=len(sc)==3 and all(v is not None and v<1e-6 for v in residual)))
        hall=next(r[1] for r in sel('AD-EC-HALL_TI_FORMED_SLOT'+str(slot)) if r[1].name=='TI_LPG0003A_PACKAGE_UNMODIFIED')
        d['hall_gap_mm'].append(A.APP.measureManager.measureMinimumDistance(mag[0][1],hall).value*10)
        home_groups=(sc,cap,nut,hub,resin,mag)
        sc=ssel(PREFIX+'CAP_SCREW_S'+str(slot));cap=ssel(PREFIX+'MAGNET_CAP_S'+str(slot));nut=ssel(PREFIX+'CAP_NUT_S'+str(slot));hub=ssel(PREFIX+'INDEX_HUB_S'+str(slot));resin=ssel(PREFIX+'KEYED_RESIN_S'+str(slot));mag=ssel('AD-R25_9098_S'+str(slot))
        sweep('S'+str(slot)+'_screw_remove',sc,[r for r in service_rows if r not in sc and r not in nut],(0,0,-1))
        sweep('S'+str(slot)+'_cap_remove',cap,[r for r in service_rows if r not in cap and r not in sc],(0,-1,0))
        sweep('S'+str(slot)+'_nut_load',nut,[r for r in service_rows if r not in nut and r not in sc and r not in cap],(0,-1,0),31)
        sweep('S'+str(slot)+'_magnet_insert',mag,[r for r in service_rows if r not in mag and r not in resin and r not in cap and r not in sc],(0,-1,0),21)
        driver=R.cylx(-25.05,0,0,1.5,25);M.transform(driver,matrix((106.45+dx,118.6,111.3)));M.transform(driver,service_mat)
        q=Q.collide([[('TX6_driver_D3',driver,driver.preciseBoundingBox)],[r for r in service_rows if r not in sc]])
        d['service'].append(dict(name='S'+str(slot)+'_driver_access',samples=[q],passed=clean(q)))
        sc,cap,nut,hub,resin,mag=home_groups
        for label,moving,fixed,delta in [('head_seat',sc,cap,(0,.03,0)),('magnet_top_stop',mag,cap,(0,0,.5)),('nut_axial_seat',nut,hub,(0,.2,0)),('resin_key_stop',resin,hub,(0,.1,0))]:
            q=Q.collide([shifted(moving,delta),fixed]);d['capture_checks'].append(dict(slot=slot,name=label,intersection=q,passed=bool(q['interferences']) and not q['errors']))
    rotating=[r for r in rows if r[0].startswith((PREFIX,'AD-R25_9098_')) or r[0].startswith(tuple('AD-R19_'+n for n in ('D_SHAFT_','DRUM_L_','DRUM_R_','GEAR_DRUM_','DRUM_CLAMP_','INDEX_CLAMP_')))]
    fixed=[r for r in rows if r not in rotating and 'flap_24_' not in r[0] and not r[0].startswith(('AD-R19_GEAR_MOTOR_','AD-R19_GEAR_IDLER_','AD-R20_GEAR_IDLER_'))]
    for angle in range(0,360,5):
        mat=core.Matrix3D.create();mat.setToRotation(math.radians(angle),core.Vector3D.create(1,0,0),A.point(0,127,AZ))
        d['rotation'].append(dict(angle_degrees=angle,**Q.collide([transformed(rotating,mat),fixed])))
    d['rotation_clearance_pass']=all(clean(q) for q in d['rotation']);d['service_pass']=all(q['passed'] for q in d['service']);d['capture_pass']=all(q['passed'] for q in d['capture_checks'])
    d['visible_flap_count']=sum(o.isVisible and o.component.name.startswith('flap_24_') for o in A.ROOT.allOccurrences)
    d['front_gaps_mm']=[o.preciseBoundingBox.minPoint.z*10-71 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')]
    d['compact_invariants_pass']=d['visible_flap_count']==72 and len(d['front_gaps_mm'])==3 and all(abs(v-4)<1e-6 for v in d['front_gaps_mm'])
    d['scoped_geometry_pass']=clean(d['new_to_rest']) and not d['cross_component_intersections'] and not d['pair_errors'] and d['printed_connected_pass'] and all(q['passed'] for q in d['source_checks']) and all(abs(g-1.7)<1e-6 for g in d['hall_gap_mm']) and d['compact_invariants_pass'] and d['rotation_clearance_pass'] and d['service_pass'] and d['capture_pass']
    (A.OUTPUT/'r26-reopen-qa.json').write_text(json.dumps(d,indent=2))
    P.saveview('R26_review',core.ViewOrientations.FrontViewOrientation)


def publish():
    qa=json.loads((A.OUTPUT/'r26-reopen-qa.json').read_text());assert qa['scoped_geometry_pass'],'R26 scoped checks failed'
    C.activate();A.colors();capture();doc=A.APP.activeDocument
    for project in A.APP.data.dataProjects:
        if project.name=='AgentDock':
            assert doc.saveAs(NAME,project.rootFolder,'R26 magnet cap and keyed potting review. Geometry only; actual adhesive, print fit, pole and magnetic tests remain open.','');break
    else:raise RuntimeError('AgentDock project missing')
    saved_check()


def saved_check():
    C.activate();doc=A.APP.activeDocument;assert doc.name.startswith(NAME)
    d=dict(document=doc.name,saved=bool(doc.dataFile),is_modified=doc.isModified)
    if doc.dataFile:d.update(data_file_id=doc.dataFile.id,version=doc.dataFile.versionNumber,processing_complete=doc.dataFile.isComplete)
    (A.OUTPUT/'r26-active-document.json').write_text(json.dumps(d,indent=2))
