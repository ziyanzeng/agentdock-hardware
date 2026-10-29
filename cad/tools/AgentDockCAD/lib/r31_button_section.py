"""Show the actual Fusion section analysis through a recessed slot switch."""
import json
import adsk
import adsk.core as core


def run(ns):
    A,C,cad=(ns[k] for k in ('A','C','CAD'))
    C.activate()
    assert 'R31_A06_PostsBeamsPanels' in A.APP.activeDocument.name
    out=cad/'assemblies/R31-simple/evidence/A06'
    plane=A.ROOT.xZConstructionPlane
    distance=(4.2-plane.geometry.origin.y)/plane.geometry.normal.y
    inp=A.DESIGN.analyses.sectionAnalyses.createInput(plane,distance)
    inp.isHatchShown=True
    section=A.DESIGN.analyses.sectionAnalyses.add(inp)
    section.name='R31 A06 button center Y42 mm'
    section.isLightBulbOn=True;A.DESIGN.analyses.isLightBulbOn=True
    cam=A.APP.activeViewport.camera
    cam.cameraType=core.CameraTypes.OrthographicCameraType
    cam.eye=A.point(60,-200,68);cam.target=A.point(60,42,68)
    cam.upVector=core.Vector3D.create(0,0,1)
    cam.isSmoothTransition=False;cam.setExtents(6,4)
    A.APP.activeViewport.camera=cam
    for i in (1,2):
        adsk.doEvents();A.APP.activeViewport.refresh()
        assert A.APP.activeViewport.saveAsImageFile(str(out/f'button-native-section-{i}.png'),1800,1200)
        if i==1:assert section.flip()
    (out/'section-view.json').write_text(json.dumps({'native_analysis':section.name,'plane_y_mm':42,'geometry_modified':False,'scope':'Supplier switch STEP in released pose; travel shown numerically in button-recess.json'},indent=2)+'\n')
