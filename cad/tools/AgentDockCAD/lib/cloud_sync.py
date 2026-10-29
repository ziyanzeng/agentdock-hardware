"""Pair immutable local CAD revisions with private Fusion review documents."""
from datetime import datetime, timezone
from pathlib import Path
import json
import hashlib
import time
import traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion


def put(path, value):
    path.write_text(json.dumps(value,indent=2)+'\n')


def close_launcher(app, require_empty=True):
    if app.documents.count == 1:
        doc=app.documents.item(0)
        d=fusion.Design.cast(doc.products.itemByProductType('DesignProductType'))
        if d and not doc.isSaved and not doc.isModified and not d.rootComponent.occurrences.count and not d.rootComponent.bRepBodies.count and not d.rootComponent.sketches.count:
            assert doc.close(False)
    if require_empty:
        assert app.documents.count == 0, 'Save and close working designs before this operation'


def sync(ns, status):
    app=ns['A'].APP;cad=ns['CAD'];registry=cad/'registry'
    close_launcher(app,require_empty=False)
    plan=json.loads((registry/'cloud-sync-plan.json').read_text())
    assert len({(r['folder'],Path(r['path']).stem) for r in plan['files']})==len(plan['files']), 'Duplicate destination names; preserve source distinctions in separate folders'
    project=next(p for p in app.data.dataProjects if p.name==plan['project'])
    root=project.rootFolder.dataFolders.itemByName(plan['root_folder'])
    if not root:root=project.rootFolder.dataFolders.add(plan['root_folder'])
    destination=registry/'fusion-cloud-map.json'
    mapping=json.loads(destination.read_text()) if destination.exists() else {'project':project.name,'project_id':project.id,'root_folder':root.name,'root_folder_id':root.id,'files':{}}
    folders={'':root}
    def folder(path):
        parent=root;prefix=''
        for name in path.split('/'):
            prefix=prefix+'/'+name
            if prefix not in folders:
                found=parent.dataFolders.itemByName(name)
                folders[prefix]=found if found else parent.dataFolders.add(name)
            parent=folders[prefix]
        return parent
    for index,entry in enumerate(plan['files']):
        key=entry['path'];src=cad/key
        assert hashlib.sha256(src.read_bytes()).hexdigest()==entry['sha256'], 'Local file changed: '+key
        record=mapping['files'].get(key)
        if record:
            assert record['sha256']==entry['sha256'], 'Create a new named revision instead of overwriting: '+key
            if record.get('file_id'):
                datafile=app.data.findFileById(record['file_id'])
                assert datafile and datafile.latestVersion.versionNumber==record['version'], 'Cloud revision changed: '+key
                record['is_complete']=datafile.isComplete
                if record['is_complete']:
                    record['state']='complete';put(destination,mapping)
                    continue
            else:
                raise RuntimeError('Unresolved prior upload; inspect cloud before retry: '+key)
        dest=folder(entry['folder'])
        if not record:
            assert not any(f.name in (src.stem,src.name) for f in dest.dataFiles), 'Unmapped duplicate name in target folder: '+key
            record=dict(entry,state='uploading',folder_id=dest.id,started_utc=datetime.now(timezone.utc).isoformat())
            mapping['files'][key]=record;put(destination,mapping)
            future=dest.uploadFile(str(src));assert future
            started=time.monotonic()
            while future.uploadState==core.UploadStates.UploadProcessing:
                put(status,{'operation':'r29_cloud_sync','state':'uploading','index':index+1,'total':len(plan['files']),'file':key,'elapsed_seconds':round(time.monotonic()-started)})
                adsk.doEvents();time.sleep(.2)
                if time.monotonic()-started>240:raise TimeoutError('Upload still pending; record retained: '+key)
            assert future.uploadState==core.UploadStates.UploadFinished, 'Cloud upload failed: '+key
            datafile=future.dataFile;assert datafile
            record.update(file_id=datafile.id,version=datafile.versionNumber,version_id=datafile.versionId,url=datafile.fusionWebURL,state='processing')
            put(destination,mapping)
        started=time.monotonic()
        while not datafile.isComplete:
            put(status,{'operation':'r29_cloud_sync','state':'processing','index':index+1,'total':len(plan['files']),'file':key,'elapsed_seconds':round(time.monotonic()-started)})
            adsk.doEvents();time.sleep(.2)
            if time.monotonic()-started>180:raise TimeoutError('Cloud processing pending; do not claim synchronization complete: '+key)
        record.update(state='complete',is_complete=True,completed_utc=datetime.now(timezone.utc).isoformat())
        put(destination,mapping)
    mapping['complete_count']=sum(r.get('is_complete',False) for r in mapping['files'].values())
    mapping['remaining_open_documents']=app.documents.count
    mapping['checked_utc']=datetime.now(timezone.utc).isoformat()
    put(destination,mapping)


def verify(ns, status, keys=None):
    app=ns['A'].APP;cad=ns['CAD'];registry=cad/'registry'
    close_launcher(app,require_empty=False)
    original_docs=[app.documents.item(i) for i in range(app.documents.count)]
    original_active=app.activeDocument
    mapping=json.loads((registry/'fusion-cloud-map.json').read_text())
    current=json.loads((registry/'current-design.json').read_text())
    revision=ns['load']('revision_copy')
    def current_inventory(key):
        if key!=current['assembly_native']:
            return None
        root=ns['A'].ROOT
        result=revision.check_current_only(root,current.get('allowed_hidden_references',[]))
        result.update(root_occurrences=root.occurrences.count,
                      all_occurrences=root.allOccurrences.count,
                      hidden_occurrences=[o.fullPathName for o in root.allOccurrences if not o.isVisible],
                      hidden_bodies=[o.fullPathName+'/'+b.name for o in root.allOccurrences for b in list(o.bRepBodies)+list(o.meshBodies) if not b.isVisible]
                                    +[b.name for b in list(root.bRepBodies)+list(root.meshBodies) if not b.isVisible])
        return result
    helper=ns['load']('r30_service');helper.H=ns['H']
    previous=json.loads((registry/'cloud-reopen-qa.json').read_text()) if (registry/'cloud-reopen-qa.json').exists() else {'files':[]}
    output={'scope':'Reopen selected review models from cloud and compare visible native solid summaries with local archives',
            'exact_topological_equivalence_proven':False,'physical_validation':False,'files':previous['files']}
    def signature(rows):
        return sorted((r['path'],r['name'],tuple(round(x,5) for x in r['bounds']['min']+r['bounds']['max']),round(r['volume_mm3'],4),r['solid'],r['lumps']) for r in rows)
    for key in (keys or ['prototypes/R29-integrable/native/B3_assembly.f3d','prototypes/R29-integrable/native/N3_assembly.f3d','assemblies/R30-serviceable/native/AgentDock_R30_A04_CoverStudy.f3d']):
        put(status,{'operation':'r29_cloud_verify','state':'checking','file':key})
        digest=hashlib.sha256((cad/key).read_bytes()).hexdigest()
        assert digest==mapping['files'][key]['sha256'], 'Local archive differs from cloud mapping: '+key
        if key==current['assembly_native']:
            assert digest==current['assembly_sha256'], 'Current archive hash mismatch'
        assert app.importManager.importToNewDocument(app.importManager.createFusionArchiveImportOptions(str(cad/key)))
        ns['C'].activate();local=helper.rows(ns['A'].ROOT)
        local_meshes=revision.mesh_inventory(ns['A'].ROOT)
        local_hygiene=current_inventory(key)
        assert app.activeDocument.close(False)
        row=mapping['files'][key];df=app.data.findFileById(row['file_id'])
        assert df and df.isComplete and df.latestVersion.versionNumber==row['version']
        existing=next((d for d in original_docs if d.isSaved and d.dataFile and d.dataFile.id==df.id),None)
        doc=existing or app.documents.open(df,True);assert doc
        doc.activate()
        ns['C'].activate();cloud=helper.rows(ns['A'].ROOT)
        result={'path':key,'file_id':df.id,'version':df.versionNumber,'local_body_count':len(local),'cloud_body_count':len(cloud),'visible_geometry_summary_equal':signature(local)==signature(cloud)}
        result.update(local_sha256=digest,local_bytes=(cad/key).stat().st_size)
        cloud_meshes=revision.mesh_inventory(ns['A'].ROOT)
        result.update(mesh_geometry_equal=local_meshes==cloud_meshes,local_meshes=local_meshes,cloud_meshes=cloud_meshes)
        assert result['mesh_geometry_equal'], 'Cloud mesh geometry differs: '+key
        if local_hygiene is not None:
            result['revision_hygiene']={'local':local_hygiene,'cloud':current_inventory(key)}
        output['files']=[r for r in output['files'] if r['path']!=key]+[result];put(registry/'cloud-reopen-qa.json',output)
        assert result['visible_geometry_summary_equal'], 'Cloud geometry summary differs: '+key
        if not existing:assert doc.close(False)
    if original_active and original_active.isValid:original_active.activate()
    output['preserved_user_documents']=[d.name for d in original_docs]
    output['remaining_documents']=app.documents.count;output['checked_utc']=datetime.now(timezone.utc).isoformat()
    output['passed']=all(x['visible_geometry_summary_equal'] and x.get('mesh_geometry_equal',True) for x in output['files'])
    put(registry/'cloud-reopen-qa.json',output)


def run(ns, mode):
    app = ns['A'].APP
    registry = ns['CAD'] / 'registry'
    status = registry / 'cloud-operation.json'
    status.write_text(json.dumps({'operation':mode, 'state':'running'})+'\n')
    try:
        if mode == 'r29_cloud_probe':
            data = app.data
            result = {'captured_utc':datetime.now(timezone.utc).isoformat(),
                      'active_hub':{'name':data.activeHub.name,'id':data.activeHub.id},
                      'projects':[]}
            for project in data.dataProjects:
                row = {'name':project.name,'id':project.id,'root_id':project.rootFolder.id}
                if 'agentdock' in project.name.lower():
                    row['folders'] = [{'name':f.name,'id':f.id} for f in project.rootFolder.dataFolders]
                    row['files'] = [{'name':f.name,'id':f.id,'version':f.versionNumber} for f in project.rootFolder.dataFiles]
                result['projects'].append(row)
            (registry/'fusion-cloud-discovery.json').write_text(json.dumps(result,indent=2)+'\n')
        elif mode == 'r29_cloud_sync':
            sync(ns,status)
        elif mode == 'r29_cloud_sync_verify_current':
            sync(ns,status)
            verify(ns,status,[json.loads((registry/'current-design.json').read_text())['assembly_native']])
        elif mode == 'r29_cloud_verify':
            verify(ns,status)
        elif mode == 'r29_cloud_verify_current':
            verify(ns,status,[json.loads((registry/'current-design.json').read_text())['assembly_native']])
        elif mode == 'r29_cloud_sync_verify_p05':
            sync(ns,status)
            current=json.loads((registry/'current-design.json').read_text())['assembly_native']
            coupon=json.loads((ns['CAD']/'prototypes/P05-cleanup/evidence/design.json').read_text())
            verify(ns,status,[current]+[r['path'] for r in coupon['natives']])
        elif mode == 'r29_cloud_sync_verify_p07':
            sync(ns,status)
            sample=json.loads((ns['CAD']/'prototypes/P07-a09-fit/evidence/export.json').read_text())
            verify(ns,status,[sample['target']])
        elif mode == 'r29_cloud_sync_verify_p06':
            sync(ns,status)
            coupon=json.loads((ns['CAD']/'prototypes/P06-simple/evidence/design.json').read_text())
            verify(ns,status,[r['path'] for r in coupon['native_files']])
        elif mode == 'r29_cloud_sync_verify_p04':
            sync(ns,status)
            current=json.loads((registry/'current-design.json').read_text())['assembly_native']
            coupon=json.loads((ns['CAD']/'prototypes/P04-mic-guides/evidence/design.json').read_text())
            verify(ns,status,[current]+[r['path'] for r in coupon['natives']])
        elif mode == 'r29_cloud_verify_p02':
            current=json.loads((registry/'current-design.json').read_text())['assembly_native']
            coupon=json.loads((ns['CAD']/'prototypes/P02-flip-mount/evidence/design.json').read_text())
            verify(ns,status,[current]+[r['path'] for r in coupon['natives']])
        else:
            raise ValueError(mode)
        status.write_text(json.dumps({'operation':mode,'state':'complete'},indent=2)+'\n')
        app.userInterface.messageBox(mode+' complete; evidence in cad/registry.')
    except Exception:
        status.write_text(json.dumps({'operation':mode,'state':'failed','error':traceback.format_exc()},indent=2)+'\n')
        app.userInterface.messageBox(traceback.format_exc())
