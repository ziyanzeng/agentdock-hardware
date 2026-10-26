"""Place manufacturer maximum-size KEMET packages on all fitted PCB instances."""
import csv
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import adsk.core as core
import adsk.fusion as fusion

NAME = 'AgentDock_R15_KEMET_Capacitors'
PREFIX = 'AD-EC-KEMET_'
HEIGHTS = {'C0805C104K3RACTU': .88, 'C0805C475J3RACTU': 1.45,
           'C0805C105K3RACTU': 1.45, 'C0805C224K3RACTU': .88,
           'C0805C472J5GACTU': 1.10, 'C0805C102J5GACTU': .88,
           'C0805C104K5RAC7210': .88}


def run(api, mode):
    global A, M, R, Q, C, P, E, T, K
    A = api; M = fusion.TemporaryBRepManager.get()
    for filename, key in [('r04_tall.py','R'), ('r05_compact.py','Q'),
                          ('r06_components.py','C'), ('r07_interconnect.py','P'),
                          ('r08_vendor_parts.py','E'), ('r10_resistors.py','T'),
                          ('r13_retention.py','K')]:
        spec = importlib.util.spec_from_file_location('r15_' + key, Path(__file__).with_name(filename))
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        globals()[key] = mod; mod.A = A; mod.M = M
    C.R=R; C.Q=Q; Q.R=R; P.C=C; P.R=R; P.Q=Q
    K.R=R; K.Q=Q; K.C=C; K.P=P; K.E=E
    C.activate()
    if mode == 'r15_inspect': inspect()
    elif mode == 'r15_build_check': build(); check()
    elif mode == 'r15_check': check()
    elif mode == 'r15_publish': publish()
    elif mode == 'r15_saved_check': saved_check()
    A.APP.userInterface.messageBox(mode + ' completed.')


def sources():
    recs=json.loads((A.CAD/'evidence/r15-kemet-downloads.json').read_text())
    assert len(recs)==7
    for r in recs:
        assert r['status']=='step_downloaded'
        assert hashlib.sha256((A.CAD/r['step_file']).read_bytes()).hexdigest()==r['step_sha256']
    return {r['mpn']:r for r in recs}


def native_rows():
    src=sources()
    rows=[r for r in csv.DictReader((A.PACKAGE/'data/component-audit.csv').open(encoding='utf-8-sig'))
          if r['assembly']=='fitted' and r['mpn'] in src]
    assert len(rows)==31
    for r in rows:
        assert hashlib.sha256((A.PACKAGE.parents[1]/r['source_pcb']).read_bytes()).hexdigest()==r['source_sha256']
    return rows,src


def pose(row):
    if not row['board'].startswith('probe'):
        mat,parent,xyz,az=T.pose(row)
        return mat,parent,xyz,az,2
    slot=int(row['board'][-1]);u,v,az=(float(row[k]) for k in ('u_mm','v_mm','rotation_deg'))
    dz=28+Q.AXIS_Z-Q.OLD_Z
    xyz=(55.7+56.55+120*(slot-1),131.75+v,139.75-u+dz)
    mat=core.Matrix3D.create()
    a=math.radians(az)
    mat.setWithCoordinateSystem(A.point(*xyz),core.Vector3D.create(0,-math.sin(a),-math.cos(a)),
                                core.Vector3D.create(0,-math.cos(a),math.sin(a)),core.Vector3D.create(-1,0,0))
    return mat,f'AD-MA-105_COMPACT_FLIP_SLOT{slot}:1',xyz,az,0


def find_old(row):
    mat,parent,xyz,az,normal=pose(row);axes=[i for i in range(3) if i!=normal]
    matches=[o for o in A.ROOT.allOccurrences if o.isVisible and o.fullPathName.startswith(parent+'+')
             and o.component.name.startswith('C_0805_2012Metric')
             and max(abs(T.center(o.preciseBoundingBox)[i]-xyz[i]) for i in axes)<.00001]
    if len(matches)!=1: raise RuntimeError('Ambiguous native capacitor '+row['component_id'])
    return matches[0]


def source_parts(rec):
    rows=C.step_records(A.CAD/rec['step_file'])
    assert len(rows)==4 and all(b.isSolid for _,_,b in rows)
    bb=rows[0][2].preciseBoundingBox.copy()
    for _,_,b in rows[1:]:bb.combine(b.preciseBoundingBox)
    x0=(bb.minPoint.x+bb.maxPoint.x)/2;z0=(bb.minPoint.z+bb.maxPoint.z)/2;ymin=bb.minPoint.y
    norm=core.Matrix3D.create();norm.setWithArray([1,0,0,-x0,0,0,-1,z0,0,1,0,-ymin,0,0,0,1])
    result=[]
    for i,(cn,bn,b) in enumerate(rows):
        q=M.copy(b); assert M.transform(q,norm)
        result.append(('Package' if i==0 else 'Source_marking_'+str(i),q))
    actual=[(bb.maxPoint.x-bb.minPoint.x)*10,(bb.maxPoint.z-bb.minPoint.z)*10,(bb.maxPoint.y-bb.minPoint.y)*10]
    expected=[2.2,1.45,HEIGHTS[rec['mpn']]]
    if max(abs(a-b) for a,b in zip(actual,expected))>.00001:raise RuntimeError('KEMET size mismatch '+rec['mpn'])
    return result,actual


def inspect():
    rows,src=native_rows();report={'native':[], 'sources':{}}
    for row in rows:
        o=find_old(row);mat,parent,xyz,az,axis=pose(row)
        report['native'].append({'reference':row['component_id'],'path':o.fullPathName,
             'expected_seat_mm':xyz,'normal_axis':axis,'bounds_mm':R.bounds(o.preciseBoundingBox)})
    original=A.APP.activeDocument
    A.APP.documents.add(core.DocumentTypes.FusionDesignDocumentType);C.activate()
    A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    for i,(mpn,rec) in enumerate(src.items()):
        rows,dims=source_parts(rec);report['sources'][mpn]={'normalized_dimensions_mm':dims,'parts':[]}
        _,c=A.component('SOURCE_'+mpn,'MANUFACTURER_MAXIMUM_PACKAGE')
        for name,b in rows:
            report['sources'][mpn]['parts'].append({'name':name,'bounds_mm':R.bounds(b.preciseBoundingBox),'volume_mm3':b.volume*1000})
            q=M.copy(b);R.move(q,[i*4,0,0]);C.writebody(c,name,q,'gray' if name=='Package' else 'black')
    P.saveview('R15_source_iso',core.ViewOrientations.IsoTopRightViewOrientation)
    (A.OUTPUT/'r15-inspection.json').write_text(json.dumps(report,indent=2))
    A.APP.activeDocument.close(False);original.activate();C.activate()


def build():
    rows,src=native_rows()
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/'AgentDock_R14_TI_Batch_Complete.f3d')))
    C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    caches={mpn:source_parts(rec) for mpn,rec in src.items()}
    A.REPORT={'revision':'R15','geometry_base':'R14','status':'building','hidden_native_parts':[],
              'capacitors':[],'electrical_CAD_changed':False,'BOM_changed':False,
              'evidence_class':'Manufacturer maximum-size shared package models retrieved through exact-MPN or datasheet-alias endpoints',
              'marking':'Source KEMET lettering retained for provenance; BOM spec sheets state unmarked devices. Lettering is not a physical procurement feature.'}
    for row in rows:
        old=find_old(row);oldbox=R.bounds(old.preciseBoundingBox);mat,parent,xyz,az,axis=pose(row)
        E.hide([old.fullPathName]);mpn=row['mpn'];parts,dims=caches[mpn]
        _,c=A.component(PREFIX+row['component_id'].replace(':','_'),'MANUFACTURER_MAXIMUM_SIZE_PACKAGE')
        for k,v in [('MPN',mpn),('PCB_reference',row['component_id']),('source_file',src[mpn]['step_file']),
                    ('geometry_basis','Maximum L/W/T from exact-MPN spec sheet; source marker not a procurement marking')]:c.attributes.add('AgentDock',k,v)
        placed=[]
        for name,b in parts:
            q=M.copy(b);assert M.transform(q,mat)
            out=C.writebody(c,name,q,'gray' if name=='Package' else 'black')
            placed.append({'name':name,'bounds_mm':R.bounds(out.preciseBoundingBox),'volume_mm3':out.volume*1000})
        A.REPORT['capacitors'].append({'reference':row['component_id'],'mpn':mpn,'seat_mm':xyz,
             'rotation_deg':az,'normal_axis':axis,'old_path':old.fullPathName,'old_bounds_mm':oldbox,
             'normalized_dimensions_mm':dims,'source':src[mpn]['step_file'],'parts':placed})
    capture()
    exp=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    A.REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
    A.REPORT['status']='exported_pending_reopen_check'
    (A.OUTPUT/'r15-integration.json').write_text(json.dumps(A.REPORT,indent=2))


def capture():
    R.views('R15',A.OUTPUT)
    state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    try:
        for board,parts in [('main',('AD-PCB-MAIN','AD-EC-RES_mainboard','AD-EC-HEADER_mainboard','AD-EC-CAP_','AD-EC-FFC_MAIN','AD-EC-TI_mainboard','AD-EC-TI14_mainboard',PREFIX+'mainboard')),
                            ('voice',('AD-PCB-VOICE','AD-EC-RES_voice','AD-EC-HEADER_voice','AD-EC-FFC_VOICE','AD-EC-TI_voice','AD-EC-TI14_voice',PREFIX+'voice')),
                            ('mic',('AD-PCB-MIC','AD-EC-RES_mic','AD-EC-MIC_','AD-EC-FFC_MIC',PREFIX+'mic'))]:
            for o,_ in state:o.isLightBulbOn=o.component.name.startswith(parts)
            P.saveview('R15_'+board+'_detail',core.ViewOrientations.IsoTopRightViewOrientation)
    finally:
        for o,on in state:o.isLightBulbOn=on
    P.saveview('R15_review',core.ViewOrientations.FrontViewOrientation)


def check():
    native_rows()
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))));C.activate()
    allrows=Q.bodies();new=[r for r in allrows if r[0].startswith(PREFIX)];rest=[r for r in allrows if not r[0].startswith(PREFIX)]
    pairs=Q.collide([new],True)
    report={'revision':'R15','new_body_count':len(new),'other_body_count':len(rest),'new_to_rest':Q.collide([new,rest]),
            'new_cross_component_interferences':[r for r in pairs['interferences'] if r['a'].rsplit('/',1)[0]!=r['b'].rsplit('/',1)[0]],
            'new_pair_check_errors':pairs['errors'],'source_internal_overlaps':{},'placements':[],
            'physical_validation':False,'package_geometry_is_manufacturer_max_L_W_T':True}
    integration=json.loads((A.OUTPUT/'r15-integration.json').read_text())
    expected=[]
    for mpn,rec in sources().items():
        parts,_=source_parts(rec);qa=Q.collide([[('source',b,b.preciseBoundingBox) for _,b in parts]],True)
        report['source_internal_overlaps'][mpn]=qa
        count=sum(r['mpn']==mpn for r in integration['capacitors'])
        expected += [r['volume_mm3'] for r in qa['interferences']]*count
    actual=[r['volume_mm3'] for r in pairs['interferences'] if r['a'].rsplit('/',1)[0]==r['b'].rsplit('/',1)[0]]
    report['source_internal_overlaps_match']=len(expected)==len(actual) and all(abs(a-b)<.000001 for a,b in zip(sorted(expected),sorted(actual))) and all(not q['errors'] for q in report['source_internal_overlaps'].values())
    for row in integration['capacitors']:
        occ=next(o for o in A.ROOT.occurrences if o.component.name==PREFIX+row['reference'].replace(':','_'))
        bb=occ.preciseBoundingBox;ctr=T.center(bb);axis=row['normal_axis'];other=[i for i in range(3) if i!=axis]
        seat=bb.maxPoint.x*10 if axis==0 else bb.minPoint.z*10
        report['placements'].append({'reference':row['reference'],'planar_center_error_mm':max(abs(ctr[i]-row['seat_mm'][i]) for i in other),
                                     'seat_error_mm':abs(seat-row['seat_mm'][axis])})
    report['placements_pass']=len(report['placements'])==31 and all(max(r['planar_center_error_mm'],r['seat_error_mm'])<.00001 for r in report['placements'])
    report['source_instance_counts_pass']=len(new)==124 and len(integration['capacitors'])==31
    report['front_gaps_mm']=[o.preciseBoundingBox.minPoint.z*10-71 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')]
    report['visible_flap_count']=sum(1 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_'))
    report['nfc_exposure_mm']=[o.preciseBoundingBox.maxPoint.z*10-71 for o in A.ROOT.occurrences if o.isVisible and o.component.name.startswith('AD-MP-010_CARD_R05_LOW')]
    report['compact_invariants_pass']=report['visible_flap_count']==72 and len(report['front_gaps_mm'])==3 and all(abs(g-4)<.000001 for g in report['front_gaps_mm']) and len(report['nfc_exposure_mm'])==3 and all(abs(g-12)<.000001 for g in report['nfc_exposure_mm'])
    report['hall_retention_after_max_size_capacitors']=K.detail_checks(allrows)
    (A.OUTPUT/'r15-reopen-qa.json').write_text(json.dumps(report,indent=2))
    P.saveview('R15_review',core.ViewOrientations.FrontViewOrientation)


def publish():
    q=json.loads((A.OUTPUT/'r15-reopen-qa.json').read_text())
    keys=('placements_pass','source_instance_counts_pass','compact_invariants_pass','source_internal_overlaps_match')
    hall=q['hall_retention_after_max_size_capacitors']
    if not all(q[k] for k in keys) or q['new_to_rest']['interferences'] or q['new_to_rest']['errors'] or q['new_cross_component_interferences'] or q['new_pair_check_errors'] or not all(hall[k] for k in ('service_extraction_pass','screw_source_overlap_pass','removed_module_tool_access_pass','head_capture_pass')):
        raise RuntimeError('R15 geometry checks not passed')
    C.activate();doc=A.APP.activeDocument
    if sum(o.component.name.startswith(PREFIX) for o in A.ROOT.occurrences)!=31:raise RuntimeError('Unexpected active design')
    for project in A.APP.data.dataProjects:
        if project.name=='AgentDock':
            if not doc.saveAs(NAME,project.rootFolder,'R15: seven KEMET factory maximum-size models at 31 fitted positions, including three vertical Hall probes. Review assembly; remaining mechanical and harness work open.',''):raise RuntimeError('Save failed')
            break
    else:raise RuntimeError('AgentDock project missing')
    saved_check()


def saved_check():
    doc=A.APP.activeDocument
    if not doc.name.startswith(NAME):raise RuntimeError('Unexpected document')
    df=doc.dataFile;data={'document':doc.name,'saved':bool(df)}
    if df:data.update({'data_file_id':df.id,'version':df.versionNumber,'cloud_processing_complete':df.isComplete})
    (A.OUTPUT/'r15-active-document.json').write_text(json.dumps(data,indent=2))
