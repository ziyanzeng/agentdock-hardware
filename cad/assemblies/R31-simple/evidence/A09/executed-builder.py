"""Lower the master panel onto the common control-beam seating plane."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion

TARGET='assemblies/R31-simple/native/AgentDock_R31_A09_LevelControls.f3d'


def run(ns):
    A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
    out=cad/'assemblies/R31-simple/evidence/A09';out.mkdir(parents=True,exist_ok=True)
    def put(n,v):(out/n).write_text(json.dumps(v,indent=2)+'\n')
    R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H
    S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
    F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
    sig=ns['load']('r30_shell_check').signature
    try:
        put('build-status.json',{'state':'running'})
        ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False)
        if A.APP.documents.count:
            assert A.APP.documents.count==1,'Preserve unrelated open designs'
            C.activate();doc=A.APP.activeDocument
            assert 'R31_A08_IntegralBaseHalves' in doc.name,'Preserve unrelated open design'
            expected=json.loads((cad/'assemblies/R31-simple/evidence/A08/output-inventory.json').read_text())['bodies']
            assert sig(G.rows(A.ROOT))==sig(expected),'Reconcile user geometry edits before continuing'
            saved={'document':doc.name,'was_modified':doc.isModified,'geometry_matches_A08':True}
            if doc.isModified:
                backup=out/('preserved-user-view-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d')
                assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(backup)))
                saved.update(path=str(backup.relative_to(cad)),sha256=hashlib.sha256(backup.read_bytes()).hexdigest())
            put('prior-review-session.json',saved);assert doc.close(False)
        tx=R.begin_revision(ns,'R31-A09',TARGET)
        before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT)
        beam=next(o for o in A.ROOT.occurrences if o.component.name=='AD-R31_CONTROL_BEAM_2')
        panel=next(o for o in A.ROOT.occurrences if o.component.name=='AD-R31_PANEL_4')
        q=H.box(180.1,31,51.4,175.9,17,10)
        for center in (180,300,229):
            H.cut(q,H.box(center-4,38.5,51.3,8,7,10.2))
            for xx in (center-12,center+12):
                if 180.1<xx<356:H.union(q,H.cyl(xx,37,61.35,1.15,1.85))
        assert q.isSolid and q.lumps.count==1
        body=R.replace_body_in_place(beam.component.bRepBodies.item(0),q)
        beam.component.attributes.add('AgentDock','modified_revision','R31-A09')
        moved=[]
        for b in list(panel.component.bRepBodies):
            old=H.bounds(b);new=R.replace_body_in_place(b,H.moved(M.copy(b),0,0,-6))
            moved.append({'name':new.name,'before':old,'after':H.bounds(new)})
        panel.component.attributes.add('AgentDock','modified_revision','R31-A09')
        changed={beam.fullPathName,panel.fullPathName};after=G.rows(A.ROOT)
        assert sig([r for r in before if r['path'] not in changed])==sig([r for r in after if r['path'] not in changed])
        assert R.mesh_inventory(A.ROOT)==meshes
        fixed=S.visible();affected=[r for r in fixed if r[0].split('/')[0] in changed]
        rest=[r for r in fixed if r[0].split('/')[0] not in changed]
        hits=F.pairs(affected,rest)
        hits+=F.pairs([r for r in affected if r[0].startswith(beam.fullPathName+'/')],[r for r in affected if r[0].startswith(panel.fullPathName+'/')])
        assert not hits,hits
        reserves=[]
        for name,q in [('master_plug_wire',H.box(221,21,37,16,9,16)),('master_switch_travel',H.box(224.45,37.75,63,9.1,8.5,14.3))]:
            h=F.pairs([(name,q,H.bounds(q))],[r for r in fixed if not r[0].startswith(panel.fullPathName+'/')])
            reserves.append({'name':name,'hits':h});assert not h,h
        imports=json.loads((cad/'assemblies/R31-simple/evidence/A06/pcb-imports.json').read_text())
        next(r for r in imports if r['name']=='PANEL_4')['translation_mm'][2]=61.4
        put('pcb-imports.json',imports)
        recess=json.loads((cad/'assemblies/R31-simple/evidence/A06/button-recess.json').read_text())
        common=dict(recess['panels'][0]);recess['panels']=[dict(common,panel=i) for i in (1,2,3,4)]
        put('button-recess.json',recess)
        path=out/'control-beam-2.stl';opt=A.DESIGN.exportManager.createSTLExportOptions(body,str(path))
        opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh
        assert A.DESIGN.exportManager.execute(opt)
        put('level-controls.json',{'revision':'R31-A09','changed_components':sorted(changed),'master_translation_mm':[0,0,-6],
            'master_bodies':moved,'all_PCB_bottom_z_mm':61.4,'all_released_tip_z_mm':77.195,
            'all_tip_above_cover_mm':5.195,'all_tip_above_cover_after_max_stroke_mm':2.315,
            'raised_master_land_removed':True,'beam_bounds_mm':H.bounds(body),'beam_volume_mm3':body.volume*1000,
            'beam_stl':str(path.relative_to(cad)),'beam_stl_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
            'unchanged_body_summaries_equal':True,'unchanged_meshes_equal':True,'static_hits':hits,'access_checks':reserves,
            'PCB_sources_changed':False,'FFC_placement_changed':False,'physical_validation':False})
        put('output-inventory.json',{'revision':'R31-A09','bodies':after})
        # A front elevation makes the four identical tip heights directly comparable.
        cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType
        cam.eye=A.point(180,-300,72);cam.target=A.point(180,42,72);cam.upVector=core.Vector3D.create(0,0,1)
        cam.setExtents(39,14);cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam
        adsk.doEvents();A.APP.activeViewport.refresh();A.APP.activeViewport.saveAsImageFile(str(out/'controls-front.png'),1800,700)
        cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;A.APP.activeViewport.camera=cam
        adsk.doEvents();A.APP.activeViewport.refresh();A.APP.activeViewport.saveAsImageFile(str(out/'assembly-iso.png'),1800,1200)
        exported=R.finish_revision(ns,tx);put('export.json',exported)
        (out/'executed-builder.py').write_bytes(Path(__file__).read_bytes())
        put('build-status.json',{'state':'candidate_saved','native':TARGET,'sha256':exported['sha256']})
        A.APP.userInterface.messageBox('A09 saved: all four buttons have the same height; master PCB lowered 6 mm and raised beam land removed.')
    except Exception:
        error=traceback.format_exc();put('build-status.json',{'state':'failed','error':error});A.APP.userInterface.messageBox(error)


def finalize(ns):
    A,C,H,cad=(ns[k] for k in ('A','C','H','CAD'))
    C.activate();assert 'R31_A09_LevelControls' in A.APP.activeDocument.name
    G=ns['load']('r30_service');G.H=H
    expected=json.loads((cad/'assemblies/R31-simple/evidence/A09/output-inventory.json').read_text())['bodies']
    assert ns['load']('r30_shell_check').signature(G.rows(A.ROOT))==ns['load']('r30_shell_check').signature(expected)
    ns['load']('revision_copy').check_current_only(A.ROOT,[])
    assert A.APP.activeDocument.close(False)
    ns['load']('cloud_sync').run(ns,'r29_cloud_sync_verify_current')
