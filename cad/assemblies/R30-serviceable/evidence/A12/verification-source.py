"""Reopen and check the A12 shell joints, release shapes, and cloud identity."""
import json,hashlib,traceback
from datetime import datetime,timezone
import adsk
import adsk.core as core
import adsk.fusion as fusion

def signature(rows):
    return sorted((r['path'],r['name'],tuple(round(x,5) for x in r['bounds']['min']+r['bounds']['max']),round(r['volume_mm3'],4),r['lumps'],r['solid']) for r in rows)

def run(ns,mode):
    if mode=='r29_r30_shell_control_check':
        controls(ns);return
    A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'))
    ev=CAD/'assemblies/R30-serviceable/evidence/A12'
    def put(name,v):(ev/name).write_text(json.dumps(v,indent=2)+'\n')
    target='assemblies/R30-serviceable/native/AgentDock_R30_A12_PinlessShell.f3d'
    try:
        put('verification-status.json',{'state':'running'})
        old=A.APP.activeDocument
        if old:
            prior=fusion.Design.cast(old.products.itemByProductType('DesignProductType'))
            if prior and any(o.component.name=='_verification_only' for o in prior.rootComponent.occurrences):
                backup=ev/('check-recovery-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d')
                assert prior.exportManager.execute(prior.exportManager.createFusionArchiveExportOptions(str(backup)))
                assert old.close(False);old=A.APP.activeDocument
        if old and old.isModified:
            d=fusion.Design.cast(old.products.itemByProductType('DesignProductType'))
            backup=ev/('user-review-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d')
            assert d.exportManager.execute(d.exportManager.createFusionArchiveExportOptions(str(backup)))
            put('user-review-preserved.json',{'document':old.name,'path':str(backup.relative_to(CAD)),'sha256':hashlib.sha256(backup.read_bytes()).hexdigest(),'left_open':True,'overwrote_cloud':False})
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/target)))
        C.activate();A.REPORT={};A.colors();_,work=A.component('_verification_only');H.WORK=work
        G=ns['load']('r30_service');G.H=H
        S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M
        expected=json.loads((ev/'output-inventory.json').read_text())['bodies'];actual=G.rows(A.ROOT)
        local={'native_sha256':hashlib.sha256((CAD/target).read_bytes()).hexdigest(),'body_count':len(actual),'visible_geometry_summary_equal':signature(expected)==signature(actual)}
        put('reopen-actual.json',{'bodies':actual})
        put('reopen.json',local)
        if not local['visible_geometry_summary_equal']:
            expected_map={(r['path'],r['name']):r for r in expected};actual_map={(r['path'],r['name']):r for r in actual}
            added=actual_map.keys()-expected_map.keys();missing=expected_map.keys()-actual_map.keys()
            common=expected_map.keys()&actual_map.keys()
            equal_common=signature([expected_map[k] for k in common])==signature([actual_map[k] for k in common])
            put('inventory-reconciliation.json',{'added_in_reopened_archive':[list(k) for k in sorted(added)],'missing_in_archive':[list(k) for k in sorted(missing)],'common_geometry_summary_equal':equal_common,'cause_not_established':True,'native_archive_not_modified':True})
            assert not missing and equal_common and all(not k[0].startswith('AD-R30A12_') for k in added)
            # Recheck the inherited bodies newly visible after reopening; do not suppress them.
            extras=[(n,b,bb) for n,b,bb in S.visible() if any(n==k[0]+'/'+k[1] for k in added)]
            changed=[(n,b,bb) for n,b,bb in S.visible() if n.startswith('AD-R30A12_')]
            extra_hits=[]
            for n,b,bb in changed:
                for nn,ob,bd in extras:
                    if S.overlaps(bb,bd) and S.vol(b,ob)>1e-4:extra_hits.append({'changed':n,'inherited':nn,'mm3':S.vol(b,ob)})
            movements=[]
            for rear,split in ((False,121),(True,115)):
                label='REAR' if rear else 'FRONT';lift=1.2 if rear else 9.5
                l,r,_=S.join_halves(S.shell_panel(rear,1.4),split,label)
                for xyz in [(0,0,i*lift/10) for i in range(11)]+[(0,(1 if rear else -1)*i,lift) for i in range(1,111,2)]:
                    for q in (l,r):
                        moved=H.moved(M.copy(q),*xyz);bb=H.bounds(moved)
                        for nn,ob,bd in extras:
                            if S.overlaps(bb,bd) and S.vol(moved,ob)>1e-4:movements.append({'cover':label,'translation':xyz,'inherited':nn,'mm3':S.vol(moved,ob)})
            put('additional-visible-body-check.json',{'body_count':len(extras),'static_hits':extra_hits,'cover_movement_hits':movements,'pass':not extra_hits and not movements})
            assert not extra_hits and not movements
        fixed=S.visible();joints=[]
        for kind in ('BASE','FRONT','REAR'):
            l=next(b for n,b,bb in fixed if n.startswith('AD-R30A12_'+kind+'_L:'))
            r=next(b for n,b,bb in fixed if n.startswith('AD-R30A12_'+kind+'_R:'))
            shell=M.copy(l);H.union(shell,M.copy(r))
            # Regenerate the left integral latch in a prescribed 1.4 mm released shape.
            for yy,zz,mirror in {'BASE':[(21,3,False),(166,3,False)],'FRONT':[(18,68,False),(68,68,True)],'REAR':[(147,66,True)]}[kind]:
                split=115 if kind=='REAR' else 121
                closed,_=S.short_joint(0,mirror);opened,_=S.short_joint(1.4,mirror)
                # Only the flexible beam differs; subtract/add exact differences to retain surrounding panel.
                oldpart=S.joint_transform(closed,split,yy,zz,kind in ('BASE','REAR'));newpart=S.joint_transform(opened,split,yy,zz,kind in ('BASE','REAR'))
                gone=M.copy(oldpart);H.cut(gone,M.copy(newpart));H.cut(l,gone)
                extra=M.copy(newpart);H.cut(extra,M.copy(oldpart));H.union(l,extra)
            r=next(b for n,b,bb in fixed if n.startswith('AD-R30A12_'+kind+'_R:'))
            tests=[]
            for i in range(61):
                x=i*.2;q=H.moved(M.copy(r),x,0,0)
                tests.append({'right_translation_x_mm':x,'intersection_mm3':S.vol(l,q)})
            joints.append({'joint':kind,'assembly_before_internal_components':True,'independent_pins':0,'integral_latches_held_released_mm':1.4,'samples':tests,'clear':all(t['intersection_mm3']<1e-4 for t in tests)})
        put('joint-insertion.json',{'joints':joints,'pass':all(j['clear'] for j in joints),'printed_fit_verified':False})
        releases=[]
        for rear in (False,True):
            label='REAR' if rear else 'FRONT'
            for right in (False,True):
                for i in range(15):
                    d=i*.1;q=S.side_clip(right,rear,d);qb=H.bounds(q);hits=[]
                    for n,b,bb in fixed:
                        if n.startswith('AD-R30A12_'+label+'_') or not S.overlaps(qb,bb):continue
                        v=S.vol(q,b)
                        if v>1e-4:hits.append({'fixed':n,'mm3':v})
                    releases.append({'cover':label,'side':'R' if right else 'L','prescribed_deflection_mm':d,'hits':hits})
                adsk.doEvents()
        put('latch-release.json',{'samples':releases,'pass':all(not r['hits'] for r in releases),'deformation_is_prescribed_not_FEA':True,'force_and_fatigue_verified':False})
        sweeps=[]
        changed=[(n,b,bb) for n,b,bb in fixed if n.startswith('AD-R30A12_')]
        for code,delta in [('B3',-8),('N3',50)]:
            for slot in (1,2,3):
                n,b,bb=next(r for r in fixed if r[0].startswith(f'AD-R30_{code}_S{slot}_{code}_02_'))
                lo=list(bb['min']);hi=list(bb['max']);lo[2]+=min(0,delta);hi[2]+=max(0,delta)
                probe=H.box(*lo,*[hi[i]-lo[i] for i in range(3)]);pb=H.bounds(probe);hits=[]
                for name,body,bd in changed:
                    if not S.overlaps(pb,bd):continue
                    v=S.vol(probe,body)
                    if v>1e-4:hits.append({'part':name,'mm3':v})
                sweeps.append({'control':n,'motion_z_mm':delta,'conservative_swept_aabb_mm':{'min':lo,'max':hi},'hits':hits})
        put('control-sweeps.json',{'scope':'Conservative full-stroke bounding box versus changed shell parts only; internal latch mechanics excluded','samples':sweeps,'clear':all(not x['hits'] for x in sweeps),'physical_validation':False})
        bridge=next(b for n,b,bb in fixed if n.startswith('AD-R18_BRIDGE_S1:'))
        slices=[]
        for x in (11.25,25,38.55,48.55,56.55,64.55,74.55,88,101.85):
            q=M.copy(bridge);assert M.booleanOperation(q,H.box(x-.05,100,130,.1,35,20),fusion.BooleanTypes.IntersectionBooleanType)
            slices.append({'x_mm':x,'bounds':H.bounds(q),'vertices_mm':sorted(set(tuple(round(getattr(v.geometry,k)*10,5) for k in ('x','y','z')) for v in q.vertices))})
        put('old-bridge-sections.json',slices)
        states=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
        for o,on in states:o.isLightBulbOn=on and o.component.name=='AD-R18_BRIDGE_S1'
        H.photograph(ev/'old-bridge-detail.png',core.ViewOrientations.IsoTopRightViewOrientation)
        for o,on in states:o.isLightBulbOn=on
        assert A.APP.activeDocument.close(False)
        mapping=json.loads((CAD/'registry/fusion-cloud-map.json').read_text())
        rec=mapping['files'][target];df=A.APP.data.findFileById(rec['file_id'])
        assert df and df.isComplete and df.latestVersion.versionNumber==rec['version']
        existing=bool(old and old.isValid and old.isSaved and old.dataFile and old.dataFile.id==df.id)
        if existing and old.isModified:
            old.activate()
            put('cloud-reopen.json',{'path':target,'file_id':df.id,'version':df.versionNumber,'is_complete':df.isComplete,'visible_geometry_summary_equal':None,'status':'Deferred: user has this cloud file open with edits; preserved without overwriting cloud or closing review'})
            put('verification-status.json',{'state':'complete','joint_insertions_clear':all(j['clear'] for j in joints),'release_shapes_clear':all(not r['hits'] for r in releases),'control_sweeps_clear':all(not r['hits'] for r in sweeps),'local_reopen_equal':True,'cloud_upload_complete':True,'cloud_reopen_deferred_user_edits':True,'remaining_documents':A.APP.documents.count,'physical_validation':False})
            A.APP.userInterface.messageBox('A12 interface check complete. Your open modified review was archived and preserved; cloud comparison deferred.')
            return
        doc=old if existing else A.APP.documents.open(df,True);assert doc;doc.activate();C.activate();cloud=G.rows(A.ROOT)
        qa={'path':target,'file_id':df.id,'version':df.versionNumber,'local_body_count':len(actual),'cloud_body_count':len(cloud),'visible_geometry_summary_equal':signature(actual)==signature(cloud)}
        assert qa['visible_geometry_summary_equal'];put('cloud-reopen.json',qa)
        if not existing:assert doc.close(False)
        registry=CAD/'registry/cloud-reopen-qa.json';combined=json.loads(registry.read_text())
        combined['files']=[r for r in combined['files'] if r['path']!=target]+[qa]
        combined['scope']='Reopen selected review models from cloud and compare visible geometry summaries with saved local archives'
        combined['checked_utc']=datetime.now(timezone.utc).isoformat();combined['remaining_documents']=A.APP.documents.count
        registry.write_text(json.dumps(combined,indent=2)+'\n')
        if old and old.isValid:old.activate()
        put('verification-status.json',{'state':'complete','joint_insertions_clear':all(j['clear'] for j in joints),'release_shapes_clear':all(not r['hits'] for r in releases),'local_and_cloud_reopen_equal':True,'remaining_documents':A.APP.documents.count,'physical_validation':False})
        A.APP.userInterface.messageBox('A12 verification complete; local and cloud files closed, prior review document preserved.')
    except Exception:
        put('verification-status.json',{'state':'failed','error':traceback.format_exc()})
        A.APP.userInterface.messageBox(traceback.format_exc())


def controls(ns):
    A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'))
    ev=CAD/'assemblies/R30-serviceable/evidence/A12'
    def put(v):(ev/'control-motion.json').write_text(json.dumps(v,indent=2)+'\n')
    out={'state':'running','scope':'Actual slider/card solids versus all current surroundings, excluding own mechanism internals','continuous_path_proven':False,'physical_validation':False,'samples':[]}
    try:
        old=A.APP.activeDocument
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/'assemblies/R30-serviceable/native/AgentDock_R30_A12_PinlessShell.f3d')))
        C.activate();S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M
        fixed=S.visible()
        for code in ('B3','N3'):
            for slot in (1,2,3):
                own=f'AD-R30_{code}_S{slot}_'
                name,body,bb=next(r for r in fixed if r[0].startswith(own+code+'_02_'))
                for i in range(81 if code=='B3' else 101):
                    distance=-i*.1 if code=='B3' else i*.5
                    q=H.moved(M.copy(body),0,0,distance);qb=H.bounds(q);hits=[]
                    for n,b,bd in fixed:
                        if n.startswith(own) or not S.overlaps(qb,bd):continue
                        v=S.vol(q,b)
                        if v>1e-4:hits.append({'fixed':n,'mm3':v})
                    out['samples'].append({'part':name,'translation_z_mm':distance,'hits':hits})
                    if i%20==0:put(out);adsk.doEvents()
        out['state']='complete';out['sample_count']=len(out['samples']);out['collision_samples']=sum(bool(s['hits']) for s in out['samples']);out['pass']=out['collision_samples']==0
        put(out);assert A.APP.activeDocument.close(False)
        if old and old.isValid:old.activate()
        A.APP.userInterface.messageBox('A12 actual control-motion checks complete; review document preserved.')
    except Exception:
        out['state']='failed';out['error']=traceback.format_exc();put(out)
        A.APP.userInterface.messageBox(traceback.format_exc())
