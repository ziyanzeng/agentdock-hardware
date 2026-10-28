"""Remove rejected light-guide hardware in a separately named current-only copy."""
from pathlib import Path
import json
import traceback
import adsk
import adsk.core as core


def run(ns):
    A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
    ev=cad/'assemblies/R30-serviceable/evidence/A40'
    def put(name,value):(ev/name).write_text(json.dumps(value,indent=2)+'\n')
    R=ns['load']('revision_copy'); G=ns['load']('r30_service'); G.H=H
    S=ns['load']('r30_shell'); S.A,S.C,S.H,S.M=A,C,H,M
    F=ns['load']('r30_flip_mount'); F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
    O=ns['load']('r30_optics'); O.A,O.C,O.H,O.M=A,C,H,M
    sig=ns['load']('r30_shell_check').signature
    target='assemblies/R30-serviceable/native/AgentDock_R30_A40_NoLightGuides.f3d'
    try:
        put('build-status.json',{'state':'running'})
        audit=json.loads((ev/'indicator-audit.json').read_text())
        assert not audit['electrical_source_changed']
        tx=R.begin_revision(ns,'R30-A40',target)
        assert tx['parent'].endswith('AgentDock_R30_A39_MicRibbon.f3d')
        before=G.rows(A.ROOT); meshes=R.mesh_inventory(A.ROOT); H.WORK=A.ROOT
        def occurrence(name):return next(o for o in A.ROOT.occurrences if o.component.name==name)
        old_cover=occurrence('AD-R30A29_FRONT_R').bRepBodies.item(0)
        cover_before=M.copy(old_cover);filled=M.copy(old_cover)
        centers=[(140,69),(151,69),(166,69),(181,69),(196,69)]
        for x,y in centers:H.union(filled,H.cyl(x,y,68,1.95,4))
        assert filled.isSolid and filled.lumps.count==1
        addition=M.copy(filled);H.cut(addition,cover_before)
        removed=M.copy(cover_before);H.cut(removed,M.copy(filled))
        assert abs(removed.volume)<1e-9,'Cover material removed unexpectedly'
        R.replace_body_in_place(old_cover.nativeObject or old_cover,filled)
        deleted=[]
        for o in list(A.ROOT.occurrences):
            if o.component.name.startswith(('AD-R30A29_ROD_','AD-R30A29_WINDOW_','AD-R30A29_RECEIVER_')):
                deleted.append({'path':o.fullPathName,'body_count':o.component.bRepBodies.count})
                assert o.deleteMe()
        assert len(deleted)==13
        changed=['AD-R30A29_FRONT_R:1']
        for x,y in ((141,15),(141,67),(193,67)):
            o=occurrence(f'AD-R30A29_VOICE_SCREW_{x}_{y}')
            b=o.bRepBodies.item(0)
            R.replace_body_in_place(b.nativeObject or b,O.bolt(x,y,O.PCB_TOP,10))
            changed.append(o.fullPathName)
        after=G.rows(A.ROOT)
        affected=set(changed+[r['path'] for r in deleted])
        untouched_before=[r for r in before if r['path'] not in affected]
        untouched_after=[r for r in after if r['path'] not in affected]
        assert sig(untouched_before)==sig(untouched_after)
        assert len(after)==len(before)-13 and R.mesh_inventory(A.ROOT)==meshes
        fixed=S.visible()
        screws=[r for r in fixed if r[0].startswith('AD-R30A29_VOICE_SCREW_')]
        assert len(screws)==4
        static=[]
        for row in screws:static+=F.pairs([row],[r for r in fixed if r[0]!=row[0]])
        static+=F.pairs([('sealed_aperture_material',addition,H.bounds(addition))],[r for r in fixed if not r[0].startswith('AD-R30A29_FRONT_R:')])
        assert not static,repr(static[:5])
        fill_checks=[]
        final_cover=occurrence('AD-R30A29_FRONT_R').bRepBodies.item(0)
        for x,y in centers:
            gauge=H.cyl(x,y,68,1.39,4)
            fill_checks.append({'xy_mm':[x,y],'full_thickness_fill':abs(S.vol(gauge,final_cover)-gauge.volume*1000)<1e-5})
        assert all(r['full_thickness_fill'] for r in fill_checks)
        cover_rest=[r for r in fixed if not r[0].startswith(('AD-R30A14_FRONT_','AD-R30A29_FRONT_'))]
        poses=[(0,0,i*9.5/10) for i in range(11)]+[(0,-i,9.5) for i in range(2,111,2)]
        travel=[{'translation_mm':p,'hits':F.translated_pairs([('sealed_aperture_material',addition,H.bounds(addition))],cover_rest,p)} for p in poses]
        assert not any(r['hits'] for r in travel)
        # Smaller screw heads start below their old positions; check their removal
        # through the newly cleared receiver locations with the front cover off.
        screw_tests=[]
        for row in screws:
            rest=[r for r in cover_rest if r[0]!=row[0]]
            samples=[{'translation_mm':[0,0,i/2],'hits':F.translated_pairs([row],rest,(0,0,i/2))} for i in range(25)]
            screw_tests.append({'body':row[0],'samples':samples,'pass':not any(r['hits'] for r in samples)})
        assert all(r['pass'] for r in screw_tests)
        put('geometry-check.json',{'pass':True,'removed_optical_components':deleted,'modified_body_paths':changed,
            'unchanged_brep_summaries':len(untouched_after),'visible_brep_bodies':len(after),'mesh_unchanged':True,
            'cover_fill':fill_checks,'static_hits':static,'front_cover_added_material_travel':travel,'screw_extraction':screw_tests,
            'all_voice_screws':'Four M2.5 x 10 at PCB CAD top Z13.51; nuts retained, actual PCB/clamp tolerance unqualified',
            'physical_validation':False,'external_status_led_count':0,'board_leds_retained':True})
        put('output-inventory.json',{'revision':'R30-A40','bodies':after,'meshes':meshes})
        cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam
        adsk.doEvents();A.APP.activeViewport.refresh();A.APP.activeViewport.saveAsImageFile(str(ev/'assembly.png'),1600,1000)
        exported=R.finish_revision(ns,tx);put('export.json',exported)
        assert A.APP.activeDocument.close(False)
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/target)))
        C.activate();assert sig(after)==sig(G.rows(A.ROOT));assert meshes==R.mesh_inventory(A.ROOT);R.check_current_only(A.ROOT,[])
        assert A.APP.activeDocument.close(False)
        put('reopen.json',{'pass':True,'visible_brep_bodies':len(after),'mesh_count':len(meshes),'remaining_documents':A.APP.documents.count})
        (ev/'executed-builder.py').write_bytes(Path(__file__).read_bytes())
        put('build-status.json',{'state':'complete','sha256':exported['sha256'],'remaining_documents':A.APP.documents.count})
        A.APP.userInterface.messageBox('A40 saved and reopened: 13 optical parts removed; 5 holes closed; PCB LEDs retained for debug; Voice PCB screws corrected.')
    except Exception:
        error=traceback.format_exc()
        if A.APP.activeDocument and A.APP.activeDocument.name==Path(target).stem:
            from datetime import datetime,timezone
            p=ev/('rejected-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d')
            A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(p)));A.APP.activeDocument.close(False)
        put('build-status.json',{'state':'failed','error':error});A.APP.userInterface.messageBox(error)
