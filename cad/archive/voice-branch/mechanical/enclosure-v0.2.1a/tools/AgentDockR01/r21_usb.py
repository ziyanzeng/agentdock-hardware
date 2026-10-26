"""Inspect and heal the public USB4085 source separately from the product."""
import importlib.util
import json
import csv
import hashlib
from pathlib import Path
import adsk.core as core
import adsk.fusion as fusion

SOURCE='USB4085-GF-A_CADLAB_REFERENCE.STEP'
NAME='AgentDock_R21_USB_Source_Review'
PREFIX='AD-R21_USB_'


def run(api,mode):
    global A,M,C,R,Q,P,H
    A=api;M=fusion.TemporaryBRepManager.get()
    for fn,key in [('r04_tall.py','R'),('r05_compact.py','Q'),('r06_components.py','C'),('r07_interconnect.py','P'),('r18_retention.py','H')]:
        sp=importlib.util.spec_from_file_location('r21_'+key,Path(__file__).with_name(fn));mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod);globals()[key]=mod;mod.A=A;mod.M=M
    C.R=R;C.Q=Q;Q.R=R;P.C=C;P.R=R;P.Q=Q;H.C=C;H.R=R;C.activate()
    if mode=='r21_stitch':stitch(.001,'')
    elif mode=='r21_stitch_010':stitch(.01,'_010')
    elif mode=='r21_build_check':build();check()
    elif mode=='r21_check':check()
    elif mode=='r21_publish':publish()
    elif mode=='r21_saved_check':saved_check()
    elif mode=='r21_raw_check':raw_check();saved_check()
    else:raise ValueError(mode)
    A.APP.userInterface.messageBox(mode+' completed.')


def info(b):
    return {'name':b.name,'solid':b.isSolid,'faces':b.faces.count,'lumps':b.lumps.count,'area_mm2':b.area*100,'bounds_mm':R.bounds(b.preciseBoundingBox),'volume_mm3':b.volume*1000 if b.isSolid else None}


def stitch(tolerance,suffix):
    rows=H.cached_step(A.CAD/'vendor'/SOURCE)
    A.APP.documents.add(core.DocumentTypes.FusionDesignDocumentType);C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    report={'source':SOURCE,'classification':'public repository exact MPN candidate; project stitching; not factory CAD','tolerance_mm':tolerance,'components':[]}
    for cn in dict.fromkeys(r[0] for r in rows):
        _,c=A.component(cn,'CADLAB_REFERENCE_STITCH_CANDIDATE')
        for i,(n,bn,b) in enumerate(rows):
            if n==cn:C.writebody(c,'Source_'+str(i),M.copy(b),'gray')
        rec={'name':cn,'before':[info(b) for b in c.bRepBodies]};surfaces=core.ObjectCollection.create()
        for b in c.bRepBodies:
            if not b.isSolid:surfaces.add(b)
        if surfaces.count:
            try:
                inp=c.features.stitchFeatures.createInput(surfaces,core.ValueInput.createByString(str(tolerance)+' mm'))
                feature=c.features.stitchFeatures.add(inp)
                if feature:rec['feature_health']=int(feature.healthState);rec['feature_message']=feature.errorOrWarningMessage
                else:rec['feature_message']='Direct-design stitch returned no persistent feature; inspect resulting bodies.'
            except Exception as e:rec['error']=str(e)
        rec['after']=[info(b) for b in c.bRepBodies];report['components'].append(rec)
    report['all_visible_solid']=all(b.isSolid for o in A.ROOT.allOccurrences if o.isVisible for b in o.bRepBodies if b.isVisible)
    exp=A.DESIGN.exportManager
    report['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(A.OUTPUT/('USB4085_CADLAB_stitched_review'+suffix+'.f3d'))))
    report['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(A.OUTPUT/('USB4085_CADLAB_stitched_review'+suffix+'.step'))))
    P.saveview('R21_USB_stitch_candidate'+suffix,core.ViewOrientations.IsoTopRightViewOrientation)
    (A.OUTPUT/('r21-stitch-inspection'+suffix+'.json')).write_text(json.dumps(report,indent=2))


def source_rows():
    rows=H.cached_step(A.OUTPUT/'USB4085_CADLAB_stitched_review_010.step')
    selected=[r for r in rows if r[0].startswith(('USB4085-GF-A_PART2','Part27^USB4085-GF-A_1'))]
    assert len(selected)==17 and all(r[2].isSolid for r in selected)
    return selected


def pose():
    m=core.Matrix3D.create();m.setWithCoordinateSystem(A.point(9.74,40,11.6),core.Vector3D.create(0,-1,0),core.Vector3D.create(0,0,1),core.Vector3D.create(-1,0,0));return m


def pins():
    row=next(r for r in csv.DictReader((A.PACKAGE/'data/component-audit.csv').open(encoding='utf-8-sig')) if r['component_id']=='mainboard:J2')
    assert row['mpn']=='USB4085-GF-A'
    assert hashlib.sha256((A.PACKAGE.parents[1]/row['source_pcb']).read_bytes()).hexdigest()==row['source_sha256']
    assert (float(row['u_mm']),float(row['v_mm']),float(row['rotation_deg']))==(32.975,6.1,180)
    # Current native layout is180 degrees in board UV, then mapped into the assembly.
    return [(p['number'],14.1-float(p['at_local'][1]),42.975-float(p['at_local'][0])) for p in json.loads(row['pad_nets_and_drills']) if p['number']!='SH']


def build():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/'AgentDock_R20_Idler_Support.f3d')));C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    src=source_rows();targets=pins();A.REPORT={'revision':'R21','base':'R20','source_class':'public exact-MPN reference;16 pins integrated, stitched shell hidden for comparison; native shell and internals retained','hidden_native_parts':[],'parts':[],'electrical_CAD_changed':False,'BOM_changed':False,'whole_USB_factory_model':False,'physical_validation':False,'shell_replacement_accepted':False,'hidden_shell_reason':'Stitched source shell overlaps KiCad internals0.142426 mm3; first-pass evidence retained.'}
    native='AD-PCB-MAIN_R04_ACTUAL:1+USB_C_Receptacle_GCT_USB4085'
    for o in A.ROOT.allOccurrences:
        if not o.isVisible or not o.fullPathName.startswith(native):continue
        n=o.component.name;is_shell=n=='USB_C_Receptacle_GCT_USB4085';idx=int(n.rsplit('(',1)[1].rstrip(')')) if '(' in n else -1
        if idx>=18:o.isLightBulbOn=False;A.REPORT['hidden_native_parts'].append(o.fullPathName)
    assert len(A.REPORT['hidden_native_parts'])==16
    for i,(cn,bn,b) in enumerate(src):
        t=M.copy(b);M.transform(t,pose());bb=t.preciseBoundingBox;cx=(bb.minPoint.x+bb.maxPoint.x)*5;cy=(bb.minPoint.y+bb.maxPoint.y)*5
        shell=cn.startswith('USB4085-GF-A_PART2')
        pin=min(targets,key=lambda p:(p[1]-cx)**2+(p[2]-cy)**2) if not shell else None
        name='SHELL_REFERENCE' if shell else 'PIN_'+pin[0]
        occ,c=A.component(PREFIX+name,'HIDDEN_COMPARISON_NOT_ACCEPTED_FOR_ASSEMBLY' if shell else 'PUBLIC_CADLAB_PIN_UNMODIFIED')
        C.writebody(c,'Source_'+str(i),t,'gray' if shell else 'amber')
        if shell:occ.isLightBulbOn=False
        A.REPORT['parts'].append({'name':name,'component':c.name,'source_index':i,'source_component':cn,'bounds_mm':R.bounds(bb),'volume_mm3':t.volume*1000,'pin_target_mm':list(pin[1:]) if pin else None})
    capture();exp=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    A.REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
    (A.OUTPUT/'r21-integration.json').write_text(json.dumps(A.REPORT,indent=2))


def capture():
    R.views('R21',A.OUTPUT);state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    try:
        for o,on in state:o.isLightBulbOn=on and o.component.name.startswith(('AD-PCB-MAIN',PREFIX,'AD-EC-HEADER_mainboard','AD-EC-ALUM_'))
        P.saveview('R21_mainboard',core.ViewOrientations.IsoTopRightViewOrientation)
        for o,on in state:o.isLightBulbOn=o.component.name.startswith(PREFIX)
        P.saveview('R21_USB_source_solids',core.ViewOrientations.IsoTopRightViewOrientation)
    finally:
        for o,on in state:o.isLightBulbOn=on
    P.saveview('R21_review',core.ViewOrientations.FrontViewOrientation)


def clean(q):return not q['interferences'] and not q['errors']


def check():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))));C.activate()
    rows=Q.bodies();new=[r for r in rows if r[0].startswith(PREFIX)];rest=[r for r in rows if not r[0].startswith(PREFIX)];src=source_rows();targets=pins()
    out={'revision':'R21','archive_reopened':True,'new_body_count':len(new),'other_body_count':len(rest),'new_to_rest':Q.collide([new,rest]),'source_checks':[],'pin_checks':[],'physical_validation':False,'complete_USB_factory_source':False}
    shell_occ=next(o for o in A.ROOT.occurrences if o.component.name==PREFIX+'SHELL_REFERENCE')
    references=[(shell_occ.fullPathName,b,b.preciseBoundingBox) for b in shell_occ.bRepBodies]
    out['hidden_shell_reference_count']=len(references);out['shell_reference_hidden']=not shell_occ.isVisible;out['shell_replacement_accepted']=False
    for p,b,bb in new+references:
        i=int(b.name.split('_')[-1]);ref=M.copy(src[i][2]);M.transform(ref,pose());res=[]
        for t,u in [(b,ref),(ref,b)]:
            v=M.copy(t);ok=M.booleanOperation(v,M.copy(u),fusion.BooleanTypes.DifferenceBooleanType);res.append(v.volume*1000 if ok else None)
        out['source_checks'].append({'path':p,'residual_mm3':res,'pass':all(v is not None and abs(v)<.00001 for v in res)})
        if p.startswith(PREFIX+'PIN_'):
            label=p.split(':')[0][len(PREFIX+'PIN_'):];target=next(t for t in targets if t[0]==label);cx=(bb.minPoint.x+bb.maxPoint.x)*5;cy=(bb.minPoint.y+bb.maxPoint.y)*5
            slab=C.box_tool(0,0,10,120,80,1.6);v=M.copy(b);assert M.booleanOperation(v,slab,fusion.BooleanTypes.IntersectionBooleanType)
            assert M.booleanOperation(v,C.cylz(target[1],target[2],9.99,.2,1.62),fusion.BooleanTypes.DifferenceBooleanType)
            out['pin_checks'].append({'pin':label,'target_xy_mm':target[1:],'center_error_mm':max(abs(cx-target[1]),abs(cy-target[2])),'outside_drill_mm3':v.volume*1000,'pass':max(abs(cx-target[1]),abs(cy-target[2]))<.00001 and abs(v.volume*1000)<.00001})
    shell=references[0][1];bb=shell.preciseBoundingBox
    out['shell_dimensions']={'width_mm':(bb.maxPoint.y-bb.minPoint.y)*10,'overall_height_including_stakes_mm':(bb.maxPoint.z-bb.minPoint.z)*10,'height_above_PCB_mm':bb.maxPoint.z*10-11.6,'length_mm':(bb.maxPoint.x-bb.minPoint.x)*10,'front_x_mm':bb.minPoint.x*10,'stake_tip_z_mm':bb.minPoint.z*10,'drawing_nominal_width':8.94,'drawing_height':3.46,'drawing_length':9.17,'drawing_length_tolerance':.3}
    out['shell_dimensions_pass']=abs(out['shell_dimensions']['width_mm']-8.94)<.00001 and abs(out['shell_dimensions']['height_above_PCB_mm']-3.46)<.00001 and abs(out['shell_dimensions']['length_mm']-9.17)<=.3
    out['front_gaps_mm']=[o.preciseBoundingBox.minPoint.z*10-71 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')]
    out['visible_flap_count']=sum(o.isVisible and o.component.name.startswith('flap_24_') for o in A.ROOT.allOccurrences)
    out['compact_invariants_pass']=out['visible_flap_count']==72 and len(out['front_gaps_mm'])==3 and all(abs(v-4)<1e-6 for v in out['front_gaps_mm'])
    out['review_check_pass']=len(new)==16 and clean(out['new_to_rest']) and len(out['source_checks'])==17 and all(r['pass'] for r in out['source_checks']) and len(out['pin_checks'])==16 and all(r['pass'] for r in out['pin_checks']) and out['shell_dimensions_pass'] and out['compact_invariants_pass'] and out['shell_reference_hidden']
    (A.OUTPUT/'r21-reopen-qa.json').write_text(json.dumps(out,indent=2))


def publish():
    assert json.loads((A.OUTPUT/'r21-reopen-qa.json').read_text())['review_check_pass']
    C.activate();doc=A.APP.activeDocument
    for project in A.APP.data.dataProjects:
        if project.name=='AgentDock':assert doc.saveAs(NAME,project.rootFolder,'R21 review:16 USB source pins; native shell/internals retained; stitched shell hidden as comparison. Whole product unfinished.','');break
    else:raise RuntimeError('AgentDock project missing')
    saved_check()


def saved_check():
    doc=A.APP.activeDocument;assert doc.name.startswith(NAME);df=doc.dataFile;d={'document':doc.name,'saved':bool(df)}
    if df:d.update({'data_file_id':df.id,'version':df.versionNumber,'cloud_processing_complete':df.isComplete})
    (A.OUTPUT/'r21-active-document.json').write_text(json.dumps(d,indent=2))


def raw_check():
    C.activate();rows=[r for r in Q.bodies() if r[0].startswith(PREFIX+'PIN_')]
    original=[M.copy(b) for cn,bn,b in H.cached_step(A.CAD/'vendor'/SOURCE) if b.isSolid]
    assert len(original)==16
    for b in original:M.transform(b,pose())
    out={'revision':'R21','source':SOURCE,'checks':[]}
    def center(b):
        bb=b.preciseBoundingBox;return [(getattr(bb.minPoint,k)+getattr(bb.maxPoint,k))*5 for k in ('x','y','z')]
    for path,b,bb in rows:
        pt=center(b);ref=min(original,key=lambda t:sum((u-v)**2 for u,v in zip(center(t),pt)));res=[]
        for t,u in ((b,ref),(ref,b)):
            v=M.copy(t);ok=M.booleanOperation(v,M.copy(u),fusion.BooleanTypes.DifferenceBooleanType);res.append(v.volume*1000 if ok else None)
        out['checks'].append({'path':path,'residual_mm3':res,'pass':all(v is not None and abs(v)<.00001 for v in res)})
    out['pass']=len(rows)==16 and all(r['pass'] for r in out['checks'])
    (A.OUTPUT/'r21-original-pin-fidelity.json').write_text(json.dumps(out,indent=2))
    assert out['pass']
