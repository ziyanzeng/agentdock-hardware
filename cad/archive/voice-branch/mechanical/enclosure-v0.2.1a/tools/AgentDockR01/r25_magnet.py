"""Import the selected manufacturer's nominal diametric-magnet CAD."""
import importlib.util
import json
import hashlib
from pathlib import Path
import adsk.core as core
import adsk.fusion as fusion

NAME='AgentDock_R25_Magnet_Source_Review'
PREFIX='AD-R25_9098_S'


def run(api,mode):
    global A,M,R,Q,C,P,H
    A=api;M=fusion.TemporaryBRepManager.get()
    for fn,key in [('r04_tall.py','R'),('r05_compact.py','Q'),('r06_components.py','C'),('r07_interconnect.py','P'),('r18_retention.py','H')]:
        spec=importlib.util.spec_from_file_location('r25_'+key,Path(__file__).with_name(fn));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
        globals()[key]=m;m.A=A;m.M=M
    C.R=R;C.Q=Q;Q.R=R;P.C=C;P.R=R;P.Q=Q;H.C=C;H.R=R
    C.activate()
    if mode=='r25_inspect':inspect()
    elif mode=='r25_build_check':build();check()
    elif mode=='r25_check':check()
    elif mode=='r25_publish':publish()
    elif mode=='r25_saved_check':saved_check()
    else:raise ValueError(mode)
    A.APP.userInterface.messageBox(mode+' completed.')


def source():
    d=json.loads((A.CAD/'evidence/r25-magnet-source.json').read_text())
    f=next(r for r in d['files'] if r['file'].endswith('.step'));p=A.CAD/f['file']
    assert hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256']
    rows=H.cached_step(p)
    return d,rows


def inspect():
    d,rows=source();out=dict(source=d,source_bodies=[dict(name=n,solid=b.isSolid,bounds_mm=R.bounds(b.preciseBoundingBox),volume_mm3=b.volume*1000) for _,n,b in rows],native=[])
    for o in A.ROOT.allOccurrences:
        if o.isVisible and (o.component.name.startswith(('AD-EC-9098','AD-MP-023','AD-R19_INDEX_HUB','AD-EC-HALL12'))):
            out['native'].append(dict(path=o.fullPathName,bounds_mm=R.bounds(o.preciseBoundingBox),bodies=[dict(name=b.name,bounds_mm=R.bounds(b.preciseBoundingBox),volume_mm3=b.volume*1000) for b in o.bRepBodies]))
    (A.OUTPUT/'r25-inspection.json').write_text(json.dumps(out,indent=2))


def build():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/'AgentDock_R24_Reader_Envelope_Review.f3d')));C.activate()
    A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors();d,rows=source()
    assert len(rows)==1 and rows[0][2].isSolid
    original=rows[0][2];sb=R.bounds(original.preciseBoundingBox)
    assert max(abs(sb['max'][i]-sb['min'][i]-v) for i,v in enumerate((3,3,2.5)))<1e-6
    A.REPORT=dict(revision='R25',geometry_base='R24',source=d,placements=[],electrical_CAD_changed=False,BOM_changed=False,
       magnetization='diametric; inherited intended S pole toward +X Hall face at home; geometry has no encoded magnetic field',
       physical_validation=False,retainer_qualified=False,grade_conflict='manufacturer N35; DigiKey N35SH; unresolved')
    for slot in (1,2,3):
        old=next(o for o in A.ROOT.allOccurrences if o.isVisible and o.fullPathName.startswith('AD-MA-105_COMPACT_FLIP_SLOT'+str(slot)+':') and o.component.name.startswith('AD-EC-9098'))
        ob=R.bounds(old.preciseBoundingBox)
        shift=[(ob['min'][i]+ob['max'][i]-sb['min'][i]-sb['max'][i])/2 for i in range(3)]
        t=M.copy(original);R.move(t,shift)
        oldbody=old.bRepBodies.item(0);diff=[]
        for x,y in ((t,oldbody),(oldbody,t)):
            z=M.copy(x);assert M.booleanOperation(z,M.copy(y),fusion.BooleanTypes.DifferenceBooleanType);diff.append(abs(z.volume)*1000)
        assert max(diff)<1e-6,'Source cylinder is not coincident with prior geometry'
        old.isLightBulbOn=False;_,c=A.component(PREFIX+str(slot),'MANUFACTURER_GENERATED_NOMINAL_CAD')
        c.attributes.add('AgentDock','MPN','Radial Magnets 9098')
        c.attributes.add('AgentDock','pole_requirement','Diametric; set S pole toward +X at home. Round geometry does not key pole direction; fixing process unqualified.')
        C.writebody(c,'9098_original_nominal_source',t,'gray')
        A.REPORT['placements'].append(dict(slot=slot,source_translation_mm=shift,old_path=old.fullPathName,bounds_mm=R.bounds(t.preciseBoundingBox),prior_geometry_difference_mm3=diff))
    capture();ex=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=ex.execute(ex.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    A.REPORT['step_export_ok']=ex.execute(ex.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
    (A.OUTPUT/'r25-integration.json').write_text(json.dumps(A.REPORT,indent=2))


def capture():
    R.views('R25',A.OUTPUT)
    state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    try:
        for o,on in state:o.isLightBulbOn=on and (o.component.name in (PREFIX+'1','AD-R19_INDEX_HUB_S1','AD-EC-HALL_TI_FORMED_SLOT1'))
        P.saveview('R25_magnet_index_hub',core.ViewOrientations.IsoTopRightViewOrientation)
    finally:
        for o,on in state:o.isLightBulbOn=on
    P.saveview('R25_review',core.ViewOrientations.FrontViewOrientation)


def check():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))));C.activate()
    rows=Q.bodies();new=[r for r in rows if r[0].startswith(PREFIX)];rest=[r for r in rows if not r[0].startswith(PREFIX)]
    d=dict(revision='R25',archive_reopened=True,new_body_count=len(new),other_body_count=len(rest),new_to_rest=Q.collide([new,rest]),physical_validation=False,magnetic_validation=False,retainer_qualified=False,source_fidelity=[],hall_gap_mm=[],
      scope='Nominal source identity and inherited seating/gap, not magnetic threshold or pole retention validation')
    _,src=source();original=src[0][2];integration=json.loads((A.OUTPUT/'r25-integration.json').read_text())
    for p in integration['placements']:
        o=next(o for o in A.ROOT.occurrences if o.component.name==PREFIX+str(p['slot']));b=o.bRepBodies.item(0)
        ref=M.copy(original);R.move(ref,p['source_translation_mm']);diff=[]
        for x,y in ((ref,b),(b,ref)):
            z=M.copy(x);assert M.booleanOperation(z,M.copy(y),fusion.BooleanTypes.DifferenceBooleanType);diff.append(abs(z.volume)*1000)
        d['source_fidelity'].append(dict(slot=p['slot'],residual_mm3=diff))
        hallocc=next(o for o in A.ROOT.occurrences if o.component.name=='AD-EC-HALL_TI_FORMED_SLOT'+str(p['slot']))
        hallbody=next(h for h in hallocc.bRepBodies if h.name=='TI_LPG0003A_PACKAGE_UNMODIFIED')
        d['hall_gap_mm'].append(A.APP.measureManager.measureMinimumDistance(b,hallbody).value*10)
    d['source_fidelity_pass']=len(d['source_fidelity'])==3 and all(max(v['residual_mm3'])<1e-6 for v in d['source_fidelity'])
    d['scoped_geometry_pass']=len(new)==3 and d['source_fidelity_pass'] and len(d['hall_gap_mm'])==3 and all(abs(g-1.7)<1e-6 for g in d['hall_gap_mm']) and not d['new_to_rest']['interferences'] and not d['new_to_rest']['errors']
    (A.OUTPUT/'r25-reopen-qa.json').write_text(json.dumps(d,indent=2))
    P.saveview('R25_review',core.ViewOrientations.FrontViewOrientation)


def publish():
    d=json.loads((A.OUTPUT/'r25-reopen-qa.json').read_text());assert d['scoped_geometry_pass']
    C.activate();A.colors();capture();doc=A.APP.activeDocument
    for project in A.APP.data.dataProjects:
        if project.name=='AgentDock':
            assert doc.saveAs(NAME,project.rootFolder,'R25 manufacturer-generated nominal9098 CAD. Pole fixing, grade discrepancy and magnetic tests remain open.','');break
    else:raise RuntimeError('AgentDock project missing')
    saved_check()


def saved_check():
    C.activate();doc=A.APP.activeDocument;d=dict(document=doc.name,saved=bool(doc.dataFile),is_modified=doc.isModified)
    if doc.dataFile:d.update(data_file_id=doc.dataFile.id,version=doc.dataFile.versionNumber,processing_complete=doc.dataFile.isComplete)
    (A.OUTPUT/'r25-active-document.json').write_text(json.dumps(d,indent=2))
