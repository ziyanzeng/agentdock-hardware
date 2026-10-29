"""Read functional datums from the open A43 archive and the checked R31 STEP exports."""
from pathlib import Path
import json
import traceback
import adsk.core as core


def run(ns):
    A, C, H, cad = (ns[k] for k in ('A', 'C', 'H', 'CAD'))
    out = cad/'assemblies/R31-simple/evidence/interface-probe'
    out.mkdir(parents=True, exist_ok=True)
    try:
        C.activate()
        assert 'A43_PrintCleanSupports' in A.APP.activeDocument.name
        records = []
        for o in A.ROOT.occurrences:
            if o.component.name not in ('AD-R30A16_FRAME_S1', 'AD-R30A14_FLAT_BRIDGE_S1',
                                        'AD-R30A16_HALL_KEEPER_S1', 'AD-R19_CAP_L_S1',
                                        'AD-R19_CAP_R_S1', 'AD-R30A15_MIC_KEEPER'):
                continue
            for b in o.bRepBodies:
                cylinders=[]
                for f in b.faces:
                    c=core.Cylinder.cast(f.geometry)
                    if c:
                        cylinders.append({'radius_mm':c.radius*10,
                                          'origin_mm':[v*10 for v in c.origin.asArray()],
                                          'axis':list(c.axis.asArray()),
                                          'face_bounds_mm':H.bounds(f),
                                          'reversed':f.isParamReversed})
                records.append({'component':o.component.name, 'body':b.name,
                                'bounds_mm':H.bounds(b),'cylinders':cylinders})
        (out/'retained-datums.json').write_text(json.dumps(records,indent=2)+'\n')
        step={}
        for name in ('panel','voice-a'):
            rows=C.step_records(cad.parent/'releases/r31-controls-2026-10-29/mechanical'/f'{name}.step')
            step[name]=[{'component':cn,'body':bn,'bounds_mm':H.bounds(b),'solid':b.isSolid}
                        for cn,bn,b in rows]
        (out/'r31-step-bodies.json').write_text(json.dumps(step,indent=2)+'\n')
        (out/'executed-probe.py').write_bytes(Path(__file__).read_bytes())
        A.APP.userInterface.messageBox('R31 interface datums and native STEP geometry captured. A43 source geometry unchanged.')
    except Exception:
        (out/'error.txt').write_text(traceback.format_exc())
        A.APP.userInterface.messageBox(traceback.format_exc())
