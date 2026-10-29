"""Replace A43 structural mechanisms with straight members around the checked R31 PCBs."""
from pathlib import Path
import hashlib
import json
import traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion


def run(ns):
    A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
    out=cad/'assemblies/R31-simple/evidence/A06'
    out.mkdir(parents=True,exist_ok=True)
    R=ns['load']('revision_copy')
    G=ns['load']('r30_service');G.H=H
    S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
    F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
    target='assemblies/R31-simple/native/AgentDock_R31_A06_PostsBeamsPanels.f3d'
    def put(name,data):(out/name).write_text(json.dumps(data,indent=2)+'\n')
    def occ(name):return next(o for o in A.ROOT.occurrences if o.component.name==name)
    def cx(x,y,z,r,length):
        return M.createCylinderOrCone(A.point(x,y,z),r/10,A.point(x+length,y,z),r/10)
    def cy(x,y,z,r,length):
        return M.createCylinderOrCone(A.point(x,y,z),r/10,A.point(x,y+length,z),r/10)
    added=[];removed=[];changed=[];prints=[]
    def add(name,q,kind='printed',color='blue'):
        assert q.isSolid,(name,'non-solid')
        if kind=='printed':assert q.lumps.count==1,(name,'disconnected',q.lumps.count)
        o,c=A.component('AD-R31_'+name,'R31_DIGITAL_CANDIDATE_NOT_PHYSICALLY_VALIDATED')
        b=C.writebody(c,name,q,color)
        added.append(o.fullPathName)
        if kind=='printed':prints.append({'name':name,'bounds_mm':H.bounds(b),'faces':b.faces.count})
        return b
    def replace(name,q):
        o=occ(name);changed.append(o.fullPathName)
        assert q.isSolid and q.lumps.count==1,(name,q.lumps.count)
        b=R.replace_body_in_place(o.component.bRepBodies.item(0),q)
        o.component.attributes.add('AgentDock','modified_revision','R31-A06')
        prints.append({'name':name,'bounds_mm':H.bounds(b),'faces':b.faces.count})
        return b
    def remove(o):
        removed.append(o.fullPathName)
        assert o.deleteMe()
    try:
        put('build-status.json',{'state':'running','stage':'preserve_and_copy'})
        ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False)
        if A.APP.documents.count:ns['save_and_close_session']()
        assert A.APP.documents.count==0
        tx=R.begin_revision(ns,'R31-A06',target)
        H.WORK=A.ROOT;A.colors();A.REPORT={}
        before=G.rows(A.ROOT)
        mesh_before=R.mesh_inventory(A.ROOT)
        tuples=S.visible()
        # Preserve the actual leaf-release tongues rather than inventing their timing.
        tongues=[]
        for i,dx in enumerate((0,120,240),1):
            q=M.copy(occ(f'AD-R30A14_FLAT_BRIDGE_S{i}').bRepBodies.item(0))
            assert M.booleanOperation(q,H.box(dx+53.55,118.1,132.9,6,2.3,10.2),fusion.BooleanTypes.IntersectionBooleanType)
            tongues.append(q)
        datums=json.loads((cad/'assemblies/R31-simple/evidence/interface-probe/retained-datums.json').read_text())
        frame=next(r for r in datums if r['component']=='AD-R30A16_FRAME_S1')
        shaft_z=next(c['origin_mm'][2] for c in frame['cylinders'] if abs(c['radius_mm']-5.1)<1e-6)
        motor_z=next(c['origin_mm'][2] for c in frame['cylinders'] if abs(c['radius_mm']-5.0)<1e-6)
        motor_holes=sorted({(c['origin_mm'][1],c['origin_mm'][2]) for c in frame['cylinders']
                            if abs(c['radius_mm']-1.7)<1e-6 and c['axis'][0]>.99 and c['origin_mm'][2]<60})
        idler=next(c['origin_mm'] for c in frame['cylinders'] if abs(c['radius_mm']-4.5)<1e-6)
        # Remove complete superseded root components from this separate native copy.
        prefixes=('AD-R30_B3_','AD-R30A34_GUIDE_','AD-R30A19_REC_',
                  'AD-R30_N3_','AD-R22_SCREW_','AD-R22_NUT_', 'AD-R30A25_N3_SLOT_',
                  'AD-R30A16_FRAME_','AD-FLIP_LOCK_', 'AD-R30A14_FLAT_BRIDGE_',
                  'AD-R18_BRIDGE_SCREW_','AD-R18_BRIDGE_NUT_',
                  'AD-R19_CAP_', 'AD-R30A14_HALL_SCREW_','AD-R30A16_HALL_NUT_',
                  'AD-R30A15_MIC_M3', 'AD-R30A29_VOICE_NUT_','AD-R30A29_VOICE_SCREW_',
                  'AD-R30A34_MAIN_NUT_','AD-R30A34_MAIN_SCREW_',
                  'AD-R19_INDEX_CLAMP_', 'AD-R26_MAGNET_CAP_', 'AD-R26_CAP_NUT_','AD-R26_CAP_SCREW_','AD-R26_KEYED_RESIN_')
        for o in list(A.ROOT.occurrences):
            n=o.component.name
            if n.startswith(prefixes) or n=='AD-PCB-VOICE_R04_ACTUAL' or (n.startswith('AD-EC-') and ('voice-a' in n or '_VOICE_' in n)):
                remove(o)
        put('removed-components.json',removed)
        put('build-status.json',{'state':'running','stage':'straight_floor_and_members'})
        # Two flat floors retain the original electronics datums, with straight locating posts.
        for side,x,w in (('L',-.8,180.7),('R',180.1,180.7)):
            q=H.box(x,-.8,0,w,181.6,3)
            holes=[(xx,yy,10,1.4) for xx in (13,103) for yy in (15,65)]
            holes += [(xx,yy,12,1.15) for xx in (141,193) for yy in (15,67)]
            for xx,yy,top,r in holes:
                if x<xx<x+w:
                    H.union(q,H.cyl(xx,yy,2.9,3.5,top-2.9))
                    H.union(q,H.cyl(xx,yy,top-.05,r,1.85))
            replace('AD-R30A34_BASE_'+side,q)
        add('FLOOR_GLUE_SPLICE',H.box(170,3,-2,20,174,2))
        for side,x,w in (('L',-.8,180.7),('R',180.1,180.7)):
            front=H.box(x,-.8,3,w,3.2,65)
            if side=='R':H.cut(front,cy(241.8,-.9,21.5,1.25,3.5))
            add('FRONT_WALL_'+side,front)
            add('REAR_WALL_'+side,H.box(x,177.6,3,w,3.2,65))
        left=H.box(-.8,2.4,3,3.2,175.2,65)
        H.cut(left,H.box(-1,34,9,6,19,10))
        add('LEFT_WALL',left)
        add('RIGHT_WALL',H.box(357.6,2.4,3,3.2,175.2,65))
        # These three posts avoid the boards and the outward MIC-FFC corridor.
        for j,x in enumerate((126,256,348),1):add(f'CONTROL_POST_{j}',H.box(x,34,3,8,12,48.4))
        for j,x,w in ((1,30,149.9),(2,180.1,175.9)):
            q=H.box(x,31,51.4,w,17,10)
            if j==2:H.union(q,H.box(214,31,61.3,30,17,6.1))
            for center in (60,180,300,229):
                H.cut(q,H.box(center-4,38.5,51.3,8,7,16.2 if center==229 else 10.2))
                for xx in (center-12,center+12):
                    if x<xx<x+w:H.union(q,H.cyl(xx,37,67.35 if center==229 else 61.35,1.15,1.85))
            add(f'CONTROL_BEAM_{j}',q)
        add('CONTROL_BEAM_GLUE_SPLICE',H.box(165,31,48.4,30,17,3))
        # Plain rectangular vertical plates/columns carry the retained axes directly to the floor.
        for i,dx in enumerate((0,120,240),1):
            q=H.box(dx+11.35,103,3,3.80,48,142)
            H.cut(q,cx(dx+11.25,127,shaft_z,5.1,4.1))
            H.cut(q,cx(dx+11.25,127,motor_z,5,4.1))
            for y,z in motor_holes:
                H.cut(q,cx(dx+11.25,y,z,1.7,4.1))
                H.cut(q,cx(dx+11.25,y,z,3.5,.30))
            H.cut(q,cx(dx+11.25,idler[1],idler[2],1.7,4.1))
            H.cut(q,cx(dx+12.75,idler[1],idler[2],3.3,2.9))
            H.cut(q,H.cyl(dx+13.2,125.5,142.1,1.7,3.0))
            add(f'FLIP_LEFT_PLATE_{i}',q)
            q=H.box(dx+97.85,117,3,3.85,20,142)
            H.cut(q,cx(dx+97.1,127,shaft_z,5.1,5.2))
            H.cut(q,H.cyl(dx+99.7,125.5,142.1,1.7,3.0))
            add(f'FLIP_RIGHT_COLUMN_{i}',q)
            add(f'FLIP_BOTTOM_BEAM_{i}',H.box(dx+15.15,117,3,82.7,20,5))
            q=H.box(dx+7.55,118.1,145,98,11.4,3)
            H.union(q,H.box(dx+53.55,118.1,143,6,2.3,2.1))
            H.union(q,tongues[i-1])
            for xx in (dx+13.2,dx+99.7):H.union(q,H.cyl(xx,125.5,142.3,1.5,2.8))
            add(f'FLIP_TOP_BEAM_{i}',q,color='orange')
            # One flat Hall backing with two rectangular clearance windows, plus a horizontal shelf.
            q=H.box(dx+113.89,123.5,105.43,2.5,28,17)
            H.cut(q,H.box(dx+113.8,124.9,110.6,2.8,10.8,5.2))
            H.cut(q,H.box(dx+113.8,145.1,108.9,2.8,3.5,8.6))
            replace(f'AD-R30A16_HALL_KEEPER_S{i}',q)
            add(f'HALL_SHELF_{i}',H.box(dx+101.7,135,119.5,12.19,16.5,2.93))
            # One round keyed hub with a rectangular glue pocket replaces cap/fastener geometry.
            q=cx(dx+102.1,127,shaft_z,10,6.25)
            bore=cx(dx+102,127,shaft_z,1.6,6.5)
            assert M.booleanOperation(bore,H.box(dx+101.9,125.9,shaft_z-2,6.7,4,4),fusion.BooleanTypes.IntersectionBooleanType)
            H.cut(q,bore)
            H.cut(q,H.box(dx+105.25,125.4,shaft_z+5.4,3.2,3.2,2.7))
            replace(f'AD-R26_INDEX_HUB_S{i}',q)
        put('build-status.json',{'state':'running','stage':'cards_and_flat_mounts'})
        for i,x in enumerate((60,180,300),1):
            guide=H.box(x-19,83.3,3,38,2.4,69)
            H.union(guide,H.box(x-19,77.7,23,38,5.6,3))
            for xx in (x-19,x+16.3):H.union(guide,H.box(xx,79.7,25.9,2.7,3.6,46.1))
            add(f'NFC_GUIDE_{i}',guide)
            add(f'NFC_FRONT_PLATE_{i}',H.box(x-19,77.7,26,38,2,41))
            add(f'NFC_CARD_{i}',H.box(x-16,80,26,32,3,60),color='orange')
            replace(f'AD-R30A25_READER_FRAME_S{i}',H.box(x-23,91.7,3,46,3,65))
            replace(f'AD-R30A21_DRIVER_CARRIER_S{i}',H.box(x-20,137,3,40,39,7.6))
        keeper=H.box(225.8,4.9,12,24,2.4,19)
        H.cut(keeper,H.box(225.7,4.8,14,21.1,2.6,15))
        for z in (12,29):H.union(keeper,H.box(225.8,2.4,z,24,2.6,2))
        replace('AD-R30A15_MIC_KEEPER',keeper)
        # Flat covers with only through openings, no concealed catches or dovetails.
        for name,x,w in (('AD-R30A14_FRONT_L',-.8,180.7),('AD-R30A29_FRONT_R',180.1,180.7)):
            q=H.box(x,-.8,68,w,95.8,4)
            for xx in (60,180,300,229):H.cut(q,H.box(xx-15.2,21.8,67.9,30.4,30.4,4.2))
            for xx in (60,180,300):H.cut(q,H.box(xx-19.2,77.5,67.9,38.4,8.4,4.2))
            replace(name,q)
        for name,x,w in (('AD-R30A14_REAR_L',-.8,180.7),('AD-R30A14_REAR_R',180.1,180.7)):
            q=H.box(x,95.5,68,w,85.3,4)
            for dx in (0,120,240):H.cut(q,H.box(dx+.8,95.4,67.9,116.4,68.1,4.2))
            replace(name,q)
        put('build-status.json',{'state':'running','stage':'checked_PCB_imports'})
        def import_board(name,xyz,label,slot=False):
            source=cad.parent/'releases/r31-controls-2026-10-29/mechanical'/f'{name}.step'
            rows=C.step_records(source)
            o,c=A.component('AD-R31_'+label,'KICAD_R31_CHECKED_NATIVE_STEP')
            c.attributes.add('AgentDock','source_sha256',hashlib.sha256(source.read_bytes()).hexdigest())
            added.append(o.fullPathName)
            omitted=[]
            for j,(cn,bn,b) in enumerate(rows):
                bb=H.bounds(b);center=[(bb['min'][k]+bb['max'][k])/2 for k in range(3)]
                if slot and any(abs(center[0]-xx)<.2 and abs(center[1]-yy)<.2 for xx,yy in ((21,-23),(22,-18),(24.5,-23),(18,-17),(18,-21))):
                    omitted.append(cn);continue
                H.moved(b,*xyz)
                color='green' if cn.endswith('_PCB') else 'light' if 'LED' in cn else 'black' if 'SOT' in cn or 'Switch' in cn else 'gray'
                C.writebody(c,f'{j:03d}_{cn}_{bn}',b,color)
            if slot:assert len(omitted)==5,(label,omitted)
            return {'name':label,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'translation_mm':xyz,'omitted':omitted}
        pcbs=[import_board('voice-a',(137,71,12),'VOICE_A_R31')]
        for i,x in enumerate((60,180,300,229),1):pcbs.append(import_board('panel',(x-15,52,61.4 if i<4 else 67.4),f'PANEL_{i}',i<4))
        put('pcb-imports.json',pcbs)
        put('printed-members.json',prints)
        put('build-status.json',{'state':'running','stage':'native_interference'})
        after=G.rows(A.ROOT)
        affected=set(removed+changed)
        sig=ns['load']('r30_shell_check').signature
        assert sig([r for r in before if r['path'].split('+')[0] not in affected])==sig([r for r in after if r['path'].split('+')[0] not in set(added+changed)])
        R.check_current_only(A.ROOT,[])
        assert R.mesh_inventory(A.ROOT)==mesh_before
        put('retained-meshes.json',{'unchanged':True,'meshes':mesh_before})
        fixed=S.visible()
        new=[r for r in fixed if r[0].split('/')[0] in set(added+changed)]
        old=[r for r in fixed if r not in new]
        hits=F.pairs(new,old)
        # Check each new pair once; overlaps inside one imported component are supplier model details.
        for j,r in enumerate(new):
            candidates=[q for q in new[j+1:] if q[0].split('/')[0]!=r[0].split('/')[0]]
            hits.extend(F.pairs([r],candidates))
            if j%25==0:adsk.doEvents()
        put('static-interference.json',{'pass':not hits,'hits':hits,'physical_validation':False})
        put('output-inventory.json',{'revision':'R31-A06','bodies':after})
        put('delta.json',{'removed_components':removed,'modified_components':changed,'new_components':added,'before_bodies':len(before),'after_bodies':len(after),'new_or_replaced_printed_members':len(prints),'physical_validation':False})
        for orientation,name in ((core.ViewOrientations.IsoTopRightViewOrientation,'assembly-iso'),(core.ViewOrientations.TopViewOrientation,'assembly-top')):
            cam=A.APP.activeViewport.camera;cam.viewOrientation=orientation;cam.isFitView=True;cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam
            adsk.doEvents();A.APP.activeViewport.refresh();A.APP.activeViewport.saveAsImageFile(str(out/f'{name}.png'),1800,1200)
        exported=R.finish_revision(ns,tx);put('export.json',exported)
        (out/'executed-builder.py').write_bytes(Path(__file__).read_bytes())
        put('build-status.json',{'state':'candidate_saved','interference_pass':not hits,'hit_count':len(hits),'native':target,'sha256':exported['sha256'],'not_promoted':True})
        A.APP.userInterface.messageBox(f'R31 A06 candidate saved. {len(hits)} interference findings require review. No manufacturing/physical pass claimed.')
    except Exception:
        error=traceback.format_exc()
        put('build-status.json',{'state':'failed','error':error})
        if A.APP.activeDocument:
            try:
                p=out/'failed-working-copy.f3d'
                A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(p)))
            except Exception:pass
        A.APP.userInterface.messageBox(error)
