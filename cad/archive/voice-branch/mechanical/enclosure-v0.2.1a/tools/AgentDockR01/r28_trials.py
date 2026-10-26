"""Isolated, spring-free mechanical experiments. Not an enclosure release."""
import json
import math
import importlib.util
from pathlib import Path
import adsk
import adsk.core as core
import adsk.fusion as fusion


def run(api, mode):
    global A, M, C, OUT, WORK, PARTS, REPORT
    A=api; M=fusion.TemporaryBRepManager.get()
    spec=importlib.util.spec_from_file_location('r28_helpers',Path(__file__).with_name('r06_components.py'))
    C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C);C.A=A;C.M=M
    OUT=A.PACKAGE/'prototypes/R28-spring-free'
    if mode=='r28_build': build()
    elif mode=='r28_finish':
        REPORT=json.loads((OUT/'evidence/build.json').read_text())
        for which in ['B1','B2']:button(which)
        verify();geometry()
    elif mode=='r28_buttons':
        REPORT=json.loads((OUT/'evidence/build.json').read_text())
        for which in ['B1','B2']:button(which)
    elif mode=='r28_validate_all':
        verify();geometry()
    elif mode=='r28_verify': verify()
    elif mode=='r28_geometry': geometry()
    else: raise ValueError(mode)
    A.APP.userInterface.messageBox(mode+' completed.')


def box(x,y,z,w,d,h): return C.box_tool(x,y,z,w,d,h)
def cyl(x,y,z,r,h): return C.cylz(x,y,z,r,h)
def union(a,b):
    assert M.booleanOperation(a,b,fusion.BooleanTypes.UnionBooleanType),'union failed'
    return a

def cut(a,b):
    assert M.booleanOperation(a,b,fusion.BooleanTypes.DifferenceBooleanType),'difference failed'
    return a

def moved(b,x=0,y=0,z=0):
    t=core.Matrix3D.create();t.translation=core.Vector3D.create(x/10,y/10,z/10)
    assert M.transform(b,t)
    return b

def rotated(b,deg,axis=(0,0,1)):
    t=core.Matrix3D.create();t.setToRotation(math.radians(deg),core.Vector3D.create(*axis),A.point(0,0,0))
    assert M.transform(b,t)
    return b

def bounds(b):
    q=b.boundingBox
    return {'min':[v*10 for v in (q.minPoint.x,q.minPoint.y,q.minPoint.z)],'max':[v*10 for v in (q.maxPoint.x,q.maxPoint.y,q.maxPoint.z)]}

def polygon(points,z,h):
    sk=WORK.sketches.add(A.plane(WORK,z))
    for p,q in zip(points,points[1:]+points[:1]): sk.sketchCurves.sketchLines.addByTwoPoints(A.point(*p),A.point(*q))
    body=A.extrude(WORK,sk,'profile',h); result=M.copy(body);body.deleteMe();sk.deleteMe()
    return result

def capsule(a,b,width,z,h):
    dx,dy=b[0]-a[0],b[1]-a[1];n=math.hypot(dx,dy);nx=-dy/n*width/2;ny=dx/n*width/2
    p=polygon([(a[0]+nx,a[1]+ny),(b[0]+nx,b[1]+ny),(b[0]-nx,b[1]-ny),(a[0]-nx,a[1]-ny)],z,h)
    union(p,cyl(*a,z,width/2,h));union(p,cyl(*b,z,width/2,h));return p

def ring_half(cx,cy,r,t,z,h,right):
    p=cut(cyl(cx,cy,z,r+t/2,h),cyl(cx,cy,z-.1,r-t/2,h+.2))
    if right: cut(p,box(cx-r-t,cy-r-t,z-.1,r+t,2*(r+t),h+.2))
    else: cut(p,box(cx,cy-r-t,z-.1,r+t,2*(r+t),h+.2))
    return p

def ramp_tool(a,b,width,f0,f1,top=7):
    length=math.dist(a,b)
    sk=WORK.sketches.add(WORK.xZConstructionPlane)
    pts=[sk.modelToSketchSpace(A.point(x,0,z)) for x,z in [(0,f0),(length,f1),(length,top),(0,top)]]
    for p,q in zip(pts,pts[1:]+pts[:1]):sk.sketchCurves.sketchLines.addByTwoPoints(p,q)
    body=A.extrude(WORK,sk,'floor_ramp',width);p=M.copy(body);body.deleteMe();sk.deleteMe()
    bb=bounds(p);moved(p,0,-(bb['min'][1]+bb['max'][1])/2,0);rotated(p,math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])));moved(p,*a,0)
    return p

def add(name,body,color='blue',qty=1,flip=False,note=''):
    assert body.isSolid and body.lumps.count==1,(name,body.isSolid,body.lumps.count)
    occ,c=A.component(name,'R28_PHYSICAL_TRIAL_NOT_VALIDATED');b=C.writebody(c,name,body,color)
    PARTS.append(dict(name=name,body=b,qty=qty,flip=flip,note=note))
    return b

def pin(name,length,qty):
    # A shallow longitudinal relief provides fit compliance without a metal fastener.
    p=cyl(0,0,0,2.7,1.2)
    union(p,cyl(0,0,1.1,1.65,length))
    cut(p,box(-.35,-1.8,3.0,.7,3.6,length))
    return add(name,p,'gray',qty,note='Press-fit printed pin; fit coupon first. Do not force a tight pin.')

def new_document(name):
    global WORK,PARTS
    A.APP.documents.add(core.DocumentTypes.FusionDesignDocumentType)
    C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.DESIGN.unitsManager.distanceDisplayUnits=fusion.DistanceUnits.MillimeterDistanceUnits
    A.ROOT.attributes.add('AgentDock','trial_name',name);A.REPORT={};A.colors();_,WORK=A.component('_construction')
    PARTS=[]

def photograph(path,orientation):
    A.APP.userInterface.activeSelections.clear()
    camera=A.APP.activeViewport.camera;camera.viewOrientation=orientation;camera.isFitView=True;A.APP.activeViewport.camera=camera
    adsk.doEvents();A.APP.activeViewport.refresh()
    assert A.APP.activeViewport.saveAsImageFile(str(path),1600,1100)

def pinholes(p,points,z,h,r=1.6):
    for x,y in points:cut(p,cyl(x,y,z,r,h))
    return p

def card(tag=True):
    p=box(-21,0,2.3,42,45,4)
    if tag:
        cut(p,cyl(0,17.5,5.9,12.7,1))
        cut(p,box(-17,35.5,2.2,34,8,.5))
    return p

def nfc(which):
    new_document(which+'_NFC_trial')
    rear=30 if which=='N1' else 24
    mounts=[(-26,1),(26,1),(-26,rear),(26,rear)]
    guide=box(-28,-3,0,56,36,2)
    for side in [-1,1]:
        x=21.3 if side==1 else -28
        union(guide,box(x,0,2,6.7,33,4.6))
    union(guide,box(-28,-3,2,56,3,4.6))
    c=card()
    if which=='N1':
        for s in [-1,1]:
            x=19.9 if s==1 else -25.5
            cut(guide,box(x,5,-.1,5.6,23,6.8))
            pts=[(s*x,y) for x,y in [(22.2,3),(23.4,3),(23.4,24),(22.2,24)]]
            union(guide,polygon(pts,0,6.3))
            union(guide,cyl(s*23.4,4,0,1.1,6.3))
            nose=[(s*x,y) for x,y in [(23.4,20.5),(21.4,20.5),(20.3,22.6),(20.3,23.4),(21.4,25.5),(23.4,25.5)]]
            union(guide,polygon(nose,0,6.3))
            x=20.15 if s==1 else -21.2
            cut(c,box(x,20.2,2.2,1.05,5.6,4.2))
    else:
        # Slot-cut compliant arms remain attached to the card bottom bridge.
        for s in [-1,1]:
            x=17.5 if s==1 else -19.6
            cut(c,box(x,7,2.2,2.1,38.1,4.2))
            # Round the slot root to reduce a sharp inside corner.
            cut(c,cyl(s*18.55,7,2.2,1.05,4.2))
            pad=box(18.6 if s==1 else -21,37,2.3,2.4,8,4)
            union(c,pad)
            hook=[(s*x,y) for x,y in [(20.0,29.5),(21.0,29.5),(21.85,32.8),(21.85,33.8),(20.0,33.8)]]
            union(c,polygon(hook,2.3,4))
            cut(guide,box(21.2 if s==1 else -25.0,28.8,2.2,3.8,5.4,4.2))
    pinholes(guide,mounts,-.1,7)
    cover=box(-28,-3,6.6,56,36,2)
    cut(cover,box(-17,0,6.5,34,33.2,2.3))
    if which=='N1':
        for x in [-25.5,21.3]:cut(cover,box(x,5,6.5,4.2,23,2.3))
    else:
        for x in [-25,21.2]:cut(cover,box(x,28.8,6.5,3.8,4.4,2.3))
    pinholes(cover,mounts,6.5,2.3)
    add(which+'_01_guide',guide)
    add(which+'_02_keeper',cover,'light')
    add(which+'_03_card',c,'orange',note='42 x 45 x 4 mm core; tag pocket D25.4 x 0.4; label pocket 34 x 8 x 0.4 mm. Tag fit not qualified.')
    pin(which+'_04_pin',7.5,4)
    finish(which,dict(interaction='pull-out detent' if which=='N1' else 'squeeze card tabs, then pull',card_core_mm=[42,45,4],card_exposed_mm=12,lateral_guide_clearance_per_side_mm=.3,face_clearance_per_side_mm=.3,nominal_max_elastic_travel_mm=.7 if which=='N1' else .75,extra_springs=0,electronics_included=False))


def button_common():
    # Test fixture is deliberately wider than a future integrated control.
    base=box(-56,-3,0,112,86,2)
    for x in [-19,13]:union(base,box(x,2,2,6,3,4.6))
    for s in [-1,1]:
        union(base,box(12.35 if s==1 else -16,16.2,2,3.65,35.8,4.6))
        union(base,cyl(s*22,4,2,4.5,10))
        for y in [20,47]:union(base,cyl(s*19, y,2,3.2,4.6))
        for y in [66,78]:union(base,cyl(s*51,y,2,3,0.3))
    pinholes(base,[(-22,4),(22,4)],-.1,12.2)
    railpts=[(s*19,y) for s in [-1,1] for y in [20,47]]
    pinholes(base,railpts,-.1,7)
    pinholes(base,[(s*51,y) for s in [-1,1] for y in [66,78]],-.1,3)
    add('B_common_01_base',base)
    slider=box(-12,8,2.3,24,47,4)
    union(slider,box(-17,5,2.3,34,3.2,4))
    union(slider,box(-8,-8,2.3,16,13.2,4))
    union(slider,box(-12,-10,2.3,24,3,4))
    # Cylindrical follower follows a loop with a lower latch cusp. Floor drops
    # oppose reverse branch entry, but actual branch selection needs the print test.
    path=[(0,30),(-5,22),(0,24.5),(5,22),(8,27),(0,30)]
    width=2.6; floor_low=3.7; floor_high=4.9; drop_lead=1.5
    for a,b in zip(path,path[1:]):
        length=math.dist(a,b);t=(length-drop_lead)/length
        e=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
        cut(slider,ramp_tool(a,e,width,floor_low,floor_high))
        cut(slider,capsule(e,b,width,floor_low,3.4))
    add('B_common_02_heart_slider',slider,'orange')
    # Retainers have wide flat print faces and do not require unsupported roofs.
    for s,label in [(-1,'L'),(1,'R')]:
        rail=box(11.2 if s==1 else -22,16,6.6,10.8,36,2)
        pinholes(rail,[(s*19,20),(s*19,47)],6.5,2.3)
        add('B_common_03_keeper_'+label,rail,'light')
    follower=box(-26,0,12,52,8,2.8)
    for s in [-1,1]:
        union(follower,box(s*17-.4,6,12,.8,45,2.8))
        union(follower,cyl(s*17,7,12,1.1,2.8))
    union(follower,box(-17.4,50,12,34.8,3,2.8))
    union(follower,box(-2,30,14,4,21,0.8))
    union(follower,cyl(0,30,6.5,1.5,8.3))
    union(follower,cyl(0,30,3.5,1,3.2))
    pinholes(follower,[(-22,4),(22,4)],11.9,3)
    add('B_common_04_follower',follower,'amber',flip=True,note='Print flat face down as supplied. Free-state tip; assembly preloads its normal leaf. Not a solved deformed shape.')
    clamp=box(-27,-1,14.8,54,10,2)
    pinholes(clamp,[(-22,4),(22,4)],14.7,2.3)
    add('B_common_05_root_clamp',clamp,'light')
    pin('B_common_06_long_pin',15.5,2)
    pin('B_common_07_keeper_pin',7.5,4)
    pin('B_common_08_spring_pin',5.5,4)
    return path


def return_spring(kind):
    frame=box(-54,76,2.3,108,6,4)
    for s in [-1,1]:union(frame,box(48 if s==1 else -54,52,2.3,6,30,4))
    if kind=='B1':
        for s in [-1,1]:
            union(frame,box(9 if s==1 else -49,54.5,2.3,40,1.2,4))
            union(frame,cyl(s*48,55.1,2.3,2,4))
            union(frame,box(8 if s==1 else -12,54.5,2.3,4,2.4,4))
    else:
        for s in [-1,1]:
            # Three beams in series; rounded returns are wider than beam roots.
            side=None
            for y in [63,68,73]:
                p=box(-40,y-.6,2.3,28,1.2,4)
                side=p if side is None else union(side,p)
            union(side,ring_half(-12,70.5,2.5,1.2,2.3,4,True))
            union(side,ring_half(-40,65.5,2.5,1.2,2.3,4,False))
            union(side,box(-49,72.4,2.3,9.2,1.2,4))
            union(side,box(-13.2,54.5,2.3,4,9.1,4))
            if s==1:rotated(side,180,(0,1,0));moved(side,0,0,8.6)
            union(frame,side)
    pinholes(frame,[(s*51,y) for s in [-1,1] for y in [66,78]],2.2,4.2)
    return frame


def button(which):
    new_document(which+'_push_push_trial')
    path=button_common()
    add(which+'_09_printed_return',return_spring(which),'orange',note='Free shape; preload and pressed shapes are physical test items. No metal spring.')
    finish(which,dict(interaction='push once to latch; push again to release — experimental',target_total_stroke_mm=8,target_stable_height_difference_mm=5.5,track_centerline_xy_mm=path,track_width_mm=2.6,follower_tip_diameter_mm=2,track_floor_mm=[3.7,4.9],return_structure='two 40 mm cantilevers, 1.2 x 4 mm section' if which=='B1' else 'two three-pass folded beams, 28 mm runs, 1.2 x 4 mm section',initial_return_preload_mm=.5,extra_springs=0,detector_included=False,branch_switching_physically_verified=False))


def finish(code,parameters):
    global WORK,PARTS
    # Hide assembly pins in the free-state overview; they are exported separately.
    for o in A.ROOT.occurrences:
        if '_pin' in o.component.name:o.isLightBulbOn=False
    for sk in WORK.sketches:sk.isVisible=False
    for p in WORK.constructionPlanes:p.isLightBulbOn=False
    photograph(OUT/'images'/(code+'_assembly.png'),core.ViewOrientations.IsoTopRightViewOrientation)
    photograph(OUT/'images'/(code+'_top.png'),core.ViewOrientations.TopViewOrientation)
    manager=A.DESIGN.exportManager
    assert manager.execute(manager.createFusionArchiveExportOptions(str(OUT/'native'/(code+'_assembly.f3d'))))
    assert manager.execute(manager.createSTEPExportOptions(str(OUT/'native'/(code+'_assembly.step'))))
    originals=[]
    for rec in PARTS:
        b=rec['body']; originals.append({**rec,'body':M.copy(b),'bounds_mm':bounds(b),'volume_mm3':b.volume*1000})
    new_document(code+'_print_layout')
    x=5;y=5;rowh=0; placed=[];records=[]
    for rec in originals:
        p=rec['body']
        if rec['flip']:rotated(p,180,(1,0,0))
        bb=bounds(p);m=bb['min'];moved(p,-m[0],-m[1],-m[2]);bb=bounds(p)
        w,d,h=bb['max'];assert max(w,d)<225
        for index in range(rec['qty']):
            if x+w>230:x=5;y+=rowh+6;rowh=0
            if y+d>235:raise ValueError('Print plate exceeds reserved 235 mm: '+code)
            _,c=A.component(rec['name']+'_'+str(index+1),'R28_PRINT_TRIAL')
            body=C.writebody(c,rec['name'],moved(M.copy(p),x,y,0),'orange' if 'card' in rec['name'] or 'slider' in rec['name'] or 'return' in rec['name'] else 'blue')
            placed.append(dict(name=rec['name'],instance=index+1,xy_mm=[x,y],bounds_mm=bounds(body)))
            if index==0:
                # The STL is centered independently of its print-plate placement.
                _,tmp=A.component('_stl_temp','EXPORT_ONLY')
                flat=C.writebody(tmp,rec['name'],M.copy(p),'blue')
                options=A.DESIGN.exportManager.createSTLExportOptions(flat,str(OUT/'stl'/(rec['name']+'.stl')))
                options.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;options.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh
                assert A.DESIGN.exportManager.execute(options)
                flat.deleteMe()
                for o in list(A.ROOT.occurrences):
                    if o.component==tmp:o.deleteMe()
            x+=w+6;rowh=max(rowh,d)
        records.append({k:v for k,v in rec.items() if k!='body'}|{'stl_dimensions_mm':[w,d,h]})
    photograph(OUT/'images'/(code+'_plate.png'),core.ViewOrientations.TopViewOrientation)
    manager=A.DESIGN.exportManager
    assert manager.execute(manager.createFusionArchiveExportOptions(str(OUT/'native'/(code+'_print_layout.f3d'))))
    assert manager.execute(manager.createSTEPExportOptions(str(OUT/'native'/(code+'_print_layout.step'))))
    REPORT['trials'][code]=dict(parameters=parameters,parts=records,plate=placed,plate_bounds_mm=[max(r['bounds_mm']['max'][0] for r in placed),max(r['bounds_mm']['max'][1] for r in placed)],status='EXPERIMENTAL PRINT TRIAL; physical results pending')
    (OUT/'evidence/build.json').write_text(json.dumps(REPORT,indent=2))
    A.APP.log('AgentDock R28 completed '+code);adsk.doEvents()


def gauges():
    new_document('G0_fit_gauges')
    block=box(0,0,0,45,20,4)
    for i,d in enumerate([3.1,3.2,3.3,3.4]):cut(block,cyl(7+i*10,7,-.1,d/2,4.2))
    for i,g in enumerate([.2,.3,.4]):cut(block,box(4+i*13,14,-.1,4+2*g,6.1,4.2))
    add('G0_01_fit_block',block)
    pin('G0_02_pin',5.5,2)
    add('G0_03_card_thickness_key',box(0,0,0,10,18,4),'orange')
    finish('G0',dict(hole_diameters_left_to_right_mm=[3.1,3.2,3.3,3.4],slot_widths_left_to_right_mm=[4.4,4.6,4.8],nominal_key_thickness_mm=4,extra_springs=0))


def build():
    global REPORT
    REPORT=dict(revision='R28',date='2026-10-26',units='mm',geometry_origin='original experimental geometry',current_assembly_unchanged='R26',physical_validation=False,electrical_changes=False,trials={})
    for which in ['N1','N2']:nfc(which)
    for which in ['B1','B2']:button(which)
    gauges()
    (OUT/'evidence/build.json').write_text(json.dumps(REPORT,indent=2))


def verify():
    report={'revision':'R28','archives':[],'physical_validation':False}
    for path in sorted((OUT/'native').glob('*.f3d')):
        A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(path)));C.activate()
        row={'file':path.name,'parts':[]}
        for o in A.ROOT.allOccurrences:
            for b in o.bRepBodies:
                row['parts'].append({'name':o.component.name,'solid':b.isSolid,'lumps':b.lumps.count,'volume_mm3':b.volume*1000,'bounds_mm':bounds(b)})
        row['all_single_solid']=all(r['solid'] and r['lumps']==1 and r['volume_mm3']>0 for r in row['parts'])
        assert row['all_single_solid']
        report['archives'].append(row)
        A.APP.activeDocument.close(False)
    (OUT/'evidence/reopen-qa.json').write_text(json.dumps(report,indent=2))


def intersection_volume(a,b):
    p=M.copy(a)
    assert M.booleanOperation(p,M.copy(b),fusion.BooleanTypes.IntersectionBooleanType)
    return p.volume*1000 if p.isSolid else 0.0


def geometry():
    report={'scope':'Rigid geometry and prescribed follower-center path only; no nonlinear flexure/contact/friction solution', 'physical_validation':False,'trials':{}}
    for code in ['N1','N2','B1','B2']:
        path=OUT/'native'/(code+'_assembly.f3d')
        A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(path)));C.activate()
        bodies={o.component.name:M.copy(b) for o in A.ROOT.allOccurrences for b in o.bRepBodies if '_pin' not in o.component.name}
        collisions=[]
        items=list(bodies.items())
        for i,(na,a) in enumerate(items):
            for nb,b in items[i+1:]:
                volume=intersection_volume(a,b)
                if volume>.005:collisions.append({'a':na,'b':nb,'volume_mm3':volume})
        row={'free_state_intersections':collisions}
        if code.startswith('B'):
            slider=bodies['B_common_02_heart_slider'];fixed=[(n,b) for n,b in items if n in ['B_common_01_base','B_common_03_keeper_L','B_common_03_keeper_R','B_common_05_root_clamp']]
            hits=[]
            for i in range(81):
                q=i/10;mobile=moved(M.copy(slider),0,q,0)
                for n,b in fixed:
                    v=intersection_volume(mobile,b)
                    if v>.005:hits.append({'q_mm':q,'obstacle':n,'volume_mm3':v})
            row['rigid_slider_sweep']={'poses':81,'interval_mm':[0,8],'hits':hits}
            if code=='B1':
                route=[(0,30),(-5,22),(0,24.5),(5,22),(8,27),(0,30)]
                floors=[]
                for leg,(a,b) in enumerate(zip(route,route[1:])):
                    for k in range(31):
                        t=k/30;x=a[0]+(b[0]-a[0])*t;y=a[1]+(b[1]-a[1])*t
                        lo,hi=3.5,6.4
                        for _ in range(9):
                            mid=(lo+hi)/2
                            if intersection_volume(slider,cyl(x,y,mid,1,6.5-mid))>.0001:lo=mid
                            else:hi=mid
                        floors.append({'leg':leg,'t':t,'x_mm':x,'y_mm':y,'tip_bottom_clear_z_mm':hi})
                row['follower_path']={'samples':floors,'max_required_tip_z_mm':max(r['tip_bottom_clear_z_mm'] for r in floors),'wall_escape_required':any(r['tip_bottom_clear_z_mm']>5.3 for r in floors),'limits':'A collision-free prescribed path is not deterministic push-push cycling. Floor drops, branch selection and return force need physical tests.'}
        report['trials'][code]=row
        (OUT/'evidence/geometric-qa.json').write_text(json.dumps(report,indent=2))
        A.APP.activeDocument.close(False)
    (OUT/'evidence/geometric-qa.json').write_text(json.dumps(report,indent=2))
