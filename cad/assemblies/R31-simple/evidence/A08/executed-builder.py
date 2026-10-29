"""Consolidate floors, walls and straight posts into two bed-sized integral base halves."""
from pathlib import Path
import hashlib
import json
import traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion


def run(ns):
    A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
    out=cad/'assemblies/R31-simple/evidence/A08';out.mkdir(parents=True,exist_ok=True)
    def put(name,data):(out/name).write_text(json.dumps(data,indent=2)+'\n')
    R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H
    S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
    signature=ns['load']('r30_shell_check').signature
    target='assemblies/R31-simple/native/AgentDock_R31_A08_IntegralBaseHalves.f3d'
    def occurrence(name):return next(o for o in A.ROOT.occurrences if o.component.name==name)
    try:
        put('build-status.json',{'state':'running'})
        ns['load']('cloud_sync').close_launcher(A.APP,require_empty=True)
        assert A.APP.documents.count==0
        tx=R.begin_revision(ns,'R31-A08',target)
        before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT);removed=[];changed=[];records=[];bodies=[]
        for side in ('L','R'):
            o=occurrence('AD-R30A34_BASE_'+side);q=M.copy(o.component.bRepBodies.item(0));initial=q.volume*1000
            names=[f'AD-R31_FRONT_WALL_{side}',f'AD-R31_REAR_WALL_{side}',f'AD-R31_{"LEFT" if side=="L" else "RIGHT"}_WALL']
            names += [f'AD-R31_CONTROL_POST_{j}' for j in ((1,) if side=='L' else (2,3))]
            expected_volume=initial
            for name in names:
                old=occurrence(name);assert old.component.bRepBodies.count==1
                member=M.copy(old.component.bRepBodies.item(0));expected_volume+=member.volume*1000
                assert M.booleanOperation(q,member,fusion.BooleanTypes.UnionBooleanType)
                removed.append(old.fullPathName);assert old.deleteMe()
            assert q.isSolid and q.lumps.count==1
            assert abs(q.volume*1000-expected_volume)<.001
            # Two short floor-edge bumps register Y and yaw. Both grow from the bed;
            # matching open-bottom notches avoid buried holes, separate pins and support.
            for y in (35,145):
                if side=='L':
                    H.union(q,H.box(179.8,y,0,2.3,6,3))
                else:
                    H.cut(q,H.box(180.0,y-.2,-.1,2.35,6.4,3.2))
            assert q.isSolid and q.lumps.count==1
            new=R.replace_body_in_place(o.component.bRepBodies.item(0),q)
            o.component.attributes.add('AgentDock','modified_revision','R31-A08')
            changed.append(o.fullPathName);bodies.append(M.copy(q))
            path=out/f'base-{side}.stl';opt=A.DESIGN.exportManager.createSTLExportOptions(new,str(path))
            opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh
            assert A.DESIGN.exportManager.execute(opt)
            records.append({'side':side,'path':o.fullPathName,'merged_components':names,'bounds_mm':H.bounds(new),
                'volume_mm3':new.volume*1000,'faces':new.faces.count,'solid':new.isSolid,'lumps':new.lumps.count,
                'stl':str(path.relative_to(cad)),'stl_sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
        splice=occurrence('AD-R31_FLOOR_GLUE_SPLICE');removed.append(splice.fullPathName);assert splice.deleteMe()
        assert len(removed)==10
        after=G.rows(A.ROOT);affected=set(changed+removed)
        assert signature([r for r in before if r['path'].split('+')[0] not in affected])==signature([r for r in after if r['path'].split('+')[0] not in affected])
        assert R.mesh_inventory(A.ROOT)==meshes
        R.check_current_only(A.ROOT,[])
        # Only the registration bumps add space; the other surfaces exactly union prior members.
        left,right=bodies
        gaps=[]
        for distance in (0,.2,.5,1,2,3,5,10):
            moved=H.moved(M.copy(right),distance,0,0)
            gaps.append({'right_offset_x_mm':distance,'intersection_mm3':S.vol(left,moved)})
        assert all(r['intersection_mm3']<1e-5 for r in gaps)
        fixed=S.visible();hits=[]
        for side,q in zip(('L','R'),bodies):
            for name,b,bb in fixed:
                if name.startswith(tuple(changed)) or not S.overlaps(H.bounds(q),bb):continue
                volume=S.vol(q,b)
                if volume>1e-4:hits.append({'base':side,'other':name,'volume_mm3':volume})
        assert not hits,hits
        put('base-consolidation.json',{'revision':'R31-A08','halves':records,'removed_components':removed,
            'body_count_delta':-10,'printed_body_count':133,'metal_component_instances':30,
            'whole_base_plan_mm':[361.6,181.6],'bed_plan_mm':[256,256],
            'alignment':{'type':'two short rectangular floor-edge bumps','positions_y_mm':[35,145],
                'male_projection_from_left_edge_mm':2.2,'male_width_mm':6,'male_height_mm':3,
                'nominal_seam_gap_mm':.2,'socket_lateral_clearance_per_side_mm':.2,'socket_end_clearance_mm':.25,
                'z_alignment':'Place both flat bottoms on a common flat surface while bonding'},
            'assembly':'Bring the two integral base halves together along X and bond the single middle seam.',
            'unaffected_geometry_summary_equal':True,'retained_meshes_equal':True,'static_hits':hits,
            'assembly_offsets':gaps,'physical_validation':False})
        put('output-inventory.json',{'revision':'R31-A08','bodies':after})
        state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
        try:
            for o,_ in state:o.isLightBulbOn=o.fullPathName in changed
            cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;cam.isSmoothTransition=False
            A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh()
            A.APP.activeViewport.saveAsImageFile(str(out/'integral-base-halves.png'),1800,1200)
        finally:
            for o,on in state:o.isLightBulbOn=on
        cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True
        A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh()
        A.APP.activeViewport.saveAsImageFile(str(out/'assembly-iso.png'),1800,1200)
        exported=R.finish_revision(ns,tx);put('export.json',exported)
        (out/'executed-builder.py').write_bytes(Path(__file__).read_bytes())
        put('build-status.json',{'state':'candidate_saved','native':target,'sha256':exported['sha256'],'not_promoted':True})
        A.APP.userInterface.messageBox('A08: two integral base halves with floor-edge locating bumps. Ten separate printed members removed.')
    except Exception:
        error=traceback.format_exc();put('build-status.json',{'state':'failed','error':error})
        A.APP.userInterface.messageBox(error)


def finalize(ns):
    A,C,H,cad=(ns[k] for k in ('A','C','H','CAD'))
    C.activate();assert 'R31_A08_IntegralBaseHalves' in A.APP.activeDocument.name
    G=ns['load']('r30_service');G.H=H
    expected=json.loads((cad/'assemblies/R31-simple/evidence/A08/output-inventory.json').read_text())['bodies']
    signature=ns['load']('r30_shell_check').signature
    assert signature(G.rows(A.ROOT))==signature(expected),'Preserve edits made since the A08 export'
    ns['load']('revision_copy').check_current_only(A.ROOT,[])
    assert A.APP.activeDocument.close(False)
    ns['load']('cloud_sync').run(ns,'r29_cloud_sync_verify_current')
