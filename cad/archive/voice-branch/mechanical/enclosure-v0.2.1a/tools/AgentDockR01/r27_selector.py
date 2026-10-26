"""Source-faithful selector study, kept separate from the reviewed assembly."""
import json
import importlib.util
from pathlib import Path
import adsk.core as core
import adsk.fusion as fusion


def run(api, mode):
    global A,C,R,P,M
    A=api; M=fusion.TemporaryBRepManager.get()
    for fn,key in [('r04_tall.py','R'),('r06_components.py','C'),('r07_interconnect.py','P')]:
        sp=importlib.util.spec_from_file_location('r27_'+key,Path(__file__).with_name(fn));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
        globals()[key]=m;m.A=A;m.M=M
    C.R=R;P.R=R;P.C=C
    if mode=='r27_source':source()
    elif mode=='r27_source_cycle':source_cycle()
    elif mode=='r27_source_save':source_save()
    elif mode=='r27_source_saved_check':source_saved_check()
    else:raise ValueError(mode)
    A.APP.userInterface.messageBox(mode+' completed.')


def source():
    A.APP.documents.add(core.DocumentTypes.FusionDesignDocumentType)
    C.activate(); A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    folder=A.CAD/'reference/joelg-push-push'
    A.REPORT=dict(revision='R27_source_study',author='3DPrintM.D. / @JoelG',license='CC BY-SA 4.0',url='https://www.printables.com/model/1484621-push-push-latch-cardioid-up-down-button',source_units='mm',geometry_scaled=False,integrated_into_agentdock=False,physical_validation=False,parts=[])
    for f in sorted(folder.glob('*.stl')):
        label=f.stem.replace('push-push-button-mechanism-','')
        _,c=A.component('SOURCE_JOELG_'+label,'UNMODIFIED_SOURCE_FACETED_CONVERSION')
        ml=c.meshBodies.add(str(f),fusion.MeshUnits.MillimeterMeshUnit)
        assert ml and ml.count==1
        inp=c.features.meshConvertFeatures.createInput([ml.item(0)])
        c.features.meshConvertFeatures.add(inp)
        row=dict(file=f.name,bodies=[])
        for b in c.bRepBodies:
            b.name=label
            b.appearance=A.COLORS['orange' if label=='latch-cam' else 'blue' if label=='button-housing' else 'gray']
            row['bodies'].append(dict(name=b.name,is_solid=b.isSolid,lumps=b.lumps.count,volume_mm3=b.volume*1000,bounds_mm=R.bounds(b.boundingBox)))
        A.REPORT['parts'].append(row);A.checkpoint('R27 source '+label)
    P.saveview('R27_source_iso',core.ViewOrientations.IsoTopRightViewOrientation)
    state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    for o,on in state:
        if o.component.name.endswith('spring'):o.isLightBulbOn=False
    P.saveview('R27_source_without_free_spring',core.ViewOrientations.RightViewOrientation)
    for o,on in state:o.isLightBulbOn=on
    ex=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=ex.execute(ex.createFusionArchiveExportOptions(str(folder/'JoelG_source_unscaled.f3d')))
    A.REPORT['step_export_ok']=ex.execute(ex.createSTEPExportOptions(str(folder/'JoelG_source_unscaled.step')))
    (folder/'fusion-import.json').write_text(json.dumps(A.REPORT,indent=2))


def source_cycle():
    import math
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.CAD/'reference/joelg-push-push/JoelG_source_unscaled.f3d')))
    C.activate();records=[(o.component.name.removeprefix('SOURCE_JOELG_'),M.copy(o.bRepBodies.item(0))) for o in A.ROOT.occurrences]
    A.APP.documents.add(core.DocumentTypes.FusionDesignDocumentType);C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    A.REPORT=dict(revision='R27_source_cycle',source='JoelG_source_unscaled.f3d',scope='Source-scale candidate positions only; no force or dynamics solution',spring_omitted='Free spring has no validated deformation model; original retained separately',source_scale=1,physical_validation=False,integrated_into_agentdock=False,states=[])
    states=[('REST_CANDIDATE',28.0,-1.95),('FIRST_PRESS_HELD',0.0,-3.3593669542596314),('LATCH_SEAT_CANDIDATE',4.75,.39),('SECOND_PRESS_HELD',0.0,6.7)]
    base_angle=-3.3593669542596314
    for i,(label,t,angle) in enumerate(states):
        rows=[]
        for name,body in records:
            if name=='spring':continue
            _,c=A.component('S'+str(i+1)+'_'+label+'_'+name,'UNSCALED_SOURCE_PRESCRIBED_POSE')
            b=M.copy(body)
            if name=='arm':
                mat=core.Matrix3D.create();mat.setToRotation(math.radians(base_angle-angle),core.Vector3D.create(1,0,0),A.point(0,-16.194145182,-86.46231448));assert M.transform(b,mat)
            mat=core.Matrix3D.create();mat.translation=core.Vector3D.create(0,i*5.5,t/10 if name=='latch-cam' else 0);assert M.transform(b,mat)
            out=C.writebody(c,name,b,'orange' if name=='latch-cam' else 'blue' if name=='button-housing' else 'gray');rows.append((name,out))
        pairs=[];errors=[]
        for j,(an,aa) in enumerate(rows):
            for bn,bb in rows[j+1:]:
                q=M.copy(aa)
                try:
                    if M.booleanOperation(q,M.copy(bb),fusion.BooleanTypes.IntersectionBooleanType) and q.volume*1000>.005:pairs.append(dict(a=an,b=bn,overlap_mm3=q.volume*1000))
                except RuntimeError as e:errors.append(dict(a=an,b=bn,error=str(e)))
        A.REPORT['states'].append(dict(label=label,cam_translation_z_mm=t,follower_angle_from_vertical_deg=angle,intersections=pairs,errors=errors,solid_count=len(rows)))
        A.checkpoint('R27 source state '+label)
    P.saveview('R27_source_cycle',core.ViewOrientations.RightViewOrientation)
    ex=A.DESIGN.exportManager;folder=A.CAD/'reference/joelg-push-push'
    A.REPORT['archive_export_ok']=ex.execute(ex.createFusionArchiveExportOptions(str(folder/'JoelG_source_cycle_study.f3d')))
    A.REPORT['step_export_ok']=ex.execute(ex.createSTEPExportOptions(str(folder/'JoelG_source_cycle_study.step')))
    (folder/'source-cycle-qa.json').write_text(json.dumps(A.REPORT,indent=2))


def source_save():
    folder=A.CAD/'reference/joelg-push-push'
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(folder/'JoelG_source_cycle_study.f3d')))
    C.activate();doc=A.APP.activeDocument
    result=dict(reopened=True,component_count=A.ROOT.occurrences.count,body_count=sum(o.bRepBodies.count for o in A.ROOT.occurrences),is_integrated_into_agentdock=False,physical_validation=False)
    assert result['component_count']==20 and result['body_count']==20
    for p in A.APP.data.dataProjects:
        if p.name=='AgentDock':
            result['cloud_save_requested']=doc.saveAs('AgentDock_R27_Selector_Source_Study',p.rootFolder,'Four prescribed source-scale latch states. Separate research model; R26 remains assembly baseline. No validated latch dynamics or spring deformation.','');break
    else:raise RuntimeError('AgentDock project missing')
    if doc.dataFile:result.update(data_file_id=doc.dataFile.id,version=doc.dataFile.versionNumber)
    (folder/'reopen-and-save.json').write_text(json.dumps(result,indent=2))
    for d in A.APP.documents:
        if d.name.startswith('AgentDock_R26_Magnet_Retention_Review') and d.dataFile and not d.isModified:
            d.activate();break


def source_saved_check():
    rows=[]
    for doc in A.APP.documents:
        if doc.name.startswith('AgentDock_R27_Selector_Source_Study'):
            df=doc.dataFile
            rows.append(dict(name=doc.name,is_modified=doc.isModified,saved=bool(df),data_file_id=df.id if df else None,version=df.versionNumber if df else None,processing_complete=df.isComplete if df else False))
    assert len(rows)==1
    (A.CAD/'reference/joelg-push-push/cloud-status.json').write_text(json.dumps(rows[0],indent=2))
