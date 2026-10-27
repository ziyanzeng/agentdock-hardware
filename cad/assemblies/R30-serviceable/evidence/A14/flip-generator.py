"""Simplify fixed Hall support and the removable top bridge; retain native moving parts."""
from pathlib import Path
import json
import adsk.core as core
import adsk.fusion as fusion

def modify(S):
    A,C,H,M=S.A,S.C,S.H,S.M
    report={'scope':'fixed Hall support and top bridge only','physical_validation':False,'hall_gap_adjustment':'Nominal sensor position retained; former continuous adjustment slots removed. Qualify actual magnetic gap before manufacturing selection.','modules':[]}
    def cylinder_x(x,y,z,r,length):return M.createCylinderOrCone(A.point(x,y,z),r/10,A.point(x+length,y,z),r/10)
    for slot,dx in enumerate((0,120,240),1):
        def old(name):return next(o for o in A.ROOT.occurrences if o.isVisible and o.component.name==name)
        fo=old(f'AD-R30_FRAME_S{slot}');co=old(f'AD-R13_CARRIAGE_S{slot}');bo=old(f'AD-R18_BRIDGE_S{slot}');coverold=old(f'AD-R13_COVER_S{slot}')
        frame=M.copy(fo.bRepBodies.item(0));carrier=M.copy(co.bRepBodies.item(0))
        # Remove the stacked slotted tab and its small nut bosses, retaining the proven package bezel and PCB edge stops.
        H.cut(carrier,H.box(dx+100,123,120.93,20,30,10))
        H.cut(carrier,H.box(dx+114.1,123,100,10,32,30))
        for zz in (105.729285670162,115.429285670162):
            H.union(carrier,H.box(dx+110.45,126.6,zz,3.65,4.7,5))
        H.cut(frame,H.box(dx+103.5,130.5,117,5.6,10.6,2.6))
        H.union(frame,H.box(dx+100.05,120,119.65,14.05,31.5,2.35))
        H.union(frame,carrier)
        # One broad accessible rear ear; the M3 nut is openly held by a spanner, with no printed hex pocket.
        H.union(frame,H.box(dx+100.05,149.9,119.65,16.4,10.1,2.35))
        H.union(frame,H.box(dx+114.1,151.5,112.5,2.35,8.5,9.5))
        H.cut(frame,cylinder_x(dx+114.0,155.5,116.0,1.8,2.6))
        cover=H.box(dx+116.45,124.5,105.429285670162,3.2,27,15.5)
        H.union(cover,H.box(dx+116.45,149.5,112.5,3.2,10.5,9.5))
        H.union(cover,H.box(dx+111.77,126,112.179285670162,4.8,2,2))
        for zz in (107.229285670162,118.229285670162):H.union(cover,H.box(dx+114.09,137,zz,2.5,6,.7))
        H.cut(cover,cylinder_x(dx+116.35,155.5,116.0,1.8,3.5))
        H.cut(cover,M.createCylinderOrCone(A.point(dx+119.1,155.5,116.0),.275,A.point(dx+117.85,155.5,116.0),.15))
        H.cut(cover,cylinder_x(dx+119.1,155.5,116.0,2.9,.65))
        H.cut(frame,H.box(dx+7.35,117.95,142.8,98.4,6.4,3.4))
        f=S.add(f'FRAME_S{slot}',frame);cv=S.add(f'HALL_KEEPER_S{slot}',cover)
        # Replace the oval pull ring and recessed bridge rails with one flat bar.
        # Keep the original central leaf-contact tongue exactly, rather than inventing a new release point.
        bridge=M.copy(bo.bRepBodies.item(0))
        assert M.booleanOperation(bridge,H.box(dx+53.55,118.1,132.9,6,2.3,10.2),fusion.BooleanTypes.IntersectionBooleanType)
        H.union(bridge,H.box(dx+7.55,118.15,143,98,6,3))
        for xx in (dx+7.55,dx+97.75):H.union(bridge,H.box(xx,121,143,7.8,8.5,3))
        for xx in (dx+11.25,dx+101.85):
            H.cut(bridge,H.cyl(xx,125.5,142.9,1.7,3.2))
            H.cut(bridge,M.createCylinderOrCone(A.point(xx,125.5,145.45),.275,A.point(xx,125.5,144.2),.15))
            H.cut(bridge,H.cyl(xx,125.5,145.45,2.9,.65))
        br=S.add(f'FLAT_BRIDGE_S{slot}',bridge,'orange')
        # M3 x 8 screw copied from an existing vendor STEP group, rotated without scaling.
        source=old(f'AD-R18_BRIDGE_SCREW_S{slot}_1')
        _,comp=A.component(f'AD-R30A14_HALL_SCREW_S{slot}','EXISTING_VENDOR_M3X8_RIGID_TRANSFORM_PROPOSED')
        mat=core.Matrix3D.create();mat.setWithCoordinateSystem(A.point(dx+119.5,155.5,116.0),core.Vector3D.create(0,0,-1),core.Vector3D.create(0,1,0),core.Vector3D.create(1,0,0))
        for b in source.bRepBodies:
            q=H.moved(M.copy(b),-(dx+11.25),-125.5,-145.85);assert M.transform(q,mat);C.writebody(comp,b.name,q,'gray')
        nutold=old(f'AD-R18_MOTOR_NUT_S{slot}_1')
        _,comp=A.component(f'AD-R30A14_HALL_NUT_S{slot}','EXISTING_DIMENSION_DERIVED_M3_NUT_PROPOSED')
        for b in nutold.bRepBodies:
            q=H.moved(M.copy(b),102.55,155.5-108.419589046988,116.0-50.0011554356244);C.writebody(comp,b.name,q,'gray')
        removed=[]
        for o in A.ROOT.occurrences:
            n=o.component.name
            if n in (fo.component.name,co.component.name,coverold.component.name,bo.component.name) or (n.startswith(('AD-R13_SCREW_','AD-R13_NUT_')) and n.endswith('_S'+str(slot))):
                removed.append(n);o.isLightBulbOn=False
        report['modules'].append({'slot':slot,'removed_components':removed,'old_fixed_frame_carriage_keeper_prints':3,'new_fixed_frame_keeper_prints':2,'old_Hall_screws_and_nuts':8,'new_Hall_screws_and_nuts':2,'new_M3_clearance_mm':3.6,'nut_trap':False,'Hall_service_scope':'remove the single-slot module for lateral tool access','bridge_contact_tongue':'original native solid cropped and retained; compliance and full leaf release remain physical tests','new_bridge_faces':br.faces.count,'old_bridge_faces':bo.bRepBodies.item(0).faces.count,'frame_bounds':H.bounds(f),'keeper_bounds':H.bounds(cv)})
    S.put('flip-simplification.json',report)
    (S.EV/'flip-generator.py').write_bytes(Path(__file__).read_bytes())
