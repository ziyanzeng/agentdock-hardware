"""Extract actual-scale A37 four-key interfaces for a separate physical fit trial."""
from pathlib import Path
import hashlib
import json
import traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion


def run(ns):
    A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
    out=cad/'prototypes/P02-flip-mount'
    for folder in ('native','stl','images','evidence'):(out/folder).mkdir(parents=True,exist_ok=True)
    def put(name,value):(out/'evidence'/name).write_text(json.dumps(value,indent=2)+'\n')
    def new(name):
        A.APP.documents.add(core.DocumentTypes.FusionDesignDocumentType)
        C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType
        A.DESIGN.unitsManager.distanceDisplayUnits=fusion.DistanceUnits.MillimeterDistanceUnits
        A.APP.activeDocument.name=name;A.REPORT={};A.colors()
    def export(name):
        p=out/'native'/(name+'.f3d');assert not p.exists()
        assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(p)))
        return {'path':str(p.relative_to(cad)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
    def photo(name):
        cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation
        cam.isFitView=True;cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam
        adsk.doEvents();A.APP.activeViewport.refresh()
        assert A.APP.activeViewport.saveAsImageFile(str(out/'images'/(name+'.png')),1400,1000)
    try:
        put('build-status.json',{'state':'running'})
        ns['load']('cloud_sync').close_launcher(A.APP)
        current=json.loads((cad/'registry/current-design.json').read_text());assert current['revision']=='R30-A36'
        source=cad/current['assembly_native'];assert hashlib.sha256(source.read_bytes()).hexdigest()==current['assembly_sha256']
        mapped=json.loads((cad/'registry/fusion-cloud-map.json').read_text())['files'][current['assembly_native']]
        cloud=A.APP.data.findFileById(mapped['file_id']);assert cloud.isComplete and cloud.latestVersion.versionNumber==mapped['version']
        candidate=json.loads((cad/'assemblies/R30-serviceable/evidence/A37/export.json').read_text())
        assert candidate['parent']==current['assembly_native']
        assert json.loads((cad/'assemblies/R30-serviceable/evidence/A37/mesh-repair-qa.json').read_text())['pass']
        current=dict(current,revision='R30-A37',assembly_native=candidate['target'],assembly_sha256=candidate['sha256'])
        source=cad/current['assembly_native'];assert hashlib.sha256(source.read_bytes()).hexdigest()==current['assembly_sha256']
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(source)));C.activate()
        pieces=[]
        for name,component,roi,rotate in [
            ('P02_base','AD-R30A34_BASE_L',(0,94,0,120.5,81,13),False),
            ('P02_frame_foot','AD-R30A16_FRAME_S1',(0,94,0,120.5,81,13),True)]:
            original=next(o for o in A.ROOT.occurrences if o.component.name==component).bRepBodies.item(0)
            q=M.copy(original);assert M.booleanOperation(q,H.box(*roi),fusion.BooleanTypes.IntersectionBooleanType)
            assert q.isSolid and q.lumps.count==1
            pieces.append({'name':name,'body':q,'component':component,'crop_box_xyz_whd_mm':roi,'rotate_y_up':rotate,
                           'assembly_bounds_mm':H.bounds(q),'volume_mm3':q.volume*1000})
        assert A.APP.activeDocument.close(False)
        new('AgentDock_P02_A37_mount_coupon')
        for r in pieces:
            _,comp=A.component(r['name'],'EXACT_CROPPED_A37_INTERFACE_NOT_FULL_FRAME');C.writebody(comp,r['name'],M.copy(r['body']),'orange' if r['rotate_y_up'] else 'blue')
        G=ns['load']('r30_service');G.H=H;sig=ns['load']('r30_shell_check').signature
        assembly_rows=G.rows(A.ROOT)
        test=M.copy(pieces[0]['body']);assert M.booleanOperation(test,M.copy(pieces[1]['body']),fusion.BooleanTypes.IntersectionBooleanType)
        assert test.volume*1000<1e-4
        photo('P02_assembled');assembly=export('AgentDock_P02_A37_mount_coupon');assert A.APP.activeDocument.close(False)
        new('AgentDock_P02_A37_print_layout');placements=[]
        for r,xy in zip(pieces,[(35,35),(35,135)]):
            q=M.copy(r['body'])
            if r['rotate_y_up']:H.rotated(q,90,(1,0,0))
            bb=H.bounds(q);origin=[-v for v in bb['min']];H.moved(q,*origin)
            _,comp=A.component(r['name'],'P02_CONDITIONAL_PLA_04_FIT_TRIAL');b=C.writebody(comp,r['name'],M.copy(q),'orange' if r['rotate_y_up'] else 'blue')
            opt=A.DESIGN.exportManager.createSTLExportOptions(b,str(out/'stl'/(r['name']+'.stl')))
            opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh
            assert A.DESIGN.exportManager.execute(opt)
            q=H.moved(q,*xy,0);ns['load']('revision_copy').replace_body_in_place(b,q)
            placements.append({'name':r['name'],'xy_mm':xy,'rotation_x_deg':90 if r['rotate_y_up'] else 0,
                               'origin_shift_after_rotation_mm':origin,'print_bounds_mm':H.bounds(q)})
        photo('P02_print_layout');layout_rows=G.rows(A.ROOT);layout=export('AgentDock_P02_A37_print_layout');assert A.APP.activeDocument.close(False)
        for record,rows in [(assembly,assembly_rows),(layout,layout_rows)]:
            assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/record['path'])));C.activate()
            assert sig(G.rows(A.ROOT))==sig(rows)
            assert A.ROOT.occurrences.count==2 and all(o.isVisible for o in A.ROOT.occurrences)
            assert A.APP.activeDocument.close(False)
        report={'source_native':current['assembly_native'],'source_sha256':current['assembly_sha256'],'source_unchanged':True,
                'scale':1,'parts':[{k:v for k,v in r.items() if k!='body'} for r in pieces],
                'placements':placements,'natives':[assembly,layout],'reopen_pass':True,'physical_validation':False,
                'tests':'four-key insertion/release, seating/rocking and M3 lock/nut fit; cropped foot does not qualify full-frame strength or upper-feature support cleanup',
                'remaining_documents':A.APP.documents.count,'generator_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
        assert hashlib.sha256(source.read_bytes()).hexdigest()==current['assembly_sha256']
        put('design.json',report);put('build-status.json',{'state':'complete','remaining_documents':A.APP.documents.count})
        A.APP.userInterface.messageBox('P02 exact-interface coupon and print layout exported, reopened and closed.')
    except Exception:
        put('build-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
