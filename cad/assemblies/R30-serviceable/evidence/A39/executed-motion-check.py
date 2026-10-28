"""Read-only control/cover travel check against the A39 MIC cable reserve."""
from pathlib import Path
import hashlib
import json
import math
import traceback
import adsk
import adsk.core as core


def run(ns):
    A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
    ev=cad/'assemblies/R30-serviceable/evidence/A39'
    def put(name,value):
        (ev/name).write_text(json.dumps(value,indent=2)+'\n')
    doc=None
    try:
        ns['load']('cloud_sync').close_launcher(A.APP)
        current=json.loads((cad/'registry/current-design.json').read_text())
        assert current['revision']=='R30-A39'
        source=cad/current['assembly_native']
        assert hashlib.sha256(source.read_bytes()).hexdigest()==current['assembly_sha256']
        assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(source)))
        doc=A.APP.activeDocument; C.activate()
        S=ns['load']('r30_shell'); S.A,S.C,S.H,S.M=A,C,H,M
        F=ns['load']('r30_flip_mount'); F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
        fixed=S.visible(); H.WORK=A.ROOT
        data=json.loads((cad/'assemblies/R30-serviceable/evidence/H02/mic-selected-family.json').read_text())
        lower=next(r for r in data['candidates'] if r['length']==115)
        start=lower['straight'][0]+math.pi/2*lower['radii'][0]
        end=start+lower['straight'][1]+math.pi*lower['radii'][1]+lower['straight'][2]
        reserves=[]
        for i,b in enumerate(lower['boxes']):
            q=M.createBox(core.OrientedBoundingBox3D.create(A.point(*b['center']),core.Vector3D.create(*b['d']),core.Vector3D.create(*b['w']),*[v/10 for v in b['size']]))
            if b['s_range'][1]>=start and b['s_range'][0]<=end:
                bd=H.bounds(q); lo,hi=bd['min'],bd['max']
                q=H.box(*lo,hi[0]-lo[0],hi[1]-lo[1],hi[2]-lo[2]+6)
            reserves.append(('MIC_family_'+str(i),q,H.bounds(q)))
        tests=[]
        for slot in (1,2,3):
            tests.extend([
                (f'B3_S{slot}',(f'AD-R30_B3_S{slot}_B3_02_',),[(0,0,-i/10) for i in range(81)]),
                (f'N3_S{slot}',(f'AD-R30_N3_S{slot}_N3_02_',),[(0,0,i/2) for i in range(101)])])
        tests.append(('REC',('AD-R30A19_REC_CAP:',),[(0,0,-i/100) for i in range(26)]))
        for name,prefix,lift,direction in [('front',('AD-R30A14_FRONT_','AD-R30A29_FRONT_'),9.5,-1),('rear',('AD-R30A14_REAR_',),1.2,1)]:
            tests.append((name,prefix,[(0,0,i*lift/10) for i in range(11)]+[(0,direction*i,lift) for i in range(2,111,2)]))
        output={'source':current['assembly_native'],'sha256':current['assembly_sha256'],
                'scope':'Rigid control/cover samples against the fixed 115..127 mm external-length MIC reserve only; prior solid-solid tests inherited. Cover clips assumed released. No cable dynamics, tolerance or physical acceptance.',
                'continuous_motion_proven':False,'physical_validation':False,'tests':[]}
        for label,prefix,poses in tests:
            payload=[r for r in fixed if r[0].startswith(prefix)]
            assert payload, 'No moving bodies: '+label
            samples=[{'translation_mm':p,'hits':F.translated_pairs(payload,reserves,p)} for p in poses]
            output['tests'].append({'name':label,'moving_bodies':[r[0] for r in payload],'samples':samples,'pass':not any(r['hits'] for r in samples)})
            put('controls-covers.json',output)
            adsk.doEvents()
        output['pass']=all(r['pass'] for r in output['tests'])
        ns['load']('revision_copy').check_current_only(A.ROOT,[])
        assert doc.close(False);doc=None
        output['remaining_documents']=A.APP.documents.count
        put('controls-covers.json',output)
        (ev/'executed-motion-check.py').write_bytes(Path(__file__).read_bytes())
        assert output['pass'],'MIC cable reserve intersects a motion sample'
        put('motion-status.json',{'state':'complete','pass':True,'remaining_documents':A.APP.documents.count})
        A.APP.userInterface.messageBox('A39 control/cover travel samples clear of MIC reserve; temporary document closed.')
    except Exception:
        if doc and doc.isValid:doc.close(False)
        put('motion-status.json',{'state':'failed','error':traceback.format_exc()})
        A.APP.userInterface.messageBox(traceback.format_exc())
