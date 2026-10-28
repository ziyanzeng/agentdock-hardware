"""Remove withdrawn cable hardware and consolidate fixed, co-serviced structures."""
from pathlib import Path
import json, hashlib, traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion


def run(ns):
    A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
    ev=cad/'assemblies/R30-serviceable/evidence/A42';ev.mkdir(parents=True,exist_ok=True)
    def put(n,v):(ev/n).write_text(json.dumps(v,indent=2)+'\n')
    R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H
    S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
    F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
    sig=ns['load']('r30_shell_check').signature
    target='assemblies/R30-serviceable/native/AgentDock_R30_A42_SimplifiedSupports.f3d'
    def occurrence(n):return next(o for o in A.ROOT.occurrences if o.component.name==n)
    def row(n,b):return (n,b,H.bounds(b))
    try:
        put('build-status.json',{'state':'running','stage':'preserve_session'})
        ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False)
        if A.APP.documents.count:ns['save_and_close_session']()
        assert A.APP.documents.count==0
        source40=cad/'assemblies/R30-serviceable/native/AgentDock_R30_A40_NoLightGuides.f3d'
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(source40)));C.activate()
        clean_base=M.copy(occurrence('AD-R30A34_BASE_R').component.bRepBodies.item(0))
        assert A.APP.activeDocument.close(False)
        tx=R.begin_revision(ns,'R30-A42',target);assert tx['parent'].endswith('A41_MicCableGuides.f3d')
        before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT);H.WORK=A.ROOT
        affected=set();deleted=[];additions=[];merges=[]
        def remove(n):
            o=occurrence(n);affected.add(o.fullPathName);deleted.append(n);assert o.deleteMe()
        def replace(n,b):
            o=occurrence(n);affected.add(o.fullPathName)
            assert b.isSolid and b.lumps.count==1,(n,b.lumps.count)
            return R.replace_body_in_place(o.component.bRepBodies.item(0),b)
        replace('AD-R30A34_BASE_R',clean_base)
        for n in ('CAP_A','CAP_B','TIE_A_RESERVE','TIE_B_RESERVE'):remove('AD-R30A41_'+n)
        for i,cx in enumerate((60,180,300),1):
            keep=f'AD-R30A34_GUIDE_S{i}';names=[keep]+[f'AD-R30A34_BRIDGE_{s}_S{i}' for s in ('L','R')]
            union=M.copy(occurrence(keep).component.bRepBodies.item(0))
            for n in names[1:]:H.union(union,M.copy(occurrence(n).component.bRepBodies.item(0)))
            original=M.copy(union)
            # These attachment lands already occupied the same envelope; fill only
            # the obsolete screw and captive-nut passages before removing hardware.
            for x in (cx-20,cx+20):H.union(union,H.box(x-4.1,10.5,56,8.2,8.2,11.7))
            added=M.copy(union);H.cut(added,original);additions.append(row('support_filled_cavities_S'+str(i),added))
            replace(keep,union)
            for n in names[1:]:remove(n)
            for s in ('L','R'):
                for part in ('SCREW','NUT'):remove(f'AD-R30A34_GUIDE_{part}_{s}_S{i}')
            occurrence(keep).component.attributes.add('AgentDock','function','A42 one-piece removable selector support; old identity retained')
            merges.append({'kept':keep,'merged':names[1:],'function':'one-piece removable selector support'})
            keep=f'AD-R30_B3_S{i}_B3_07_detector_mount'
            names=[keep]+[f'AD-R30_B3_S{i}_B3_06_detector_spacer_{s}' for s in ('L','R')]
            union=M.copy(occurrence(keep).component.bRepBodies.item(0))
            for n in names[1:]:H.union(union,M.copy(occurrence(n).component.bRepBodies.item(0)))
            replace(keep,union)
            for n in names[1:]:remove(n)
            merges.append({'kept':keep,'merged':names[1:],'function':'one-piece removable detector bridge'})
            keep=f'AD-R30A16_FRAME_S{i}';other=f'AD-R30_DISPLAY_LEDGE_S{i}'
            union=M.copy(occurrence(keep).component.bRepBodies.item(0));H.union(union,M.copy(occurrence(other).component.bRepBodies.item(0)))
            original=M.copy(union)
            # Replace the former 0.2 mm glue layer with solid material only on the existing cleats.
            for x in (cx-45.45,cx+32.55):H.union(union,H.box(x,102,67.7,6,17,.4))
            added=M.copy(union);H.cut(added,original);additions.append(row('ledge_filled_glue_S'+str(i),added))
            replace(keep,union);remove(other);merges.append({'kept':keep,'merged':[other],'function':'frame with integral display ledge'})
        after=G.rows(A.ROOT);unchanged=[r for r in before if r['path'] not in affected]
        assert sig(unchanged)==sig([r for r in after if r['path'] not in affected])
        assert len(after)==2711 and R.mesh_inventory(A.ROOT)==meshes,(len(after),len(before))
        fixed=S.visible();static=F.pairs(additions,fixed)
        # Exclude each filled cavity's own new support from the interference test.
        static=[r for r in static if not any(r['a'].endswith('S'+str(i)) and r['b'].startswith(f'AD-R30A34_GUIDE_S{i}:' if r['a'].startswith('support_') else f'AD-R30A16_FRAME_S{i}:') for i in (1,2,3))]
        put('static.json',{'pass':not static,'hits':static,'check':'Added material only; all other retained geometry is an exact union or subtraction.'})
        assert not static,repr(static[:5])
        put('build-status.json',{'state':'running','stage':'service_and_motion'})
        front=lambda n:n.startswith(('AD-R30A14_FRONT_','AD-R30A29_FRONT_'))
        def module(n,i):
            return n.startswith(f'AD-R30_B3_S{i}_') or n.startswith(f'AD-R30A34_GUIDE_S{i}:') or (i==2 and n.startswith('AD-R30A19_REC_'))
        services=[]
        for i in (1,2,3):
            payload=[r for r in fixed if module(r[0],i)];rest=[r for r in fixed if not module(r[0],i) and not front(r[0])]
            samples=[{'delta_mm':p,'hits':F.translated_pairs(payload,rest,p)} for p in [(0,0,j) for j in range(0,81,2)]+[(0,-j,80) for j in range(2,111,2)]]
            services.append({'slot':i,'pass':not any(s['hits'] for s in samples),'samples':samples});adsk.doEvents()
        controls=[]
        for i in (1,2,3):
            moving=next(r for r in fixed if r[0].startswith(f'AD-R30_B3_S{i}_B3_02_'))
            tests=[{'z_mm':-j*.1,'hits':F.translated_pairs([moving],additions,(0,0,-j*.1))} for j in range(81)]
            controls.append({'slot':i,'pass':not any(t['hits'] for t in tests),'samples':tests})
        put('service.json',{'pass':all(s['pass'] for s in services+controls),'selector_removal':services,'button_stroke':controls,'covers_and_leads_removed_before_module_service':True,'continuous_sweep_proven':False})
        assert all(s['pass'] for s in services+controls),'See service.json'
        put('geometry-check.json',{'pass':True,'deleted_components':deleted,'merged_groups':merges,'unchanged_brep_summaries':len(unchanged),'before_brep':len(before),'after_brep':len(after),'mesh_unchanged':True,'dedicated_cable_hardware':0,'external_status_lamps':0,'removed_separate_prints':17,'removed_structural_screws':6,'removed_structural_nuts':6,'physical_validation':False})
        put('output-inventory.json',{'revision':'R30-A42','bodies':after,'meshes':meshes})
        states=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
        for o,on in states:o.isLightBulbOn=on and o.component.name in ('AD-R30A34_GUIDE_S1','AD-R30A16_FRAME_S1','AD-R30_B3_S1_B3_07_detector_mount')
        cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam
        adsk.doEvents();A.APP.activeViewport.refresh();A.APP.activeViewport.saveAsImageFile(str(ev/'consolidated-parts.png'),1600,1100)
        for o,on in states:o.isLightBulbOn=on
        cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;A.APP.activeViewport.camera=cam
        exported=R.finish_revision(ns,tx);put('export.json',exported);assert A.APP.activeDocument.close(False)
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/target)));C.activate()
        assert sig(after)==sig(G.rows(A.ROOT));assert R.mesh_inventory(A.ROOT)==meshes;R.check_current_only(A.ROOT,[])
        assert A.APP.activeDocument.close(False)
        put('reopen.json',{'pass':True,'visible_brep_bodies':len(after),'remaining_documents':A.APP.documents.count})
        (ev/'executed-builder.py').write_bytes(Path(__file__).read_bytes());put('build-status.json',{'state':'complete','sha256':exported['sha256'],'remaining_documents':A.APP.documents.count})
        A.APP.userInterface.messageBox('A42 cleanup saved: cable fixtures removed, stationary supports/bridges/ledges consolidated. No new features; physical printing remains unqualified.')
    except Exception:
        error=traceback.format_exc()
        if A.APP.activeDocument and A.APP.activeDocument.name==Path(target).stem:A.APP.activeDocument.close(False)
        put('build-status.json',{'state':'failed','error':error});A.APP.userInterface.messageBox(error)
