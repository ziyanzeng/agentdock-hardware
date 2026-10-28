"""Extract the A41 guide interfaces at 1:1 scale and export one repeated cap."""
from pathlib import Path
import json,hashlib,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion


def run(ns):
    A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
    out=cad/'prototypes/P04-mic-guides'
    for f in ('native','stl','images','evidence'):(out/f).mkdir(parents=True,exist_ok=True)
    def put(n,v):(out/'evidence'/n).write_text(json.dumps(v,indent=2)+'\n')
    R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H;sig=ns['load']('r30_shell_check').signature
    def new(name):
        A.APP.documents.add(core.DocumentTypes.FusionDesignDocumentType);C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType
        A.DESIGN.unitsManager.distanceDisplayUnits=fusion.DistanceUnits.MillimeterDistanceUnits
        A.APP.activeDocument.name=name;A.REPORT={};A.colors()
    def add(n,b,color):
        _,c=A.component(n,'P04_EXACT_SCALE_TRIAL_NOT_PHYSICAL_ACCEPTANCE');return C.writebody(c,n,b,color)
    def photo(n):
        cam=A.APP.activeViewport.camera;cam.eye=A.point(278,86,86);cam.target=A.point(214,28,24);cam.upVector=core.Vector3D.create(0,0,1);cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.isSmoothTransition=False;cam.setExtents(7,6);A.APP.activeViewport.camera=cam
        adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/'images'/(n+'.png')),1400,1100)
    def export(n):
        p=out/'native'/(n+'.f3d');assert not p.exists()
        assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(p)))
        return {'path':str(p.relative_to(cad)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
    try:
        put('build-status.json',{'state':'running'})
        ns['load']('cloud_sync').close_launcher(A.APP)
        ex=json.loads((cad/'assemblies/R30-serviceable/evidence/A41/export.json').read_text());source=cad/ex['target']
        assert hashlib.sha256(source.read_bytes()).hexdigest()==ex['sha256']
        assert json.loads((source.parent.parent/'evidence/A41/reopen.json').read_text())['pass']
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(source)));C.activate()
        body=lambda n:next(o for o in A.ROOT.occurrences if o.component.name==n).bRepBodies.item(0)
        base=M.copy(body('AD-R30A34_BASE_R'));roi=[198,16,0,22,30,30]
        assert M.booleanOperation(base,H.box(*roi),fusion.BooleanTypes.IntersectionBooleanType)
        assert base.isSolid and base.lumps.count==1
        a=M.copy(body('AD-R30A41_CAP_A'));b=M.copy(body('AD-R30A41_CAP_B'))
        aa=H.moved(M.copy(a),-207.9,-32.1,-23)
        bb=M.copy(b);H.rotated(bb,90,(1,0,0));H.moved(bb,-211.9,27.4,-20)
        difference=M.copy(aa);H.cut(difference,M.copy(bb));reverse=M.copy(bb);H.cut(reverse,M.copy(aa))
        assert abs(difference.volume)*1000<1e-5 and abs(reverse.volume)*1000<1e-5
        ties=[(n,M.copy(body('AD-R30A41_'+n))) for n in ('TIE_A_RESERVE','TIE_B_RESERVE')]
        mesh=json.loads((cad/'assemblies/R30-serviceable/evidence/H02/mic-selected-mesh.json').read_text())
        assert A.APP.activeDocument.close(False)
        new('AgentDock_P04_A41_GuideInterfaces')
        add('P04_BASE_COUPON',M.copy(base),'blue');add('P04_CAP_A',M.copy(a),'orange');add('P04_CAP_B',M.copy(b),'orange')
        for n,q in ties:add(n,q,'black')
        _,c=A.component('MIC_RIBBON_REFERENCE_NOT_PRINTABLE','ACTUAL_CABLE_QUALIFICATION_OPEN')
        mb=c.meshBodies.addByTriangleMeshData([x/10 for p in mesh['vertices_mm'] for x in p],[i for t in mesh['triangles'] for i in t],[],[]);mb.name='MIC_RIBBON_REFERENCE_NOT_PRINTABLE';mb.appearance=A.COLORS['orange']
        photo('P04_assembled');review_rows=G.rows(A.ROOT);review_mesh=R.mesh_inventory(A.ROOT);review=export('AgentDock_P04_A41_GuideInterfaces');assert A.APP.activeDocument.close(False)
        new('AgentDock_P04_A41_PrintLayout');placements=[]
        pieces=[('P04_base',H.moved(M.copy(base),-198,-16,0),(100,105),'blue'),('P04_cap',M.copy(aa),(135,105),'orange'),('P04_cap',M.copy(aa),(145,105),'orange')]
        for i,(n,q,xy,color) in enumerate(pieces):
            localbounds=H.bounds(q);ob=add(n+'_'+str(i+1),M.copy(q),color)
            if i<2:
                stl=out/'stl'/(n+'.stl');opt=A.DESIGN.exportManager.createSTLExportOptions(ob,str(stl));opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh;assert A.DESIGN.exportManager.execute(opt)
            R.replace_body_in_place(ob,H.moved(q,*xy,0))
            placements.append({'name':n,'xy_mm':list(xy),'print_bounds_mm':localbounds})
        cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh();A.APP.activeViewport.saveAsImageFile(str(out/'images/P04_print_layout.png'),1400,1000)
        layout_rows=G.rows(A.ROOT);layout=export('AgentDock_P04_A41_PrintLayout');assert A.APP.activeDocument.close(False)
        for record,rows,mi in ((review,review_rows,review_mesh),(layout,layout_rows,[])):
            assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/record['path'])));C.activate()
            assert sig(G.rows(A.ROOT))==sig(rows);assert R.mesh_inventory(A.ROOT)==mi;R.check_current_only(A.ROOT,[]);assert A.APP.activeDocument.close(False)
        assert hashlib.sha256(source.read_bytes()).hexdigest()==ex['sha256']
        put('design.json',{'source_native':ex['target'],'source_sha256':ex['sha256'],'source_unchanged':True,'crop_box_xyz_whd_mm':roi,'scale':1,'identical_caps_bidirectional_boolean_verified':True,'cap_quantity':2,'placements':placements,'natives':[review,layout],'reopen_pass':True,'remaining_documents':A.APP.documents.count,'physical_validation':False,'purpose':'Hard-stop guide fit, tie routing, cable handling and cap service only; not full-base strength or electrical/acoustic qualification.'})
        (out/'evidence/executed-builder.py').write_bytes(Path(__file__).read_bytes())
        put('build-status.json',{'state':'complete','remaining_documents':A.APP.documents.count})
        A.APP.userInterface.messageBox('P04 exact A41 guide coupon and repeated cap exported; two natives reopened and closed. No printer started.')
    except Exception:
        put('build-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
