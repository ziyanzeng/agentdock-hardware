"""Review the open R31 native against motion and connector space reservations."""
from pathlib import Path
import hashlib
import json
import math
import re
import traceback
import adsk
import adsk.core as core


def run(ns):
    A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
    C.activate()
    revision=re.search(r'R31_(A\d+)_PostsBeamsPanels',A.APP.activeDocument.name).group(1)
    out=cad/'assemblies/R31-simple/evidence'/revision
    def put(name,data):(out/name).write_text(json.dumps(data,indent=2)+'\n')
    G=ns['load']('r30_service');G.H=H
    S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
    F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
    signature=ns['load']('r30_shell_check').signature
    states=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    original_camera=A.APP.activeViewport.camera
    def cx(x,y,z,r,length):return M.createCylinderOrCone(A.point(x,y,z),r/10,A.point(x+length,y,z),r/10)
    def check(name,q,rest):return {'name':name,'bounds':H.bounds(q),'hits':F.pairs([(name,q,H.bounds(q))],rest)}
    def cover(path):return path.startswith(('AD-R30A14_FRONT_','AD-R30A29_FRONT_','AD-R30A14_REAR_'))
    def shot(name,keep,eye=None,target=None,extent=None):
        for o,on in states:o.isLightBulbOn=on and keep(o.component.name)
        cam=A.APP.activeViewport.camera
        cam.cameraType=core.CameraTypes.OrthographicCameraType
        cam.isSmoothTransition=False
        if eye:
            cam.eye=A.point(*eye);cam.target=A.point(*target);cam.upVector=core.Vector3D.create(0,0,1);cam.setExtents(*extent)
        else:cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True
        A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh()
        assert A.APP.activeViewport.saveAsImageFile(str(out/(name+'.png')),1800,1200)
        for o,on in states:o.isLightBulbOn=on
    try:
        put('review-status.json',{'state':'running'})
        inventory=json.loads((out/'output-inventory.json').read_text())['bodies']
        assert signature(G.rows(A.ROOT))==signature(inventory),'Open model differs from the saved candidate'
        fixed=S.visible()
        delta=json.loads((out/'delta.json').read_text())
        paths=set(delta['new_components']+delta['modified_components'])
        changed=[r for r in fixed if r[0].split('/')[0] in paths]
        structural=[r for r in changed if not r[0].startswith('AD-R26_INDEX_HUB_')]
        # Exclude only the retained release tongue from the free-rotation clearance check.
        # Contact with that tongue is functional and still needs actual flip testing.
        for j,(name,b,bb) in enumerate(structural):
            if name.startswith('AD-R31_FLIP_TOP_BEAM_'):
                slot=int(name.split(':')[0].rsplit('_',1)[1]);dx=(slot-1)*120
                q=M.copy(b);H.cut(q,H.box(dx+53.549,118.099,132.8,6.002,2.302,10.301))
                structural[j]=(name,q,H.bounds(q))
        rotations=[]
        for slot,dx in enumerate((0,120,240),1):
            leaves=[r for r in fixed if r[0].startswith(f'AD-MA-105_COMPACT_FLIP_SLOT{slot}:') and 'Tall_leaf_' in r[0]]
            assert len(leaves)==24
            axis=next(r for r in fixed if r[0].startswith(f'AD-R19_D_SHAFT_S{slot}:'))
            z=(axis[2]['min'][2]+axis[2]['max'][2])/2
            radius=max(math.hypot(v.geometry.y*10-127,v.geometry.z*10-z) for _,b,_ in leaves for v in b.vertices)
            # An additional 0.3 mm radial and 0.2 mm axial allowance encloses the leaf edges.
            q=cx(dx+15.35,127,z,radius+.3,82.4)
            row=check(f'S{slot}_leaf_full_rotary_reserve',q,structural);row['maximum_vertex_radius_mm']=radius;rotations.append(row)
            for name in ('GEAR_MOTOR','GEAR_DRUM','GEAR_IDLER'):
                r=next(r for r in fixed if f'_{name}_S{slot}:' in r[0])
                bb=r[2];y=(bb['min'][1]+bb['max'][1])/2;zz=(bb['min'][2]+bb['max'][2])/2
                rad=max(bb['max'][1]-y,bb['max'][2]-zz)+.2
                rotations.append(check(f'S{slot}_{name}_rotary_reserve',cx(bb['min'][0],y,zz,rad,bb['max'][0]-bb['min'][0]),structural))
            rotations.append(check(f'S{slot}_index_hub_rotary_reserve',cx(dx+102.1,127,z,10.2,6.25),structural))
            adsk.doEvents()
        put('rotary-reserves.json',{'checks':rotations,'pass':not any(r['hits'] for r in rotations),'scope':'Changed geometry; full cylindrical reserves. Original release tongue excluded, gear meshing and gravity-driven leaf sequence unqualified.','physical_validation':False})
        cards=[]
        for i,x in enumerate((60,180,300),1):
            cards.append(check(f'card_{i}_vertical_extraction',H.box(x-16,80,26,32,3,160),[r for r in fixed if not r[0].startswith(f'AD-R31_NFC_CARD_{i}:')]))
        put('card-extraction.json',{'checks':cards,'pass':not any(r['hits'] for r in cards),'scope':'Continuous straight 100 mm withdrawal of nominal 32 x 60 x 3 mm card; no NFC tag installed'})
        covers=[]
        for side,x,w in (('L',-.8,180.7),('R',180.1,180.7)):
            q=H.box(x,-.8,68,w,95.8,154)
            for xx in (60,180,300,229):H.cut(q,H.box(xx-15.2,21.8,67.9,30.4,30.4,154.2))
            for xx in (60,180,300):H.cut(q,H.box(xx-19.2,77.5,67.9,38.4,8.4,154.2))
            covers.append(check('front_'+side+'_vertical_lift_150',q,[r for r in fixed if not cover(r[0])]))
            q=H.box(x,95.5,68,w,85.3,154)
            for dx in (0,120,240):H.cut(q,H.box(dx+.8,95.4,67.9,116.4,68.1,154.2))
            covers.append(check('rear_'+side+'_vertical_lift_150',q,[r for r in fixed if not cover(r[0])]))
        put('cover-extraction.json',{'checks':covers,'pass':not any(r['hits'] for r in covers),'scope':'Continuous 150 mm vertical lift after releasing adhesive; no bonded-joint removal force qualification'})
        access=[]
        source=json.loads((cad/'assemblies/R30-serviceable/evidence/H01/ffc-access.json').read_text())
        for c in source['connectors']:
            entry=c['entry_reference_mm'];direction=c['outward_vector'];width=c['width_vector'];normal=c['board_outward_normal']
            corners=[[entry[k]+t*8*direction[k]+u*c['tail_envelope_width_mm']/2*width[k]+v*.175*normal[k] for k in range(3)] for t in (0,1) for u in (-1,1) for v in (-1,1)]
            lo=[min(v[k] for v in corners) for k in range(3)];hi=[max(v[k] for v in corners) for k in range(3)]
            access.append(check(c['connector']+'_straight_tail',H.box(*lo,*[hi[k]-lo[k] for k in range(3)]),fixed))
            bb=c['finger_reserve_bounds_mm'];lo=bb['min'];hi=bb['max']
            access.append(check(c['connector']+'_finger_reserve',H.box(*lo,*[hi[k]-lo[k] for k in range(3)]),[r for r in fixed if not cover(r[0])]))
        put('ffc-access.json',{'checks':access,'pass':not any(r['hits'] for r in access),'scope':'Existing connector datums, 8 mm straight tail and historical rectangular finger reserves; full main/Voice routing, actual insertion and cable continuity unqualified'})
        route_checks=[]
        family=json.loads((cad/'assemblies/R30-serviceable/evidence/H02/mic-selected-family.json').read_text())
        route_rest=[r for r in changed if not r[0].startswith('AD-R31_VOICE_A_R31:')]
        for route in family['candidates']:
            if route['length']>127:continue
            hits=[]
            for i,b in enumerate(route['boxes']):
                q=M.createBox(core.OrientedBoundingBox3D.create(A.point(*b['center']),core.Vector3D.create(*b['d']),core.Vector3D.create(*b['w']),*[v/10 for v in b['size']]))
                hits.extend(F.pairs([(f"{route['id']}_{i}",q,H.bounds(q))],route_rest))
            route_checks.append({'name':route['id'],'box_count':len(route['boxes']),'hits':hits})
            adsk.doEvents()
        put('mic-route-reserve.json',{'checks':route_checks,'pass':not any(r['hits'] for r in route_checks),'scope':'Inherited 115-127 mm developed MIC cable candidates against changed structural geometry; existing connector engagements excluded. Cable fit/bend/contact acceptance remains open.'})
        headers=[];controls=[];recess=[]
        imported=json.loads((out/'pcb-imports.json').read_text())
        for i,x in enumerate((60,180,300,229),1):
            pcb_z=next(p['translation_mm'][2] for p in imported if p['name']==f'PANEL_{i}')
            rest=[r for r in fixed if not r[0].startswith(f'AD-R31_PANEL_{i}:')]
            headers.append(check(f'panel_{i}_cable_entry',H.box(x-8,21,pcb_z-24.4,16,9,16),rest))
            controls.append(check(f'panel_{i}_upper_switch_envelope',H.box(x-4.55,37.75,pcb_z+1.6,9.1,8.5,14.3),rest))
            recess.append({'panel':i,'pcb_bottom_z_mm':pcb_z,'cover_top_z_mm':72,'nominal_PCB_top_recess_mm':72-pcb_z-1.6,'switch_body_top_z_mm':pcb_z+10.095,'released_tip_z_mm':pcb_z+15.795,'released_tip_above_cover_mm':pcb_z+15.795-72,'tip_above_cover_after_2_88_mm_stroke':pcb_z+15.795-2.88-72,'source':'Aligned TL2201 supplier STEP plus drawing P010354 H; nominal placement, no physical tolerance acceptance'})
        put('panel-access.json',{'connector_checks':headers,'control_checks':controls,'pass':not any(r['hits'] for r in headers+controls),'scope':'Nominal 16 x 9 x 16 mm downward plug/wire reserve; complete upper switch envelope including released position. Actual mating housing and force unqualified'})
        put('button-recess.json',{'panels':recess,'keycap':'Reserved for a later design; no cap or prototype made'})
        shot('assembly-iso-reviewed',lambda n:True)
        shot('internal-front',lambda n:not cover(n) and not n.startswith(('AD-R31_FRONT_WALL_','AD-R31_LEFT_WALL','AD-R31_RIGHT_WALL')), (430,-280,280),(180,90,65),(43,29))
        shot('internal-rear',lambda n:not cover(n) and not n.startswith(('AD-R31_REAR_WALL_','AD-R31_LEFT_WALL','AD-R31_RIGHT_WALL')), (430,380,270),(180,90,65),(43,29))
        frame=lambda n:n.startswith(('AD-R31_CONTROL_','AD-R31_FLIP_','AD-R31_HALL_SHELF_','AD-R31_NFC_GUIDE_','AD-R31_NFC_FRONT_','AD-R30A16_HALL_KEEPER_','AD-R30A34_BASE_','AD-R30A25_READER_FRAME_','AD-R30A21_DRIVER_CARRIER_','AD-R30A15_MIC_KEEPER'))
        shot('straight-structure',frame,(430,-280,280),(180,90,65),(43,29))
        shot('controls-and-FFC',lambda n:not cover(n) and not n.startswith(('AD-R31_FRONT_WALL_','AD-R31_LEFT_WALL','AD-R31_RIGHT_WALL')), (310,-130,230),(170,35,35),(27,18))
        ns['load']('revision_copy').check_current_only(A.ROOT,[])
        assert signature(G.rows(A.ROOT))==signature(inventory)
        put('review-status.json',{'state':'complete','native_geometry_unchanged':True,'pass':not any(r['hits'] for r in rotations+cards+covers+access+route_checks+headers+controls),'physical_validation':False,'native_sha256':hashlib.sha256((cad/'assemblies/R31-simple/native'/f'AgentDock_R31_{revision}_PostsBeamsPanels.f3d').read_bytes()).hexdigest()})
        (out/'executed-review.py').write_bytes(Path(__file__).read_bytes())
        A.APP.userInterface.messageBox(f'R31 {revision} motion/access review saved. Check review-status and native views before promotion.')
    except Exception:
        put('review-status.json',{'state':'failed','error':traceback.format_exc()});A.APP.userInterface.messageBox(traceback.format_exc())
    finally:
        for o,on in states:
            if o.isValid:o.isLightBulbOn=on
        A.APP.activeViewport.camera=original_camera
