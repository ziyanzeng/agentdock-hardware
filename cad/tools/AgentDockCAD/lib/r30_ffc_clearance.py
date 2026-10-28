"""Move the S2 front support column outward to release the Voice J1 tail."""
from pathlib import Path
import hashlib
import json
import traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion


def run(ns):
    A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
    ev=cad/'assemblies/R30-serviceable/evidence/A38';ev.mkdir(parents=True,exist_ok=True)
    def put(n,v):(ev/n).write_text(json.dumps(v,indent=2)+'\n')
    R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H
    S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M
    F=ns['load']('r30_flip_mount');F.A=A;F.C=C;F.H=H;F.M=M;F.S=S
    sig=ns['load']('r30_shell_check').signature
    target='assemblies/R30-serviceable/native/AgentDock_R30_A38_FFCAccess.f3d'
    component='AD-R30A34_BRIDGE_L_S2'
    try:
        put('build-status.json',{'state':'running'})
        tx=R.begin_revision(ns,'R30-A38',target);H.WORK=A.ROOT
        before=G.rows(A.ROOT);prior=S.visible()
        occ=next(o for o in A.ROOT.occurrences if o.component.name==component)
        source=occ.component.bRepBodies.item(0);q=M.copy(source)
        # Preserve a 5x3 mm column, with its outer face aligned to the old foot.
        # Relief runs to the bottom: a closed cable notch would trap the connected FFC.
        H.union(q,H.box(153.5,5.5,6.1,5,3,50))
        H.cut(q,H.box(158.5,4.9,2.9,6,4.2,52.1))
        assert q.isSolid and q.lumps.count==1
        body=R.replace_body_in_place(source,q)
        occ.component.attributes.add('AgentDock','modified_revision','R30-A38')
        # The old arbitrary S ribbon is disproved by H01; preserve it only in A37.
        obsolete=next(o for o in A.ROOT.occurrences if o.component.name=='AD-R30A15_FFC_CORRIDOR_REFERENCE')
        assert obsolete.deleteMe()
        tx['allowed_hidden']=[]
        after=G.rows(A.ROOT);current=S.visible()
        changed=[r for r in current if r[0].startswith(component+':')]
        keep=lambda rows:[r for r in rows if not r['path'].startswith(component+':')]
        assert sig(keep(before))==sig(keep(after))
        hits=F.pairs(changed,[r for r in current if not r[0].startswith(component+':')])
        assert not hits, hits
        tail=H.box(159,3.55,14.525,16,8,.35)
        assert not F.pairs([('Voice_J1_8mm_tail',tail,H.bounds(tail))],
                           [r for r in current if not r[0].startswith('AD-EC-FFC_VOICE_J1_')])
        # Verify column material through the cable-height section and foot contact.
        column=M.copy(body);assert M.booleanOperation(column,H.box(153,5.4,14.65,8,3.2,.1),fusion.BooleanTypes.IntersectionBooleanType)
        foot=M.copy(body);assert M.booleanOperation(foot,H.box(153,4.9,3,10,4.2,.1),fusion.BooleanTypes.IntersectionBooleanType)
        assert abs(column.volume*1000/.1-15)<.001
        assert abs(foot.volume*1000/.1-20)<.001
        put('geometry-check.json',{'pass':True,'source':tx['parent'],'source_sha256':tx['parent_sha256'],
            'unchanged_visible_body_summaries':len(keep(after)), 'visible_body_count':len(after),
            'static_hits':hits,'column_cross_section_mm2':column.volume*1000/.1,
            'front_foot_contact_mm2':foot.volume*1000/.1,'column_bounds_at_tail_mm':H.bounds(column),
            'tail_clearance_x_mm':.5,'foot_reduced_from_nominal_mm2':32,
            'added_printed_parts':0,'added_fasteners':0,'removed_hidden_reference_bodies':64,
            'physical_strength_qualified':False})
        payload=[r for r in current if r[0].startswith('AD-R30_B3_S2_') or
                 (r[0].startswith('AD-R30A34_') and r[0].split(':')[0].endswith('_S2')) or
                 r[0].startswith('AD-R30A19_REC_')]
        names={r[0] for r in payload}
        rest=[r for r in current if r[0] not in names and not r[0].startswith(('AD-R30A14_FRONT_', 'AD-R30A29_FRONT_'))]
        samples=[]
        for xyz in [(0,0,j) for j in range(81)]+[(0,-j,80) for j in range(2,111,2)]:
            # The entire module is checked against the connected straight-tail reserve.
            h=F.translated_pairs(payload,rest+[('Voice_J1_tail',tail,H.bounds(tail))],xyz)
            samples.append({'translation_mm':xyz,'hits':h})
        put('selector-service.json',{'samples':samples,'pass':not any(r['hits'] for r in samples),
            'scope':'S2 complete rigid payload against remaining solids and Voice J1 straight tail; front cover removed. Other leads disconnected; full FFC route not proven.'})
        assert not any(r['hits'] for r in samples), 'S2 service collision'
        # Photograph only this component in the disposable working copy, then restore.
        visibility=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
        for o,on in visibility:o.isLightBulbOn=o.component.name==component
        cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation
        cam.isFitView=True;cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam
        adsk.doEvents();A.APP.activeViewport.refresh()
        assert A.APP.activeViewport.saveAsImageFile(str(ev/'support.png'),1200,1000)
        for o,on in visibility:o.isLightBulbOn=on
        opt=A.DESIGN.exportManager.createSTLExportOptions(body,str(ev/'S2_left_support.stl'))
        opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh
        assert A.DESIGN.exportManager.execute(opt)
        put('output-inventory.json',{'revision':'R30-A38','bodies':after})
        exported=R.finish_revision(ns,tx);put('export.json',exported)
        assert A.APP.activeDocument.close(False)
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/target)))
        C.activate();assert sig(after)==sig(G.rows(A.ROOT));R.check_current_only(A.ROOT,[])
        assert A.APP.activeDocument.close(False)
        put('reopen.json',{'pass':True,'visible_body_count':len(after),'remaining_documents':A.APP.documents.count})
        (ev/'executed-builder.py').write_bytes(Path(__file__).read_bytes())
        put('build-status.json',{'state':'complete','sha256':exported['sha256'],'remaining_documents':A.APP.documents.count})
        A.APP.userInterface.messageBox('A38 independent revision saved and reopened. Voice J1 tail and S2 removal clear; full cable routing remains open.')
    except Exception:
        error=traceback.format_exc()
        if A.APP.activeDocument and A.APP.activeDocument.name==Path(target).stem:
            from datetime import datetime,timezone
            p=ev/('rejected-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d')
            A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(p)))
            A.APP.activeDocument.close(False)
        put('build-status.json',{'state':'failed','error':error});A.APP.userInterface.messageBox(error)
