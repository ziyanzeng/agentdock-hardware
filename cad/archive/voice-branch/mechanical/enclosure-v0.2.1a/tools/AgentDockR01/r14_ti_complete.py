"""Inspect and place TI-linked package models using native PCB references."""
import csv
import hashlib
import importlib.util
import json
from pathlib import Path
import adsk.core as core
import adsk.fusion as fusion

NAME = 'AgentDock_R14_TI_Batch_Complete'
PREFIX = 'AD-EC-TI14_'

def run(api, mode):
    global A, M, R, Q, C, P, E, T
    A = api
    M = fusion.TemporaryBRepManager.get()
    for filename, key in [('r04_tall.py','R'),('r05_compact.py','Q'),('r06_components.py','C'),('r07_interconnect.py','P'),('r08_vendor_parts.py','E'),('r10_resistors.py','T')]:
        spec = importlib.util.spec_from_file_location('r14_'+key, Path(__file__).with_name(filename))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        globals()[key] = mod
        mod.A = A
        mod.M = M
    C.R=R; C.Q=Q; Q.R=R; P.C=C; P.R=R; P.Q=Q; C.activate()
    if mode == 'r14_inspect':
        inspect()
    elif mode == 'r14_build':
        build()
    elif mode == 'r14_build_check':
        build(); check()
    elif mode == 'r14_publish':
        publish()
    elif mode == 'r14_saved_check':
        saved_check()
    elif mode == 'r14_check':
        check()
    A.APP.userInterface.messageBox(mode+' completed.')

def sources():
    records = json.loads((A.CAD/'evidence/r14-ti-downloads.json').read_text())
    for rec in records:
        for model in rec['models']:
            if hashlib.sha256((A.CAD/model['file']).read_bytes()).hexdigest() != model['sha256']:
                raise RuntimeError('Source hash changed: '+rec['bom_mpn'])
    return records

def inspect():
    data = {'native': [], 'sources': {}}
    targets=[T.pose(r)[2] for r in csv.DictReader((A.PACKAGE/'data/component-audit.csv').open(encoding='utf-8-sig')) if r['mpn'] in {x['bom_mpn'] for x in sources()}]
    for o in A.ROOT.allOccurrences:
        if o.isVisible and o.fullPathName.startswith(('AD-PCB-MAIN','AD-PCB-VOICE')) and any(max(abs(T.center(o.preciseBoundingBox)[i]-xyz[i]) for i in (0,1))<0.01 for xyz in targets):
            data['native'].append({'path':o.fullPathName,'bounds':R.bounds(o.preciseBoundingBox),'bodies':[{'name':b.name,'bounds':R.bounds(b.preciseBoundingBox),'volume_mm3':b.volume*1000} for b in o.bRepBodies if b.isVisible]})
    for rec in sources():
        model = rec['models'][0]
        rows = C.step_records(A.CAD/model['file'])
        data['sources'][rec['bom_mpn']] = [{'component':cn,'body':bn,'solid':b.isSolid,'bounds':R.bounds(b.preciseBoundingBox),'volume_mm3':b.volume*1000 if b.isSolid else None} for cn,bn,b in rows]
    (A.OUTPUT/'r14-inspection.json').write_text(json.dumps(data,indent=2))
    original=A.APP.activeDocument
    A.APP.documents.add(core.DocumentTypes.FusionDesignDocumentType);C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    for i,rec in enumerate(sources()):
        rows=C.step_records(A.CAD/rec['models'][0]['file'])
        _,c=A.component('SOURCE_'+rec['bom_mpn'],'SOURCE_INSPECTION')
        mat=core.Matrix3D.create();mat.translation=core.Vector3D.create(i*1.5,0,0)
        for j,(cn,bn,b) in enumerate(rows):
            t=M.copy(b);M.transform(t,mat);C.writebody(c,cn+'_'+str(j),t,'black' if cn.startswith('BODY') else 'gray')
    P.saveview('R14_source_top',core.ViewOrientations.TopViewOrientation)
    A.APP.activeDocument.close(False);original.activate();C.activate()

def numbered_parts(rows):
    leads=[(i,b) for i,(cn,_,b) in enumerate(rows) if cn.startswith(('LEAD','FRAME')) and cn!='LEAD-DUMMY']
    left=sorted([(i,b) for i,b in leads if T.center(b.preciseBoundingBox)[0]<0],key=lambda r:-T.center(r[1].preciseBoundingBox)[1])
    right=sorted([(i,b) for i,b in leads if T.center(b.preciseBoundingBox)[0]>0],key=lambda r:T.center(r[1].preciseBoundingBox)[1])
    pins={i:n for n,(i,_) in enumerate(left+right,1)}
    return [('Pin_'+str(pins[i]) if i in pins else 'ThermalPad' if cn.startswith('THERMAL') else 'Leadframe_TieBar_NotPin' if cn=='LEAD-DUMMY' else 'Body',b) for i,(cn,_,b) in enumerate(rows)]

def native_rows():
    src={r['bom_mpn']:r for r in sources()}
    rows=[r for r in csv.DictReader((A.PACKAGE/'data/component-audit.csv').open(encoding='utf-8-sig')) if r['assembly']=='fitted' and r['mpn'] in src]
    if len(rows)!=6:raise RuntimeError('Expected six fitted TI references')
    for r in rows:
        if hashlib.sha256((A.PACKAGE.parents[1]/r['source_pcb']).read_bytes()).hexdigest()!=r['source_sha256']:raise RuntimeError('Stale native PCB audit')
    return rows,src

def pad_bounds(pad,mat):
    x,y=pad['at_xy_model_mm'];w,h=pad['size_xy_mm']
    points=[A.point(x+dx*w/2,y+dy*h/2,0) for dx in (-1,1) for dy in (-1,1)]
    for pt in points:pt.transformBy(mat)
    return {'min':[min(getattr(pt,k)*10 for pt in points) for k in ('x','y')],'max':[max(getattr(pt,k)*10 for pt in points) for k in ('x','y')]}

def foot_bounds(b):
    bb=R.bounds(b.preciseBoundingBox);x,y,z=bb['min'];xm,ym,_=bb['max']
    slab=C.box_tool(x-1,y-1,z-.001,xm-x+2,ym-y+2,.051)
    q=M.copy(b)
    if not M.booleanOperation(q,slab,fusion.BooleanTypes.IntersectionBooleanType) or q.volume<=0:
        raise RuntimeError('No material in bottom 0.05 mm of '+b.name)
    return R.bounds(q.preciseBoundingBox)

def build():
    rows,src=native_rows()
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/'AgentDock_R13_Hall_Retention.f3d')));C.activate()
    doc=A.APP.activeDocument;A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    A.REPORT={'revision':'R14','geometry_base':'R13','hidden_native_parts':[],'ti_components':[],'electrical_CAD_changed':False,'BOM_changed':False,'status':'building','pin_numbering_basis':'TI package top views: pin 1 at local -X,+Y, counterclockwise; source bodies have no electrical pin metadata. DBV0005A LEAD-DUMMY is a raised tie-bar stub, retained without a pin number.'}
    caches={mpn:numbered_parts(C.step_records(A.CAD/r['models'][0]['file'])) for mpn,r in src.items()}
    prefixes={'TPS22918DBVT':'SOT-23-6','LM74700QDBVTQ1':'SOT-23-6','SN74LVC1G17DBVT':'SOT-23-5','TPS7A2433DBVR':'SOT-23-5','TCA9539PWR':'TSSOP-24','SN74LVC14ADT':'SOIC-14'}
    pads={r['reference']:r for r in json.loads((A.CAD/'evidence/r14-native-pads.json').read_text())}
    for row in rows:
        mat,parent,xyz,az=T.pose(row);mpn=row['mpn']
        matches=[o for o in A.ROOT.allOccurrences if o.isVisible and o.fullPathName.startswith(parent+'+') and o.component.name.startswith(prefixes[mpn]) and max(abs(T.center(o.preciseBoundingBox)[i]-xyz[i]) for i in (0,1))<1e-5]
        if len(matches)!=1:raise RuntimeError('Ambiguous native TI component '+row['component_id'])
        old=matches[0];oldbox=R.bounds(old.preciseBoundingBox);E.hide([old.fullPathName])
        _,c=A.component(PREFIX+row['component_id'].replace(':','_'),'TI_UL_'+src[mpn]['classification'].upper())
        c.attributes.add('AgentDock','MPN',mpn);c.attributes.add('AgentDock','PCB_reference',row['component_id']);c.attributes.add('AgentDock','source_file',src[mpn]['models'][0]['file']);c.attributes.add('AgentDock','source_class',src[mpn]['classification'])
        parts=[]
        for name,b in caches[mpn]:
            if not b.isSolid:raise RuntimeError('Surface-only TI source')
            t=M.copy(b)
            if not M.transform(t,mat):raise RuntimeError('TI transform failed')
            placed=C.writebody(c,name,t,'black' if name=='Body' else 'gray')
            parts.append({'name':name,'bounds_mm':R.bounds(placed.preciseBoundingBox),'volume_mm3':placed.volume*1000})
        nativepads=[dict(p,world_xy_bounds_mm=pad_bounds(p,mat)) for p in pads[row['component_id']]['pads']]
        A.REPORT['ti_components'].append({'reference':row['component_id'],'mpn':mpn,'classification':src[mpn]['classification'],'source':src[mpn]['models'][0]['file'],'seat_mm':xyz,'rotation_deg':az,'old_path':old.fullPathName,'old_bounds_mm':oldbox,'parts':parts,'native_pads':nativepads})
    capture()
    exp=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    A.REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
    A.REPORT['status']='exported_pending_reopen_check';(A.OUTPUT/'r14-integration.json').write_text(json.dumps(A.REPORT,indent=2))

def capture():
    R.views('R14',A.OUTPUT)
    state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    try:
        for board,parts in [('main',('AD-PCB-MAIN','AD-EC-RES_mainboard','AD-EC-HEADER_mainboard','AD-EC-CAP_','AD-EC-FFC_MAIN','AD-EC-TI_mainboard',PREFIX+'mainboard')),('voice',('AD-PCB-VOICE','AD-EC-RES_voice','AD-EC-HEADER_voice','AD-EC-FFC_VOICE','AD-EC-TI_voice',PREFIX+'voice'))]:
            for o,_ in state:o.isLightBulbOn=o.component.name.startswith(parts)
            P.saveview('R14_'+board+'_detail',core.ViewOrientations.IsoTopRightViewOrientation)
            P.saveview('R14_'+board+'_top',core.ViewOrientations.TopViewOrientation)
    finally:
        for o,on in state:o.isLightBulbOn=on
    P.saveview('R14_review',core.ViewOrientations.FrontViewOrientation)

def check():
    native_rows()
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))));C.activate()
    allrows=Q.bodies();new=[r for r in allrows if r[0].startswith(PREFIX)];rest=[r for r in allrows if not r[0].startswith(PREFIX)]
    pairs=Q.collide([new],True)
    report={'revision':'R14','scope':'Six TI package placements and bottom 0.05 mm lead-section bounding projections; new-to-rest/cross-component intersections; compact invariants','new_body_count':len(new),'other_body_count':len(rest),'intersections':Q.collide([new,rest]),'cross_component_intersections':[r for r in pairs['interferences'] if r['a'].rsplit('/',1)[0]!=r['b'].rsplit('/',1)[0]],'pair_check_errors':pairs['errors'],'source_overlaps':{},'physical_validation':False,'pad_projection_check_is_not_solder_joint_acceptance':True}
    integration=json.loads((A.OUTPUT/'r14-integration.json').read_text())
    expected=[]
    for rec in sources():
        rs=C.step_records(A.CAD/rec['models'][0]['file']);over=Q.collide([[('source',b,b.preciseBoundingBox) for _,_,b in rs]],True)
        report['source_overlaps'][rec['bom_mpn']]=over
        count=sum(r['mpn']==rec['bom_mpn'] for r in integration['ti_components'])
        expected += [r['volume_mm3'] for r in over['interferences']]*count
    actual=[r['volume_mm3'] for r in pairs['interferences'] if r['a'].rsplit('/',1)[0]==r['b'].rsplit('/',1)[0]]
    report['source_internal_overlaps_match']=len(expected)==len(actual) and all(abs(a-b)<1e-6 for a,b in zip(sorted(expected),sorted(actual)))
    report['placements']=[];report['pins']=[]
    for r in integration['ti_components']:
        occ=next(o for o in A.ROOT.occurrences if o.component.name==PREFIX+r['reference'].replace(':','_'));ctr=T.center(occ.preciseBoundingBox)
        report['placements'].append({'reference':r['reference'],'xy_error_mm':max(abs(ctr[i]-r['seat_mm'][i]) for i in (0,1)),'seat_error_mm':abs(occ.preciseBoundingBox.minPoint.z*10-r['seat_mm'][2])})
        for pad in r['native_pads']:
            b=next(b for b in occ.bRepBodies if b.name=='Pin_'+str(pad['pin']));foot=foot_bounds(b);target=pad['world_xy_bounds_mm']
            overlap=[min(foot['max'][i],target['max'][i])-max(foot['min'][i],target['min'][i]) for i in (0,1)]
            report['pins'].append({'reference':r['reference'],'pin':pad['pin'],'foot_bounds_mm':foot,'pad_bounds_mm':target,'projected_overlap_xy_mm':overlap,'positive_overlap':min(overlap)>1e-5,'seat_error_mm':abs(foot['min'][2]-r['seat_mm'][2])})
    report['placements_pass']=len(report['placements'])==6 and all(max(p['xy_error_mm'],p['seat_error_mm'])<1e-6 for p in report['placements'])
    report['pin_projections_pass']=len(report['pins'])==60 and all(p['positive_overlap'] and p['seat_error_mm']<1e-6 for p in report['pins'])
    report['front_gaps_mm']=[o.preciseBoundingBox.minPoint.z*10-71 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')]
    report['visible_flap_count']=sum(1 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_'))
    report['nfc_exposure_mm']=[o.preciseBoundingBox.maxPoint.z*10-71 for o in A.ROOT.occurrences if o.isVisible and o.component.name.startswith('AD-MP-010_CARD_R05_LOW')]
    report['compact_invariants_pass']=report['visible_flap_count']==72 and len(report['front_gaps_mm'])==3 and all(abs(g-4)<1e-6 for g in report['front_gaps_mm']) and len(report['nfc_exposure_mm'])==3 and all(abs(g-12)<1e-6 for g in report['nfc_exposure_mm'])
    (A.OUTPUT/'r14-reopen-qa.json').write_text(json.dumps(report,indent=2))
    P.saveview('R14_review',core.ViewOrientations.FrontViewOrientation)


def publish():
    q=json.loads((A.OUTPUT/'r14-reopen-qa.json').read_text())
    if not all(q[k] for k in ('placements_pass','pin_projections_pass','compact_invariants_pass','source_internal_overlaps_match')) or q['intersections']['interferences'] or q['intersections']['errors'] or q['cross_component_intersections'] or q['pair_check_errors']:
        raise RuntimeError('R14 geometry QA not passed')
    C.activate();doc=A.APP.activeDocument
    current=[o for o in A.ROOT.occurrences if o.component.name.startswith(PREFIX)]
    if len(current)!=6:raise RuntimeError('Unexpected active design; six R14 replacements required')
    for project in A.APP.data.dataProjects:
        if project.name=='AgentDock':
            if not doc.saveAs(NAME,project.rootFolder,'R14 all eleven TI BOM model sources retained; six new package placements with 60 pin-to-pad checks. Mechanical review, not a manufacturing release.',''):
                raise RuntimeError('Cloud save request failed')
            break
    else:raise RuntimeError('AgentDock project missing')
    saved_check()


def saved_check():
    doc=A.APP.activeDocument
    if not doc.name.startswith(NAME):raise RuntimeError('Unexpected active document: '+doc.name)
    df=doc.dataFile
    data={'document':doc.name,'saved':bool(df)}
    if df:data.update({'data_file_id':df.id,'version':df.versionNumber,'cloud_processing_complete':df.isComplete})
    (A.OUTPUT/'r14-active-document.json').write_text(json.dumps(data,indent=2))
