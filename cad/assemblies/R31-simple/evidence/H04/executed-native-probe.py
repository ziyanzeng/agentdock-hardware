"""Check a catalog cable candidate against the saved A09 without changing it."""
from pathlib import Path
import json,hashlib,traceback
import adsk
import adsk.core as core

def run(ns):
    A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
    out=cad/'assemblies/R31-simple/evidence/H04'
    def put(n,v):(out/n).write_text(json.dumps(v,indent=2)+'\n')
    S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
    F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
    G=ns['load']('r30_service');G.H=H
    try:
        put('native-status.json',{'state':'running'})
        ns['load']('cloud_sync').close_launcher(A.APP,require_empty=True)
        data=json.loads((out/'main-152mm-family.json').read_text());path=cad/data['source_native']
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(path)))
        C.activate();before=G.rows(A.ROOT);fixed=S.visible();results=[]
        for route in data['candidates']:
            hits=[]
            for i,b in enumerate(route['boxes']):
                q=M.createBox(core.OrientedBoundingBox3D.create(A.point(*b['center']),core.Vector3D.create(*b['d']),core.Vector3D.create(*b['w']),*[v/10 for v in b['size']]))
                rest=[r for r in fixed if not (b['s_range'][0]<2 and r[0].startswith('AD-EC-FFC_MAIN_J13_')) and not (b['s_range'][1]>route['length']-2 and r[0].startswith('AD-R31_VOICE_A_R31:1/003_lock_'))]
                hits.extend(F.pairs([(str(i),q,H.bounds(q))],rest))
            results.append({'external_length_mm':route['length'],'box_count':len(route['boxes']),'hits':hits,'clear':not hits})
            put('native-clearance.json',{'source_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'routes':results,'physical_validation':False})
            adsk.doEvents()
        # Show only the boards, control structure and a temporary cable surface.
        states=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
        route=next(r for r in data['candidates'] if r['length']==147);grid=route['surface_grid'];verts=[p for row in grid for p in row];cols=len(grid[0]);tris=[]
        for i in range(len(grid)-1):
            for j in range(cols-1):
                a=i*cols+j;b=a+cols;tris.extend([a,a+1,b+1,a,b+1,b])
        A.colors();o,c=A.component('TEMP_MAIN_FFC_147mm_EXTERNAL','DISPOSABLE_VISUAL_ONLY')
        body=c.meshBodies.addByTriangleMeshData([v/10 for p in verts for v in p],tris,[],[]);body.appearance=A.COLORS['orange']
        for occ,_ in states:occ.isLightBulbOn=occ.component.name.startswith(('AD-PCB-MAIN','AD-EC-FFC_MAIN','AD-R31_VOICE_A','AD-R31_CONTROL','AD-R30A15_MIC'))
        cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType
        cam.eye=A.point(260,-180,180);cam.target=A.point(150,35,25);cam.upVector=core.Vector3D.create(0,0,1);cam.setExtents(22,16);cam.isSmoothTransition=False
        A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh();A.APP.activeViewport.saveAsImageFile(str(out/'main-route-147.png'),1600,1100)
        assert o.deleteMe()
        for occ,on in states:occ.isLightBulbOn=on
        assert ns['load']('r30_shell_check').signature(G.rows(A.ROOT))==ns['load']('r30_shell_check').signature(before)
        assert A.APP.activeDocument.close(False)
        (out/'executed-native-probe.py').write_bytes(Path(__file__).read_bytes())
        put('native-status.json',{'state':'complete','unchanged_source':True,'clear_external_lengths_mm':[r['external_length_mm'] for r in results if r['clear']]})
        A.APP.userInterface.messageBox('Main FFC candidate review complete; saved A09 unchanged. Results in H04.')
    except Exception:
        e=traceback.format_exc();put('native-status.json',{'state':'failed','error':e});A.APP.userInterface.messageBox(e)
