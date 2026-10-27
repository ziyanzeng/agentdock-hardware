"""R30 shell revisions from saved native inputs; all measurements are millimetres."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion

PARENT='assemblies/R30-serviceable/native/AgentDock_R30_A05_MicMount.f3d'

def put(name,value):
    (EV/name).write_text(json.dumps(value,indent=2)+'\n')

def overlaps(a,b):
    return all(a['min'][i]<b['max'][i]-1e-6 and b['min'][i]<a['max'][i]-1e-6 for i in range(3))

def vol(a,b):
    c=M.copy(a);assert M.booleanOperation(c,M.copy(b),fusion.BooleanTypes.IntersectionBooleanType)
    return abs(c.volume*1000)

def visible():
    return [(o.fullPathName+'/'+b.name,M.copy(b),H.bounds(b)) for o in A.ROOT.allOccurrences if o.isVisible for b in o.bRepBodies if b.isVisible]

def parent_open():
    record=json.loads((CAD/'registry/fusion-cloud-map.json').read_text())['files'][PARENT]
    assert hashlib.sha256((CAD/PARENT).read_bytes()).hexdigest()==record['sha256']
    df=A.APP.data.findFileById(record['file_id'])
    assert df and df.isComplete and df.latestVersion.versionNumber==record['version'],'Cloud parent changed; reconcile edits'
    ns['load']('cloud_sync').close_launcher(A.APP,require_empty=False)
    old=A.APP.activeDocument
    assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(CAD/PARENT)))
    C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    _,work=A.component('_R30A08_construction');H.WORK=work
    return old

def finish(old):
    assert A.APP.activeDocument.close(False)
    if old and old.isValid:old.activate()
    put('session.json',{'remaining_documents':A.APP.documents.count,'user_document_preserved':old.name if old and old.isValid else None})

def probe():
    old=parent_open();out=[]
    slab=H.box(-1,95,61.5,362,67,6.5);bb=H.bounds(slab)
    for name,b,bd in visible():
        if not overlaps(bb,bd) or any(t in name for t in ('BASE_','REAR_','DISPLAY_LEDGE')):continue
        assert M.booleanOperation(b,M.copy(slab),fusion.BooleanTypes.IntersectionBooleanType)
        if b.volume<1e-8:continue
        out.append({'name':name,'bounds':H.bounds(b),'lumps':[H.bounds(l) for l in b.lumps] if False else [],'volume':b.volume*1000})
        # Split the X section into 2 mm strips, preserving detailed frame posts rather than their whole bounding box.
        strips=[]
        if 'FRAME_' in name:
            start=int(H.bounds(b)['min'][0]);end=int(H.bounds(b)['max'][0])+1
            for x in range(start,end,2):
                s=M.copy(b);assert M.booleanOperation(s,H.box(x,95,61.5,2,67,6.5),fusion.BooleanTypes.IntersectionBooleanType)
                if s.volume>1e-8:strips.append(H.bounds(s))
            out[-1]['strips']=strips
    put('rear-section-probe.json',out);finish(old)

def run(namespace,mode):
    global ns,A,C,H,M,CAD,OUT,EV
    ns=namespace;A=ns['A'];C=ns['C'];H=ns['H'];M=ns['M'];CAD=ns['CAD']
    OUT=CAD/'assemblies/R30-serviceable';EV=OUT/'evidence/A08';EV.mkdir(parents=True,exist_ok=True)
    A.REPORT={};A.OUTPUT=EV
    try:
        put('run-status.json',{'state':'running','mode':mode})
        if mode=='r29_r30_shell_probe':probe()
        elif mode=='r29_r30_shell_build':build()
        else:raise ValueError(mode)
        put('run-status.json',{'state':'complete','mode':mode,'utc':datetime.now(timezone.utc).isoformat()})
        A.APP.userInterface.messageBox(mode+' complete; temporary document saved/closed.')
    except Exception:
        put('run-status.json',{'state':'failed','mode':mode,'error':traceback.format_exc()})
        A.APP.userInterface.messageBox(traceback.format_exc())


def add(name,b,color='blue'):
    assert b.isSolid and b.lumps.count==1,(name,b.lumps.count)
    _,c=A.component('AD-R30A08_'+name,'R30_A08_REVIEW_NOT_PRINT_RELEASE')
    return C.writebody(c,name,b,color)


def round_mask(z,h):
    b=H.box(3.2,-.8,z,353.6,181.6,h)
    H.union(b,H.box(-.8,3.2,z,361.6,173.6,h))
    for x in (3.2,356.8):
        for y in (3.2,176.8):H.union(b,H.cyl(x,y,z,4,h))
    return b


def rounding(b,r=.8):
    # Only exposed perimeter edges; mating and flexure edges retain their dimensions.
    edges=[]
    for e in b.edges:
        q=H.bounds(e);a=q['min'];z=q['max']
        if abs(a[2]-z[2])<1e-5 and (abs(a[2]-72)<1e-5 or abs(a[2])<1e-5):
            if (a[0]<-.79 and z[0]<3.21) or (z[0]>360.79 and a[0]>356.79) or (a[1]<-.79 and z[1]<3.21) or (z[1]>180.79 and a[1]>176.79):edges.append(e)
    if edges:
        fs=b.parentComponent.features.filletFeatures;inp=fs.createInput()
        collection=core.ObjectCollection.create()
        for edge in edges:collection.add(edge)
        inp.edgeSetInputs.addConstantRadiusEdgeSet(collection,core.ValueInput.createByReal(r/10),False)
        f=fs.add(inp);assert f
    return len(edges)



def folded_rear_clip(right,release):
    # Two in-plane beams and a rounded return keep the latch behind the transmission.
    pts=[]
    for i in range(25):
        u=i/24;pts.append((7.4+.5*release*u*u*(3-2*u),179.4-14.8*u))
    b=H.polygon(pts+[(x+1.2,y) for x,y in reversed(pts)],68,4)
    pts=[]
    for i in range(25):
        u=i/24;pts.append((3.2+.5*release+.5*release*u*u*(3-2*u),164.6+11.8*u))
    H.union(b,H.polygon(pts+[(x+1.2,y) for x,y in reversed(pts)],68,4))
    H.union(b,H.capsule((3.8+.5*release,164.6),(8+.5*release,164.6),1.2,68,4))
    H.union(b,H.box(3.2+release,170,62.2,1.2,7,9.8))
    H.union(b,H.box(1.4+release,170,62.2,3,7,3.6))
    if right:
        m=core.Matrix3D.create();m.setCell(0,0,-1);m.setCell(0,3,36);assert M.transform(b,m)
    return b


def side_clip(right=False,rear=False,release=0):
    if rear:return folded_rear_clip(right,release)
    start=16
    end=start+30
    pts=[]
    for i in range(31):
        u=i/30;pts.append((3.2+release*u*u*(3-u)/2,start+i))
    if rear:pts=[(x-1.8,y) for x,y in pts]
    points=pts+[(x+1.2,y) for x,y in reversed(pts)]
    b=H.polygon(points,68,4)
    H.union(b,H.box(1.4 if rear else 3.2,start-.6,68,1.2,1,4))
    H.union(b,H.box(3.2+release,end-1,62.2,1.2,10,9.8))
    H.union(b,H.box(1.4+release,end-1,62.2,3,10,3.6))
    if rear:
        H.union(b,H.box(1.4+release,end-1,68,3,1,4))
        m=core.Matrix3D.create();m.setCell(1,1,-1);m.setCell(1,3,17.9);assert M.transform(b,m)
    if right:
        m=core.Matrix3D.create();m.setCell(0,0,-1);m.setCell(0,3,36);assert M.transform(b,m)
    return b


def shell_panel(rear=False,release=0):
    if not rear:
        b=H.box(-.8,-.8,68,361.6,95.8,4)
        for cx in (60,180,300):
            H.cut(b,H.box(cx-12.4,32.6,67.9,24.8,24.8,4.2))
            H.cut(b,H.box(cx-21.4,79.6,67.9,49.7,15.5,4.2))
        for x in (139,153,167,188,214):H.cut(b,H.cyl(x,15,67.9,1.6,4.2))
        H.cut(b,H.cyl(229,35,67.9,6.3,4.2))
        for x in (30,90,270,330):H.union(b,H.box(x-5,.7,64,10,2,4.2))
    else:
        # Lower tray covers the flip wells. The tall rear band remains outside the leaves.
        b=H.box(2.7,95.5,62,354.6,71.2,4)
        H.union(b,H.box(2.7,163,62,354.6,4,10))
        H.union(b,H.box(-.8,163,68,361.6,17.8,4))
        H.union(b,H.box(-.8,177.6,61.7,361.6,3.2,10.3))
        for dx in (0,120,240):
            H.cut(b,H.box(dx+(2.6 if dx==0 else 3.5),95.4,61.9,18.75 if dx==0 else 17.85,63.1,4.3))
            H.cut(b,H.box(dx+91.75,95.4,61.9,11.6,42.6,4.3))
    for right in (False,True):
        x=350.5 if right else -.9;sy=163 if rear else 16
        H.cut(b,H.box(x,sy,61.5,10.4,16 if rear else 40,10.7))
        H.union(b,side_clip(right,rear,release))
    assert M.booleanOperation(b,round_mask(61,12),fusion.BooleanTypes.IntersectionBooleanType)
    return b


def join_halves(b,split,kind):
    # Horizontal insertion; closed mortises establish height without adhesive thickness.
    left=M.copy(b);right=M.copy(b)
    H.cut(left,H.box(split,-3,-2,400,190,180))
    H.cut(right,H.box(-3,-3,-2,split+3.3,190,180))
    pins=[]
    if kind=='BASE':
        ys=(18,46,70,170);bottom=0;top=8;tz=3;th=2
        for y in ys:
            H.union(left,H.box(split-8,y-7,0,8.1,14,8))
            H.union(right,H.box(split+.3,y-7,0,12.7,14,8))
        # Wall fingers resist shear while the pinned floor tenons resist separation.
        for y in (-.8,177.6):
            for z in (14,40):
                H.union(left,H.box(split-.1,y,z,8.1,3.2,12))
                H.cut(right,H.box(split-.1,y-.1,z-.25,8.35,3.4,12.5))
    elif kind=='FRONT':
        ys=(18,68);bottom=64;top=72;tz=66;th=4
        for y in ys:
            H.union(left,H.box(split-8,y-9,64,8.1,18,4.1))
            H.union(right,H.box(split+.3,y-9,64,12.7,18,4.1))
    else:
        # Seam is between mechanisms, so the two mortises remain outside their notches.
        ys=(110,171);bottom=62;top=66;tz=63.25;th=1.5
        # At Y171 the raised rear band needs a separate, stronger same-height joint.
    for y in ys:
        bz,tz1,th1,top1=(bottom,tz,th,top)
        if kind=='REAR' and y==171:bz,tz1,th1,top1=64,66,4,72
        if kind=='REAR' and y==171:
            H.union(left,H.box(split-8,y-5,64,8.1,10,4.1))
            H.union(right,H.box(split+.3,y-5,64,12.7,10,4.1))
        H.union(left,H.box(split-.1,y-5,tz1,8.1,10,th1))
        H.cut(right,H.box(split-.1,y-5.2,tz1-.15,8.35,10.4,th1+.3))
        x=split+5
        for p in (left,right):
            H.cut(p,H.cyl(x,y,bz-.1,1.6,top1-bz+.2))
            H.cut(p,H.cyl(x,y,top1-.9,2.1,1.0))
        # Split end barb sits in a counterbore; seated shape has no interference.
        pin=H.cyl(x,y,bz-1.2,2.7,1.2)
        H.union(pin,H.cyl(x,y,bz-.1,1.5,top1-bz-.1))
        H.union(pin,H.cyl(x,y,top1-.8,1.9,.35))
        taper=M.createCylinderOrCone(A.point(x,y,top1-.45),.19,A.point(x,y,top1-.05),.14);H.union(pin,taper)
        H.cut(pin,H.box(x-.45,y-2.2,max(bz+.8,top1-4),.9,4.4,4.2))
        pins.append((kind+'_JOINT_PIN_'+str(y),pin))
    return left,right,pins


def bases():
    old=[next(o for o in A.ROOT.occurrences if o.isVisible and o.component.name==n) for n in ('AD-R30_BASE_L','AD-R30A05_BASE_R')]
    b=M.copy(old[0].bRepBodies.item(0));H.union(b,M.copy(old[1].bRepBodies.item(0)))
    # Recover only the former seam's floor/wall material; retain all other mount holes.
    H.union(b,H.box(120.9,0,0,.7,180,3))
    for y in (0,177.6):H.union(b,H.box(120.9,y,0,.7,2.4,68))
    for x in (-.8,359.9):H.union(b,H.box(x,-.8,0,.9,181.6,68))
    for y in (-.8,179.9):H.union(b,H.box(-.8,y,0,361.6,.9,68))
    H.cut(b,H.box(-1,34,9,6,19,10))  # Preserve the inherited USB wall aperture.
    # Replace buried adhesive laps with continuous material, then restore both affected module bores.
    H.union(b,H.box(113,3.7,0,21.3,172.6,3))
    for yy in (2.0,174.9):H.union(b,H.box(113,yy,5.7,21.3,3.1,54.6))
    for yy in (14,166):H.cut(b,H.cyl(127,yy,3,2.21,1))
    for yy in (103,142):
        tool=H.cyl(126.55,yy,-.1,2.9,.65)
        H.union(tool,M.createCylinderOrCone(A.point(126.55,yy,.55),.275,A.point(126.55,yy,1.8),.15))
        H.union(tool,H.cyl(126.55,yy,-.1,1.7,3.2));H.cut(b,tool)
    # Seal the superseded front/rear catch holes.
    for start in (26,274):
        for y in (-.8,177.6):H.union(b,H.box(start+23.5,y,63.9,5,3.2,3))
    # The rear wall is lowered to permit the new lower tray to slide out.
    H.cut(b,H.box(-1,177.55,61.7,362,3.5,6.4))
    for x in (30,90,270,330):
        H.union(b,H.box(x-7,2.3,62,14,1.9,6))
        H.cut(b,H.box(x-5.25,.45,63.7,10.5,2.5,4.5))
    for right in (False,True):
        x=357.5 if right else -1
        for y,depth in ((45,10.6),(170,7.6)):H.cut(b,H.box(x,y-.3,61.9,3.5,depth,4.2))
    assert M.booleanOperation(b,round_mask(-.1,68.2),fusion.BooleanTypes.IntersectionBooleanType)
    for o in old:o.isLightBulbOn=False
    return join_halves(b,121,'BASE')


def photo(name,orient):
    A.APP.userInterface.activeSelections.clear();cam=A.APP.activeViewport.camera
    cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.viewOrientation=orient
    cam.isSmoothTransition=False;cam.isFitView=True;A.APP.activeViewport.camera=cam
    adsk.doEvents();A.APP.activeViewport.refresh();cam=A.APP.activeViewport.camera
    ok,w,h=cam.getExtents();assert ok;cam.setExtents(w*1.16,h*1.16);A.APP.activeViewport.camera=cam
    adsk.doEvents();A.APP.activeViewport.refresh()
    assert A.APP.activeViewport.saveAsImageFile(str(OUT/'images'/name),1600,1100)


def build():
    target=OUT/'native/AgentDock_R30_A08_InterlockedShell.f3d'
    assert not target.exists(),'Preserve previous candidate; assign next revision before rerunning'
    # Preserve only this generator's interrupted temporary document before retry.
    if A.APP.activeDocument:
        current=A.APP.activeDocument
        d=fusion.Design.cast(current.products.itemByProductType('DesignProductType'))
        if d and any(o.component.name=='AD-R30A08_BASE_L' for o in d.rootComponent.occurrences):
            backup=EV/('interrupted-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d')
            assert d.exportManager.execute(d.exportManager.createFusionArchiveExportOptions(str(backup)))
            assert current.close(False)
    old=parent_open();pins=[];added=[];fillets=[]
    for o in A.ROOT.occurrences:
        if o.isVisible and o.component.name in ('AD-R30_FRONT_L','AD-R30A05_FRONT_R','AD-R30_REAR_L','AD-R30_REAR_R'):o.isLightBulbOn=False
    l,r,ps=bases();pins+=ps
    for side,b in [('L',l),('R',r)]:
        body=add('BASE_'+side,b);added.append(body);fillets.append({'part':body.name,'edges':rounding(body)})
    for rear,split in ((False,121),(True,115)):
        label='REAR' if rear else 'FRONT'
        l,r,ps=join_halves(shell_panel(rear),split,label);pins+=ps
        for side,b in [('L',l),('R',r)]:
            body=add(label+'_'+side,b);added.append(body);fillets.append({'part':body.name,'edges':rounding(body)})
    for name,b in pins:added.append(add(name,b,'orange'))
    for comp in A.DESIGN.allComponents:
        for sk in comp.sketches:sk.isVisible=False
    fixed=visible();raw=[]
    for i,(name,b,bb) in enumerate(fixed):
        if not name.startswith('AD-R30A08_'):continue
        for j,(nn,other,ob) in enumerate(fixed):
            if i==j or (j<i and nn.startswith('AD-R30A08_')) or not overlaps(bb,ob):continue
            v=vol(b,other)
            if v>1e-4:raw.append({'a':name,'b':nn,'mm3':v})
    put('static-intersections.json',{'raw_no_suppression':True,'scope':'All changed shell parts versus every visible body','intersections':raw})
    qa={'prescribed_release_mm':1.4,'other_cover_installed':True,'continuous_motion_proven':False,'samples':[]}
    for rear,split in ((False,121),(True,115)):
        label='REAR' if rear else 'FRONT';lift=1.2 if rear else 9.5
        l,r,ps=join_halves(shell_panel(rear,1.4),split,label)
        movers=[(label+'_L',l),(label+'_R',r)]+ps
        poses=[(0,0,i*lift/10) for i in range(11)]+[(0,(1 if rear else -1)*i,lift) for i in range(1,111,2)]
        for ix,xyz in enumerate(poses):
            hits=[]
            for part,b in movers:
                q=H.moved(M.copy(b),*xyz);qb=H.bounds(q)
                for nn,other,ob in fixed:
                    if nn.startswith('AD-R30A08_'+label+'_') or not overlaps(qb,ob):continue
                    v=vol(q,other)
                    if v>1e-4:hits.append({'moving':part,'fixed':nn,'mm3':v})
            qa['samples'].append({'cover':label,'translation_mm':xyz,'hits':hits})
            if ix%10==0:put('cover-removal.json',qa);adsk.doEvents()
    qa['collision_samples']=sum(bool(x['hits']) for x in qa['samples']);qa['pass']=not qa['collision_samples'];put('cover-removal.json',qa)
    G=ns['load']('r30_service');G.H=H
    put('output-inventory.json',{'revision':'R30-A08','bodies':G.rows(A.ROOT)})
    assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(target)))
    put('design.json',{'revision':'R30-A08','parent':PARENT,'native_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),
         'wall_mm':3.2,'cover_mm':4,'overall_xy_mm':[361.6,181.6],'floor_mm':3,'base_top_mm':68,'cover_top_mm':72,
         'rear_lower_tray_z_mm':[62,66],'rear_lift_mm':1.2,'front_lift_mm':9.5,'outer_corner_radius_mm':4,'edge_radius_mm':.8,
         'joints':'X-inserted tenons in closed mortises, 0.2 mm lateral and 0.15 mm vertical clearance; split printed cross-pins prevent withdrawal. No glue determines level.',
         'front_location':'Four downward tongues enter open-top grooves in front base wall; release both side catches then lift straight up.',
         'fillets':fillets,'physical_validation':False,'print_release':False,'whole_objective_complete':False})
    (EV/'generator.py').write_bytes(Path(__file__).read_bytes())
    photo('R30_A08_assembly.png',core.ViewOrientations.IsoTopRightViewOrientation)
    photo('R30_A08_top.png',core.ViewOrientations.TopViewOrientation)
    states=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    for o,on in states:o.isLightBulbOn=on and o.component.name.startswith('AD-R30A08_')
    photo('R30_A08_shell.png',core.ViewOrientations.IsoTopRightViewOrientation)
    for o,on in states:o.isLightBulbOn=on and o.component.name.startswith('AD-R30A08_REAR_')
    photo('R30_A08_rear_cover.png',core.ViewOrientations.IsoTopRightViewOrientation)
    for o,on in states:o.isLightBulbOn=on
    finish(old)
