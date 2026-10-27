"""A15 front-wall microphone: fixed to the base, independent of both covers."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,math,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion

REV='A15'
PARENT='assemblies/R30-serviceable/native/AgentDock_R30_A14_PinlessShell.f3d'
TARGET='assemblies/R30-serviceable/native/AgentDock_R30_A15_FrontMic.f3d'
CX=237.8
PORTX=CX+4

def put(n,v):(EV/n).write_text(json.dumps(v,indent=2)+'\n')
def cy(x,y,z,r,length):return M.createCylinderOrCone(A.point(x,y,z),r/10,A.point(x,y+length,z),r/10)
def add(n,b,color='blue'):
    assert b.isSolid and b.lumps.count==1,(n,b.lumps.count)
    _,c=A.component('AD-R30A15_'+n,'REVIEW_NOT_PRINT_RELEASE')
    return C.writebody(c,n,b,color)
def occ(n):return next(o for o in A.ROOT.occurrences if o.isVisible and o.component.name==n)
def movedmic(n):return n.startswith('AD-R30A15_MIC_ELECTRONICS:')
def mic_payload(n):return n.startswith('AD-R30A15_MIC_')
def pairs(changed,fixed):
    hits=[]
    for n,b,bb in changed:
        for nn,ob,bd in fixed:
            if n==nn or not S.overlaps(bb,bd):continue
            v=S.vol(b,ob)
            if v>1e-4:hits.append({'moving':n,'fixed':nn,'mm3':v})
    return hits

def electronics():
    names=json.loads((OUT/'evidence/A05/design.json').read_text())['moved_electronics']
    source=[r for r in S.visible() if any(r[0].startswith(n+':') for n in names)]
    # Proper rotation: old X -> +Z, old Y -> +X, old Z -> +Y. No mirror or scaling.
    mat=core.Matrix3D.create();mat.setWithCoordinateSystem(A.point(CX-45,3-5,21.5-208.5),core.Vector3D.create(0,0,1),core.Vector3D.create(1,0,0),core.Vector3D.create(0,1,0))
    _,comp=A.component('AD-R30A15_MIC_ELECTRONICS','NATIVE_MIC_GEOMETRY_RIGID_TRANSFORM')
    rows=[]
    for i,(n,b,bb) in enumerate(source):
        volume=b.volume;assert M.transform(b,mat)
        q=C.writebody(comp,f'{i:03d}_'+n.rsplit('/',1)[-1],b,'green' if 'mic-a_PCB' in n else 'gray')
        rows.append({'source':n,'new_body':q.name,'before_bounds':bb,'after_bounds':H.bounds(q),'volume_delta_mm3':(q.volume-volume)*1000})
    for o in A.ROOT.occurrences:
        if o.component.name in names or o.component.name.startswith('AD-R30A05_MIC_'):o.isLightBulbOn=False
    assert source
    put('mic-relocation.json',{'rigid_rotation_columns':[[0,0,1],[1,0,0],[0,1,0]],'translation_mm':[CX-45,-2,21.5-208.5],'pcb_nominal_dimensions_mm':[20,1.6,15],'pcb_source_substrate_thickness_mm':1.51,'bare_port_surface_y_mm':3,'sound_axis_xz_mm':[PORTX,21.5],'rows':rows})

def mount():
    old=occ('AD-R30A14_BASE_R');base=M.copy(old.bRepBodies.item(0))
    # Seal A05 floor sound hole and four locating pockets, without retaining a false lower route.
    H.union(base,H.cyl(208.5,49,0,2.3,3))
    for x,y in [(199.5,35),(217.5,35),(199.5,54),(217.5,54)]:H.union(base,H.box(x-1.15,y-1.15,2.1,2.3,2.3,.9))
    # Open M3 nut shelves. Both ends can be reached with a file; exterior wall stays unpierced.
    for z in (8.5,34.5):
        H.union(base,H.box(CX-5,2.3,z-5,10,5.7,10))
        H.cut(base,H.box(CX-5.1,3.1,z-3.2,10.2,2.8,6.4))
        H.cut(base,cy(CX,1.7,z,1.8,6.4))
    # Open rectangular edge guides, with 0.35 mm nominal lateral clearance.
    for x in (CX-12.35,CX+10.35):H.union(base,H.box(x,2.3,13,2,2.6,17))
    for z in (11.65,29.35):H.union(base,H.box(CX-10.35,2.3,z,20.7,2.6,2))
    H.cut(base,cy(PORTX,-.9,21.5,1.25,3.5))
    H.cut(base,M.createCylinderOrCone(A.point(PORTX,-.81,21.5),.165,A.point(PORTX,-.4,21.5),.125))
    add('BASE_R',base);old.isLightBulbOn=False
    # A single flat-print frame; four short pillars load only PCB edges via soft pads.
    keeper=H.box(CX-12,8,4,24,2,35)
    H.cut(keeper,H.box(CX-10.2,7.9,13.5,20.4,2.2,16))
    for x in (CX-10,CX+9):
        for z in (14.2,26.5):
            H.union(keeper,H.box(x-.8 if x<CX else x,4.9,z,1.8,3.2,2.3))
            add('MIC_EDGE_PAD_'+str(x)+'_'+str(z),H.box(x,4.6,z,1,.3,2.3),'black')
    for z in (8.5,34.5):H.cut(keeper,cy(CX,7.9,z,1.8,2.2))
    add('MIC_KEEPER',keeper)
    gasket=cy(PORTX,2.4,21.5,3,.6);H.cut(gasket,cy(PORTX,2.3,21.5,1.25,.8))
    add('MIC_GASKET_COMPRESSED_REFERENCE',gasket,'black')
    # Dimension-derived fastener references, not downloaded vendor CAD or printed pins.
    for z in (8.5,34.5):
        screw=cy(CX,2,z,1.5,8);H.union(screw,cy(CX,10,z,2.75,3))
        H.cut(screw,H.box(CX-2,12,z-.4,4,1.1,.8));add('MIC_M3x8_SCREW_REFERENCE_'+str(z),screw,'gray')
        points=[(CX+3.175*math.cos(i*math.pi/3),z+3.175*math.sin(i*math.pi/3)) for i in range(6)]
        nut=H.polygon(points,0,2.4)
        mat=core.Matrix3D.create();mat.setWithCoordinateSystem(A.point(0,5.7,0),core.Vector3D.create(1,0,0),core.Vector3D.create(0,0,1),core.Vector3D.create(0,-1,0));assert M.transform(nut,mat)
        H.cut(nut,cy(CX,3.2,z,1.6,2.6));add('MIC_M3_NUT_REFERENCE_'+str(z),nut,'gray')

def cable_check(fixed):
    # Two broad quarter-arcs establish a routing corridor; exact FFC contacts/twist remain an interface qualification.
    pts=[]
    for j in range(65):
        t=j/64
        if t<=.5:
            a=math.pi/2-math.pi*t;x=196.5+16.2*math.cos(a);y=21.8+16.2*math.sin(a)
        else:
            a=math.pi+math.pi*(t-.5);x=228.9+16.2*math.cos(a);y=21.8+16.2*math.sin(a)
        z=14.7+6.8*t*t*(3-2*t);pts.append((x,y,z))
    routes=[];hits=[]
    _,comp=A.component('AD-R30A15_FFC_CORRIDOR_REFERENCE','NONPRINTABLE_ROUTE_ENVELOPE_ELECTRICAL_MAPPING_OPEN')
    for i,(a,b) in enumerate(zip(pts,pts[1:])):
        d=core.Vector3D.create(*[b[k]-a[k] for k in range(3)]);ln=d.length;d.normalize()
        n=core.Vector3D.create(-d.y,d.x,0);n.normalize();v=d.crossProduct(n);v.normalize()
        angle=(i+.5)/64*math.pi/2
        w=core.Vector3D.create(*[getattr(n,k)*math.cos(angle)+getattr(v,k)*math.sin(angle) for k in ('x','y','z')]);w.normalize();th=d.crossProduct(w);th.normalize()
        q=H.box(-ln/2-.04,-3,-.5,ln+.08,6,1)
        mat=core.Matrix3D.create();mat.setWithCoordinateSystem(A.point(*[(a[k]+b[k])/2 for k in range(3)]),d,w,th);assert M.transform(q,mat)
        bb=H.bounds(q)
        for nn,ob,bd in fixed:
            # Connector engagement is checked separately when the electrical contact map is closed.
            if nn.startswith(('AD-EC-FFC_VOICE_J9_', 'AD-R30A15_MIC_ELECTRONICS:')) or not S.overlaps(bb,bd):continue
            v0=S.vol(q,ob)
            if v0>1e-4:hits.append({'segment':i,'fixed':nn,'mm3':v0})
        C.writebody(comp,'corridor_'+str(i),q,'orange')
    length=sum(math.dist(a,b) for a,b in zip(pts,pts[1:]))
    for o in A.ROOT.occurrences:
        if o.component==comp:o.isLightBulbOn=False
    slack=H.box(210,15,24,35,30,20);bb=H.bounds(slack);sh=[]
    for nn,b,bd in fixed:
        if S.overlaps(bb,bd):
            v0=S.vol(slack,b)
            if v0>1e-4:sh.append({'fixed':nn,'mm3':v0})
    put('ffc-route-study.json',{'route_points_mm':pts,'sampled_centerline_length_mm':length,'xy_bend_radius_target_mm':16.2,'envelope_width_mm':6,'envelope_thickness_mm':1,'route_hits':hits,'spare_loop_volume_mm':H.bounds(slack),'spare_loop_hits':sh,'proposed_cable':'Molex 152660099, 10-way, 0.5 mm pitch, 76 +/-3 mm, same-side Type A; 152660100 opposite-side alternative only if ICD determines it','insertion_budget_mm':8,'nominal_remaining_length_mm':76-length-8,'shortest_cable_remaining_mm':73-length-8,'old_30mm_reaches':False,'contacts_and_pin_mapping_accepted':False,'icd':'AD-ICD-FFC-001','FFC_twist_and_service_loop_physical_validation':False,'note':'Corridor and spare-loop volume are space reservations, not a fabricated flexible cable or an electrically qualified route. Final contact orientation, insertion depth, flex limits and 76 mm I2S signal behavior require verification.'})

def checks():
    fixed=S.visible();changed=[r for r in fixed if r[0].startswith('AD-R30A15_')]
    raw=[]
    for i,(n,b,bb) in enumerate(changed):
        for nn,ob,bd in fixed:
            if nn==n or (nn.startswith('AD-R30A15_') and nn<n) or not S.overlaps(bb,bd):continue
            v=S.vol(b,ob)
            if v>1e-4:raw.append({'a':n,'b':nn,'mm3':v,'category':'within_copied_MIC_electronics' if movedmic(n) and movedmic(nn) else 'cross_part'})
    put('static-intersections.json',{'raw_no_suppression':True,'intersections':raw,'cross_part_pass':not any(r['category']=='cross_part' for r in raw)})
    # Follow the actual bottom port into the MEMS package, not merely through the cover wall.
    probe=cy(PORTX,-.9,21.5,.2,5.7);hits=pairs([('sound_probe',probe,H.bounds(probe))],fixed)
    put('acoustic-clearance.json',{'probe_diameter_mm':.4,'y_span_mm':[-.9,4.8],'external_aperture_mm':2.5,'PCB_aperture_mm':.5,'wall_to_PCB_sound_path_mm':3.8,'hits':hits,'axial_path_clear':not hits,'frequency_response_verified':False})
    # Actual keeper/electronics extraction and driver access with the front cover removed.
    movable=[r for r in fixed if mic_payload(r[0]) and 'GASKET' not in r[0]]
    surroundings=[r for r in fixed if not mic_payload(r[0]) and not r[0].startswith('AD-R30A14_FRONT_')]
    moves=[]
    for j in range(21):
        delta=j*.5;qs=[(n,H.moved(M.copy(b),0,delta,0),None) for n,b,bb in movable]
        qs=[(n,b,H.bounds(b)) for n,b,bb in qs]
        moves.append({'translation_y_mm':delta,'hits':pairs(qs,surroundings)})
    tool=[]
    for z in (8.5,34.5):
        b=cy(CX,10,z,3,55)
        fixedtool=[r for r in surroundings if r[0]!='AD-R30A15_BASE_R:1/BASE_R']
        tool.append({'screw_z_mm':z,'driver_diameter_mm':6,'clear_length_mm':55,'hits':pairs([('driver',b,H.bounds(b))],fixedtool)})
    put('mic-service.json',{'front_cover_removed':True,'assembly_extraction_samples':moves,'driver_access':tool,'extraction_is_staged':False,'note':'This conservative simultaneous group translation includes fasteners; actual sequence removes screws, keeper, pads and PCB separately. Nut lateral withdrawal is a separate service check.','pass':not any(s['hits'] for s in moves+tool)})
    # Cover geometry from A14, checked against the new fixed payload and wall.
    samples=[]
    for rear,split in ((False,121),(True,112.5)):
        label='REAR' if rear else 'FRONT';lift=1.2 if rear else 9.5
        l,r,_=S.join_halves(S.shell_panel(rear,1.4),split,label)
        for xyz in [(0,0,i*lift/10) for i in range(11)]+[(0,(1 if rear else -1)*i,lift) for i in range(1,111,2)]:
            qs=[(label,H.moved(M.copy(q),*xyz),None) for q in (l,r)];qs=[(n,b,H.bounds(b)) for n,b,_ in qs]
            samples.append({'cover':label,'translation_mm':xyz,'hits':pairs(qs,changed)})
    put('cover-removal.json',{'samples':samples,'pass':not any(s['hits'] for s in samples),'scope':'A14 released cover geometry against all A15 changed parts; inherits A14 whole-assembly test','microphone_moves_with_cover':False,'FFC_disconnect_for_cover_removal':False,'continuous_motion_proven':False})
    cable_check(fixed)

def build():
    assert not (CAD/TARGET).exists(),'Preserve revision'
    rec=json.loads((CAD/'registry/fusion-cloud-map.json').read_text())['files'][PARENT]
    assert hashlib.sha256((CAD/PARENT).read_bytes()).hexdigest()==rec['sha256']
    df=A.APP.data.findFileById(rec['file_id']);assert df and df.isComplete and df.latestVersion.versionNumber==rec['version']
    old=A.APP.activeDocument
    if old:
        current=fusion.Design.cast(old.products.itemByProductType('DesignProductType'))
        if current and any(o.component.name=='_R30A15_construction' for o in current.rootComponent.occurrences):
            backup=EV/('interrupted-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d')
            assert current.exportManager.execute(current.exportManager.createFusionArchiveExportOptions(str(backup)))
            assert old.close(False);old=A.APP.activeDocument
    assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/PARENT)))
    C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors();_,work=A.component('_R30A15_construction');H.WORK=work
    electronics();mount();checks()
    for c in A.DESIGN.allComponents:
        for sk in c.sketches:sk.isVisible=False
    put('output-inventory.json',{'revision':'R30-A15','bodies':G.rows(A.ROOT)})
    assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(CAD/TARGET)))
    put('design.json',{'revision':'R30-A15','parent':PARENT,'native_sha256':hashlib.sha256((CAD/TARGET).read_bytes()).hexdigest(),'user_requirement':'M30-U09 revised: base front-wall port and mount; no top-panel mounting','sound_axis_xz_mm':[PORTX,21.5],'PCB_front_surface_y_mm':3,'PCB_nominal_thickness_mm':1.6,'wall_inner_y_mm':2.4,'gasket_compressed_mm':.6,'gasket_OD_ID_mm':[6,2.5],'bracket_print_flat_face':'rear Y10 face on bed; edge posts upward','fasteners':'2 x M3x8 dimension-derived references, 2 x M3 nuts AF5.5 x 2.4; no printed pins; accessible open nut channels','soft_parts':'0.6 mm compressed annular gasket, four 0.3 mm edge pads; material and preload unqualified','print_release':False,'physical_validation':False,'whole_objective_complete':False})
    (EV/'generator.py').write_bytes(Path(__file__).read_bytes())
    S.OUT=OUT
    S.photo('R30_A15_assembly.png',core.ViewOrientations.IsoTopRightViewOrientation)
    states=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    for o,on in states:o.isLightBulbOn=on and (o.component.name.startswith('AD-R30A15_MIC_'))
    S.photo('R30_A15_mic_detail.png',core.ViewOrientations.IsoTopRightViewOrientation)
    for o,on in states:o.isLightBulbOn=on
    # A cropped section includes the real wall, cradle and sound hole for review.
    base=M.copy(occ('AD-R30A15_BASE_R').bRepBodies.item(0));assert M.booleanOperation(base,H.box(CX-17,-1,0,34,16,44),fusion.BooleanTypes.IntersectionBooleanType)
    _,c=A.component('_A15_section_review_only');C.writebody(c,'front_wall_section',base,'blue')
    for o,on in states:o.isLightBulbOn=on and o.component.name.startswith('AD-R30A15_MIC_')
    S.photo('R30_A15_frontwall_detail.png',core.ViewOrientations.IsoTopRightViewOrientation)
    # Section is an unsaved review view; native archive above contains only the maintained assembly.
    assert A.APP.activeDocument.close(False)
    if old and old.isValid:old.activate()
    put('session.json',{'remaining_documents':A.APP.documents.count,'preserved_document':old.name if old and old.isValid else None})

def run(ns,mode):
    global A,C,H,M,CAD,OUT,EV,S,G
    A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'))
    OUT=CAD/'assemblies/R30-serviceable';EV=OUT/'evidence/A15';EV.mkdir(parents=True,exist_ok=True)
    S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M
    G=ns['load']('r30_service');G.H=H;G.M=M;A.REPORT={};A.OUTPUT=EV
    try:
        put('run-status.json',{'state':'running','mode':mode});build()
        put('run-status.json',{'state':'complete','mode':mode,'utc':datetime.now(timezone.utc).isoformat()})
        A.APP.userInterface.messageBox('A15 front-wall MIC saved and closed; evidence recorded.')
    except Exception:
        put('run-status.json',{'state':'failed','mode':mode,'error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
