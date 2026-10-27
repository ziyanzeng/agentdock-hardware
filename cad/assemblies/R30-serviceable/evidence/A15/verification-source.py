"""Read-only A15 checks with staged service and separate PCB/package acoustic gauges."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion

def run(ns,mode):
    A,C,H,M,CAD=(ns[k] for k in ('A','C','H','M','CAD'))
    ev=CAD/'assemblies/R30-serviceable/evidence/A15';out=ev.parent.parent
    def put(n,v):(ev/n).write_text(json.dumps(v,indent=2)+'\n')
    target='assemblies/R30-serviceable/native/AgentDock_R30_A15_FrontMic.f3d'
    def sig(rows):return sorted((r['path'],r['name'],tuple(round(x,5) for x in r['bounds']['min']+r['bounds']['max']),round(r['volume_mm3'],4),r['lumps'],r['solid']) for r in rows)
    try:
        put('verification-status.json',{'state':'running'})
        ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False);old=A.APP.activeDocument
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/target)))
        C.activate();A.colors();A.REPORT={};_,work=A.component('_A15_check_only');H.WORK=work
        F=ns['load']('r30_frontmic');F.A=A;F.C=C;F.H=H;F.M=M;F.CAD=CAD;F.EV=ev
        S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M;F.S=S
        G=ns['load']('r30_service');G.H=H
        actual=G.rows(A.ROOT);expected=json.loads((ev/'output-inventory.json').read_text())['bodies']
        put('reopen-actual.json',{'revision':'R30-A15','bodies':actual})
        equal=sig(actual)==sig(expected)
        put('reopen.json',{'native_sha256':hashlib.sha256((CAD/target).read_bytes()).hexdigest(),'expected_count':len(expected),'actual_count':len(actual),'visible_geometry_summary_equal':equal})
        assert equal,'Preserve and investigate archive-visible geometry mismatch'
        fixed=S.visible();pkg=[]
        for n,b,bb in fixed:
            if n.startswith('AD-R30A15_MIC_ELECTRONICS:') and 'Substrate' in n:
                for e in b.edges:
                    g=core.Circle3D.cast(e.geometry)
                    if g:pkg.append({'center_mm':[g.center.x*10,g.center.y*10,g.center.z*10],'diameter_mm':g.radius*20})
        put('package-port-native-circles.json',pkg)
        gauges=[]
        for label,diam,y,length in [('external_wall_gasket_and_PCB',.4,-.9,5.499),('MEMS_package_port',.2,4.599,.252)]:
            b=F.cy(F.PORTX,y,21.5,diam/2,length)
            gauges.append({'scope':label,'diameter_mm':diam,'y_span_mm':[y,y+length],'hits':F.pairs([(label,b,H.bounds(b))],fixed)})
        put('acoustic-staged-check.json',{'gauges':gauges,'pass':not any(g['hits'] for g in gauges),'reason_for_separate_gauges':'PCB aperture is 0.5 mm; the copied MEMS substrate has its own smaller port, measured independently from native circular edges. Original over-wide full-depth probe failure is retained.','physical_acoustic_performance':False})
        service=[]
        def movement(label,selected,excluded,axis,distance):
            movers=[r for r in fixed if selected(r[0])];rest=[r for r in fixed if not selected(r[0]) and not excluded(r[0])]
            samples=[]
            for j in range(41):
                delta=[0,0,0];delta[axis]=j*distance/40
                qs=[(n,H.moved(M.copy(b),*delta),None) for n,b,bb in movers];qs=[(n,b,H.bounds(b)) for n,b,bb in qs]
                samples.append({'translation_mm':delta,'hits':F.pairs(qs,rest)})
            service.append({'stage':label,'samples':samples,'pass':not any(r['hits'] for r in samples)})
            put('service-staged-check.json',{'stages':service,'state':'running'})
        isfront=lambda n:n.startswith('AD-R30A14_FRONT_')
        screw=lambda n:n.startswith('AD-R30A15_MIC_M3x8')
        nut=lambda n:n.startswith('AD-R30A15_MIC_M3_NUT')
        keeper=lambda n:n.startswith(('AD-R30A15_MIC_KEEPER:','AD-R30A15_MIC_EDGE_PAD_'))
        movement('1_remove_M3_screws_axially',screw,isfront,1,18)
        movement('2_remove_keeper_and_edge_pads',keeper,lambda n:isfront(n) or screw(n),1,12)
        movement('3_unplug_FFC_then_withdraw_MIC_PCB',F.movedmic,lambda n:isfront(n) or screw(n) or keeper(n),1,12)
        movement('optional_nut_withdrawal_to_right',nut,lambda n:isfront(n) or screw(n) or keeper(n) or F.movedmic(n),0,16)
        tool=[]
        for z in (8.5,34.5):
            b=F.cy(F.CX,13,z,3,55)
            tool.append({'z_mm':z,'diameter_mm':6,'length_mm':55,'hits':F.pairs([('driver',b,H.bounds(b))],[r for r in fixed if not isfront(r[0]) and not screw(r[0])])})
        put('service-staged-check.json',{'state':'complete','stages':service,'driver_access':tool,'pass':all(r['pass'] for r in service) and not any(r['hits'] for r in tool),'front_cover_removed':True,'FFC_disconnect_required_only_for_MIC_service':True,'printed_fit_and_manual_access_tested':False})
        # Native control bodies against the new mount/board, preserving own latch internals.
        new=[r for r in fixed if r[0].startswith('AD-R30A15_')];control=[]
        for code in ('B3','N3'):
            for slot in (1,2,3):
                own=f'AD-R30_{code}_S{slot}_';n,b,bb=next(r for r in fixed if r[0].startswith(own+code+'_02_'))
                for j in range(81 if code=='B3' else 101):
                    z=-j*.1 if code=='B3' else j*.5;q=H.moved(M.copy(b),0,0,z)
                    control.append({'part':n,'translation_z_mm':z,'hits':F.pairs([(n,q,H.bounds(q))],new)})
        put('control-motion.json',{'samples':control,'sample_count':len(control),'scope':'Actual B3/N3 solids against A15 changed parts only','pass':not any(r['hits'] for r in control)})
        states=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
        base=next(b for n,b,bb in fixed if n=='AD-R30A15_BASE_R:1/BASE_R');section=M.copy(base)
        assert M.booleanOperation(section,H.box(F.CX-17,-1,0,34,16,44),fusion.BooleanTypes.IntersectionBooleanType)
        _,cc=A.component('_A15_review_section');C.writebody(cc,'front_wall_section',section,'blue')
        for o,on in states:o.isLightBulbOn=on and o.component.name.startswith('AD-R30A15_MIC_')
        def photo(name,eye):
            cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType
            cam.eye=A.point(*eye);cam.target=A.point(F.CX,5,21.5);cam.upVector=core.Vector3D.create(0,0,1);cam.isFitView=False;cam.isSmoothTransition=False;cam.setExtents(6.5,5.0)
            A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh()
            assert A.APP.activeViewport.saveAsImageFile(str(out/'images'/name),1400,1100)
        photo('R30_A15_frontwall_inside.png',(F.CX+58,88,58))
        photo('R30_A15_frontwall_outside.png',(F.CX,-100,21.5))
        assert A.APP.activeDocument.close(False)
        if old and old.isValid:old.activate()
        put('verification-status.json',{'state':'complete','local_reopen_equal':equal,'acoustic_axial_clear':not any(g['hits'] for g in gauges),'service_stages_clear':all(r['pass'] for r in service),'control_poses_clear':not any(r['hits'] for r in control),'remaining_documents':A.APP.documents.count,'physical_validation':False})
        (ev/'verification-source.py').write_bytes(Path(__file__).read_bytes())
        A.APP.userInterface.messageBox('A15 staged verification complete; temporary document closed.')
    except Exception:
        put('verification-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
