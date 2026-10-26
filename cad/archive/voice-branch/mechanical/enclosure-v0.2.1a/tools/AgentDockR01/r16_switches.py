"""Seat the E-Switch variant-group source against native through-hole footprints."""
import csv
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import adsk.core as core
import adsk.fusion as fusion

NAME = 'AgentDock_R16_Tactile_Switches'
PREFIX = 'AD-EC-ESWITCH_'


def run(api, mode):
    global A, M, R, Q, C, P, E, T
    A=api; M=fusion.TemporaryBRepManager.get()
    for filename,key in [('r04_tall.py','R'),('r05_compact.py','Q'),
                         ('r06_components.py','C'),('r07_interconnect.py','P'),
                         ('r08_vendor_parts.py','E'),('r10_resistors.py','T')]:
        spec=importlib.util.spec_from_file_location('r16_'+key,Path(__file__).with_name(filename))
        mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
        globals()[key]=mod;mod.A=A;mod.M=M
    C.R=R;C.Q=Q;Q.R=R;P.C=C;P.R=R;P.Q=Q;C.activate()
    if mode=='r16_inspect': inspect()
    elif mode=='r16_build_check': build();check()
    elif mode=='r16_check': check()
    elif mode=='r16_review_check': check();diagnostic()
    elif mode=='r16_diagnostic': diagnostic()
    elif mode=='r16_publish': publish()
    elif mode=='r16_saved_check': saved_check()
    A.APP.userInterface.messageBox(mode+' completed.')


def inputs():
    src=json.loads((A.CAD/'evidence/r16-switch-download.json').read_text())
    for rec in [src]+src['drawings']:
        assert hashlib.sha256((A.CAD/rec['file']).read_bytes()).hexdigest()==rec['sha256']
    rows=[r for r in csv.DictReader((A.PACKAGE/'data/component-audit.csv').open(encoding='utf-8-sig'))
          if r['assembly']=='fitted' and r['mpn']==src['bom_mpn']]
    assert {r['component_id'] for r in rows}=={'voice-a:SW4','voice-a:SW5'}
    for row in rows:
        assert hashlib.sha256((A.PACKAGE.parents[1]/row['source_pcb']).read_bytes()).hexdigest()==row['source_sha256']
    return src,rows


def source():
    src,_=inputs();parts=C.step_records(A.CAD/src['file'])
    assert len(parts)==1 and parts[0][2].isSolid
    b=parts[0][2];bb=R.bounds(b.preciseBoundingBox)
    assert abs(bb['max'][2]-3.21)<.00001 and abs(bb['min'][2]+5.34)<.00001
    support=[]
    for face in b.faces:
        geom=face.geometry
        if geom.surfaceType==core.SurfaceTypes.PlaneSurfaceType and abs(geom.normal.z)>.99999:
            fb=face.boundingBox
            if abs(fb.minPoint.z*10+1.79)<.00001 and abs(fb.maxPoint.z*10+1.79)<.00001:
                support.append({'bounds_mm':R.bounds(fb),'area_mm2':face.area*100})
    assert len(support)==2
    q=M.copy(b);R.move(q,[3.25,-2.25,1.79])
    return q,{'raw_bounds_mm':bb,'raw_volume_mm3':b.volume*1000,
              'raw_support_faces':support,'normalized_bounds_mm':R.bounds(q.preciseBoundingBox),
              'normalization_translation_mm':[3.25,-2.25,1.79],
              'source_classification':'Manufacturer-provided TL1105AF variant-group fused solid',
              'installed_height_mm':5.0,'source_housing_height_mm':3.50,
              'drawing_housing_height_mm':3.60,'source_tail_length_mm':3.55,
              'drawing_tail_length_mm':3.50,'drawing_general_XX_tolerance_mm':.25,
              'drawing_travel_mm':{'nominal':.25,'tolerance':.1}}


def target(row):
    mat,parent,xyz,az=T.pose(row)
    center=A.point(3.25,-2.25,0);center.transformBy(mat)
    return mat,parent,xyz,[center.x*10,center.y*10,center.z*10]


def old_switch(row):
    _,parent,_,xyz=target(row)
    matches=[o for o in A.ROOT.allOccurrences if o.isVisible and o.fullPathName.startswith(parent+'+')
             and o.component.name.lower().startswith('sw_push_6mm_h5mm')
             and max(abs(T.center(o.preciseBoundingBox)[i]-xyz[i]) for i in (0,1))<.11]
    if len(matches)!=1:raise RuntimeError('Ambiguous native switch '+row['component_id'])
    return matches[0]


def inspect():
    _,rows=inputs();body,info=source()
    info['native']=[{'path':o.fullPathName,'bounds_mm':R.bounds(o.preciseBoundingBox)}
                    for o in A.ROOT.allOccurrences if o.isVisible and o.fullPathName.startswith('AD-PCB-VOICE')
                    and ('SW_' in o.component.name or 'SWITCH' in o.component.name.upper())]
    (A.OUTPUT/'r16-inspection.json').write_text(json.dumps(info,indent=2))


def build():
    src,rows=inputs()
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/'AgentDock_R15_KEMET_Capacitors.f3d')))
    C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    body,info=source()
    A.REPORT={'revision':'R16','geometry_base':'R15','switches':[],'source':info,
              'hidden_native_parts':[],'electrical_CAD_changed':False,'BOM_changed':False,
              'actuator_motion_verified':False,'status':'building'}
    for row in rows:
        mat,_,seat,center=target(row);old=old_switch(row);oldbox=R.bounds(old.preciseBoundingBox)
        E.hide([old.fullPathName]);_,c=A.component(PREFIX+row['component_id'].replace(':','_'),'MANUFACTURER_VARIANT_GROUP_STATIC')
        for key,val in [('MPN',row['mpn']),('PCB_reference',row['component_id']),
                        ('source_file',src['file']),('source_class',info['source_classification']),
                        ('limitations','Fused solid; static nominal fit only. External actuator transmission remains open.')]:
            c.attributes.add('AgentDock',key,val)
        q=M.copy(body);assert M.transform(q,mat)
        out=C.writebody(c,'TL1105AF_SUPPLIER_UNMODIFIED',q,'gray')
        pads=[]
        for pad in json.loads(row['pad_nets_and_drills']):
            x,y=map(float,pad['at_local']);pt=A.point(x,-y,0);pt.transformBy(mat)
            pads.append({'number':pad['number'],'net':pad['net'],
                         'center_mm':[pt.x*10,pt.y*10,pt.z*10],
                         'diameter_mm':float(pad['drill'][0])})
        A.REPORT['switches'].append({'reference':row['component_id'],'MPN':row['mpn'],
             'body_center_at_seat_mm':center,'footprint_origin_mm':seat,
             'old_path':old.fullPathName,'old_bounds_mm':oldbox,
             'new_bounds_mm':R.bounds(out.preciseBoundingBox),'source_volume_mm3':body.volume*1000,
             'native_pads':pads})
    capture();exp=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    A.REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
    A.REPORT['status']='exported_pending_reopen_check'
    (A.OUTPUT/'r16-integration.json').write_text(json.dumps(A.REPORT,indent=2))


def capture():
    R.views('R16',A.OUTPUT)
    state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    try:
        prefixes=('AD-PCB-VOICE','AD-EC-RES_voice','AD-EC-HEADER_voice','AD-EC-FFC_VOICE',
                  'AD-EC-TI_voice','AD-EC-TI14_voice','AD-EC-KEMET_voice',PREFIX)
        for o,_ in state:o.isLightBulbOn=o.component.name.startswith(prefixes)
        P.saveview('R16_voice_detail',core.ViewOrientations.IsoTopRightViewOrientation)
        P.saveview('R16_voice_top',core.ViewOrientations.TopViewOrientation)
    finally:
        for o,on in state:o.isLightBulbOn=on
    P.saveview('R16_review',core.ViewOrientations.FrontViewOrientation)


def check():
    inputs()
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))));C.activate()
    rows=Q.bodies();new=[r for r in rows if r[0].startswith(PREFIX)];rest=[r for r in rows if not r[0].startswith(PREFIX)]
    report={'revision':'R16','new_body_count':len(new),'other_body_count':len(rest),
            'new_to_rest':Q.collide([new,rest]),'new_internal':Q.collide([new],True),
            'placements':[],'through_holes':[],'physical_validation':False,
            'full_board_thickness_checked_mm':1.6,'actuator_motion_verified':False}
    integration=json.loads((A.OUTPUT/'r16-integration.json').read_text())
    for row in integration['switches']:
        o=next(o for o in A.ROOT.occurrences if o.component.name==PREFIX+row['reference'].replace(':','_'))
        assert o.bRepBodies.count==1
        b=o.bRepBodies.item(0);bb=R.bounds(b.preciseBoundingBox);center=T.center(b.preciseBoundingBox)
        xyz=row['body_center_at_seat_mm']
        report['placements'].append({'reference':row['reference'],
             'center_error_xy_mm':max(abs(center[i]-xyz[i]) for i in (0,1)),
             'height_error_mm':abs(bb['max'][2]-xyz[2]-5),
             'source_volume_error_mm3':abs(b.volume*1000-row['source_volume_mm3']),
             'tail_below_board_mm':xyz[2]-1.6-bb['min'][2]})
        for pad in row['native_pads']:
            x,y,z=pad['center_mm'];q=M.copy(b)
            if not M.booleanOperation(q,C.box_tool(x-.8,y-.8,z-1.6,1.6,1.6,1.6),fusion.BooleanTypes.IntersectionBooleanType) or q.volume<=0:
                raise RuntimeError('No through-hole lead material')
            section=R.bounds(q.preciseBoundingBox)
            worst_radius=max(math.hypot(xx-x,yy-y) for xx in (section['min'][0],section['max'][0]) for yy in (section['min'][1],section['max'][1]))
            before=q.volume*1000
            assert M.booleanOperation(q,C.cylz(x,y,z-1.601,pad['diameter_mm']/2,1.602),fusion.BooleanTypes.DifferenceBooleanType)
            outside=q.volume*1000
            report['through_holes'].append({'reference':row['reference'],**pad,
                'lead_slab_bounds_mm':section,'lead_slab_volume_mm3':before,
                'lead_volume_outside_hole_mm3':outside,
                'conservative_bbox_radial_clearance_mm':pad['diameter_mm']/2-worst_radius})
    report['placements_pass']=len(report['placements'])==2 and all(max(r['center_error_xy_mm'],r['height_error_mm'],r['source_volume_error_mm3'])<.00001 for r in report['placements'])
    report['through_holes_pass']=len(report['through_holes'])==8 and all(r['lead_volume_outside_hole_mm3']<.000001 for r in report['through_holes'])
    report['known_interface_issue']='AD-ICD-SW-001'
    report['fit_qualified']=False
    report['contact_interpretation']='Unmodified supplier free-state formed leads intersect the lower PCB/hole walls. Elastic insertion or a source-shape discrepancy is unverified; this is not a confirmed physical defect or an accepted interference.'
    report['unclassified_interferences']=[]
    for hit in report['new_to_rest']['interferences']:
        matching=next((r for r in integration['switches'] if hit['a'].startswith(PREFIX+r['reference'].replace(':','_')+':')),None)
        located=False
        if matching and hit['b'].startswith('AD-PCB-VOICE_R04_ACTUAL:1+voice-a_'):
            bb=hit['bounds_mm'];z=matching['body_center_at_seat_mm'][2]
            # PCB and plated copper share the same known lower through-hole conflict.
            xy=matching['body_center_at_seat_mm']
            located=(z-1.641<=bb['min'][2] and bb['max'][2]<=z-1.10 and
                     xy[0]-4.01<=bb['min'][0] and bb['max'][0]<=xy[0]+4.01 and
                     xy[1]-2.61<=bb['min'][1] and bb['max'][1]<=xy[1]+2.61)
        if not located:report['unclassified_interferences'].append(hit)
    report['review_export_check_pass']=not report['unclassified_interferences'] and not report['new_to_rest']['errors'] and len(report['new_to_rest']['interferences'])==18
    report['source_counts_pass']=len(new)==2
    report['front_gaps_mm']=[o.preciseBoundingBox.minPoint.z*10-71 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')]
    report['visible_flap_count']=sum(o.isVisible and o.component.name.startswith('flap_24_') for o in A.ROOT.allOccurrences)
    report['nfc_exposure_mm']=[o.preciseBoundingBox.maxPoint.z*10-71 for o in A.ROOT.occurrences if o.isVisible and o.component.name.startswith('AD-MP-010_CARD_R05_LOW')]
    report['compact_invariants_pass']=report['visible_flap_count']==72 and len(report['front_gaps_mm'])==3 and all(abs(v-4)<.000001 for v in report['front_gaps_mm']) and len(report['nfc_exposure_mm'])==3 and all(abs(v-12)<.000001 for v in report['nfc_exposure_mm'])
    (A.OUTPUT/'r16-reopen-qa.json').write_text(json.dumps(report,indent=2))
    P.saveview('R16_review',core.ViewOrientations.FrontViewOrientation)


def diagnostic():
    original=A.APP.activeDocument
    selected=[]
    for path,b,bb in Q.bodies():
        if path.startswith(PREFIX+'voice-a_SW4') or path.startswith('AD-PCB-VOICE_R04_ACTUAL:1+voice-a_'):
            if bb.maxPoint.x*10<179 or bb.minPoint.x*10>190 or bb.maxPoint.y*10<52.6 or bb.minPoint.y*10>53:
                continue
            q=M.copy(b)
            if M.booleanOperation(q,C.box_tool(179,52.6,9,11,.4,11),fusion.BooleanTypes.IntersectionBooleanType) and q.volume>1e-12:
                selected.append((path,b.name,q))
    A.APP.documents.add(core.DocumentTypes.FusionDesignDocumentType);C.activate()
    A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    for i,(path,name,b) in enumerate(selected):
        _,c=A.component('SECTION_'+str(i),'DIAGNOSTIC_CUT_COPY_NOT_PRODUCT')
        C.writebody(c,name,b,'orange' if path.startswith(PREFIX) else 'green' if 'voice-a_PCB:' in path else 'gray')
    P.saveview('R16_SW4_hole_section',core.ViewOrientations.FrontViewOrientation)
    A.APP.activeDocument.close(False);original.activate();C.activate()


def publish():
    q=json.loads((A.OUTPUT/'r16-reopen-qa.json').read_text())
    if not all(q[k] for k in ('placements_pass','source_counts_pass','compact_invariants_pass','review_export_check_pass')) or q['new_internal']['interferences'] or q['new_internal']['errors']:
        raise RuntimeError('R16 review export checks not passed')
    C.activate();doc=A.APP.activeDocument
    assert sum(o.component.name.startswith(PREFIX) for o in A.ROOT.occurrences)==2
    for project in A.APP.data.dataProjects:
        if project.name=='AgentDock':
            assert doc.saveAs(NAME,project.rootFolder,'R16 REVIEW: unmodified TL1105AF group sources at SW4/SW5. AD-ICD-SW-001 OPEN: free-state leads intersect lower PCB holes; fit not qualified. Full mechanism, actuator transmission and harness work remain open.','')
            break
    else:raise RuntimeError('AgentDock project missing')
    saved_check()


def saved_check():
    doc=A.APP.activeDocument
    assert doc.name.startswith(NAME)
    df=doc.dataFile;data={'document':doc.name,'saved':bool(df)}
    if df:data.update({'data_file_id':df.id,'version':df.versionNumber,'cloud_processing_complete':df.isComplete})
    (A.OUTPUT/'r16-active-document.json').write_text(json.dumps(data,indent=2))
