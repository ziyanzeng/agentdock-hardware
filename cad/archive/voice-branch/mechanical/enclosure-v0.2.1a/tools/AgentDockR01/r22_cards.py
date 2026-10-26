"""Anchored stationary-card detents and removable guide fastening."""
import importlib.util
import json
import math
from pathlib import Path
import adsk.core as core
import adsk.fusion as fusion

NAME = 'AgentDock_R22_Card_Retention'
PREFIX = 'AD-R22_'
BASE = 'AgentDock_R21_USB_Source_Review'


def run(api, mode):
    global A, M, R, Q, C, P, H, K, G
    A = api
    M = fusion.TemporaryBRepManager.get()
    for filename, key in [('r04_tall.py','R'), ('r05_compact.py','Q'),
                          ('r06_components.py','C'), ('r07_interconnect.py','P'),
                          ('r18_retention.py','H'), ('r13_retention.py','K'),
                          ('r17_frame.py','G')]:
        spec = importlib.util.spec_from_file_location('r22_'+key, Path(__file__).with_name(filename))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        globals()[key] = mod
        mod.A = A
        mod.M = M
    C.R=R; C.Q=Q; Q.R=R; P.C=C; P.R=R; P.Q=Q
    H.C=C; H.R=R; K.C=C; K.R=R; K.Q=Q; G.C=C; G.R=R
    C.activate()
    if mode == 'r22_build_check':
        build(); check()
    elif mode == 'r22_check':
        check()
    elif mode == 'r22_publish':
        publish()
    elif mode == 'r22_saved_check':
        saved_check()
    else:
        raise ValueError(mode)
    A.APP.userInterface.messageBox(mode+' completed.')


def prism(c, name, xz, y=79.8, depth=4.4):
    plane_input=c.constructionPlanes.createInput()
    plane_input.setByOffset(c.xZConstructionPlane,A.value(-y))
    plane=c.constructionPlanes.add(plane_input)
    plane.isLightBulbOn=False
    sk=c.sketches.add(plane)
    sk.name=name+'_section'
    pts=[sk.modelToSketchSpace(A.point(x,y,z)) for x,z in xz]
    for p,q in zip(pts,pts[1:]+pts[:1]):
        sk.sketchCurves.sketchLines.addByTwoPoints(p,q)
    feature=A.extrude(c,sk,name,depth,A.NEW)
    sk.isVisible=False
    return feature


def copy(old, name, color):
    _,c=A.component(PREFIX+name,'PROJECT_REVIEW_GEOMETRY')
    for b in old.bRepBodies:
        C.writebody(c,b.name,M.copy(b),color)
    old.isLightBulbOn=False
    A.REPORT['hidden_parts'].append(old.fullPathName)
    return c


def union_body(c, temp):
    H.union(c,temp)


def nose_points(cx,side,displacement=0):
    return [(cx+side*(x+displacement),z) for x,z in
            [(23.7,53.2),(21.4,53.2),(20.25,55.5),
             (20.25,55.9),(21.4,58.2),(23.7,58.2)]]


def screw_matrix(x,y):
    mat=core.Matrix3D.create()
    mat.setWithCoordinateSystem(A.point(x,y,.15),core.Vector3D.create(0,0,1),
                                core.Vector3D.create(1,0,0),core.Vector3D.create(0,1,0))
    return mat


def nut_matrix(x,y):
    mat=core.Matrix3D.create()
    mat.translation=core.Vector3D.create(x/10,y/10,.6)
    return mat


def add_source(label,records,mat):
    _,c=A.component(PREFIX+label,'UNMODIFIED_SUPPLIER_STEP_PROPOSED_NOT_PURCHASED')
    for i,(_,_,b) in enumerate(records):
        q=M.copy(b)
        assert M.transform(q,mat)
        C.writebody(c,'Source_'+str(i),q,'gray')
    return c


def build():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(BASE+'.f3d'))))
    C.activate(); A.DESIGN.designType=fusion.DesignTypes.DirectDesignType; A.colors()
    A.REPORT={'revision':'R22','base':'R21','hidden_parts':[],'guides':[],
              'physical_validation':False,'electrical_CAD_changed':False,'BOM_changed':False,
              'status':'building','sources':{
                  'screw':'vendor/r17-hardware/Wurth_40243_10_M3x10.stp',
                  'nut':'vendor/r20-hardware/Wurth_032293_M3_nut.stp'},
              'deformation_model':'geometric prescribed deflection, not FEA or force prediction'}
    sources={key:H.cached_step(A.CAD/path) for key,path in A.REPORT['sources'].items()}
    bases=[]
    for side in ('L','R'):
        old=next(o for o in A.ROOT.occurrences if o.isVisible and o.component.name=='AD-R17_BASE_'+side)
        bases.append(copy(old,'BASE_'+side,'blue'))
    for slot,cx in enumerate((60,180,300),1):
        old=next(o for o in A.ROOT.occurrences if o.isVisible and o.component.name==f'AD-MP-041_CARD_GUIDE_{slot}')
        guide=copy(old,'GUIDE_S'+str(slot),'blue')
        # The inherited channel stopped 0.4 mm below the inserted card.
        union_body(guide,C.box_tool(cx-21.4,79.6,37.5,42.8,4.8,.5))
        for side in (-1,1):
            oldarm=next(o for o in A.ROOT.occurrences if o.isVisible and o.component.name==f'AD-MP-041_CARD_FLEXURE_{slot}_{side}_UNQUALIFIED')
            oldarm.isLightBulbOn=False; A.REPORT['hidden_parts'].append(oldarm.fullPathName)
            xx=cx-24.8 if side<0 else cx+23.6
            union_body(guide,C.box_tool(xx,79.8,38,1.2,4.4,17.9))
            nose=prism(guide,'Ramped_nose_'+str(side),nose_points(cx,side))
            t=M.copy(nose); nose.deleteMe(); union_body(guide,t)
            gx=cx-26.85 if side<0 else cx+25.85
            union_body(guide,C.box_tool(min(gx,xx),79.8,38,abs(gx-xx)+1.2,4.4,2.5))
            union_body(guide,C.box_tool(gx,79.8,40.4,1,4.4,18.6))
        for side in (-1,1):
            x=cx+side*23; y=82
            union_body(guide,C.cylz(x,y,3,5,7))
            K.hexprism(guide,'M3_nut_pocket_'+str(side),x,y,6,5.8,2.65,'z',A.CUT)
            C.cut(guide,C.box_tool(x-2.9,75.9,6,5.8,6.2,2.65))
            C.cut(guide,C.cylz(x,y,2.9,1.7,8))
            for base in bases:C.cut(base,G.countersink(x,y))
            add_source('SCREW_S'+str(slot)+'_'+str(side),sources['screw'],screw_matrix(x,y))
            add_source('NUT_S'+str(slot)+'_'+str(side),sources['nut'],nut_matrix(x,y))
        A.color(guide,'blue')
        A.REPORT['guides'].append({'slot':slot,'component':guide.name,'center_x_mm':cx,
            'card_bottom_z_mm':38,'beam_root_z_mm':40.5,'nose_load_z_mm':55.7,
            'beam_section_mm':[1.2,4.4],'edge_deflection_mm':.75,
            'travel_stop_mm':1.05,'nose_flat_mm':.4,'nut_z_span_mm':[6,8.4],
            'screw_head_top_z_mm':.15,'screw_tip_z_mm':10.15,'fasteners':2})
        A.checkpoint('R22 NFC guide '+str(slot))
    for c in A.DESIGN.allComponents:
        for sk in c.sketches:sk.isVisible=False
    capture()
    exp=A.DESIGN.exportManager
    A.REPORT['archive_export_ok']=exp.execute(exp.createFusionArchiveExportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    A.REPORT['step_export_ok']=exp.execute(exp.createSTEPExportOptions(str(A.OUTPUT/(NAME+'.step'))))
    A.REPORT['status']='exported_pending_check'
    (A.OUTPUT/'r22-integration.json').write_text(json.dumps(A.REPORT,indent=2))


def capture():
    R.views('R22',A.OUTPUT)
    state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    try:
        for o,on in state:
            n=o.component.name
            o.isLightBulbOn=on and (n==PREFIX+'GUIDE_S1' or n.startswith((PREFIX+'SCREW_S1',PREFIX+'NUT_S1')) or n=='AD-MP-010_CARD_R05_LOW_1' or n.startswith('AD-EC-010_NFC_B0BKZVMPCV_1'))
        P.saveview('R22_card_retention',core.ViewOrientations.IsoTopRightViewOrientation)
        P.saveview('R22_card_front',core.ViewOrientations.FrontViewOrientation)
        for o,_ in state:
            if o.component.name=='AD-MP-010_CARD_R05_LOW_1' or o.component.name.startswith('AD-EC-010_NFC_B0BKZVMPCV_1'):o.isLightBulbOn=False
        P.saveview('R22_empty_guide',core.ViewOrientations.IsoTopRightViewOrientation)
    finally:
        for o,on in state:o.isLightBulbOn=on
    P.saveview('R22_review',core.ViewOrientations.FrontViewOrientation)


def clean(report):
    return not report['interferences'] and not report['errors']


def check():
    A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(A.OUTPUT/(NAME+'.f3d'))))
    C.activate()
    rows=Q.bodies()
    new=[r for r in rows if r[0].startswith(PREFIX)]
    rest=[r for r in rows if not r[0].startswith(PREFIX)]
    pairs=Q.collide([new],True)
    out={'revision':'R22','archive_reopened':True,'new_body_count':len(new),
         'other_body_count':len(rest),'new_to_rest':Q.collide([new,rest]),
         'new_pairs':pairs,'physical_validation':False,
         'force_and_fatigue_validated':False,'deformation_check':'prescribed geometry only'}
    out['printed_parts']=[{'component':o.component.name,'bodies':o.component.bRepBodies.count,
        'lumps':[b.lumps.count for b in o.component.bRepBodies]} for o in A.ROOT.occurrences
        if o.isVisible and o.component.name.startswith((PREFIX+'GUIDE',PREFIX+'BASE'))]
    out['connected_parts_pass']=len(out['printed_parts'])==5 and all(r['bodies']==1 and r['lumps']==[1] for r in out['printed_parts'])
    out['compact']={'leaves':sum(o.isVisible and o.component.name.startswith('flap_24_') for o in A.ROOT.allOccurrences),
        'gaps_mm':[o.preciseBoundingBox.minPoint.z*10-71 for o in A.ROOT.allOccurrences if o.isVisible and o.component.name.startswith('flap_24_25')],
        'card_exposure_mm':[o.preciseBoundingBox.maxPoint.z*10-71 for o in A.ROOT.occurrences if o.isVisible and o.component.name.startswith('AD-MP-010_CARD_R05_LOW')]}
    out['compact_pass']=out['compact']['leaves']==72 and len(out['compact']['gaps_mm'])==3 and all(abs(v-4)<1e-6 for v in out['compact']['gaps_mm']) and len(out['compact']['card_exposure_mm'])==3 and all(abs(v-12)<1e-6 for v in out['compact']['card_exposure_mm'])
    # A copied supplier joint is the comparison basis for simplified thread ribs.
    out['source_fidelity']=[]
    out['joint_source_overlap']=[]
    sources={kind:H.cached_step(A.CAD/path) for kind,path in json.loads((A.OUTPUT/'r22-integration.json').read_text())['sources'].items()}
    for slot,cx in enumerate((60,180,300),1):
        for side in (-1,1):
            joint=[]
            for kind,mat in [('screw',screw_matrix(cx+side*23,82)),('nut',nut_matrix(cx+side*23,82))]:
                occ=next(o for o in A.ROOT.occurrences if o.component.name==PREFIX+kind.upper()+'_S'+str(slot)+'_'+str(side))
                for i,(_,_,source) in enumerate(sources[kind]):
                    expected=M.copy(source); M.transform(expected,mat)
                    b=occ.bRepBodies.item(i)
                    residual=[]
                    for first,second in [(expected,b),(b,expected)]:
                        t=M.copy(first); ok=M.booleanOperation(t,M.copy(second),fusion.BooleanTypes.DifferenceBooleanType)
                        residual.append(t.volume*1000 if ok else 0)
                    out['source_fidelity'].append({'component':occ.component.name,'body':i,'residual_mm3':residual})
                    joint.append((occ.fullPathName+'/'+b.name,expected))
            for i,(an,a) in enumerate(joint):
                for bn,b in joint[i+1:]:
                    v=overlap(a,b)
                    if v>.005:out['joint_source_overlap'].append({'a':an,'b':bn,'volume_mm3':v})
    allowed={(r['a'],r['b']):r['volume_mm3'] for r in out['joint_source_overlap']}
    out['unexplained_new_pairs']=[r for r in pairs['interferences'] if (r['a'],r['b']) not in allowed or abs(allowed[(r['a'],r['b'])]-r['volume_mm3'])>1e-5]
    out['source_fidelity_pass']=all(max(r['residual_mm3'])<1e-5 for r in out['source_fidelity'])
    out.update(motion_checks(rows))
    out['review_check_pass']=clean(out['new_to_rest']) and not out['unexplained_new_pairs'] and not pairs['errors'] and out['connected_parts_pass'] and out['compact_pass'] and out['source_fidelity_pass'] and out['card_clearance_pass'] and out['nut_loading_pass'] and out['tool_pass']
    (A.OUTPUT/'r22-reopen-qa.json').write_text(json.dumps(out,indent=2))


def overlap(a,b):
    q=M.copy(a)
    ok=M.booleanOperation(q,M.copy(b),fusion.BooleanTypes.IntersectionBooleanType)
    return q.volume*1000 if ok else 0


def motion_checks(rows):
    out={'card_poses':[],'nut_loading':[],'tool_access':[],
         'card_motion_limits':'Nose translation is prescribed. Beam stress, changing nose angle, friction and contact forces are not simulated.'}
    scratch,c=A.component('R22_QA_TEMPORARY','TEMPORARY_CHECK_GEOMETRY')
    try:
        nose={s:M.copy(prism(c,'Test_nose_'+str(s),nose_points(60,s))) for s in (-1,1)}
        scratch.isLightBulbOn=False
        for slot,cx in enumerate((60,180,300),1):
            card=next(b for p,b,_ in rows if p==f'AD-MP-010_CARD_R05_LOW_{slot}:1')
            guide=next(b for p,b,_ in rows if p==PREFIX+'GUIDE_S'+str(slot)+':1')
            rigid=M.copy(guide)
            for x in (cx-25.1,cx+19):
                assert M.booleanOperation(rigid,C.box_tool(x,79.5,40.5,6.1,5,19.2),fusion.BooleanTypes.DifferenceBooleanType)
            static=[r for r in rows if r[0] not in (f'AD-MP-010_CARD_R05_LOW_{slot}:1',PREFIX+'GUIDE_S'+str(slot)+':1')
                    and not r[0].startswith(f'AD-EC-010_NFC_B0BKZVMPCV_{slot}_')]
            static.append(('Rigid_guide_except_flexing_arms',rigid,rigid.preciseBoundingBox))
            for step in range(91):
                lift=step*.5; moving=M.copy(card);R.move(moving,(0,0,lift))
                required=[];tip_overlaps=[]
                for side in (-1,1):
                    n=M.copy(nose[side]);R.move(n,(cx-60,0,0))
                    def v(d):
                        t=M.copy(n);R.move(t,(side*d,0,0));return overlap(t,moving)
                    if v(0)<1e-6:d=0
                    else:
                        lo,hi=0,.8
                        for _ in range(11):
                            mid=(lo+hi)/2
                            if v(mid)>1e-6:lo=mid
                            else:hi=mid
                        d=hi
                    required.append(d);tip_overlaps.append(v(d))
                hit=Q.collide([[('Moving_card',moving,moving.preciseBoundingBox)],static])
                out['card_poses'].append({'slot':slot,'lift_mm':lift,'prescribed_nose_deflections_mm':required,
                    'tip_overlap_mm3':tip_overlaps,'static_hits':hit['interferences'],'errors':hit['errors']})
            for side in (-1,1):
                nutpath=PREFIX+'NUT_S'+str(slot)+'_'+str(side)+':1'
                screwpath=PREFIX+'SCREW_S'+str(slot)+'_'+str(side)+':1'
                nb=next(b for p,b,_ in rows if p==nutpath)
                obstacles=[r for r in rows if r[0] not in (nutpath,screwpath)]
                for step in range(21):
                    n=M.copy(nb);R.move(n,(0,-step*.5,0))
                    hit=Q.collide([[('Loading_nut',n,n.preciseBoundingBox)],obstacles])
                    out['nut_loading'].append({'slot':slot,'side':side,'offset_mm':step*.5,'hits':hit['interferences'],'errors':hit['errors']})
                tool=C.cylz(cx+side*23,82,-30,2.4,30.15)
                hit=Q.collide([[('TX10_shank_envelope',tool,tool.preciseBoundingBox)],obstacles])
                out['tool_access'].append({'slot':slot,'side':side,'hits':hit['interferences'],'errors':hit['errors']})
    finally:
        scratch.deleteMe()
    out['max_required_deflection_mm']=max(max(r['prescribed_nose_deflections_mm']) for r in out['card_poses'])
    out['engagement_present_pass']=.74 < out['max_required_deflection_mm'] < .801
    out['card_clearance_pass']=out['engagement_present_pass'] and len(out['card_poses'])==273 and all(not r['static_hits'] and not r['errors'] and max(r['tip_overlap_mm3'])<1e-5 and max(r['prescribed_nose_deflections_mm'])<.801 for r in out['card_poses'])
    out['nut_loading_pass']=len(out['nut_loading'])==126 and all(not r['hits'] and not r['errors'] for r in out['nut_loading'])
    out['tool_pass']=len(out['tool_access'])==6 and all(not r['hits'] and not r['errors'] for r in out['tool_access'])
    return out


def publish():
    qa=json.loads((A.OUTPUT/'r22-reopen-qa.json').read_text())
    assert qa['review_check_pass'],'R22 has unresolved nominal interference'
    C.activate(); A.colors(); doc=A.APP.activeDocument
    capture(); section_view()
    for project in A.APP.data.dataProjects:
        if project.name=='AgentDock':
            assert doc.saveAs(NAME,project.rootFolder,'R22 review: NFC card guide, ramped flexures, travel stops and bottom-access fastening. Materials/force/life/whole-device service remain open.','')
            break
    else:raise RuntimeError('AgentDock project missing')
    saved_check()


def section_view():
    state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
    cutaway,c=A.component('R22_SECTION_REVIEW_ONLY','TEMPORARY_SECTION_NOT_MANUFACTURED')
    try:
        for o,on in state:
            n=o.component.name
            if on and (n==PREFIX+'GUIDE_S1' or n=='AD-MP-010_CARD_R05_LOW_1'):
                for b in o.bRepBodies:
                    q=M.copy(b)
                    assert M.booleanOperation(q,C.box_tool(0,0,-5,120,82,120),fusion.BooleanTypes.DifferenceBooleanType)
                    C.writebody(c,n,q,'orange' if 'CARD' in n else 'blue')
            o.isLightBulbOn=False
        P.saveview('R22_card_section',core.ViewOrientations.FrontViewOrientation)
    finally:
        cutaway.deleteMe()
        for o,on in state:o.isLightBulbOn=on
    P.saveview('R22_review',core.ViewOrientations.FrontViewOrientation)


def saved_check():
    C.activate(); doc=A.APP.activeDocument
    info={'document':doc.name,'saved':bool(doc.dataFile),'is_modified':doc.isModified}
    if doc.dataFile:info.update({'data_file_id':doc.dataFile.id,'version':doc.dataFile.versionNumber,'processing_complete':doc.dataFile.isComplete})
    (A.OUTPUT/'r22-active-document.json').write_text(json.dumps(info,indent=2))
