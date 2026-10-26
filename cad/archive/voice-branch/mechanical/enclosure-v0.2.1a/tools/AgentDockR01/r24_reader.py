"""Correct the selected reader's documented provisional reserve."""
import importlib.util
import json
from pathlib import Path
import adsk.core as core
import adsk.fusion as fusion

NAME='AgentDock_R24_Reader_Envelope_Review'
PREFIX='AD-R24_RC522_'


def run(api,mode):
    global A,M,R,Q,C,P
    A=api;M=fusion.TemporaryBRepManager.get()
    for fn,key in [('r04_tall.py','R'),('r05_compact.py','Q'),('r06_components.py','C'),('r07_interconnect.py','P')]:
        spec=importlib.util.spec_from_file_location('r24_'+key,Path(__file__).with_name(fn));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
        globals()[key]=m;m.A=A;m.M=M
    C.R=R;C.Q=Q;Q.R=R;P.C=C;P.R=R;P.Q=Q
    C.activate()
    if mode=='r24_build_check':build();check()
    elif mode=='r24_check':check()
    elif mode=='r24_publish':publish()
    elif mode=='r24_saved_check':saved_check()
    else:raise ValueError(mode)
    A.APP.userInterface.messageBox(mode+' completed.')


def build():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/'AgentDock_R23_ST_Package_Review.f3d')));C.activate()
    A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    A.REPORT=dict(revision='R24',geometry_base='R23',source='docs/remote-sensors.md:92 (seller claim; not measurement)',
        source_mpn='HiLetgo B07VLDSYRW',source_dimensions_mm=[40,60],inherited_depth_reserve_mm=4,
        model_class='provisional envelope; exact module CAD not obtained',electrical_CAD_changed=False,BOM_changed=False,readers=[])
    for i,x in enumerate((60,180,300),1):
        old=next(o for o in A.ROOT.occurrences if o.component.name==f'AD-EC-020_RC522_{i}_EXACT_BOARD_TBD' and o.isVisible)
        oldbounds=R.bounds(old.preciseBoundingBox);old.isLightBulbOn=False
        _,c=A.component(PREFIX+str(i)+'_PROVISIONAL','SELLER_SIZE_ENVELOPE_NOT_MODULE_CAD')
        c.attributes.add('AgentDock','MPN','HiLetgo B07VLDSYRW')
        c.attributes.add('AgentDock','open_interfaces','Antenna position, RF spacing, holes, component thickness, plug, support, actual lot')
        b=C.writebody(c,'40x60_board_reserve_4mm_depth_UNMEASURED',C.box_tool(x-20,90,6,40,4,60),'green')
        A.REPORT['readers'].append(dict(slot=i,old_path=old.fullPathName,old_bounds_mm=oldbounds,new_bounds_mm=R.bounds(b.preciseBoundingBox),lid_inner_nominal_clearance_mm=2,base_floor_nominal_clearance_mm=3))
    capture()
    ex=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=ex.execute(ex.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    A.REPORT['step_export_ok']=ex.execute(ex.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
    (A.OUTPUT/'r24-integration.json').write_text(json.dumps(A.REPORT,indent=2))


def capture():
    R.views('R24',A.OUTPUT)
    state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    try:
        for o,on in state:
            o.isLightBulbOn=on and (o.component.name.startswith(PREFIX) or o.component.name.startswith('AD-R22_GUIDE') or o.component.name.startswith('AD-MP-010_CARD_R05') or o.component.name.startswith('AD-MP-011'))
        P.saveview('R24_card_reader',core.ViewOrientations.IsoTopRightViewOrientation)
        P.saveview('R24_reader_side',core.ViewOrientations.RightViewOrientation)
    finally:
        for o,on in state:o.isLightBulbOn=on
    P.saveview('R24_review',core.ViewOrientations.FrontViewOrientation)


def check():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))));C.activate()
    rows=Q.bodies();new=[r for r in rows if r[0].startswith(PREFIX)];rest=[r for r in rows if not r[0].startswith(PREFIX)]
    d=dict(revision='R24',archive_reopened=True,new_body_count=len(new),other_body_count=len(rest),new_to_rest=Q.collide([new,rest]),new_pairs=Q.collide([new],True),physical_validation=False,
        scope='Three seller-size reserves against current visible geometry; not received module fit, plug envelope, mounting or RF acceptance',reader_bounds=[])
    for path,b,bb in new:
        v=R.bounds(bb);dims=[v['max'][i]-v['min'][i] for i in range(3)];d['reader_bounds'].append(dict(path=path,bounds_mm=v,dimensions_mm=dims,pass_dimensions=max(abs(a-b) for a,b in zip(dims,[40,4,60]))<1e-6))
    d['front_gaps_mm']=[o.preciseBoundingBox.minPoint.z*10-71 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')]
    d['visible_flap_count']=sum(1 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_'))
    d['nfc_exposure_mm']=[o.preciseBoundingBox.maxPoint.z*10-71 for o in A.ROOT.occurrences if o.isVisible and o.component.name.startswith('AD-MP-010_CARD_R05_LOW')]
    d['compact_pass']=d['visible_flap_count']==72 and len(d['front_gaps_mm'])==3 and all(abs(g-4)<1e-6 for g in d['front_gaps_mm']) and len(d['nfc_exposure_mm'])==3 and all(abs(g-12)<1e-6 for g in d['nfc_exposure_mm'])
    d['scoped_geometry_pass']=len(new)==3 and all(r['pass_dimensions'] for r in d['reader_bounds']) and d['compact_pass'] and not d['new_to_rest']['interferences'] and not d['new_to_rest']['errors'] and not d['new_pairs']['interferences'] and not d['new_pairs']['errors']
    (A.OUTPUT/'r24-reopen-qa.json').write_text(json.dumps(d,indent=2))
    P.saveview('R24_review',core.ViewOrientations.FrontViewOrientation)


def publish():
    d=json.loads((A.OUTPUT/'r24-reopen-qa.json').read_text());assert d['scoped_geometry_pass']
    C.activate();A.colors();capture();doc=A.APP.activeDocument
    assert sum(o.component.name.startswith(PREFIX) for o in A.ROOT.occurrences)==3
    for project in A.APP.data.dataProjects:
        if project.name=='AgentDock':
            assert doc.saveAs(NAME,project.rootFolder,'R24 corrects reader reserve to seller claimed40x60 mm. Exact module, connector, mounting and RF remain open.','');break
    else:raise RuntimeError('AgentDock project missing')
    saved_check()


def saved_check():
    C.activate();doc=A.APP.activeDocument
    info=dict(document=doc.name,saved=bool(doc.dataFile),is_modified=doc.isModified)
    if doc.dataFile:info.update(data_file_id=doc.dataFile.id,version=doc.dataFile.versionNumber,processing_complete=doc.dataFile.isComplete)
    (A.OUTPUT/'r24-active-document.json').write_text(json.dumps(info,indent=2))
