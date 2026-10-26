"""Place exact Hirose references before closing routed cable geometry."""
import importlib.util
import json
import math
from pathlib import Path
import adsk
import adsk.core as core
import adsk.fusion as fusion


def run(api, mode):
    global A, M, C, R, Q
    A=api;M=fusion.TemporaryBRepManager.get()
    for file,key in [('r04_tall.py','R'),('r05_compact.py','Q'),('r06_components.py','C')]:
        sp=importlib.util.spec_from_file_location('r07_'+key,Path(__file__).with_name(file));mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod)
        globals()[key]=mod;mod.A=A;mod.M=M
    C.R=R;C.Q=Q;Q.R=R
    C.activate()
    if mode=='r07_inspect':inspect()
    elif mode=='r07_build':build()
    elif mode=='r07_check':check()
    elif mode=='r07_present':present()
    A.APP.userInterface.messageBox(mode+' completed.')


def inspect():
    result={'native_candidates':[],'vendor':{}}
    for o in A.ROOT.allOccurrences:
        if not o.isVisible or not o.fullPathName.startswith('AD-PCB'):continue
        for b in o.bRepBodies:
            bb=b.boundingBox
            # Footprint centers and their complete nearby geometry, not a name-only match.
            for key,x,y in [('main_J13',103,40),('voice_J1',167,16),('voice_J9',192,38),('mic_J1',208.5,40.5)]:
                if bb.minPoint.x*10<=x+11 and bb.maxPoint.x*10>=x-11 and bb.minPoint.y*10<=y+11 and bb.maxPoint.y*10>=y-11:
                    result['native_candidates'].append({'near':key,'path':o.fullPathName,'body':b.name,'bounds':R.bounds(bb)})
    for n in (10,30):
        rows=C.step_records(A.CAD/f'vendor/FH12-{n}S-0.5SH.stp')
        result['vendor'][str(n)]=[{'component':cn,'body':bn,'bounds':R.bounds(t.boundingBox),'volume_mm3':t.volume*1000} for cn,bn,t in rows]
    (A.OUTPUT/'r07-connector-inspection.json').write_text(json.dumps(result,indent=2))


NAME='AgentDock_R07_Compact_ExactFFCConnectors'
CONNECTORS=[
    ('MAIN_J13',30,(103,40,11.6),90,'AD-PCB-MAIN_R04_ACTUAL:1',('body:1','lock:1','pins:1')),
    ('VOICE_J1',30,(167,16,13.6),0,'AD-PCB-VOICE_R04_ACTUAL:1',('body (1):1','lock (1):1','pins (1):1')),
    ('VOICE_J9',10,(192,38,13.6),90,'AD-PCB-VOICE_R04_ACTUAL:1',('body (2):1','lock (1) (1):1','pins (2):1')),
    ('MIC_J1',10,(208.5,40.5,18.6),0,'AD-PCB-MIC_R04_ACTUAL:1',('body (3):1','lock (2):1','pins (3):1')),
]


def placed(body,n,xyz,az):
    # Source +X is height, +Y is cable entry, +Z is pin-row width.
    # Seating datum comes from the ten/thirty coplanar solder-foot faces.
    t=M.copy(body);m=core.Matrix3D.create()
    source_x=237.9352108440487 if n==10 else 77.9352108440487
    source_z=-19.4425 if n==10 else -14.4425
    m.setWithArray([0,0,1,-source_z/10, 0,-1,0,-10.5778354586873/10, 1,0,0,-source_x/10, 0,0,0,1])
    if not M.transform(t,m):raise RuntimeError('Vendor normalization failed')
    m=core.Matrix3D.create();m.setToRotation(math.radians(az),core.Vector3D.create(0,0,1),A.point(0,0,0));m.translation=core.Vector3D.create(*(v/10 for v in xyz))
    if not M.transform(t,m):raise RuntimeError('Connector placement failed')
    return t


def build():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(C.NAME+'.f3d'))));C.activate()
    doc=A.APP.activeDocument;A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    A.REPORT={'revision':'R07','status':'building','geometry_base':'R06','compact_height_base':'R05','hidden_native_connectors':[],'manufacturer_connectors':[],
        'ffc_status':'TYPE_A_PIN_PERMUTATION_REQUIRES_ELECTRICAL_REVIEW; no routed cable claimed',
        'source_geometry_note':'Manufacturer STEP total envelope is 2.1 mm high; nominal catalog height is 2.0 mm. Model is preserved at 1:1 scale.'}
    sources={n:C.step_records(A.CAD/f'vendor/FH12-{n}S-0.5SH.stp') for n in (10,30)}
    for key,n,xyz,az,board,names in CONNECTORS:
        expected={board+'+'+name for name in names};found=[]
        for o in A.ROOT.allOccurrences:
            if o.fullPathName in expected:
                o.isLightBulbOn=False;found.append(o.fullPathName)
        if set(found)!=expected:raise RuntimeError('Cannot identify all superseded bodies for '+key+': '+str(found))
        A.REPORT['hidden_native_connectors']+=found
        if len(sources[n])!=1:raise RuntimeError('Unexpected manufacturer source body count')
        occ,c=A.component('AD-EC-FFC_'+key+'_HIROSE_FACTORY',f'MANUFACTURER_STEP_FH12_{n}S_0_5SH_55')
        c.attributes.add('AgentDock','source_file',f'vendor/FH12-{n}S-0.5SH.stp')
        c.attributes.add('AgentDock','PCB_reference',key)
        body=C.writebody(c,f'FH12-{n}S-0.5SH(55)',placed(sources[n][0][2],n,xyz,az),'light')
        A.REPORT['manufacturer_connectors'].append({'reference':key,'mpn':f'FH12-{n}S-0.5SH(55)','footprint_origin_mm':xyz,'rotation_z_deg':az,'bounds_mm':R.bounds(body.preciseBoundingBox),'volume_mm3':body.volume*1000})
        A.checkpoint('R07 exact connector '+key)
    capture()
    export=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=export.execute(export.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    A.REPORT['step_export_ok']=export.execute(export.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
    A.REPORT['status']='exported_pending_reopen_check'
    for project in A.APP.data.dataProjects:
        if project.name=='AgentDock':
            A.REPORT['cloud_save_requested']=doc.saveAs(NAME,project.rootFolder,'R07 compact mechanism: 4 mm reading gap, 12 mm exposed NFC; four exact Hirose manufacturer connectors. FFC electrical permutation unresolved.','');break
    (A.OUTPUT/'r07-integration.json').write_text(json.dumps(A.REPORT,indent=2))


def capture():
    R.views('R07',A.OUTPUT)
    state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    try:
        for o,_ in state:
            if o.component.name.startswith(('AD-MP-001','AD-MP-002','AD-MP-003','AD-MP-004')):o.isLightBulbOn=False
        saveview('R07_internal',core.ViewOrientations.IsoTopRightViewOrientation)
        for o,on in state:o.isLightBulbOn=on
        for o,_ in state:o.isLightBulbOn=o.component.name.startswith(('AD-PCB','AD-EC-FFC_'))
        saveview('R07_interconnect_detail',core.ViewOrientations.IsoTopRightViewOrientation)
        saveview('R07_interconnect_top',core.ViewOrientations.TopViewOrientation)
    finally:
        for o,on in state:o.isLightBulbOn=on
    saveview('R07_review',core.ViewOrientations.FrontViewOrientation)


def saveview(filename,orientation):
    cam=A.APP.activeViewport.camera;cam.viewOrientation=orientation;cam.isFitView=True;A.APP.activeViewport.camera=cam
    adsk.doEvents();A.APP.activeViewport.refresh();adsk.doEvents()
    A.APP.activeViewport.saveAsImageFile(str(A.OUTPUT/(filename+'.png')),1800,1100)


def check():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))));C.activate()
    rows=Q.bodies();new=[r for r in rows if r[0].startswith('AD-EC-FFC_')];rest=[r for r in rows if not r[0].startswith('AD-EC-FFC_')]
    report={'revision':'R07','scope':'four manufacturer connectors vs rest of visible assembly; compact-height invariants','connector_count':len(new),'other_body_count':len(rest),'intersections':Q.collide([new,rest]),'electrical_continuity_verified':False,'full_routed_cables':False,'physical_validation':False}
    report['front_gaps_mm']=[o.preciseBoundingBox.minPoint.z*10-71 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')]
    report['visible_flap_count']=sum(1 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_'))
    report['shell_bounds']=[{'name':o.component.name,'bounds_mm':R.bounds(o.preciseBoundingBox)} for o in A.ROOT.occurrences if o.isVisible and o.component.name.startswith(('AD-MP-001','AD-MP-002','AD-MP-003','AD-MP-004'))]
    report['nfc_bounds']=[{'name':o.component.name,'bounds_mm':R.bounds(o.preciseBoundingBox)} for o in A.ROOT.occurrences if o.isVisible and 'CARD' in o.component.name and o.preciseBoundingBox]
    report['exact_connector_bounds']=[{'name':path,'bounds_mm':R.bounds(bb)} for path,b,bb in new]
    report['compact_invariants_pass']=len(report['front_gaps_mm'])==3 and all(abs(g-4)<1e-6 for g in report['front_gaps_mm']) and report['visible_flap_count']==72 and len(new)==4
    (A.OUTPUT/'r07-reopen-qa.json').write_text(json.dumps(report,indent=2))
    present()


def present():
    candidates=[]
    for doc in A.APP.documents:
        if not doc.name.startswith(NAME):continue
        design=fusion.Design.cast(doc.products.itemByProductType('DesignProductType'))
        if design and any(o.component.name.startswith('AD-EC-FFC_MAIN_J13') for o in design.rootComponent.occurrences):candidates.append(doc)
    if not candidates:raise RuntimeError('R07 assembly not found')
    # Prefer the saved cloud document over the archive-check document.
    doc=next((d for d in reversed(candidates) if d.dataFile),candidates[-1]);doc.activate();C.activate()
    info={'document':doc.name,'saved':bool(doc.dataFile)}
    if doc.dataFile:info.update({'data_file_id':doc.dataFile.id,'version':doc.dataFile.versionNumber})
    (A.OUTPUT/'r07-active-document.json').write_text(json.dumps(info,indent=2))
    saveview('R07_review',core.ViewOrientations.FrontViewOrientation)
