"""Read connector pad/net facts from KiCad; never write the electrical source."""
from pathlib import Path
import argparse
import hashlib
import json
import pcbnew

parser=argparse.ArgumentParser()
parser.add_argument('electrical_worktree',type=Path)
parser.add_argument('output',type=Path)
args=parser.parse_args()
records=[]
for name in ('mainboard','voice-a','mic-a'):
    rel=Path('pcb/prototype2')/name/(name+'.kicad_pcb')
    path=args.electrical_worktree/rel
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    board=pcbnew.LoadBoard(str(path));connectors=[]
    for fp in board.GetFootprints():
        ref=fp.GetReference()
        if not ref.startswith('J'):
            continue
        pads=[]
        for p in fp.Pads():
            if not p.GetNumber():
                continue
            pos=p.GetPosition()
            pads.append({'pin':int(p.GetNumber()) if p.GetNumber().isdigit() else p.GetNumber(),'net':p.GetNetname(),
                         'xy_mm':[pcbnew.ToMM(pos.x),pcbnew.ToMM(pos.y)]})
        pos=fp.GetPosition()
        connectors.append({'reference':ref,'value':fp.GetValue(),
            'footprint':str(fp.GetFPID().GetLibItemName()),
            'properties':{f.GetName():f.GetText() for f in fp.GetFields()},
            'position_xy_mm':[pcbnew.ToMM(pos.x),pcbnew.ToMM(pos.y)],
            'rotation_deg':fp.GetOrientationDegrees(), 'pads':sorted(pads,key=lambda p:(isinstance(p['pin'],str),p['pin']))})
    assert hashlib.sha256(path.read_bytes()).hexdigest()==digest
    records.append({'board':name,'source_path':str(rel),'sha256':digest,
                    'connectors':sorted(connectors,key=lambda c:int(c['reference'][1:]))})
interface=args.electrical_worktree/'pcb/prototype2/interface.json'
args.output.parent.mkdir(parents=True,exist_ok=True)
args.output.write_text(json.dumps({'boards':records,'interface_path':'pcb/prototype2/interface.json',
    'interface_sha256':hashlib.sha256(interface.read_bytes()).hexdigest(),
    'interface':json.loads(interface.read_text()),'sources_modified':False},indent=2)+'\n')
print('Extracted',sum(len(b['connectors']) for b in records),'connector records')
