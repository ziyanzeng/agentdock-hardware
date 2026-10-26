"""R20 stationary sleeve and washer stack for the compact idler."""
import importlib.util
import json
import math
from pathlib import Path
import adsk.core as core
import adsk.fusion as fusion
NAME='AgentDock_R20_Idler_Support'
PREFIX='AD-R20_'
OFFSETS=(56.55,176.55,296.55)
Y=144.5470011044985
Z=68.2734093500658
GF=-49.4251043766225
CACHE={}
FILES={'screw':'Wurth_009801310_M3x10.stp','washer':'Wurth_464381603_M3_washer.stp','nut':'Wurth_032293_M3_nut.stp'}


def run(api,mode):
    global A,M,R,Q,C,P,E,K,H,T
    A=api;M=fusion.TemporaryBRepManager.get()
    for filename,key in [('r04_tall.py','R'),('r05_compact.py','Q'),('r06_components.py','C'),('r07_interconnect.py','P'),('r08_vendor_parts.py','E'),('r13_retention.py','K'),('r18_retention.py','H'),('r19_shaft.py','T')]:
        sp=importlib.util.spec_from_file_location('r20_'+key,Path(__file__).with_name(filename));mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod);globals()[key]=mod;mod.A=A;mod.M=M
    C.R=R;C.Q=Q;Q.R=R;P.C=C;P.R=R;P.Q=Q;K.R=R;K.C=C;K.Q=Q;H.C=C;H.R=R
    T.C=C;T.R=R;T.Q=Q;T.H=H;T.K=K;T.P=P;T.E=E;C.step_records=H.cached_step;C.activate()
    if mode=='r20_sources':inspect_sources()
    elif mode=='r20_build_check':build();check()
    elif mode=='r20_check':check()
    elif mode=='r20_publish':capture();publish()
    elif mode=='r20_saved_check':saved_check()
    else:raise ValueError(mode)
    A.APP.userInterface.messageBox(mode+' completed.')


def source(kind):
    if kind not in CACHE:CACHE[kind]=H.cached_step(A.CAD/'vendor/r20-hardware'/FILES[kind])
    return CACHE[kind]


def inspect_sources():
    out={}
    for k,f in FILES.items():
        if not (A.CAD/'vendor/r20-hardware'/f).exists():continue
        out[k]=[]
        for cn,bn,b in source(k):
            faces=[]
            for face in b.faces:
                g=face.geometry
                if g.surfaceType==core.SurfaceTypes.CylinderSurfaceType:faces.append({'kind':'cylinder','axis':[g.axis.x,g.axis.y,g.axis.z],'origin_mm':[g.origin.x*10,g.origin.y*10,g.origin.z*10],'radius_mm':g.radius*10})
            out[k].append({'component':cn,'body':bn,'bounds_mm':R.bounds(b.preciseBoundingBox),'volume_mm3':b.volume*1000,'cylinders':faces})
    (A.OUTPUT/'r20-source-inspection.json').write_text(json.dumps(out,indent=2))


def supplier(kind,label,xyz):
    _,c=A.component(PREFIX+label,'UNMODIFIED_WURTH_SOURCE_PROPOSED')
    mat=source_matrix(kind,xyz)
    for i,(_,_,b) in enumerate(source(kind)):
        q=M.copy(b);M.transform(q,mat);C.writebody(c,'Source_'+str(i),q,'gray')
    A.REPORT['sources'].append({'kind':kind,'component':c.name,'origin_mm':xyz,'file':FILES[kind]});return c


def source_matrix(kind,xyz):
    mat=T.matrix(xyz,'x')
    if kind=='nut':
        # Wurth nut is Z-axis; cyclic rotation keeps its AF flats on assembly Y.
        mat.setWithCoordinateSystem(A.point(*xyz),core.Vector3D.create(0,1,0),core.Vector3D.create(0,0,1),core.Vector3D.create(1,0,0))
    return mat


def copy(old,label,color):
    _,c=A.component(PREFIX+label,'PROJECT_REVIEW_GEOMETRY')
    for b in old.bRepBodies:C.writebody(c,b.name,M.copy(b),color)
    old.isLightBulbOn=False;A.REPORT['hidden_native_parts'].append(old.fullPathName);return c


def build():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/'AgentDock_R19_Shaft_Bearing_Retention.f3d')));C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    for k in FILES:source(k)
    A.REPORT={'revision':'R20','base':'R19','status':'building','sources':[],'hidden_native_parts':[],
              'physical_validation':False,'BOM_changed':False,'electrical_CAD_changed':False,'whole_enclosure_service_accepted':False}
    for slot,dx in enumerate(OFFSETS,1):
        def old(name):return next(o for o in A.ROOT.occurrences if o.isVisible and o.component.name==name+'_S'+str(slot))
        frame=copy(old('AD-R19_FRAME'),'FRAME_S'+str(slot),'blue')
        gear=copy(old('AD-R19_GEAR_IDLER'),'GEAR_IDLER_S'+str(slot),'orange')
        shoulder=old('AD-R19_IDLER_SHOULDER');shoulder.isLightBulbOn=False;A.REPORT['hidden_native_parts'].append(shoulder.fullPathName)
        H.union(frame,R.cylx(dx-45,Y,Z,2.66,4))
        H.union(frame,R.cylx(dx+GF+3,Y,Z,4.5,-45-(GF+3)))
        C.cut(frame,R.cylx(dx+GF+2.9,Y,Z,1.7,8))
        C.cut(frame,T.hex_tool((dx-43.7,Y,Z),5.8,2.5))
        C.cut(frame,C.box_tool(dx-43.7,Y,Z-5.8/math.sqrt(3),2.5,12,11.6/math.sqrt(3)))
        H.union(gear,R.cylx(dx+GF-.25,Y,Z,4.5,2.5))
        C.cut(gear,R.cylx(dx+GF-.35,Y,Z,2.5,2.7))
        supplier('screw','IDLER_SCREW_S'+str(slot),(dx+GF-1,Y,Z))
        supplier('washer','WASHER_FRONT_S'+str(slot),(dx+GF-1,Y,Z))
        supplier('washer','WASHER_REAR_S'+str(slot),(dx+GF+2.5,Y,Z))
        supplier('nut','IDLER_NUT_S'+str(slot),(dx-43.7,Y,Z))
        _,c=A.component(PREFIX+'SLEEVE_S'+str(slot),'HARWIN_R30_6010302_DRAWING_DERIVED_NOT_FACTORY_CAD')
        t=R.cylx(dx+GF-.5,Y,Z,2.38,3)
        M.booleanOperation(t,R.cylx(dx+GF-.51,Y,Z,1.65,3.02),fusion.BooleanTypes.DifferenceBooleanType);C.writebody(c,'Brass_sleeve_4_76_3_30_L3',t,'gray')
        A.checkpoint('R20 idler stack slot '+str(slot))
    for c in A.DESIGN.allComponents:
        for sk in c.sketches:sk.isVisible=False
    capture();exp=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    A.REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
    A.REPORT['status']='exported_pending_check';(A.OUTPUT/'r20-integration.json').write_text(json.dumps(A.REPORT,indent=2))


def capture():
    R.views('R20',A.OUTPUT);state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    try:
        for o,on in state:
            n=o.component.name;o.isLightBulbOn=on and (n.startswith(('AD-MA-105_COMPACT_FLIP_SLOT1','AD-EC-HALL_TI_FORMED_SLOT1','AD-EC-HEADER_probe1')) or(n.startswith(('AD-R13_','AD-R17_','AD-R18_','AD-R19_',PREFIX)) and '_S1' in n and 'RIGHT_POST' not in n))
        P.saveview('R20_single_module',core.ViewOrientations.IsoTopRightViewOrientation)
        P.saveview('R20_drive_side',core.ViewOrientations.LeftViewOrientation)
        for o,_ in state:o.isLightBulbOn=o.component.name.startswith(PREFIX) and '_S1' in o.component.name and not o.component.name.startswith(PREFIX+'FRAME')
        P.saveview('R20_idler_stack',core.ViewOrientations.IsoTopRightViewOrientation)
    finally:
        for o,on in state:o.isLightBulbOn=on
    P.saveview('R20_review',core.ViewOrientations.FrontViewOrientation)


def clean(q):return not q['interferences'] and not q['errors']


def check():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))));C.activate()
    rows=Q.bodies();new=[r for r in rows if r[0].startswith(PREFIX)];rest=[r for r in rows if not r[0].startswith(PREFIX)]
    q=Q.collide([new],True)
    out={'revision':'R20','new_body_count':len(new),'other_body_count':len(rest),'new_to_rest':Q.collide([new,rest]),'new_pair_errors':q['errors'],
        'cross_component_intersections':[r for r in q['interferences'] if r['a'].rsplit('/',1)[0]!=r['b'].rsplit('/',1)[0]],
        'same_component_intersections':[r for r in q['interferences'] if r['a'].rsplit('/',1)[0]==r['b'].rsplit('/',1)[0]],'physical_validation':False}
    out['printed_parts']=[{'name':o.component.name,'bodies':o.component.bRepBodies.count,'lumps':[b.lumps.count for b in o.component.bRepBodies]} for o in A.ROOT.occurrences if o.isVisible and o.component.name.startswith((PREFIX+'FRAME_',PREFIX+'GEAR_'))]
    out['connected_printed_parts_pass']=len(out['printed_parts'])==6 and all(r['bodies']==1 and r['lumps']==[1] for r in out['printed_parts'])
    out['front_gaps_mm']=[o.preciseBoundingBox.minPoint.z*10-71 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')]
    out['visible_flap_count']=sum(o.isVisible and o.component.name.startswith('flap_24_') for o in A.ROOT.allOccurrences)
    out['compact_invariants_pass']=out['visible_flap_count']==72 and len(out['front_gaps_mm'])==3 and all(abs(v-4)<1e-6 for v in out['front_gaps_mm'])
    out.update(detail_checks(rows,out['cross_component_intersections']))
    out['nominal_review_pass']=clean(out['new_to_rest']) and not out['unexplained_cross_intersections'] and not out['new_pair_errors'] and out['connected_printed_parts_pass'] and out['compact_invariants_pass']
    out['review_check_pass']=out['nominal_review_pass'] and all(out[k] for k in ('source_preservation_pass','service_pass','contact_pass','gear_checks_pass'))
    (A.OUTPUT/'r20-reopen-qa.json').write_text(json.dumps(out,indent=2))


def publish():
    qa=json.loads((A.OUTPUT/'r20-reopen-qa.json').read_text());assert qa['review_check_pass']
    C.activate();doc=A.APP.activeDocument
    for project in A.APP.data.dataProjects:
        if project.name=='AgentDock':
            assert doc.saveAs(NAME,project.rootFolder,'R20 REVIEW: idler sleeve and washer retention. Complete service/physical acceptance remain open.','');break
    else:raise RuntimeError('AgentDock project missing')
    saved_check()


def saved_check():
    doc=A.APP.activeDocument;assert doc.name.startswith(NAME);df=doc.dataFile
    d={'document':doc.name,'saved':bool(df)}
    if df:d.update({'data_file_id':df.id,'version':df.versionNumber,'cloud_processing_complete':df.isComplete})
    (A.OUTPUT/'r20-active-document.json').write_text(json.dumps(d,indent=2))


def detail_checks(rows,cross):
    report=json.loads((A.OUTPUT/'r20-integration.json').read_text())
    out={'source_checks':[],'service_samples':[],'contacts':[],'gear_samples':[],
         'scope':'Removed slot1 module for service; nominal geometry; 37 coupled tooth phases at each of three idler axial positions.',
         'continuous_motion_proven':False,'physical_fit_verified':False,'full_flap_kinematics_verified':False,
         'whole_enclosure_service_accepted':False,
         'retained_R19_open_issue':'Hall probe extraction on assembled slots1/2 hits adjacent drum hub; remove module first. Whole module/lid removal remains open.',
         'source_thread_limit':'Unmodified Wurth models contain tilted annular thread representations, not mating helices. Only the specified M3 screw/nut pair inside the threaded nut length and radius1.56 is treated as a source representation overlap; raw intersections remain recorded.'}
    def group(n):return [r for r in rows if r[0].startswith(n+':')]
    for spec in report['sources']:
        gs=group(spec['component']);mat=source_matrix(spec['kind'],spec['origin_mm']);res=[]
        for p,b,bb in gs:
            i=int(b.name.rsplit('_',1)[1]);ref=M.copy(source(spec['kind'])[i][2]);M.transform(ref,mat)
            for t,u in ((b,ref),(ref,b)):
                v=M.copy(t);ok=M.booleanOperation(v,M.copy(u),fusion.BooleanTypes.DifferenceBooleanType);res.append(v.volume*1000 if ok else None)
        out['source_checks'].append({'component':spec['component'],'residual_mm3':res,'pass':len(gs)==len(source(spec['kind'])) and all(v is not None and abs(v)<.00001 for v in res)})
    out['source_preservation_pass']=len(out['source_checks'])==12 and all(v['pass'] for v in out['source_checks'])
    out['supplier_thread_representation_overlaps']=[];out['unexplained_cross_intersections']=[]
    for clash in cross:
        allowed=False
        for slot,dx in enumerate(OFFSETS,1):
            sc=PREFIX+'IDLER_SCREW_S'+str(slot);nu=PREFIX+'IDLER_NUT_S'+str(slot)
            if {clash['a'].split(':')[0],clash['b'].split(':')[0]}!={sc,nu}:continue
            a=next(r[1] for r in group(sc) if r[1].name==clash['a'].rsplit('/',1)[1]);b=next(r[1] for r in group(nu) if r[1].name==clash['b'].rsplit('/',1)[1])
            v=M.copy(a);assert M.booleanOperation(v,M.copy(b),fusion.BooleanTypes.IntersectionBooleanType)
            assert M.booleanOperation(v,R.cylx(dx-43.7001,Y,Z,1.56,2.4002),fusion.BooleanTypes.DifferenceBooleanType)
            allowed=abs(v.volume*1000)<.00001
        out['supplier_thread_representation_overlaps' if allowed else 'unexplained_cross_intersections'].append(clash)
    def ismodule(r):
        p=r[0];return '_probe1_' in p or p.startswith(('AD-MA-105_COMPACT_FLIP_SLOT1:','AD-EC-HALL_TI_FORMED_SLOT1:','AD-EC-HEADER_probe1:')) or (p.startswith(('AD-R13_','AD-R17_','AD-R18_','AD-R19_',PREFIX)) and ('_S1:' in p or '_S1_' in p))
    scope=[r for r in rows if ismodule(r)]
    def selected(s):return group(PREFIX+s+'_S1')
    screw=selected('IDLER_SCREW');nut=selected('IDLER_NUT');wf=selected('WASHER_FRONT');wr=selected('WASHER_REAR');sleeve=selected('SLEEVE');gear=selected('GEAR_IDLER');frame=selected('FRAME')
    def moved(gs,vector):
        result=[]
        for p,b,bb in gs:
            t=M.copy(b);R.move(t,vector);result.append((p,t,t.preciseBoundingBox))
        return result
    def sweep(label,gs,removed,vec,n,inc):
        fixed=[r for r in scope if r not in gs and r not in removed];samples=[]
        for i in range(n):samples.append({'distance_mm':i*inc,**Q.collide([moved(gs,[i*inc*v for v in vec]),fixed])})
        out['service_samples'].append({'name':label,'samples':samples,'pass':bool(gs) and all(clean(q) for q in samples)})
    # Mating nut is omitted only for screw unscrewing; its simplified threads are not a withdrawal obstruction.
    sweep('Screw_unscrew_then_withdraw',screw,nut,(-1,0,0),25,.5)
    sweep('Nut_load_from_rear_after_screw_removed',nut,screw,(0,1,0),29,.5)
    sweep('Front_washer_remove',wf,screw,(-1,0,0),25,.5)
    sweep('Sleeve_remove',sleeve,screw+wf,(-1,0,0),25,.5)
    sweep('Idler_remove',gear,screw+wf+sleeve,(-1,0,0),25,.5)
    sweep('Rear_washer_remove',wr,screw+wf+sleeve+gear,(-1,0,0),25,.5)
    driver=R.cylx(OFFSETS[0]+GF-1-30,Y,Z,1.5,28.3)
    q=Q.collide([[('HS2_driver_clearance_D3',driver,driver.preciseBoundingBox)],[r for r in scope if r not in screw]])
    out['service_samples'].append({'name':'HS2_driver_access','samples':[q],'pass':clean(q)})
    out['service_pass']=all(r['pass'] for r in out['service_samples'])
    for label,gs,fixed,sign in [('head_to_frontwasher',screw,wf,1),('frontwasher_to_sleeve',wf,sleeve,1),('sleeve_to_rearwasher',sleeve,wr,1),('rearwasher_to_frame',wr,frame,1),('nut_to_pocket_floor',nut,frame,-1)]:
        q=Q.collide([moved(gs,(sign*.03,0,0)),fixed]);out['contacts'].append({'name':label,**q,'pass':bool(q['interferences']) and not q['errors']})
    for shift,washer in [(-.28,wf),(.28,wr)]:
        q=Q.collide([moved(gear,(shift,0,0)),washer]);out['contacts'].append({'name':'gear_axial_stop_'+str(shift),**q,'pass':bool(q['interferences']) and not q['errors']})
    out['contact_pass']=all(r['pass'] for r in out['contacts'])
    motor=group('AD-R19_GEAR_MOTOR_S1');drum=group('AD-R19_GEAR_DRUM_S1')
    stationary=[r for r in scope if r not in gear and r not in motor and r not in drum and 'flap_24_' not in r[0]]
    for shift in (-.25,0,.25):
        for i in range(37):
            a=i*.5;posed=[]
            for gs,ang,cy,cz,dx in [(motor,a,127,55.0030381330964,0),(gear,-a*20/24,Y,Z,shift),(drum,a/3,127,106.4323238031622,0)]:
                mat=core.Matrix3D.create();mat.setToRotation(math.radians(ang),core.Vector3D.create(1,0,0),A.point(0,cy,cz));gg=[]
                for p,b,bb in gs:
                    t=M.copy(b);M.transform(t,mat);R.move(t,(dx,0,0));gg.append((p,t,t.preciseBoundingBox))
                posed.append(gg)
            meshes=[Q.collide([posed[0],posed[1]]),Q.collide([posed[1],posed[2]])]
            clearance=Q.collide([posed[1],stationary])
            out['gear_samples'].append({'motor_angle_deg':a,'idler_axial_shift_mm':shift,'mesh_checks':meshes,'idler_support_clearance':clearance,'pass':all(clean(q) for q in meshes+[clearance])})
    out['gear_checks_pass']=len(out['gear_samples'])==111 and all(r['pass'] for r in out['gear_samples'])
    out['nominal_stack']={'sleeve_length_mm':3,'hub_length_mm':2.5,'axial_float_mm':.5,'radial_clearance_mm':.12,'minimum_tooth_face_overlap_mm':1.75,'spacer_ID_mm':3.3,'screw_nominal_major_diameter_mm':3,'sleeve_radial_location_qualified':False,'torque_and_locking_qualified':False,'worst_case_tolerance_chain_closed':False}
    return out
