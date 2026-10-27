"""A05: low microphone carrier and direct underside acoustic path candidate."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion


def write(name,data):
    (OUT/'evidence/A05'/name).write_text(json.dumps(data,indent=2)+'\n')


def add(name,body,color='blue'):
    assert body.isSolid and body.lumps.count==1,(name,body.lumps.count)
    _,comp=A.component('AD-R30A05_'+name,'R30_A05_MIC_TRIAL_NOT_RELEASE')
    return C.writebody(comp,name,body,color)


def ring(x,y,z,outer,inner,h):
    b=H.cyl(x,y,z,outer,h);H.cut(b,H.cyl(x,y,z-.1,inner,h+.2));return b


def photo(name,orient):
    A.APP.userInterface.activeSelections.clear()
    cam=A.APP.activeViewport.camera
    cam.cameraType=core.CameraTypes.OrthographicCameraType
    cam.isSmoothTransition=False;cam.viewOrientation=orient;cam.isFitView=True
    A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh()
    cam=A.APP.activeViewport.camera;ok,w,h=cam.getExtents();assert ok
    assert cam.setExtents(w*1.2,h*1.2)
    cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam
    adsk.doEvents();A.APP.activeViewport.refresh()
    assert A.APP.activeViewport.saveAsImageFile(str(OUT/'images'/name),1600,1100)


def visible():
    result=[]
    for o in A.ROOT.allOccurrences:
        if o.isVisible:
            for b in o.bRepBodies:
                if b.isVisible:result.append((o.fullPathName+'/'+b.name,M.copy(b),H.bounds(b)))
    return result


def local_cloud_parent():
    record=json.loads((CAD/'registry/fusion-cloud-map.json').read_text())['files'][PARENT]
    assert hashlib.sha256((CAD/PARENT).read_bytes()).hexdigest()==record['sha256']
    f=A.APP.data.findFileById(record['file_id'])
    assert f and f.isComplete and f.latestVersion.versionNumber==record['version'],'Reconcile newer cloud parent before building'
    return record


def build():
    parent=local_cloud_parent()
    ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False)
    before=[{'name':A.APP.documents.item(i).name,'modified':A.APP.documents.item(i).isModified} for i in range(A.APP.documents.count)]
    original=A.APP.activeDocument
    assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/PARENT)))
    C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    _,work=A.component('_R30A05_construction');H.WORK=work
    moved=[]
    for o in A.ROOT.occurrences:
        name=o.component.name
        if name.startswith('AD-MP-060_MIC_'):o.isLightBulbOn=False
        if name.startswith(('AD-PCB-MIC_','AD-EC-MIC_','AD-EC-FFC_MIC_')) or '_mic-a_' in name:
            t=o.transform2;v=t.translation;v.z-=1.2;t.translation=v;o.transform2=t
            moved.append(name)
    assert moved
    # A low connected saddle, edge seats and two removable PCB keepers.
    carrier=H.box(198,33.5,3.2,21,23,1.2)
    H.cut(carrier,H.box(202.2,36,3.1,12.6,17.5,1.4))
    H.union(carrier,H.box(201.5,47,3.2,14,4,1))
    for xx in (201,215):H.union(carrier,H.box(xx,35,3.2,1,20,1.8))
    for xx in (199.8,216.3):H.union(carrier,H.box(xx,35,4.2,.9,20,2.5))
    for yy in (33.8,55.3):H.union(carrier,H.box(199.8,yy,4.2,17.4,.9,2.5))
    for xx in (198.5,218.5):
        H.union(carrier,H.cyl(xx,46,3.2,2,3.7))
        H.cut(carrier,H.cyl(xx,46,3.8,.8,3.2))
    H.union(carrier,H.cyl(208.5,49,3.2,4.5,1.5))
    H.union(carrier,H.cyl(208.5,49,2.2,2,1.2))
    H.cut(carrier,H.cyl(208.5,49,2.1,1,2.8))
    keys=[(199.5,35),(217.5,35),(199.5,54),(217.5,54)]
    for x,y in keys:H.union(carrier,H.box(x-.9,y-.9,2.4,1.8,1.8,1))
    add('MIC_CARRIER',carrier)
    gasket=ring(208.5,49,4.7,3,1,.3);add('MIC_PORT_GASKET_COMPRESSED_REFERENCE',gasket,'black')
    for side,x,edge in [('L',198.5,201.2),('R',218.5,214.8)]:
        keeper=H.box(x-2,44,6.9,6,4,1.2)
        if side=='R':H.moved(keeper,-2,0,0)
        H.cut(keeper,H.cyl(x,46,6.8,1.1,1.4));add('MIC_KEEPER_'+side,keeper)
        add('MIC_CLAMP_PAD_'+side,H.box(edge,44.5,6.6,1,3,.3),'black')
        screw=H.cyl(x,46,4.1,1,4)
        H.union(screw,H.cyl(x,46,8.1,1.9,1.4))
        H.cut(screw,H.box(x-1.5,45.7,8.9,3,.6,.7))
        add('MIC_M2x4_SCREW_ENVELOPE_'+side,screw,'gray')
    old=next(o for o in A.ROOT.occurrences if o.isVisible and o.component.name=='AD-R30_BASE_R')
    base=M.copy(old.bRepBodies.item(0))
    H.cut(base,H.cyl(208.5,49,-.1,1,3.4))
    H.cut(base,H.cyl(208.5,49,2,2.2,1.3))
    for x,y in keys:H.cut(base,H.box(x-1.1,y-1.1,2.2,2.2,2.2,1.1))
    add('BASE_R',base);old.isLightBulbOn=False
    # The prior top aperture was disconnected. The tested proposal is a direct lower port.
    old=next(o for o in A.ROOT.occurrences if o.isVisible and o.component.name=='AD-R30_FRONT_R')
    lid=M.copy(old.bRepBodies.item(0));H.union(lid,H.cyl(209,48,68,1.1,3))
    add('FRONT_R',lid);old.isLightBulbOn=False
    for comp in A.DESIGN.allComponents:
        for sketch in comp.sketches:sketch.isVisible=False
    report={'revision':'R30-A05','parent':PARENT,'parent_sha256':parent['sha256'],'parent_cloud_version':parent['version'],
            'moved_electronics':moved,'mic_translation_mm':[0,0,-12],
            'mic_nominal_pcb_underside_z_mm':5,'nominal_sound_path_to_bottom_mm':5,
            'channel_diameter_mm':2,'pcb_aperture_mm':.5,'table_clearance_assumed_mm':2,
            'carrier_floor_glue_gap_mm':.2,'locating_key_clearance_per_side_mm':.2,
            'acoustic_seal':'Continuous annular adhesive joint at floor and separate D6/D2, 0.3 mm compressed upper gasket. Gasket material, free thickness/compression and adhesive process unqualified.',
            'keeper_hardware':'Two nominal M2 x 4 screws, 1.2 mm keeper, D2.2 clearance, D1.6 pilot, 2.8 mm nominal thread engagement. Exact screw and printed pilot fit unqualified.',
            'keeper_pad':'1 x 3 x 0.3 mm compressed reference per side, nominal PCB top Z6.6; substrate-only CAD top Z6.51 is not a pressure/contact proof.',
            'electrical_pin_mapping':'AD-ICD-FFC-001 remains open; same-side Type A is not electrically accepted. No routed cable or verified reach is claimed.',
            'remaining_open_documents_before':before,'physical_validation':False,'whole_objective_complete':False}
    fixed=visible();raw=[]
    for i,(name,b,bb) in enumerate(fixed):
        if not (name.startswith('AD-R30A05_') or any(name.startswith(x+':') for x in moved)):continue
        for j,(nn,other,ob) in enumerate(fixed):
            if i==j:continue
            if j<i and (nn.startswith('AD-R30A05_') or any(nn.startswith(x+':') for x in moved)):continue
            v=G.intersection(b,other)
            if v>1e-4:raw.append({'a':name,'b':nn,'mm3':v})
    write('static-intersections.json',{'scope':'changed parts and relocated MIC electronics versus every visible body','raw_no_suppression':True,'intersections':raw})
    # A small probe follows the actual PCB port, through the support and floor.
    probe=H.cyl(208.5,49,-.1,.2,6.7);blocked=[]
    for name,b,bb in fixed:
        v=G.intersection(probe,b)
        if v>1e-5:blocked.append({'part':name,'mm3':v})
    write('acoustic-clearance.json',{'probe_diameter_mm':.4,'z_span_mm':[-.1,6.6],'hits':blocked,'nominal_axial_path_clear':not blocked,'frequency_response_verified':False})
    write('output-inventory.json',{'revision':'R30-A05','bodies':G.rows(A.ROOT)})
    photo('R30_A05_assembly.png',core.ViewOrientations.IsoTopRightViewOrientation)
    target=OUT/'native/AgentDock_R30_A05_MicMount.f3d'
    assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(target)))
    report['native_sha256']=hashlib.sha256(target.read_bytes()).hexdigest()
    report['generator_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    write('design.json',report)
    (OUT/'evidence/A05/generator.py').write_bytes(Path(__file__).read_bytes())
    states=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    for o,on in states:
        n=o.component.name
        o.isLightBulbOn=on and ('MIC_' in n or '_mic-a_' in n) and not n.startswith('AD-MP-060')
    photo('R30_A05_mic_detail.png',core.ViewOrientations.IsoTopRightViewOrientation)
    photo('R30_A05_mic_top.png',core.ViewOrientations.TopViewOrientation)
    for o,on in states:o.isLightBulbOn=on
    assert A.APP.activeDocument.close(False)
    if original and original.isValid:original.activate()
    write('session-after-build.json',{'remaining_documents':A.APP.documents.count,'preserved_user_documents':before})


def run(namespace,mode):
    global ns,A,C,H,M,CAD,OUT,G,PARENT
    ns=namespace;A=ns['A'];C=ns['C'];H=ns['H'];M=ns['M'];CAD=ns['CAD']
    OUT=CAD/'assemblies/R30-serviceable';PARENT='assemblies/R30-serviceable/native/AgentDock_R30_A04_CoverStudy.f3d'
    (OUT/'evidence/A05').mkdir(parents=True,exist_ok=True)
    A.REPORT={};A.OUTPUT=OUT/'evidence/A05'
    G=ns['load']('r30_service');G.H=H;G.M=M
    try:
        write('run-status.json',{'mode':mode,'state':'running','started_utc':datetime.now(timezone.utc).isoformat()})
        if mode=='r29_r30_mic_build':build()
        else:raise ValueError(mode)
        write('run-status.json',{'mode':mode,'state':'complete','completed_utc':datetime.now(timezone.utc).isoformat()})
        A.APP.userInterface.messageBox(mode+' complete; saved and closed. User review document preserved.')
    except Exception:
        write('run-status.json',{'mode':mode,'state':'failed','error':traceback.format_exc()})
        A.APP.userInterface.messageBox(traceback.format_exc())
