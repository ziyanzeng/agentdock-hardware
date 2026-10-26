"""Place the TI-linked Hall package with explicitly derived formed leads."""
import csv
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import adsk.core as core
import adsk.fusion as fusion

NAME = 'AgentDock_R12_Compact_TI_Hall'
PREFIX = 'AD-EC-HALL_TI_FORMED_SLOT'
MPN = 'DRV5023AJELPGMQ1'


def run(api, mode):
    global A, M, R, Q, C, P, E, T
    A = api
    M = fusion.TemporaryBRepManager.get()
    for filename, key in [('r04_tall.py', 'R'), ('r05_compact.py', 'Q'),
                          ('r06_components.py', 'C'), ('r07_interconnect.py', 'P'),
                          ('r08_vendor_parts.py', 'E'), ('r10_resistors.py', 'T')]:
        spec = importlib.util.spec_from_file_location('r12_' + key, Path(__file__).with_name(filename))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        globals()[key] = mod
        mod.A = A
        mod.M = M
    C.R = R; C.Q = Q; Q.R = R; P.C = C; P.R = R; P.Q = Q
    C.activate()
    if mode == 'r12_inspect':
        inspect()
    elif mode == 'r12_build':
        build()
    elif mode == 'r12_check':
        check()
    A.APP.userInterface.messageBox(mode + ' completed.')


def source():
    record = json.loads((A.CAD / 'evidence/r12-hall-download.json').read_text())
    model = record['models'][0]
    path = A.CAD / model['file']
    if hashlib.sha256(path.read_bytes()).hexdigest() != model['sha256']:
        raise RuntimeError('Hall source hash changed')
    return record, C.step_records(path)


def inspect():
    record, rows = source()
    data = {'source': record, 'vendor': [], 'current': []}
    for cn, bn, b in rows:
        data['vendor'].append({'component': cn, 'body': bn, 'solid': b.isSolid,
                               'bounds': R.bounds(b.preciseBoundingBox), 'volume_mm3': b.volume * 1000})
    for o in A.ROOT.allOccurrences:
        if not o.isVisible:
            continue
        if o.component.name.startswith(('AD-EC-DRV5023', 'AD-MP-033', 'AD-MP-034', 'AD-EC-9098')) or 'hall_probe' in o.component.name:
            data['current'].append({'path': o.fullPathName, 'name': o.component.name,
                                    'bounds': R.bounds(o.preciseBoundingBox),
                                    'bodies': [{'name': b.name, 'bounds': R.bounds(b.preciseBoundingBox)}
                                               for b in o.bRepBodies if b.isVisible]})
    (A.OUTPUT / 'r12-inspection.json').write_text(json.dumps(data, indent=2))


def formed_tail(c, x, y, z):
    """R1 centerline bend joins the retained source lead at its straight section."""
    width, thickness, radius = .415, .435, 1.0
    cx, end = x + radius, 59.2 + (x - 54.4775)
    ri, ro = radius - thickness / 2, radius + thickness / 2
    sk = c.sketches.add(A.plane(c, z - width / 2))
    sk.name = 'DERIVED_90deg_R1_formed_tail'
    lines, arcs = sk.sketchCurves.sketchLines, sk.sketchCurves.sketchArcs
    p = [A.point(cx-ri,y), A.point(cx,y+ri), A.point(end,y+ri),
         A.point(end,y+ro), A.point(cx,y+ro), A.point(cx-ro,y)]
    arcs.addByThreePoints(p[0], A.point(cx-ri/math.sqrt(2), y+ri/math.sqrt(2)), p[1])
    lines.addByTwoPoints(p[1],p[2]); lines.addByTwoPoints(p[2],p[3]); lines.addByTwoPoints(p[3],p[4])
    arcs.addByThreePoints(p[4], A.point(cx-ro/math.sqrt(2), y+ro/math.sqrt(2)), p[5])
    lines.addByTwoPoints(p[5],p[0])
    before = {b.entityToken for b in c.bRepBodies}
    A.extrude(c, sk, 'DERIVED_tail', width)
    b = next(b for b in c.bRepBodies if b.entityToken not in before)
    t = M.copy(b)
    b.deleteMe()
    return t, end


def build():
    record, rows = source()
    if len(rows) != 4 or not all(b.isSolid for _, _, b in rows):
        raise RuntimeError('Expected one Hall body and three solid leads')
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(
        str(A.OUTPUT / 'AgentDock_R11_Compact_TI_Packages.f3d')))
    C.activate(); A.DESIGN.designType = fusion.DesignTypes.DirectDesignType; A.colors()
    doc = A.APP.activeDocument
    A.REPORT = {'revision': 'R12', 'geometry_base': 'R11', 'hidden_native_parts': [],
                'hall_components': [], 'status': 'building', 'BOM_changed': False,
                'electrical_CAD_changed': False,
                'source_classification': 'Exact TI-linked unformed STEP; unmodified package body and retained lead roots; custom bend and cut tails',
                'magnetic_validation': False, 'forming_process_validation': False}
    old = [o for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('AD-EC-DRV5023_LPG_90DEG_FORMED')]
    old.sort(key=lambda o: o.preciseBoundingBox.minPoint.x)
    if len(old) != 3:
        raise RuntimeError('Expected three prior Hall assemblies')
    body = next(b for cn, _, b in rows if cn.startswith('BODY'))
    leads = sorted([b for cn, _, b in rows if cn.startswith('LEAD')], key=lambda b: T.center(b.preciseBoundingBox)[0])
    audit = {r['board']: r for r in csv.DictReader((A.PACKAGE/'data/component-audit.csv').open(encoding='utf-8-sig')) if r['mpn'] == MPN}
    for slot, previous in enumerate(old, 1):
        if hashlib.sha256((A.PACKAGE.parents[1]/audit['probe'+str(slot)]['source_pcb']).read_bytes()).hexdigest() != audit['probe'+str(slot)]['source_sha256']:
            raise RuntimeError('Native Hall PCB changed')
        head = next(b for b in previous.bRepBodies if 'Marked_sensing_face' in b.name)
        bb = R.bounds(head.preciseBoundingBox)
        dx, dz = bb['min'][0] - 53.5, bb['min'][2] - 131.75
        mat = core.Matrix3D.create()
        mat.setWithCoordinateSystem(A.point(54.26+dx,130.475,133.75+dz),
                                    core.Vector3D.create(0,0,-1), core.Vector3D.create(1,0,0), core.Vector3D.create(0,-1,0))
        E.hide([previous.fullPathName])
        _, c = A.component(PREFIX+str(slot), 'TI_BODY_WITH_PROJECT_FORMED_LEADS')
        c.attributes.add('AgentDock', 'MPN', MPN)
        c.attributes.add('AgentDock', 'PCB_reference', 'probe'+str(slot)+':U1')
        c.attributes.add('AgentDock', 'source_file', record['models'][0]['file'])
        c.attributes.add('AgentDock', 'formed_leads', 'Project-derived R1 bend; qualification pending')
        t = M.copy(body); M.transform(t,mat)
        placed = C.writebody(c,'TI_LPG0003A_PACKAGE_UNMODIFIED',t,'black')
        pins=[]
        for pin, b in enumerate(leads, 1):
            root = M.copy(b); M.transform(root,mat)
            M.booleanOperation(root, C.box_tool(50+dx,120,125+dz,12,13.75,20), fusion.BooleanTypes.IntersectionBooleanType)
            z = 133.75+dz+(2-pin)*1.27
            tail, end = formed_tail(c,54.4775+dx,133.75,z)
            if not M.booleanOperation(root,tail,fusion.BooleanTypes.UnionBooleanType):
                raise RuntimeError('Formed lead union failed')
            placedlead=C.writebody(c,'Pin_'+str(pin)+'_TI_ROOT_DERIVED_BEND',root,'gray')
            u = float(audit['probe'+str(slot)]['u_mm'])+(pin-1)*1.27
            pin_z = 139.75-u+dz
            pins.append({'pin':pin,'net':json.loads(audit['probe'+str(slot)]['pad_nets_and_drills'])[pin-1]['net'],
                         'lead_center_yz_mm':[134.75,z], 'native_pad_center_yz_mm':[134.75,pin_z],
                         'hole_diameter_mm':.75,'lead_section_mm':[.435,.415],
                         'corner_to_hole_radial_clearance_mm':(.75-math.hypot(.435,.415))/2,
                         'tail_end_x_mm':end,'pcb_back_x_mm':57.3+dx,
                         'tail_protrusion_mm':end-(57.3+dx),
                         'bounds_mm':R.bounds(placedlead.preciseBoundingBox)})
        A.REPORT['hall_components'].append({'slot':slot,'reference':'probe'+str(slot)+':U1',
            'source_body_volume_mm3':body.volume*1000,'placed_body_volume_mm3':placed.volume*1000,
            'body_bounds_mm':R.bounds(placed.preciseBoundingBox),'marked_face_normal':[-1,0,0],
            'nominal_magnet_face_gap_mm':1.7,'bend_center_radius_mm':1,'straight_before_bend_mm':5.175,
            'formed_neutral_length_mm':5.175+math.pi/2+(59.2-55.4775),
            'stock_lead_length_mm':15.3,'pin_mapping':pins,'old_path':previous.fullPathName})
    for c in A.DESIGN.allComponents:
        for sk in c.sketches: sk.isVisible=False
    capture()
    exp=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    A.REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
    for project in A.APP.data.dataProjects:
        if project.name=='AgentDock':
            A.REPORT['cloud_save_requested']=doc.saveAs(NAME,project.rootFolder,'R12 exact TI-linked Hall package bodies and project-formed leads. Compact R11 geometry retained; forming and magnetic tests pending.','');break
    A.REPORT['status']='exported_pending_reopen_check'
    (A.OUTPUT/'r12-integration.json').write_text(json.dumps(A.REPORT,indent=2))


def capture():
    R.views('R12',A.OUTPUT)
    state=[(o,o.isLightBulbOn) for o in A.ROOT.allOccurrences]
    try:
        for o in A.ROOT.occurrences:
            o.isLightBulbOn=o.component.name.startswith(('AD-MA-105_COMPACT_FLIP_SLOT1',PREFIX+'1','AD-EC-HEADER_probe1'))
        for o in A.ROOT.allOccurrences:
            if o.component.name.startswith(('AD-MP-033','AD-MP-034')):o.isLightBulbOn=False
        P.saveview('R12_module_cutaway',core.ViewOrientations.IsoTopRightViewOrientation)
        keep=('AD-PCB-HALL','hall_probe','AD-MP-032','AD-EC-9098','AD-MP-022','AD-MP-023',PREFIX+'1','AD-EC-HEADER_probe1')
        for o in A.ROOT.allOccurrences:
            if o.isVisible and len(o.fullPathName.split('+'))>1:
                if not o.component.name.startswith(keep) and not any(k in o.fullPathName for k in ('AD-PCB-HALL','hall_probe')):
                    o.isLightBulbOn=False
        P.saveview('R12_hall_detail',core.ViewOrientations.IsoTopLeftViewOrientation)
        P.saveview('R12_hall_top',core.ViewOrientations.TopViewOrientation)
    finally:
        for o,on in state:o.isLightBulbOn=on
    P.saveview('R12_review',core.ViewOrientations.FrontViewOrientation)


def check():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    C.activate()
    allrows=Q.bodies();new=[r for r in allrows if r[0].startswith(PREFIX)];rest=[r for r in allrows if not r[0].startswith(PREFIX)]
    report={'revision':'R12','new_body_count':len(new),'other_body_count':len(rest),
            'intersections':Q.collide([new,rest]),'new_internal_intersections':Q.collide([new],True),
            'physical_validation':False,'forming_validation':False,'magnetic_validation':False}
    integration=json.loads((A.OUTPUT/'r12-integration.json').read_text())
    report['pin_mapping']=[];report['body_volume_errors_mm3']=[];report['magnet_clearances_mm']=[]
    for h in integration['hall_components']:
        o=next(o for o in A.ROOT.occurrences if o.component.name==PREFIX+str(h['slot']))
        body=next(b for b in o.bRepBodies if b.name=='TI_LPG0003A_PACKAGE_UNMODIFIED')
        report['body_volume_errors_mm3'].append(abs(body.volume*1000-h['source_body_volume_mm3']))
        magnet=next(o for o in A.ROOT.allOccurrences if o.isVisible and o.fullPathName.startswith('AD-MA-105_COMPACT_FLIP_SLOT'+str(h['slot'])+':') and o.component.name.startswith('AD-EC-9098'))
        measured=A.APP.measureManager.measureMinimumDistance(body,magnet.bRepBodies.item(0))
        report['magnet_clearances_mm'].append(measured.value*10)
        for p in h['pin_mapping']:
            lead=next(b for b in o.bRepBodies if b.name.startswith('Pin_'+str(p['pin'])+'_'))
            x=p['pcb_back_x_mm']-.8
            section=M.copy(lead)
            M.booleanOperation(section,C.box_tool(x-.01,134,100,.02,1.5,30),fusion.BooleanTypes.IntersectionBooleanType)
            bb=R.bounds(section.preciseBoundingBox)
            yz=[(bb['min'][i]+bb['max'][i])/2 for i in (1,2)]
            report['pin_mapping'].append({'slot':h['slot'],'pin':p['pin'],'net':p['net'],
                'actual_cross_section_yz_mm':yz,'expected_pad_yz_mm':p['native_pad_center_yz_mm'],
                'center_error_mm':max(abs(a-b) for a,b in zip(yz,p['native_pad_center_yz_mm'])),
                'minimum_radial_clearance_mm':p['corner_to_hole_radial_clearance_mm'],
                'tail_protrusion_mm':p['tail_protrusion_mm']})
    report['front_gaps_mm']=[o.preciseBoundingBox.minPoint.z*10-71 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')]
    report['visible_flap_count']=sum(o.isVisible and o.component.name.startswith('flap_24_') for o in A.ROOT.allOccurrences)
    report['nfc_exposure_mm']=[o.preciseBoundingBox.maxPoint.z*10-71 for o in A.ROOT.occurrences if o.isVisible and o.component.name.startswith('AD-MP-010_CARD_R05_LOW')]
    report['compact_invariants_pass']=report['visible_flap_count']==72 and len(report['front_gaps_mm'])==3 and all(abs(g-4)<1e-6 for g in report['front_gaps_mm']) and len(report['nfc_exposure_mm'])==3 and all(abs(g-12)<1e-6 for g in report['nfc_exposure_mm'])
    report['pin_mapping_pass']=len(report['pin_mapping'])==9 and all(p['center_error_mm']<1e-6 and p['minimum_radial_clearance_mm']>0 for p in report['pin_mapping'])
    (A.OUTPUT/'r12-reopen-qa.json').write_text(json.dumps(report,indent=2))
    candidates=[d for d in A.APP.documents if d.name.startswith(NAME)]
    doc=next((d for d in reversed(candidates) if d.dataFile),candidates[-1]);doc.activate();C.activate()
    info={'document':doc.name,'saved':bool(doc.dataFile)}
    if doc.dataFile:info.update({'data_file_id':doc.dataFile.id,'version':doc.dataFile.versionNumber})
    (A.OUTPUT/'r12-active-document.json').write_text(json.dumps(info,indent=2))
    P.saveview('R12_review',core.ViewOrientations.FrontViewOrientation)
