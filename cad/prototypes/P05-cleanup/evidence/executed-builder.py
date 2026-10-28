"""Extract the cleaned support and detector bridge into the existing button trial."""
from pathlib import Path
import json,hashlib,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion


def run(ns):
    A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
    out=cad/'prototypes/P05-cleanup'
    for d in ('native','stl','images','evidence'):(out/d).mkdir(parents=True,exist_ok=True)
    R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H;sig=ns['load']('r30_shell_check').signature
    def put(n,v):(out/'evidence'/n).write_text(json.dumps(v,indent=2)+'\n')
    def new(n):
        A.APP.documents.add(core.DocumentTypes.FusionDesignDocumentType);C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType
        A.DESIGN.unitsManager.distanceDisplayUnits=fusion.DistanceUnits.MillimeterDistanceUnits;A.APP.activeDocument.name=n;A.REPORT={};A.colors()
    def add(n,q,color='blue'):
        _,c=A.component(n,'P05_EXACT_SCALE_PHYSICAL_TRIAL_PENDING');return C.writebody(c,n,q,color)
    def photo(n):
        cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam
        adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/'images'/(n+'.png')),1400,1000)
    def save(n):
        p=out/'native'/(n+'.f3d');assert not p.exists();assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(p)))
        return {'path':str(p.relative_to(cad)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
    def normalized(q):
        b=H.bounds(q);return H.moved(q,*[-v for v in b['min']])
    try:
        put('build-status.json',{'state':'running'});ns['load']('cloud_sync').close_launcher(A.APP)
        ex=json.loads((cad/'assemblies/R30-serviceable/evidence/A43/export.json').read_text());source=cad/ex['target']
        assert hashlib.sha256(source.read_bytes()).hexdigest()==ex['sha256']
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(source)));C.activate()
        def get(n):return M.copy(next(o for o in A.ROOT.occurrences if o.component.name==n).bRepBodies.item(0))
        frame=get('AD-R30A34_GUIDE_S1');detector=get('AD-R30_B3_S1_B3_07_detector_mount');flip=get('AD-R30A16_FRAME_S1')
        module=[(o.component.name,M.copy(b)) for o in A.ROOT.occurrences if o.component.name.startswith('AD-R30_B3_S1_') for b in o.bRepBodies]
        assert A.APP.activeDocument.close(False)
        new('AgentDock_P05_A43_ButtonAssembly');add('P05_integral_support',M.copy(frame))
        for n,q in module:add(n,q,'orange' if 'slider' in n or 'spring' in n else 'blue')
        photo('P05_button_assembly');rows=G.rows(A.ROOT);assembly=save('AgentDock_P05_A43_ButtonAssembly');assert A.APP.activeDocument.close(False)
        new('AgentDock_P05_A43_PrintParts');variants=[]
        for n,body,deg,axis,xy in [
            ('B4_01_support_X',frame,-90,(0,1,0),(20,35)),
            ('B4_01_support_Y',frame,90,(1,0,0),(105,35)),
            ('B4_07_detector_bridge',detector,-90,(1,0,0),(195,35)),
            ('F42_integral_flip_frame_Y',flip,90,(1,0,0),(25,125))]:
            q=M.copy(body);H.rotated(q,deg,axis);normalized(q);b=add(n,M.copy(q));bounds=H.bounds(q)
            opt=A.DESIGN.exportManager.createSTLExportOptions(b,str(out/'stl'/(n+'.stl')));opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh;assert A.DESIGN.exportManager.execute(opt)
            R.replace_body_in_place(b,H.moved(q,*xy,0));variants.append({'name':n,'rotation_deg':deg,'axis':axis,'bounds_mm':bounds,'scale':1})
        # Test-only 4 mm lid patch reproduces the current aperture; it is held by
        # the test fixture, not attached through the removed guide screw holes.
        coupon=H.box(0,0,0,56,48,4);H.cut(coupon,H.box(15.6,9.6,-.1,24.8,24.8,4.2));b=add('B4_14_lid_gauge',coupon)
        opt=A.DESIGN.exportManager.createSTLExportOptions(b,str(out/'stl/B4_14_lid_gauge.stl'));opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh;assert A.DESIGN.exportManager.execute(opt)
        R.replace_body_in_place(b,H.moved(M.copy(coupon),180,130,0))
        photo('P05_fixed_parts');partsrows=G.rows(A.ROOT);parts=save('AgentDock_P05_A43_PrintParts');assert A.APP.activeDocument.close(False)
        for record,want in ((assembly,rows),(parts,partsrows)):
            assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/record['path'])));C.activate();assert sig(G.rows(A.ROOT))==sig(want);R.check_current_only(A.ROOT,[]);assert A.APP.activeDocument.close(False)
        put('design.json',{'source_native':ex['target'],'source_sha256':ex['sha256'],'natives':[assembly,parts],'variants':variants,'reopen_pass':True,'remaining_documents':A.APP.documents.count,'physical_validation':False,'original_button_printed_instances':21,'new_button_printed_instances':19,'scope':'Original R29 button kit except integral A43 support, integral detector bridge and 4 mm lid aperture gauge. Select only one support orientation. Flip frame is manufacturing study, not next-day print selection. Assembly view omits unplaced print pins; the print kit retains them.'})
        (out/'evidence/executed-builder.py').write_bytes(Path(__file__).read_bytes());put('build-status.json',{'state':'complete','remaining_documents':A.APP.documents.count});A.APP.userInterface.messageBox('P05 current support and detector trial extracted. Two natives saved/reopened/closed; no new mechanism.')
    except Exception:
        put('build-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
