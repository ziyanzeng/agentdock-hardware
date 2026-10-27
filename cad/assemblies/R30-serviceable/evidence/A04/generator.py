"""R30 serviceable enclosure iteration; preserve inputs and inspect real solids."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion


def write(name, data):
    (OUT/'evidence'/name).write_text(json.dumps(data, indent=2, ensure_ascii=False)+'\n')


def rows(root):
    result=[]
    for o in root.allOccurrences:
        if not o.isVisible:
            continue
        for b in o.bRepBodies:
            if b.isVisible:
                result.append({'path':o.fullPathName,'name':b.name,
                               'bounds':H.bounds(b),'volume_mm3':b.volume*1000,
                               'solid':b.isSolid,'lumps':b.lumps.count})
    return result


def capture():
    docs=[A.APP.documents.item(i) for i in range(A.APP.documents.count)]
    stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    records=[]
    for index,doc in enumerate(docs):
        d=fusion.Design.cast(doc.products.itemByProductType('DesignProductType'))
        if not d:
            raise RuntimeError('Non-design document left open: '+doc.name)
        name=re.sub('[^A-Za-z0-9_-]','_',doc.name)[:65]
        dst=OUT/'session-backup'/f'{stamp}_{index:02}_{name}.f3d'
        record={'name':doc.name,'was_modified':doc.isModified,'was_saved':doc.isSaved,
                'references':doc.allDocumentReferences.count,'closed':False}
        assert d.exportManager.execute(d.exportManager.createFusionArchiveExportOptions(str(dst)))
        assert dst.exists() and dst.stat().st_size>100
        record.update({'path':str(dst.relative_to(CAD)),'sha256':hashlib.sha256(dst.read_bytes()).hexdigest(),
                       'bytes':dst.stat().st_size,'visible_bodies':rows(d.rootComponent)})
        records.append(record)
        write('session-preservation.json',records)
        if record['references']:
            raise RuntimeError('Preserved linked document; dependencies need review before close')
        assert doc.close(False)
        record['closed']=True
        write('session-preservation.json',records)
    write('session-status.json',{'captured_utc':datetime.now(timezone.utc).isoformat(),
                                'remaining_documents':A.APP.documents.count,'saved_count':len(records)})


def clip(start, rear=False, deflection=0):
    length=26.0
    def shift(x):
        u=max(0,min(1,(x-start)/length))
        return deflection*u*u*(3-u)/2
    xx=[start-.5]+[start+i*length/26 for i in range(27)]
    profile=[(x,3.2+shift(x)) for x in xx]+[(x,4.4+shift(x)) for x in reversed(xx)]
    body=H.polygon(profile,68,3)
    H.union(body,H.box(start+24,3.2+deflection,64.2,4,1.2,6.8))
    H.union(body,H.box(start+22,4.2+deflection,68,8,5.3,3))
    # Positive retaining shoulder; deliberately record its small print overhang for review.
    H.union(body,H.box(start+24,1.3+deflection,65.4,4,3.1,1.1))
    if rear:
        # Mirror in Y without changing Z using the CAD kernel reflection matrix.
        m=core.Matrix3D.create();m.setCell(1,1,-1);m.setCell(1,3,18)
        assert M.transform(body,m)
    return body


def panel(side,rear=False,released=False):
    split=128 if rear else 121
    x,w=(0,split) if side=='L' else (split+.3,360-split-.3)
    y,d=(95.5,84.5) if rear else (0,95)
    body=H.box(x,y,68,w,d,3)
    if side=='L':H.union(body,H.box(split-8,y+4,68,21,d-8,1.2))
    else:H.cut(body,H.box(split-1,y+3.7,67.9,14.3,d-7.4,1.6))
    if rear:
        for i,cx in enumerate((60,180,300)):
            # Open-front wells clear the complete hanging-leaf and frame envelope.
            left=0 if i==0 else cx-58.5
            right=360 if i==2 else cx+58.5
            H.cut(body,H.box(left,95.4,67.8,right-left,65.1,3.5))
        rib_x=118.5 if side=='L' else 238.5
        H.union(body,H.box(rib_x,95.5,61,3,69,7.2))
    else:
        for cx in (60,180,300):
            H.cut(body,H.box(cx-12.4,32.6,67.8,24.8,24.8,3.5))
            H.cut(body,H.box(cx-21.4,79.6,67.8,49.7,15.6,3.5))
        for xx in (139,153,167,188,214):H.cut(body,H.cyl(xx,15,67.8,1.6,3.5))
        H.cut(body,H.cyl(229,35,67.8,6.3,3.5))
        H.cut(body,H.cyl(209,48,67.8,1,3.5))
    start=26 if side=='L' else 274
    H.cut(body,H.box(start,169 if rear else -.2,63.8,33,11.2,7.5))
    H.union(body,clip(start,rear,1.6 if released else 0))
    # Small outside-corner chamfers are straight printable edges; mating datums are retained.
    corners=[(0,180 if rear else 0)] if side=='L' else [(360,180 if rear else 0)]
    for xx,yy in corners:
        sx=1 if xx==0 else -1;sy=-1 if rear else 1
        H.cut(body,H.polygon([(xx,yy),(xx+2*sx,yy),(xx,yy+2*sy)],67.8,3.5))
    assert body.isSolid and body.lumps.count==1,(side,rear,body.lumps.count)
    return body


def add(name,body,color='blue'):
    _,comp=A.component('AD-R30_'+name,'R30_A04_COVER_STUDY_NOT_RELEASE')
    return C.writebody(comp,name,body,color)


def overlaps(a,b):
    aa=H.bounds(a);bb=H.bounds(b)
    return all(aa['min'][i]<bb['max'][i]-1e-6 and bb['min'][i]<aa['max'][i]-1e-6 for i in range(3))


def intersection(a,b):
    if not overlaps(a,b):return 0.0
    temp=M.copy(a)
    assert M.booleanOperation(temp,M.copy(b),fusion.BooleanTypes.IntersectionBooleanType)
    return abs(temp.volume*1000)


def build():
    # Home has no script shortcut; close only an untouched empty launcher document.
    if A.APP.documents.count==1:
        launch=A.APP.documents.item(0)
        ld=fusion.Design.cast(launch.products.itemByProductType('DesignProductType'))
        if ld and not launch.isModified and not launch.isSaved and ld.rootComponent.occurrences.count==0 and ld.rootComponent.bRepBodies.count==0 and ld.rootComponent.sketches.count==0:
            launch.close(False)
    if A.APP.documents.count:
        raise RuntimeError('Preserve/close open designs with r29_r30_capture before building')
    trial_rows={}
    for code in ('N3','B3'):
        trial_rows[code]=R['archive_rows'](CAD/'prototypes/R29-integrable/native'/f'{code}_assembly.f3d')
    src=R['LEGACY']/'cad/fusion/AgentDock_R26_Magnet_Retention_Review.f3d'
    assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(src)))
    C.activate();A.DESIGN.designType=fusion.DesignTypes.DirectDesignType;A.colors()
    _,work=A.component('_R30_construction');H.WORK=work
    write('input-inventory.json',{'source':str(src.relative_to(CAD)),
                                'sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'bodies':rows(A.ROOT)})
    bases=[]
    reject=('AD-MA-040','AD-MP-087','AD-EC-040','NKK_FB','NKK_AT','AD-R22_GUIDE','AD-MP-010_CARD','AD-EC-010_NFC')
    for o in A.ROOT.occurrences:
        if o.component.name.startswith(reject):o.isLightBulbOn=False
    for o in list(A.ROOT.occurrences):
        if not o.isVisible:continue
        n=o.component.name
        if n.startswith('AD-R19_LID_'):o.isLightBulbOn=False
        if n.startswith('AD-R22_BASE_'):
            body=M.copy(o.bRepBodies.item(0));side=n[-1]
            for xx in ((8,108) if side=='L' else (144,248,352)):
                for yy in (5,172):
                    H.cut(body,H.cyl(xx,yy,3,4.6,65.1))
                    H.union(body,H.box(xx-4.6,0 if yy==5 else 177.6,3,9.2,2.4,65))
            for start in (26,274):
                for yy in (-.1,175.5):
                    H.cut(body,H.box(start+23.6,yy,64,4.8,4.6,2.8))
            for cx in (60,180,300):
                for xx in (cx-22.5,cx+22.5):
                    for yy in (7,73.75):
                        H.cut(body,H.box(xx-1.7,yy-1.2,2,3.4,2.4,1.3))
            assert body.isSolid and body.lumps.count==1
            bases.append(add('BASE_'+side,body));o.isLightBulbOn=False
    for slot,cx in enumerate((60,180,300),1):
        for code,rr in trial_rows.items():
            for name,b in rr:
                if name.startswith('B3_14'):continue
                placed=H.moved(M.copy(b),cx-60,0,0)
                if name.startswith('B3_01_'):
                    for mx in (cx-20,cx+20):
                        H.cut(placed,H.cyl(mx,32,63.9,1.35,4.2))
                        H.cut(placed,M.createCylinderOrCone(A.point(mx,32,66.7),.135,A.point(mx,32,68.1),.25))
                add(f'{code}_S{slot}_{name}',placed,
                    'orange' if any(t in name for t in ('slider','card','spring')) else 'blue')
        for side,sign in (('L',-1),('R',1)):
            xx=cx+sign*22.5
            bridge=H.box(xx-2.5,5.5,56,5,70.5,8)
            for yy,depth in ((5.5,3),(71.5,4.5)):
                H.union(bridge,H.box(xx-2.5,yy,3.2,5,depth,53.2))
            for yy in (7,73.75):
                H.union(bridge,H.box(xx-4,yy-2,3.2,8,4,3))
                H.union(bridge,H.box(xx-1.5,yy-1,2.2,3,2,1.2))
            mount_x=cx+sign*20
            H.union(bridge,H.box(mount_x-3,29,56,6,6,8))
            H.cut(bridge,H.cyl(mount_x,32,58,1,6.1))
            add(f'BUTTON_BRIDGE_{side}_S{slot}',bridge)
    for slot,cx in enumerate((60,180,300),1):
        dx=cx-3.45
        old=next(o for o in A.ROOT.occurrences if o.isVisible and o.component.name==f'AD-R20_FRAME_S{slot}')
        frame=M.copy(old.bRepBodies.item(0))
        for xx in (dx-46,dx+36):
            H.union(frame,H.box(xx,102,65,10,17,2.8))
        H.cut(frame,H.box(dx-42.3,101.7,67.8,84.6,17.6,3.5))
        assert frame.isSolid and frame.lumps.count==1,('frame with ledge cleats',slot,frame.lumps.count)
        add(f'FRAME_S{slot}',frame);old.isLightBulbOn=False
        add(f'DISPLAY_LEDGE_S{slot}',H.box(dx-42,102,68,84,17,3))
    covers=[];report={'revision':'R30-A04','scope':'independent covers; R29 N3/B3 integrated on base-mounted button bridges; remaining controls and harness supports under audit',
                     'whole_objective_complete':False,'physical_validation':False,'cover_parts':[],
                     'old_lid_screw_bosses_removed':10,'proposed_lid_screws':0,
                     'button_mount':'two proposed M2.5 x 8 flat-head screws per selector; guide flange changed to D2.7 clearance and D5 nominal countersink; base bridge D2 trial pilot. Screw head must finish below Z68. Exact hardware and torque not qualified; no fastener through removable cover',
                     'button_bridges':{'quantity':6,'floor_attachment':'two keyed adhesive feet per bridge; 0.2 mm glue gap; slots depth 1 mm with 2 mm remaining floor'},
                     'fixed_display_ledge':{'size_mm':[84,17,3],'top_z_mm':71,'front_leaf_gap_mm':4,'attachment':'two 6 x 17 mm minimum overlap cleats, 0.2 mm adhesive gap; adhesive and strength unvalidated'},
                     'cover_joint':'0.3 mm seam; 13 mm lap with 0.3 mm glue-layer clearance; front split X121, rear split X128 avoids dividing 3 mm comb rib',
                     'rear_cover_lift_mm':8.0,'clip_release_mm':1.6,'clip_beam_mm':[26,1.2,3],
                     'clip_estimated_small_deflection_outer_strain':1.5*1.2*1.6/26**2,
                     'strain_is_not_material_allowable_or_fatigue_validation':True}
    for rear in (False,True):
        for side in ('L','R'):
            label=('REAR_' if rear else 'FRONT_')+side
            body=add(label,panel(side,rear));covers.append((label,body))
            report['cover_parts'].append({'name':label,'bounds_mm':H.bounds(body),'lumps':body.lumps.count})
    for comp in A.DESIGN.allComponents:
        for sketch in comp.sketches:sketch.isVisible=False
    H.photograph(OUT/'images/R30_A04_cover_study.png',core.ViewOrientations.IsoTopRightViewOrientation)
    exp=A.DESIGN.exportManager
    target=OUT/'native/AgentDock_R30_A04_CoverStudy.f3d'
    assert exp.execute(exp.createFusionArchiveExportOptions(str(target)))
    report['native_sha256']=hashlib.sha256(target.read_bytes()).hexdigest()
    report['generator_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    write('cover-study.json',report)
    write('output-inventory.json',{'revision':'R30-A04','bodies':rows(A.ROOT)})
    visible=[]
    for o in A.ROOT.allOccurrences:
        if o.isVisible:
            for b in o.bRepBodies:
                if b.isVisible:visible.append((o.fullPathName+'/'+b.name,M.copy(b),H.bounds(b)))
    static=[]
    for i,(name,b,bb) in enumerate(visible):
        if not name.startswith('AD-R30_'):continue
        for j,(nn,other,ob) in enumerate(visible):
            if j==i or (nn.startswith('AD-R30_') and j<i):continue
            if not all(bb['min'][k]<ob['max'][k]-1e-6 and ob['min'][k]<bb['max'][k]-1e-6 for k in range(3)):continue
            v=intersection(b,other)
            if v>1e-4:static.append({'a':name,'b':nn,'mm3':v})
    write('static-intersections.json',{'scope':'every new R30 body versus every visible body','intersections':static,'raw_no_suppression':True,'physical_validation':False})
    # Check the prescribed released shape and removal poses against every visible fixed solid.
    fixed=[]
    for o in A.ROOT.allOccurrences:
        if o.isVisible:
            for b in o.bRepBodies:
                if b.isVisible:fixed.append((o.fullPathName+'/'+b.name,M.copy(b),H.bounds(b)))
    qa={'status':'running','scope':'prescribed clip deflection and sampled cover removal; installed R26 mechanisms retained',
        'physical_tests':False,'continuous_path_proven':False,'other_cover_installed':True,'samples':[]}
    for rear in (False,True):
        for side in ('L','R'):
            label=('REAR_' if rear else 'FRONT_')+side
            released=panel(side,rear,True)
            lift=8.0 if rear else 9.5
            poses=[(0,0,i*lift/20) for i in range(21)]
            poses += [(0,(1 if rear else -1)*i,lift) for i in range(1,111)]
            for j,xyz in enumerate(poses):
                moving=H.moved(M.copy(released),*xyz);hits=[];mb=H.bounds(moving)
                for name,b,bb in fixed:
                    if name.startswith('AD-R30_'+('REAR_' if rear else 'FRONT_')):continue
                    if not all(mb['min'][k]<bb['max'][k]-1e-6 and bb['min'][k]<mb['max'][k]-1e-6 for k in range(3)):continue
                    v=intersection(moving,b)
                    if v>1e-4:hits.append({'part':name,'mm3':v})
                qa['samples'].append({'cover':label,'translation_mm':xyz,'hits':hits})
            write('cover-removal-qa.json',qa);adsk.doEvents()
    qa['status']='complete';qa['sample_count']=len(qa['samples'])
    qa['collision_sample_count']=sum(bool(r['hits']) for r in qa['samples'])
    qa['pass']=qa['collision_sample_count']==0
    write('cover-removal-qa.json',qa)
    motion={'scope':'R29 slider/card against surroundings; internal latch dynamics excluded and retained as R29 physical test',
            'physical_validation':False,'samples':[]}
    for code in ('B3','N3'):
        for slot in (1,2,3):
            own=f'AD-R30_{code}_S{slot}_'
            target=next((b for n,b,bb in visible if n.startswith(own+('B3_02_' if code=='B3' else 'N3_02_'))),None)
            assert target
            for i in range(81 if code=='B3' else 101):
                travel=-i/10 if code=='B3' else i/2
                moving=H.moved(M.copy(target),0,0,travel);mb=H.bounds(moving);hits=[]
                for nn,b,bb in visible:
                    if nn.startswith(own):continue
                    if not all(mb['min'][k]<bb['max'][k]-1e-6 and bb['min'][k]<mb['max'][k]-1e-6 for k in range(3)):continue
                    v=intersection(moving,b)
                    if v>1e-4:hits.append({'part':nn,'mm3':v})
                motion['samples'].append({'mechanism':code,'slot':slot,'z_mm':travel,'hits':hits})
            write('control-surroundings-qa.json',motion);adsk.doEvents()
    motion['sample_count']=len(motion['samples']);motion['collision_sample_count']=sum(bool(x['hits']) for x in motion['samples'])
    motion['sampled_surroundings_clear']=motion['collision_sample_count']==0
    write('control-surroundings-qa.json',motion)
    write('session-after-build.json',{'saved_native':str(target) if isinstance(target,Path) else 'native/AgentDock_R30_A04_CoverStudy.f3d',
                                     'close_after_export':True,'remaining_designs_expected':0})
    assert A.APP.activeDocument.close(False)
    write('session-after-build.json',{'saved_native':'native/AgentDock_R30_A04_CoverStudy.f3d','remaining_documents':A.APP.documents.count})


def run(namespace,mode):
    global A,C,H,M,R,CAD,OUT
    R=namespace;A=R['A'];C=R['C'];H=R['H'];M=R['M'];CAD=R['CAD']
    OUT=CAD/'assemblies/R30-serviceable'
    A.OUTPUT=OUT/'evidence';A.REPORT={}
    for sub in ['evidence','native','images','stl','session-backup']:
        (OUT/sub).mkdir(parents=True,exist_ok=True)
    try:
        write('run-status.json',{'operation':mode,'state':'running','started_utc':datetime.now(timezone.utc).isoformat()})
        if mode=='r29_r30_capture':capture()
        elif mode=='r29_r30_build':build()
        else:raise ValueError(mode)
        write('run-status.json',{'operation':mode,'state':'complete','completed_utc':datetime.now(timezone.utc).isoformat()})
        A.APP.userInterface.messageBox(mode+' completed; saved under cad/assemblies/R30-serviceable.')
    except Exception:
        write('run-status.json',{'operation':mode,'state':'failed','error':traceback.format_exc()})
        A.APP.userInterface.messageBox(traceback.format_exc())
