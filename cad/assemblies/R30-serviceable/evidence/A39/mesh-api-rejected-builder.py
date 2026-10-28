"""Keep a single developed MIC cable reference in a separately named review copy."""
from pathlib import Path
import json,hashlib,math,traceback
import adsk
import adsk.core as core


def run(ns):
    A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
    ev=cad/'assemblies/R30-serviceable/evidence/A39';ev.mkdir(parents=True,exist_ok=True)
    src=cad/'assemblies/R30-serviceable/evidence/H02'
    def put(n,v):(ev/n).write_text(json.dumps(v,indent=2)+'\n')
    R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H
    S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
    F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
    sig=ns['load']('r30_shell_check').signature
    target='assemblies/R30-serviceable/native/AgentDock_R30_A39_MicRibbon.f3d'
    try:
        put('build-status.json',{'state':'running'})
        data=json.loads((src/'mic-selected-family.json').read_text())
        qa=json.loads((src/'selected-native-clearance.json').read_text())
        assert all(r['clear'] for r in qa['routes'] if r['developed_external_length_mm']<=127)
        assert all(r['pass'] for r in json.loads((src/'self-and-mesh-qa.json').read_text())['routes'])
        tx=R.begin_revision(ns,'R30-A39',target);assert tx['parent_sha256']==data['source_sha256']
        before=G.rows(A.ROOT);fixed=S.visible();H.WORK=A.ROOT
        lower=next(r for r in data['candidates'] if r['length']==115)
        variable_start=lower['straight'][0]+math.pi/2*lower['radii'][0]
        variable_end=variable_start+lower['straight'][1]+math.pi*lower['radii'][1]+lower['straight'][2]
        reserves=[]
        for i,b in enumerate(lower['boxes']):
            q=M.createBox(core.OrientedBoundingBox3D.create(A.point(*b['center']),core.Vector3D.create(*b['d']),core.Vector3D.create(*b['w']),*[v/10 for v in b['size']]))
            # A global AABB extended 6 mm upwards contains every translated patch
            # on the variable U loop for external lengths 115..127 mm.
            if b['s_range'][1]>=variable_start and b['s_range'][0]<=variable_end:
                bd=H.bounds(q);lo=bd['min'];hi=bd['max'];q=H.box(*lo,hi[0]-lo[0],hi[1]-lo[1],hi[2]-lo[2]+6)
            reserves.append(('MIC_length_family_'+str(i),q,H.bounds(q)))
        checkfixed=[r for r in fixed if not r[0].startswith(('AD-EC-FFC_VOICE_J9_','AD-R30A15_MIC_ELECTRONICS:1/029_FH12-'))]
        hits=F.pairs(reserves,checkfixed)
        put('length-family-clearance.json',{'pass':not hits,'external_length_interval_mm':[115,127], 'hits':hits,'reserve_count':len(reserves),'engagement_unmeasured':True,'radius_unqualified':True})
        assert not hits,'Length-family swept reserve collision'
        payload=[r for r in fixed if r[0].startswith('AD-R30_B3_S2_') or (r[0].startswith('AD-R30A34_') and r[0].split(':')[0].endswith('_S2')) or r[0].startswith('AD-R30A19_REC_')]
        samples=[]
        for xyz in [(0,0,j) for j in range(81)]+[(0,-j,80) for j in range(2,111,2)]:
            h=F.translated_pairs(payload,reserves,xyz);samples.append({'translation_mm':xyz,'hits':h})
        put('selector-service.json',{'samples':samples,'pass':not any(r['hits'] for r in samples),'scope':'S2 rigid payload against developed MIC length-family envelope only; existing A38 solids check inherited. All selector/REC leads disconnected, MIC FFC stays in the prescribed shape.'})
        assert not any(r['hits'] for r in samples),'S2 module crosses MIC cable'
        mesh=json.loads((src/'mic-selected-mesh.json').read_text())
        A.colors();_,component=A.component('AD-R30A39_MIC_FFC_ROUTE_REFERENCE','NONPRINTABLE_CANDIDATE_ENGAGEMENT_RADIUS_STRAIN_RELIEF_OPEN')
        body=component.meshBodies.addByTriangleMeshData([v/10 for p in mesh['vertices_mm'] for v in p],[i for tr in mesh['triangles'] for i in tr],[],[])
        assert body and body.isClosed and body.isOriented
        body.name='MIC_FFC_119mm_external_6mm_width_reserve_NOT_PRINTABLE';body.appearance=A.COLORS['orange']
        mi=R.mesh_inventory(A.ROOT);assert len(mi)==1
        after=G.rows(A.ROOT);assert sig(before)==sig(after)
        put('output-inventory.json',{'revision':'R30-A39','bodies':after,'meshes':mi})
        put('geometry-check.json',{'pass':True,'unchanged_visible_brep_summaries':len(after),'added_meshes':1,'added_printed_parts':0,'added_fasteners':0,'mesh':mi,'physical_validation':False})
        # Isolate the real connector/board and current support for readable review.
        visibility=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
        keep=('AD-R30A39_','AD-R30A15_MIC_','AD-EC-FFC_VOICE_J9_','AD-R30A34_BRIDGE_R_S2')
        for o,on in visibility:o.isLightBulbOn=o.component.name.startswith(keep)
        for name,orientation in [('mic-route-iso',core.ViewOrientations.IsoTopRightViewOrientation),('mic-route-front',core.ViewOrientations.FrontViewOrientation)]:
            cam=A.APP.activeViewport.camera;cam.viewOrientation=orientation;cam.isFitView=True;cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam
            adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(ev/(name+'.png')),1400,1100)
        for o,on in visibility:o.isLightBulbOn=on
        cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;A.APP.activeViewport.camera=cam
        exported=R.finish_revision(ns,tx);put('export.json',exported)
        assert A.APP.activeDocument.close(False)
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/target)))
        C.activate();assert sig(after)==sig(G.rows(A.ROOT));assert R.mesh_inventory(A.ROOT)==mi;R.check_current_only(A.ROOT,[])
        assert A.APP.activeDocument.close(False)
        put('reopen.json',{'pass':True,'visible_brep_body_count':len(after),'mesh_count':1,'remaining_documents':A.APP.documents.count})
        (ev/'executed-builder.py').write_bytes(Path(__file__).read_bytes())
        put('build-status.json',{'state':'complete','sha256':exported['sha256'],'remaining_documents':A.APP.documents.count})
        A.APP.userInterface.messageBox('A39 independent copy saved and reopened; one MIC ribbon mesh, all existing solids unchanged. Cable qualification and strain relief remain open.')
    except Exception:
        error=traceback.format_exc()
        if A.APP.activeDocument and A.APP.activeDocument.name==Path(target).stem:
            from datetime import datetime,timezone
            p=ev/('rejected-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d')
            A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(p)));A.APP.activeDocument.close(False)
        put('build-status.json',{'state':'failed','error':error});A.APP.userInterface.messageBox(error)
