"""Replace diagonal edge-only guide contacts with short solid corner bridges."""
from pathlib import Path
import hashlib,json,traceback
import adsk
import adsk.fusion as fusion


def run(ns):
    A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
    ev=cad/'assemblies/R30-serviceable/evidence/A37';ev.mkdir(parents=True,exist_ok=True)
    def put(name,value):(ev/name).write_text(json.dumps(value,indent=2)+'\n')
    def stl(body,name):
        opt=A.DESIGN.exportManager.createSTLExportOptions(body,str(ev/name))
        opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh
        assert A.DESIGN.exportManager.execute(opt)
    R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H
    S=ns['load']('r30_shell');S.A=A;S.C=C;S.H=H;S.M=M
    F=ns['load']('r30_flip_mount');F.A=A;F.C=C;F.H=H;F.M=M;F.S=S;F.CAD=cad
    sig=ns['load']('r30_shell_check').signature
    target='assemblies/R30-serviceable/native/AgentDock_R30_A37_JoinedGuideCorners.f3d'
    try:
        if A.APP.activeDocument and A.APP.activeDocument.name==Path(target).stem and not A.APP.activeDocument.isSaved:
            C.activate();p=ev/'rejected01.f3d';assert not p.exists()
            assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(p)))
            assert A.APP.activeDocument.close(False)
        put('build-status.json',{'state':'running'})
        tx=R.begin_revision(ns,'R30-A37',target);H.WORK=A.ROOT
        before=G.rows(A.ROOT);old=S.visible();modified=[];bridges=[]
        for side,centers in [('L',(60,)),('R',(180,300))]:
            name='AD-R30A34_BASE_'+side;o=next(o for o in A.ROOT.occurrences if o.component.name==name)
            source=o.component.bRepBodies.item(0);stl(source,'before_base_'+side+'.stl')
            q=M.copy(source)
            for cx in centers:
                for family,offset,ys,height in [('driver',24.4,(148.6,172.4),2.8),('selector',26.8,(4.7,9.3),3.3)]:
                    for right in (False,True):
                        x=cx+(offset if right else -offset)
                        for rear,y in enumerate(ys):
                            # Fill only the exterior quadrant. Mating clearances stay unchanged.
                            bx=x if right else x-1.2;by=y if rear else y-1.2
                            H.union(q,H.box(bx,by,2.9,1.2,1.2,height))
                            bridges.append({'family':family,'original_edge_xy_mm':[x,y],
                                            'box_xyz_whd_mm':[bx,by,2.9,1.2,1.2,height]})
            assert q.isSolid and q.lumps.count==1
            body=R.replace_body_in_place(source,q);o.component.attributes.add('AgentDock','modified_revision','R30-A37')
            stl(body,'after_base_'+side+'.stl');modified.append(name)
        after=G.rows(A.ROOT);current=S.visible();changed=[r for r in current if r[0].split(':')[0] in modified]
        hits=[]
        for r in changed:hits+=F.pairs([r],[q for q in current if q[0]!=r[0]])
        assert not hits
        keep=lambda rows:[r for r in rows if r['path'].split(':')[0] not in modified]
        assert sig(keep(before))==sig(keep(after))
        put('static-and-inheritance.json',{'pass':True,'hits':hits,'unchanged_body_summaries':len(keep(after)),
                                        'bridges':bridges,'source_generator_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()})
        diff=[]
        for r in changed:
            previous=next(q[1] for q in old if q[0]==r[0]);added=M.copy(r[1]);removed=M.copy(previous)
            assert M.booleanOperation(added,M.copy(previous),fusion.BooleanTypes.DifferenceBooleanType)
            assert M.booleanOperation(removed,M.copy(r[1]),fusion.BooleanTypes.DifferenceBooleanType)
            assert removed.volume*1000<1e-4
            diff.append({'name':r[0],'added_volume_mm3':added.volume*1000,'added_bounds_mm':H.bounds(added),'removed_volume_mm3':removed.volume*1000})
        put('local-differences.json',diff)
        selector=[]
        for i in (1,2,3):
            payload=[r for r in current if r[0].startswith(f'AD-R30_B3_S{i}_') or
                     (r[0].startswith('AD-R30A34_') and r[0].split(':')[0].endswith('_S'+str(i))) or
                     (i==2 and r[0].startswith('AD-R30A19_REC_'))]
            poses=[(0,0,j) for j in range(81)]+[(0,-j,80) for j in range(2,111,2)]
            results=[{'translation_mm':xyz,'hits':F.translated_pairs(payload,changed,xyz)} for xyz in poses]
            selector.append({'slot':i,'samples':results,'pass':not any(r['hits'] for r in results)})
        assert all(r['pass'] for r in selector)
        put('selector-service.json',{'pass':True,'stages':selector,'scope':'Previously checked selector trajectories against modified base bodies only; other bodies unchanged'})
        assert F.checks(ns,current,put)
        put('output-inventory.json',{'revision':'R30-A37','bodies':after})
        exported=R.finish_revision(ns,tx);put('export.json',exported);assert A.APP.activeDocument.close(False)
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/target)));C.activate()
        assert sig(after)==sig(G.rows(A.ROOT));R.check_current_only(A.ROOT,tx['allowed_hidden'])
        assert A.APP.activeDocument.close(False)
        put('reopen.json',{'pass':True,'visible_body_count':len(after),'remaining_documents':A.APP.documents.count})
        (ev/'executed-builder.py').write_bytes(Path(__file__).read_bytes())
        (ev/'executed-service-helper.py').write_bytes(Path(F.__file__).read_bytes())
        put('build-status.json',{'state':'complete','sha256':exported['sha256'],'remaining_documents':A.APP.documents.count})
        A.APP.userInterface.messageBox('A37 guide corners joined; native/service checks passed. Validate exported meshes before selecting candidate.')
    except Exception:
        error=traceback.format_exc()
        if A.APP.activeDocument and A.APP.activeDocument.name==Path(target).stem:
            from datetime import datetime,timezone
            p=ev/('rejected-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d')
            assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(p)))
            assert A.APP.activeDocument.close(False)
        put('build-status.json',{'state':'failed','error':error});A.APP.userInterface.messageBox(error)
