"""Inspect ST-linked package CAD before exact native-footprint placement."""
import csv
import hashlib
import importlib.util
import json
from pathlib import Path
import adsk.core as core
import adsk.fusion as fusion

NAME='AgentDock_R23_ST_Package_Review'
PREFIX='AD-EC-ST23_'


def run(api,mode):
    global A,M,R,Q,C,P,H,T,E,F
    A=api;M=fusion.TemporaryBRepManager.get()
    for fn,key in [('r04_tall.py','R'),('r05_compact.py','Q'),('r06_components.py','C'),
                   ('r07_interconnect.py','P'),('r18_retention.py','H'),('r10_resistors.py','T'),
                   ('r08_vendor_parts.py','E'),('r14_ti_complete.py','F')]:
        sp=importlib.util.spec_from_file_location('r23_'+key,Path(__file__).with_name(fn))
        mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod)
        globals()[key]=mod;mod.A=A;mod.M=M
    C.R=R;C.Q=Q;Q.R=R;P.C=C;P.R=R;P.Q=Q;H.C=C;H.R=R;F.C=C;F.T=T;F.R=R
    C.activate()
    if mode=='r23_inspect':inspect()
    elif mode=='r23_build_check':build();check()
    elif mode=='r23_check':check()
    elif mode=='r23_publish':publish()
    elif mode=='r23_saved_check':saved_check()
    else:raise ValueError(mode)
    A.APP.userInterface.messageBox(mode+' completed.')


def source_records():
    recs=json.loads((A.CAD/'evidence/r23-st-downloads.json').read_text())
    for r in recs:
        for s in r['models']:
            assert hashlib.sha256((A.CAD/s['file']).read_bytes()).hexdigest()==s['sha256']
    return recs


def inspect():
    data={'sources':{},'native':[]}
    for o in A.ROOT.allOccurrences:
        if o.isVisible and o.fullPathName.startswith('AD-PCB-MAIN_R04_ACTUAL:') and o.component.name.startswith(('LQFP-64','SOT-223')):
            data['native'].append({'path':o.fullPathName,'bounds':R.bounds(o.preciseBoundingBox),
                'bodies':[{'name':b.name,'bounds':R.bounds(b.preciseBoundingBox),'volume_mm3':b.volume*1000} for b in o.bRepBodies]})
    for r in source_records():
        rows=H.cached_step(A.CAD/r['models'][0]['file'])
        data['sources'][r['mpn']]=[{'component':cn,'name':bn,'solid':b.isSolid,'bounds':R.bounds(b.preciseBoundingBox),
                                   'volume_mm3':b.volume*1000 if b.isSolid else None} for cn,bn,b in rows]
    (A.OUTPUT/'r23-inspection.json').write_text(json.dumps(data,indent=2))


def numbered_parts(rows):
    if len(rows)!=66 or not all(b.isSolid for _,_,b in rows):
        raise RuntimeError('Expected 66 solid MCU package source bodies')
    leads=[(i,b,T.center(b.preciseBoundingBox)) for i,(_,_,b) in enumerate(rows) if b.volume*1000>.01 and b.volume*1000<1]
    groups=[sorted([q for q in leads if q[2][0]<-5],key=lambda q:-q[2][1]),
            sorted([q for q in leads if q[2][1]<-5],key=lambda q:q[2][0]),
            sorted([q for q in leads if q[2][0]>5],key=lambda q:q[2][1]),
            sorted([q for q in leads if q[2][1]>5],key=lambda q:-q[2][0])]
    if [len(g) for g in groups]!=[16]*4:raise RuntimeError('MCU lead group mismatch')
    pins={q[0]:n for n,q in enumerate(sum(groups,[]),1)}
    out=[]
    for i,(_,_,b) in enumerate(rows):
        name='Pin_'+str(pins[i]) if i in pins else 'Body' if b.volume*1000>100 else 'Pin1_Mark'
        out.append((name,b))
    marker=next(b for n,b in out if n=='Pin1_Mark')
    if not(T.center(marker.preciseBoundingBox)[0]<-3 and T.center(marker.preciseBoundingBox)[1]>3):
        raise RuntimeError('Source pin-one marker is not at -X,+Y')
    return out


def native_row():
    row=next(r for r in csv.DictReader((A.PACKAGE/'data/component-audit.csv').open(encoding='utf-8-sig')) if r['component_id']=='mainboard:U1')
    assert row['mpn']=='STM32G431RBT6' and row['assembly']=='fitted'
    assert hashlib.sha256((A.PACKAGE.parents[1]/row['source_pcb']).read_bytes()).hexdigest()==row['source_sha256']
    return row


def build():
    row=native_row();src=next(r for r in source_records() if r['mpn']==row['mpn'])
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/'AgentDock_R22_Card_Retention.f3d')))
    C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    mat,parent,xyz,az=T.pose(row)
    matches=[o for o in A.ROOT.allOccurrences if o.isVisible and o.fullPathName.startswith(parent+'+') and o.component.name.startswith('LQFP-64')]
    assert len(matches)==1
    old=matches[0];oldbounds=R.bounds(old.preciseBoundingBox)
    parts=numbered_parts(H.cached_step(A.CAD/src['models'][0]['file']))
    zmin=min(b.preciseBoundingBox.minPoint.z*10 for _,b in parts)
    source_mat=mat.copy();v=source_mat.translation;v.z-=zmin/10;source_mat.translation=v
    old.isLightBulbOn=False;_,c=A.component(PREFIX+'mainboard_U1','ST_LINKED_UL_REFERENCE_DIMENSION_DEVIATIONS')
    for k,v in [('MPN',row['mpn']),('PCB_reference',row['component_id']),('source_file',src['models'][0]['file']),('qualification','Reference only; source exceeds DS12589 Rev6 A/A2/b values')]:c.attributes.add('AgentDock',k,v)
    placed=[]
    for name,b in parts:
        q=M.copy(b);assert M.transform(q,source_mat)
        body=C.writebody(c,name,q,'black' if name=='Body' else 'light' if name=='Pin1_Mark' else 'gray')
        placed.append(dict(name=name,bounds=R.bounds(body.preciseBoundingBox),volume_mm3=body.volume*1000))
    pads=next(r for r in json.loads((A.CAD/'evidence/r23-native-pads.json').read_text()) if r['reference']==row['component_id'])
    nativepads=[dict(p,world_xy_bounds_mm=F.pad_bounds(p,mat)) for p in pads['pads']]
    sourcebody=next(b for n,b in parts if n=='Body');bb=R.bounds(sourcebody.preciseBoundingBox)
    sourcefoot=F.foot_bounds(next(b for n,b in parts if n=='Pin_1'))
    comparison={
      'datasheet':'components/datasheets/STM32G431RBT6/DS12589_Rev6_manufacturer_mirror.pdf pages 178-179 Table95',
      'A_max_mm':1.6,'source_A_excluding_mark_mm':bb['max'][2]-zmin,
      'source_A_with_mark_mm':max(b.preciseBoundingBox.maxPoint.z*10 for _,b in parts)-zmin,
      'A2_range_mm':[1.35,1.45],'source_body_thickness_mm':bb['max'][2]-bb['min'][2],
      'b_range_mm':[.17,.27],'source_lead_full_width_mm':.304,
      'source_bottom_lead_width_mm':sourcefoot['max'][1]-sourcefoot['min'][1],
      'pitch_mm':.5,'lead_span_nominal_mm':12,'source_lead_span_mm':11.994,
      'body_nominal_mm':10,'source_body_xy_mm':[bb['max'][i]-bb['min'][i] for i in (0,1)],
      'manufacturer_dimension_acceptance':False,
      'policy':'Original geometry retained with a rigid seat translation only; no scaling/trimming. Reference source is not qualified to all datasheet dimensions.'}
    A.REPORT=dict(revision='R23',geometry_base='R22',reference=row['component_id'],mpn=row['mpn'],source=src,
        old_path=old.fullPathName,old_bounds_mm=oldbounds,seat_mm=xyz,rotation_deg=az,source_seat_shift_mm=-zmin,
        source_matrix=source_mat.asArray(),native_pads=nativepads,parts=placed,dimensional_comparison=comparison,
        electrical_CAD_changed=False,BOM_changed=False,
        pin_numbering_basis='ST Fig55 rotated 90 degrees clockwise: pin1 at -X,+Y, then left/down, bottom/right, right/up, top/left. Source mark at -X,+Y supports this orientation; source solids have no pin metadata.')
    capture()
    ex=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=ex.execute(ex.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    A.REPORT['step_export_ok']=ex.execute(ex.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
    (A.OUTPUT/'r23-integration.json').write_text(json.dumps(A.REPORT,indent=2))


def capture():
    R.views('R23',A.OUTPUT)
    state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    try:
        for o,on in state:o.isLightBulbOn=on and (o.component.name.startswith('AD-PCB-MAIN') or o.component.name.startswith('AD-EC-') and ('mainboard' in o.component.name or o.component.name.startswith('AD-EC-FFC_MAIN')))
        P.saveview('R23_mainboard',core.ViewOrientations.IsoTopRightViewOrientation)
        for o,on in state:o.isLightBulbOn=o.component.name.startswith(PREFIX)
        P.saveview('R23_MCU_top',core.ViewOrientations.TopViewOrientation)
        P.saveview('R23_MCU_iso',core.ViewOrientations.IsoTopRightViewOrientation)
    finally:
        for o,on in state:o.isLightBulbOn=on
    P.saveview('R23_review',core.ViewOrientations.FrontViewOrientation)


def check():
    native_row();src=source_records()[0]
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))));C.activate()
    integration=json.loads((A.OUTPUT/'r23-integration.json').read_text())
    allrows=Q.bodies();new=[r for r in allrows if r[0].startswith(PREFIX)];rest=[r for r in allrows if not r[0].startswith(PREFIX)]
    report=dict(revision='R23',archive_reopened=True,new_body_count=len(new),other_body_count=len(rest),new_to_rest=Q.collide([new,rest]),
      new_pairs=Q.collide([new],True),physical_validation=False,manufacturer_dimension_acceptance=False,
      scope='Unmodified source placement, pin numbering and projected bottom-lead overlap; not complete solder geometry or source dimensional qualification.')
    occ=next(o for o in A.ROOT.occurrences if o.component.name==PREFIX+'mainboard_U1')
    report['pins']=[]
    for pad in integration['native_pads']:
        b=next(b for b in occ.bRepBodies if b.name=='Pin_'+str(pad['pin']))
        foot=F.foot_bounds(b);target=pad['world_xy_bounds_mm']
        overlap=[min(foot['max'][i],target['max'][i])-max(foot['min'][i],target['min'][i]) for i in (0,1)]
        overhang=[max(0,target['min'][i]-foot['min'][i],foot['max'][i]-target['max'][i]) for i in (0,1)]
        report['pins'].append(dict(pin=pad['pin'],foot_bounds_mm=foot,pad_bounds_mm=target,projected_overlap_xy_mm=overlap,
            maximum_overhang_per_axis_mm=overhang,positive_overlap=min(overlap)>1e-5,seat_error_mm=abs(foot['min'][2]-integration['seat_mm'][2])))
    mat=core.Matrix3D.create();mat.setWithArray(integration['source_matrix'])
    report['source_fidelity']=[];sourcepairs=[]
    for name,b in numbered_parts(H.cached_step(A.CAD/src['models'][0]['file'])):
        ref=M.copy(b);assert M.transform(ref,mat);sourcepairs.append(('source',ref,ref.preciseBoundingBox))
        target=next(q for q in occ.bRepBodies if q.name==name)
        residual=[]
        for x,y in [(ref,target),(target,ref)]:
            d=M.copy(x);assert M.booleanOperation(d,M.copy(y),fusion.BooleanTypes.DifferenceBooleanType);residual.append(abs(d.volume)*1000)
        report['source_fidelity'].append(dict(body=name,residual_mm3=residual))
    refpairs=Q.collide([sourcepairs],True)
    expected=sorted(q['volume_mm3'] for q in refpairs['interferences']);actual=sorted(q['volume_mm3'] for q in report['new_pairs']['interferences'])
    report['source_internal_overlaps_match']=not refpairs['errors'] and len(expected)==len(actual) and all(abs(x-y)<1e-6 for x,y in zip(expected,actual))
    report['front_gaps_mm']=[o.preciseBoundingBox.minPoint.z*10-71 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')]
    report['visible_flap_count']=sum(1 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_'))
    report['nfc_exposure_mm']=[o.preciseBoundingBox.maxPoint.z*10-71 for o in A.ROOT.occurrences if o.isVisible and o.component.name.startswith('AD-MP-010_CARD_R05_LOW')]
    report['compact_pass']=report['visible_flap_count']==72 and len(report['front_gaps_mm'])==3 and all(abs(g-4)<1e-6 for g in report['front_gaps_mm']) and len(report['nfc_exposure_mm'])==3 and all(abs(g-12)<1e-6 for g in report['nfc_exposure_mm'])
    report['pins_pass']=len(report['pins'])==64 and all(p['positive_overlap'] and p['seat_error_mm']<1e-6 for p in report['pins'])
    report['source_fidelity_pass']=len(report['source_fidelity'])==66 and all(max(x['residual_mm3'])<1e-6 for x in report['source_fidelity'])
    report['scoped_geometry_pass']=len(new)==66 and report['compact_pass'] and report['pins_pass'] and report['source_fidelity_pass'] and report['source_internal_overlaps_match'] and not report['new_to_rest']['interferences'] and not report['new_to_rest']['errors'] and not report['new_pairs']['errors']
    (A.OUTPUT/'r23-reopen-qa.json').write_text(json.dumps(report,indent=2))
    P.saveview('R23_review',core.ViewOrientations.FrontViewOrientation)


def publish():
    q=json.loads((A.OUTPUT/'r23-reopen-qa.json').read_text());assert q['scoped_geometry_pass']
    C.activate();A.colors();capture();doc=A.APP.activeDocument
    assert sum(o.component.name.startswith(PREFIX) for o in A.ROOT.occurrences)==1
    for project in A.APP.data.dataProjects:
        if project.name=='AgentDock':
            assert doc.saveAs(NAME,project.rootFolder,'R23 ST-linked MCU reference with 64 pin projection checks. Source dimensional deviations explicitly open; not manufacturing acceptance.','');break
    else:raise RuntimeError('AgentDock project missing')
    saved_check()


def saved_check():
    C.activate();doc=A.APP.activeDocument
    info=dict(document=doc.name,saved=bool(doc.dataFile),is_modified=doc.isModified)
    if doc.dataFile:info.update(data_file_id=doc.dataFile.id,version=doc.dataFile.versionNumber,processing_complete=doc.dataFile.isComplete)
    (A.OUTPUT/'r23-active-document.json').write_text(json.dumps(info,indent=2))
