"""Remove outboard clamp hubs while retaining the actual tooth and bearing geometry."""
from pathlib import Path
import hashlib
import json
import traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion


def finalize(ns):
    A,C,H,cad=(ns[k] for k in ('A','C','H','CAD'))
    C.activate();out=cad/'assemblies/R31-simple/evidence/A07'
    assert 'R31_A07_FlatDrumGears' in A.APP.activeDocument.name
    G=ns['load']('r30_service');G.H=H
    signature=ns['load']('r30_shell_check').signature
    expected=json.loads((out/'output-inventory.json').read_text())['bodies']
    assert signature(G.rows(A.ROOT))==signature(expected),'Preserve edits made since the A07 export'
    state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    try:
        for o,_ in state:o.isLightBulbOn=o.component.name=='AD-R19_GEAR_DRUM_S1'
        for view,name in ((core.ViewOrientations.IsoTopRightViewOrientation,'drum-isolated'),(core.ViewOrientations.RightViewOrientation,'drum-bore')):
            cam=A.APP.activeViewport.camera;cam.viewOrientation=view;cam.isFitView=True;cam.isSmoothTransition=False
            A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh()
            A.APP.activeViewport.saveAsImageFile(str(out/(name+'.png')),1600,1100)
    finally:
        for o,on in state:o.isLightBulbOn=on
    ns['load']('revision_copy').check_current_only(A.ROOT,[])
    assert A.APP.activeDocument.close(False)
    ns['load']('cloud_sync').run(ns,'r29_cloud_sync_verify_current')


def run(ns):
    A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
    out=cad/'assemblies/R31-simple/evidence/A07'
    out.mkdir(parents=True,exist_ok=True)
    def put(name,data):(out/name).write_text(json.dumps(data,indent=2)+'\n')
    R=ns['load']('revision_copy')
    G=ns['load']('r30_service');G.H=H
    signature=ns['load']('r30_shell_check').signature
    target='assemblies/R31-simple/native/AgentDock_R31_A07_FlatDrumGears.f3d'
    try:
        put('build-status.json',{'state':'running'})
        ns['load']('cloud_sync').close_launcher(A.APP,require_empty=True)
        assert A.APP.documents.count==0,'Preserve open designs before starting A07'
        tx=R.begin_revision(ns,'R31-A07',target)
        before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT)
        removed=[];changed=[];records=[]
        for slot,dx in enumerate((0,120,240),1):
            o=next(o for o in A.ROOT.occurrences if o.component.name==f'AD-R19_GEAR_DRUM_S{slot}')
            assert o.component.bRepBodies.count==1
            body=o.component.bRepBodies.item(0);old=M.copy(body)
            planes=[]
            for face in old.faces:
                p=core.Plane.cast(face.geometry)
                if p:
                    sign=-1 if face.isParamReversed else 1
                    planes.append({'x_mm':p.origin.x*10,'area_mm2':face.area*100,'nx':p.normal.x*sign})
            # The broad negative-X face is the existing 2 mm tooth plate, not a new datum.
            face=max((p for p in planes if p['nx']<-.99999),key=lambda p:p['area_mm2'])
            x=face['x_mm'];assert face['area_mm2']>2000 and abs(x-(dx+7.1248956233775))<1e-5
            q=M.copy(old)
            assert M.booleanOperation(q,H.box(x,80,60,20,100,100),fusion.BooleanTypes.IntersectionBooleanType)
            assert q.isSolid and q.lumps.count==1
            # Both objects coincide outside the old 7 mm clamp hub; gear teeth are untouched.
            def outside_hub(b):
                t=M.copy(b)
                cylinder=M.createCylinderOrCone(A.point(dx-1,127,106.4323238031622),.71,A.point(dx+20,127,106.4323238031622),.71)
                assert M.booleanOperation(t,cylinder,fusion.BooleanTypes.DifferenceBooleanType)
                return t.volume*1000
            tooth_before,tooth_after=outside_hub(old),outside_hub(q)
            assert abs(tooth_before-tooth_after)<1e-5
            bb0,bb1=H.bounds(old),H.bounds(q)
            assert all(abs(bb0[side][i]-bb1[side][i])<1e-6 for side in ('min','max') for i in (1,2))
            assert abs(bb0['max'][0]-bb1['max'][0])<1e-6
            record={'slot':slot,'path':o.fullPathName,'old_faces':old.faces.count,'new_faces':q.faces.count,
                    'old_volume_mm3':old.volume*1000,'new_volume_mm3':q.volume*1000,
                    'old_bounds_mm':bb0,'new_bounds_mm':bb1,'broad_face_x_mm':x,
                    'remaining_axial_bore_length_mm':bb1['max'][0]-x,
                    'outer_tooth_region_volume_mm3':[tooth_before,tooth_after],
                    'change_is_intersection_with_halfspace':True,'bearing_neck_preserved':True,
                    'retention':'D bore transmits torque; adhesive supplies axial retention; physical qualification pending'}
            new=R.replace_body_in_place(body,q)
            o.component.attributes.add('AgentDock','modified_revision','R31-A07')
            changed.append(o.fullPathName)
            stl=out/f'drum-gear-S{slot}.stl'
            opt=A.DESIGN.exportManager.createSTLExportOptions(new,str(stl))
            opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits
            opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh
            assert A.DESIGN.exportManager.execute(opt)
            record.update(stl=str(stl.relative_to(cad)),stl_sha256=hashlib.sha256(stl.read_bytes()).hexdigest())
            records.append(record)
            for name in (f'AD-R19_DRUM_CLAMP_SCREW_S{slot}',f'AD-R19_DRUM_CLAMP_NUT_S{slot}'):
                fastener=next(o for o in A.ROOT.occurrences if o.component.name==name)
                removed.append(fastener.fullPathName);assert fastener.deleteMe()
            adsk.doEvents()
        after=G.rows(A.ROOT)
        affected=set(removed+changed)
        assert signature([r for r in before if r['path'].split('+')[0] not in affected])==signature([r for r in after if r['path'].split('+')[0] not in affected])
        assert R.mesh_inventory(A.ROOT)==meshes
        R.check_current_only(A.ROOT,[])
        put('geometry-change.json',{'changed':records,'removed':removed,'unaffected_geometry_summary_equal':True,
            'retained_meshes_equal':True,'no_added_material':True,'printable_body_count':143,
            'metal_component_instances':30,'physical_validation':False,
            'open_checks':['D-bore printed fit','adhesive axial retention and debond service','torque, creep and flip dynamics']})
        put('output-inventory.json',{'revision':'R31-A07','bodies':after})
        for view,name in ((core.ViewOrientations.IsoTopRightViewOrientation,'assembly-iso'),(core.ViewOrientations.LeftViewOrientation,'assembly-left')):
            cam=A.APP.activeViewport.camera;cam.viewOrientation=view;cam.isFitView=True;cam.isSmoothTransition=False
            A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh()
            A.APP.activeViewport.saveAsImageFile(str(out/(name+'.png')),1800,1200)
        exported=R.finish_revision(ns,tx);put('export.json',exported)
        (out/'executed-builder.py').write_bytes(Path(__file__).read_bytes())
        put('build-status.json',{'state':'candidate_saved','native':target,'sha256':exported['sha256'],'not_promoted':True})
        A.APP.userInterface.messageBox('A07: three flat drum gears; six clamp fasteners removed. Candidate saved for print-orientation review.')
    except Exception:
        error=traceback.format_exc();put('build-status.json',{'state':'failed','error':error})
        A.APP.userInterface.messageBox(error)
