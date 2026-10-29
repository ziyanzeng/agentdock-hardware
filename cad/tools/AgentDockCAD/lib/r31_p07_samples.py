"""Extract small A09 specimens without changing product geometry or electrical sources."""
from pathlib import Path
import hashlib
import json
import traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion


def run(ns):
    A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
    out=cad/'prototypes/P07-a09-fit'
    for folder in ('native','source-stl','images','evidence'):(out/folder).mkdir(parents=True,exist_ok=True)
    R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H
    S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
    F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
    signature=ns['load']('r30_shell_check').signature
    def put(name,value):(out/'evidence'/name).write_text(json.dumps(value,indent=2)+'\n')
    def occurrence(name):return next(o for o in A.ROOT.occurrences if o.component.name==name)
    def sample(name,source,clip,up,description):
        source_body=occurrence(source).bRepBodies.item(0);q=M.copy(source_body)
        original_volume=q.volume*1000
        if clip:
            assert M.booleanOperation(q,H.box(*clip),fusion.BooleanTypes.IntersectionBooleanType)
        assert q.isSolid and q.lumps.count==1,(name,q.lumps.count)
        return dict(name=name,source_component=source,source_body=source_body.name,source_volume_mm3=original_volume,
                    clip_box_mm=clip,print_up=up,description=description,shape=q)
    def photo(name,eye,target,extent):
        cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType
        cam.eye=A.point(*eye);cam.target=A.point(*target);cam.upVector=core.Vector3D.create(0,0,1)
        cam.setExtents(*extent);cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam
        adsk.doEvents();A.APP.activeViewport.refresh()
        assert A.APP.activeViewport.saveAsImageFile(str(out/'images'/(name+'.png')),1600,1100)
    try:
        put('build-status.json',{'state':'running'})
        ns['load']('cloud_sync').close_launcher(A.APP,require_empty=True)
        tx=R.begin_revision(ns,'P07-V1','prototypes/P07-a09-fit/native/AgentDock_P07_V1_A09_FitSamples.f3d')
        assert tx['parent'].endswith('AgentDock_R31_A09_LevelControls.f3d')
        H.WORK=A.ROOT;A.colors();A.REPORT={}
        original=list(A.ROOT.occurrences)
        parts=[
            sample('P07_N1_NFC_BackGuide','AD-R31_NFC_GUIDE_1',None,(0,-1,0),'Complete current straight guide, rails and bottom stop.'),
            sample('P07_N2_NFC_Front','AD-R31_NFC_FRONT_PLATE_1',None,(0,1,0),'Complete current flat front retainer; bond only its rail contact faces.'),
            sample('P07_N3_Card_32x60x3','AD-R31_NFC_CARD_1',None,(0,1,0),'Complete plain card; NFC sticker remains deferred.'),
            sample('P07_P1_FloorAndPost','AD-R30A34_BASE_L',[38,21,0,102,32,52],(0,0,1),'Cropped native floor and first control post. No extra support geometry.'),
            sample('P07_P2_ButtonBeam','AD-R31_CONTROL_BEAM_1',[29.9,30.9,48,110.1,17.2,17],(0,0,1),'Actual first-selector cantilever from X30 to140; original switch and post lever arm retained.'),
            sample('P07_P3_CoverGauge','AD-R30A14_FRONT_L',[39,16,67.9,42,42,4.2],(0,0,1),'Loose native cover crop for aperture/height comparison; it has no shell support in this fixture.'),
            sample('P07_G1_SeamLeft','AD-R30A34_BASE_L',[165,30,-.1,18,16,3.2],(0,0,1),'Actual floor seam with one locating bump; not a full-shell load surrogate.'),
            sample('P07_G2_SeamRight','AD-R30A34_BASE_R',[179,30,-.1,17,16,3.2],(0,0,1),'Actual matching open-edge pocket and middle gap.')]
        panel=occurrence('AD-R31_PANEL_4');references=[(b.name,H.moved(M.copy(b),-169,0,0)) for b in panel.bRepBodies]
        # Extract before removing the parent assembly from this separately named document.
        for o in original:assert o.deleteMe()
        for b in list(A.ROOT.bRepBodies)+list(A.ROOT.meshBodies):assert b.deleteMe()
        records=[];created={}
        for part in parts:
            q=part.pop('shape');o,c=A.component(part['name'],'P07_A09_EXTRACTED_UNTESTED_SPECIMEN')
            b=C.writebody(c,part['name'],q,'orange' if part['name'].startswith('P07_N3') else 'blue');created[part['name']]=o
            path=out/'source-stl'/(part['name']+'.stl');opt=A.DESIGN.exportManager.createSTLExportOptions(b,str(path))
            opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh
            assert A.DESIGN.exportManager.execute(opt)
            records.append(part|{'bounds_mm':H.bounds(b),'volume_mm3':b.volume*1000,'faces':b.faces.count,'solid':b.isSolid,'lumps':b.lumps.count,
                'stl':str(path.relative_to(cad)),'stl_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'quantity':1})
        ref_o,ref_c=A.component('REF_R31_B05_MasterPCB_NOT_PRINTED','R31_PCB_REFERENCE_NOT_RECEIVED_OR_TESTED')
        for name,q in references:C.writebody(ref_c,name,q,'green' if name.endswith('_PCB') else 'gray')
        fixed=S.visible();hits=[]
        for i,a in enumerate(fixed):
            rest=[b for b in fixed[i+1:] if a[0].split('/')[0]!=b[0].split('/')[0]]
            hits.extend(F.pairs([a],rest))
        assert not hits,hits
        photo('P07_V1_assembled_samples',(240,-220,190),(110,53,37),(23,16))
        photo('P07_V1_panel_height',(160,-180,100),(75,37,45),(15,11))
        cover=created['P07_P3_CoverGauge'];cover.isLightBulbOn=False
        photo('P07_V1_panel_seating',(160,-180,100),(75,37,45),(15,11));cover.isLightBulbOn=True
        photo('P07_V1_nfc',(130,-90,120),(60,81,45),(10,12))
        before=G.rows(A.ROOT);export=R.finish_revision(ns,tx);put('export.json',export)
        assert A.APP.activeDocument.close(False)
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/export['target'])))
        C.activate();assert signature(before)==signature(G.rows(A.ROOT));R.check_current_only(A.ROOT,[])
        assert A.APP.activeDocument.close(False)
        assert hashlib.sha256((cad/tx['parent']).read_bytes()).hexdigest()==tx['parent_sha256']
        put('design.json',{'revision':'P07-V1','source':tx['parent'],'source_sha256':tx['parent_sha256'],'source_unchanged':True,
            'parts':records,'printable_part_count':8,'reference_PCB_printed':False,'cross_component_hits':hits,'native_reopen_equal':True,
            'key_geometry':{'PCB_bottom_z_mm':61.4,'cover_top_z_mm':72,'released_tip_z_mm':77.195,'card_mm':[32,60,3],
                'guide_clear_width_mm':32.6,'guide_clear_depth_mm':3.6,'post_bounds_x_mm':[126,134],'button_center_x_mm':60},
            'coupon_limits':['Cover crop is a loose aperture/height gauge; support manually at the marked datum, not on the PCB.',
                'Panel fixture preserves the selector-to-post lever arm; it does not qualify the complete joined beam, all columns or full-shell strength.',
                'Seam specimen proves local locator fit and qualitative glue handling only; it is not full-device load or creep evidence.',
                'NFC tag placement, powered buttons, LED behavior, actual FFCs, print quality and bonds have not been tested.'],
            'physical_validation':False,'remaining_documents':A.APP.documents.count})
        put('native-inventory.json',{'bodies':before})
        (out/'evidence/executed-builder.py').write_bytes(Path(__file__).read_bytes())
        put('build-status.json',{'state':'complete','parts':8,'source_unchanged':True,'remaining_documents':A.APP.documents.count})
        A.APP.userInterface.messageBox('P07 V1: eight A09-derived specimens saved and reopened. Physical tests pending.')
    except Exception:
        error=traceback.format_exc();put('build-status.json',{'state':'failed','error':error});A.APP.userInterface.messageBox(error)


def review(ns):
    A,C,cad=(ns[k] for k in ('A','C','CAD'))
    out=cad/'prototypes/P07-a09-fit';path=cad/json.loads((out/'evidence/export.json').read_text())['target']
    ns['load']('cloud_sync').close_launcher(A.APP,require_empty=True)
    assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(path)))
    C.activate();occs=list(A.ROOT.occurrences)
    groups=[('P07_V1_nfc',('P07_N',),(130,-90,110),(60,81,44),(7,10)),
            ('P07_V1_panel_height',('P07_P','REF_R31'),(165,-160,110),(85,38,35),(15,11)),
            ('P07_V1_panel_seating',('P07_P1','P07_P2','REF_R31'),(165,-160,110),(85,38,35),(15,11)),
            ('P07_V1_seam',('P07_G',),(210,-10,45),(180,38,1.5),(5,4))]
    for name,prefix,eye,target,extent in groups:
        for o in occs:o.isLightBulbOn=o.component.name.startswith(prefix)
        cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType
        cam.eye=A.point(*eye);cam.target=A.point(*target);cam.upVector=core.Vector3D.create(0,0,1);cam.setExtents(*extent);cam.isSmoothTransition=False
        A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh()
        assert A.APP.activeViewport.saveAsImageFile(str(out/'images'/(name+'.png')),1600,1100)
    for o in occs:o.isLightBulbOn=True
    assert A.APP.activeDocument.close(False)
    (out/'evidence/executed-view-review.py').write_bytes(Path(__file__).read_bytes())
    A.APP.userInterface.messageBox('P07 isolated views saved; native unchanged, all review documents closed.')
