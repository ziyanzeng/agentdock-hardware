"""Capture the MIC ribbon in open, hard-stop guides without clamping its laminate."""
from pathlib import Path
import json, math, traceback
import adsk
import adsk.core as core


def run(ns):
    A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
    ev=cad/'assemblies/R30-serviceable/evidence/A41';ev.mkdir(parents=True,exist_ok=True)
    def put(n,v):(ev/n).write_text(json.dumps(v,indent=2)+'\n')
    R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H
    S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
    F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
    sig=ns['load']('r30_shell_check').signature
    target='assemblies/R30-serviceable/native/AgentDock_R30_A41_MicCableGuides.f3d'
    def xz_prism(points,y,depth):
        q=H.polygon(points,0,depth);H.rotated(q,90,(1,0,0));return H.moved(q,0,y+depth,0)
    def row(name,b):return (name,b,H.bounds(b))
    try:
        put('build-status.json',{'state':'running','stage':'copy'})
        tx=R.begin_revision(ns,'R30-A41',target);assert tx['parent'].endswith('A40_NoLightGuides.f3d')
        before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT);fixed=S.visible();H.WORK=A.ROOT
        base_occ=next(o for o in A.ROOT.occurrences if o.component.name=='AD-R30A34_BASE_R')
        old_base=base_occ.component.bRepBodies.item(0);base=M.copy(old_base)
        # Split feet leave the first R4 bend open below the elevated bearing face.
        support_a=H.box(204,32.1,2.9,3.9,2.4,26.1)
        H.union(support_a,H.box(204,41.5,2.9,3.9,2.4,26.1))
        H.union(support_a,H.box(204,32.1,22,3.9,11.8,7))
        H.cut(support_a,H.box(203.9,31.9,24.5,.7,12.2,3))
        for p in ([(207.5,22),(207.9,22),(207.9,22.4)],[(207.5,29),(207.9,28.6),(207.9,29)]):
            H.cut(support_a,xz_prism(p,34.5,7))
        support_b=H.box(208,18,2.9,3.9,2,24.5)
        H.union(support_b,H.box(208,26,2.9,3.9,2,24.5))
        H.union(support_b,H.box(208,18,15.6,3.9,10,11.8))
        H.cut(support_b,H.box(207.9,21.5,15.4,.7,3,12.2))
        H.cut(support_b,H.box(211.3,26,15.5,.7,2.1,12))
        for p in ([(211.5,20),(211.9,20),(211.9,20.4)],[(211.5,26),(211.9,25.6),(211.9,26)]):
            H.cut(support_b,H.polygon(p,18,7))
        H.union(base,M.copy(support_a));H.union(base,M.copy(support_b))
        additions=M.copy(base);H.cut(additions,M.copy(old_base))
        cap_a=H.box(208.9,32.1,23,2.4,11.8,6)
        for y in (32.1,41.5):H.union(cap_a,H.box(207.9,y,23,1.01,2.4,6))
        H.cut(cap_a,H.box(210.7,31.9,24.5,.7,12.2,3))
        for p in ([(208.9,23),(209.3,23),(208.9,23.4)],[(208.9,28.6),(209.3,29),(208.9,29)]):
            H.cut(cap_a,xz_prism(p,34.5,7))
        cap_b=H.box(212.9,20,15.6,2.4,6,11.8)
        for z in (15.6,25):H.union(cap_b,H.box(211.9,20,z,1.01,6,2.4))
        H.cut(cap_b,H.box(214.7,21.5,15.4,.7,3,12.2))
        for p in ([(212.9,20),(213.3,20),(212.9,20.4)],[(212.9,25.6),(213.3,26),(212.9,26)]):
            H.cut(cap_b,H.polygon(p,18,7))
        def tie(x0,x1,y0,y1,z,head):
            # Clearance envelope only, not an authenticated vendor model.
            b=H.box(x0-.6,y0-.6,z,x1-x0+1.2,y1-y0+1.2,2.5)
            H.cut(b,H.box(x0,y0,z-.1,x1-x0,y1-y0,2.7))
            H.union(b,H.box(*head));return b
        tie_a=tie(204.5,210.8,32,44,24.75,[198.9,34,23.5,5.1,6,5])
        tie_b=H.box(207.9,21.75,14.9,7.5,2.5,13.2)
        H.cut(tie_b,H.box(208.5,21.65,15.5,6.3,2.7,12))
        H.union(tie_b,H.box(202.9,20.5,18.5,5.1,5,6))
        parts=[row('CAP_A',cap_a),row('CAP_B',cap_b),row('TIE_A_RESERVE',tie_a),row('TIE_B_RESERVE',tie_b)]
        solids=[row('base_added_material',additions)]+parts
        assert base.isSolid and base.lumps.count==1
        assert all(q.isSolid and q.lumps.count==1 for n,q,b in parts)
        put('build-status.json',{'state':'running','stage':'static'})
        static=F.pairs(solids,[r for r in fixed if not r[0].startswith(base_occ.fullPathName+'/')])
        static+=F.pairs(parts,[row('modified_base',base)])
        for i,p in enumerate(parts):static+=F.pairs([p],parts[i+1:])
        data=json.loads((cad/'assemblies/R30-serviceable/evidence/H02/mic-selected-family.json').read_text())
        lower=next(r for r in data['candidates'] if r['length']==115)
        start=lower['straight'][0]+math.pi/2*lower['radii'][0]
        end=start+lower['straight'][1]+math.pi*lower['radii'][1]+lower['straight'][2]
        reserves=[]
        for i,b in enumerate(lower['boxes']):
            q=M.createBox(core.OrientedBoundingBox3D.create(A.point(*b['center']),core.Vector3D.create(*b['d']),core.Vector3D.create(*b['w']),*[v/10 for v in b['size']]))
            if b['s_range'][1]>=start and b['s_range'][0]<=end:
                lo,hi=(H.bounds(q)[k] for k in ('min','max'))
                q=H.box(*lo,hi[0]-lo[0],hi[1]-lo[1],hi[2]-lo[2]+6)
            reserves.append(row('MIC_family_'+str(i),q))
        cable_hits=F.pairs(solids,reserves)
        put('static.json',{'pass':not static and not cable_hits,'assembly_hits':static,'cable_family_hits':cable_hits,
            'cable_external_length_mm':[115,127],'mesh_unchanged':True,'physical_validation':False})
        assert not static and not cable_hits, 'Guide/static clearance failed; see static.json'
        put('build-status.json',{'state':'running','stage':'service'})
        tests=[]
        covers=lambda n:n.startswith(('AD-R30A14_FRONT_','AD-R30A29_FRONT_','AD-R30A14_REAR_'))
        paths={
            'CAP_A':[(0,0,i*.5) for i in range(17)]+[(i*.2,0,8) for i in range(1,7)]+[(1.2,i,8) for i in range(1,15)]+[(1.2,14,8+i*2) for i in range(1,41)],
            'CAP_B':[(i*.2,0,0) for i in range(7)]+[(1.2,0,i*2) for i in range(1,41)]}
        for name,poses in paths.items():
            cap=next(r for r in parts if r[0]==name)
            obstacles=[r for r in fixed if not covers(r[0]) and not r[0].startswith(base_occ.fullPathName+'/')]
            obstacles+=[row('modified_base',base)]+[r for r in parts if r[0]!=name and not r[0].startswith('TIE_')]+reserves
            samples=[{'translation_mm':p,'hits':F.translated_pairs([cap],obstacles,p)} for p in poses]
            tests.append({'name':name,'samples':samples,'pass':not any(r['hits'] for r in samples)})
        s2=[r for r in fixed if r[0].startswith('AD-R30_B3_S2_') or (r[0].startswith('AD-R30A34_') and r[0].split(':')[0].endswith('_S2')) or r[0].startswith('AD-R30A19_REC_')]
        poses=[(0,0,i) for i in range(81)]+[(0,-i,80) for i in range(2,111,2)]
        samples=[{'translation_mm':p,'hits':F.translated_pairs(s2,solids,p)} for p in poses]
        tests.append({'name':'S2_module','samples':samples,'pass':not any(r['hits'] for r in samples)})
        for name,prefix,lift,direction in [('front',('AD-R30A14_FRONT_','AD-R30A29_FRONT_'),9.5,-1),('rear',('AD-R30A14_REAR_',),1.2,1)]:
            payload=[r for r in fixed if r[0].startswith(prefix)]
            poses=[(0,0,i*lift/10) for i in range(11)]+[(0,direction*i,lift) for i in range(2,111,2)]
            samples=[{'translation_mm':p,'hits':F.translated_pairs(payload,solids,p)} for p in poses]
            tests.append({'name':name+'_cover','samples':samples,'pass':not any(r['hits'] for r in samples)})
        put('service.json',{'tests':tests,'pass':all(r['pass'] for r in tests),'cover_clips_released':True,'cap_service_ties_cut_and_removed':True,'S2_selector_REC_leads_disconnected':True,'MIC_cable_fixed_in_prescribed_family':True,'continuous_motion_proven':False,'physical_validation':False})
        assert all(r['pass'] for r in tests),'Guide service clearance failed; see service.json'
        R.replace_body_in_place(old_base,base);A.colors()
        for name,b,bb in parts:
            _,c=A.component('AD-R30A41_'+name,'CABLE_POSITION_GUIDE_NOT_PULL_STRENGTH_QUALIFIED' if name.startswith('CAP_') else 'NONPRINTABLE_TIE_RESERVE_EXACT_SUPPLIER_TBC')
            C.writebody(c,name,b,'orange' if name.startswith('CAP_') else 'black')
        after=G.rows(A.ROOT)
        unchanged=lambda rows:[r for r in rows if r['path']!=base_occ.fullPathName and not r['path'].startswith('AD-R30A41_')]
        assert sig(unchanged(before))==sig(unchanged(after)) and meshes==R.mesh_inventory(A.ROOT)
        put('output-inventory.json',{'revision':'R30-A41','bodies':after,'meshes':meshes})
        put('geometry-check.json',{'pass':True,'unchanged_brep_summaries':len(unchanged(after)),'visible_brep_bodies':len(after),'added_printed_caps':2,'added_screws':0,'added_tie_envelopes':2,'modified_base_parts':1,'cable_channel_nominal_mm':{'thickness':1,'width':7},'tie_reserve_mm':{'band_width':2.5,'band_thickness':.6,'head':[5,6,5]},'physical_validation':False})
        vis=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
        for o,on in vis:o.isLightBulbOn=o.component.name.startswith(('AD-R30A41_','AD-R30A39_','AD-R30A15_MIC_','AD-EC-FFC_VOICE_J9_','AD-R30A34_BASE_R'))
        cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(292,-15,83);cam.target=A.point(216,29,24);cam.upVector=core.Vector3D.create(0,0,1);cam.isSmoothTransition=False;cam.setExtents(9,7);A.APP.activeViewport.camera=cam
        adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(ev/'guides.png'),1400,1100)
        for o,on in vis:o.isLightBulbOn=on
        cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;A.APP.activeViewport.camera=cam
        exported=R.finish_revision(ns,tx);put('export.json',exported)
        assert A.APP.activeDocument.close(False)
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/target)))
        C.activate();assert sig(after)==sig(G.rows(A.ROOT));assert meshes==R.mesh_inventory(A.ROOT);R.check_current_only(A.ROOT,[])
        assert A.APP.activeDocument.close(False)
        put('reopen.json',{'pass':True,'visible_brep_bodies':len(after),'remaining_documents':A.APP.documents.count})
        (ev/'executed-builder.py').write_bytes(Path(__file__).read_bytes())
        put('build-status.json',{'state':'complete','sha256':exported['sha256'],'remaining_documents':A.APP.documents.count})
        A.APP.userInterface.messageBox('A41 MIC positional guides saved and reopened. Two caps, two tie reserves, no extra screws. Cable-pull strength, real fit and printing remain unqualified.')
    except Exception:
        error=traceback.format_exc()
        if A.APP.activeDocument and A.APP.activeDocument.name==Path(target).stem:
            A.APP.activeDocument.close(False)
        put('build-status.json',{'state':'failed','error':error,'source_unchanged':True})
        A.APP.userInterface.messageBox(error)
