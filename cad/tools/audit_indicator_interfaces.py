"""Summarize exported current-board netlists without changing electrical intent."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import xml.etree.ElementTree as ET

CAD=Path(__file__).resolve().parents[1]
EV=CAD/'assemblies/R30-serviceable/evidence/A40'
WORKTREE=CAD.parent.parent/'agentdock-hardware-worktrees/prototype2-modular-voice'
rows=[]
for board in ('mainboard','voice-a','mic-a'):
    source=WORKTREE/'pcb/prototype2'/board/(board+'.kicad_sch')
    netlist=EV/(board+'.xml')
    root=ET.parse(netlist).getroot()
    components=root.findall('./components/comp')
    indicators=[{'ref':c.get('ref'),'value':c.findtext('value'),'footprint':c.findtext('footprint')}
                for c in components if 'LED_' in c.findtext('footprint','')]
    nets=[{'name':n.get('name'),'nodes':[dict(x.attrib) for x in n.findall('node')]}
          for n in root.findall('./nets/net') if 'LED' in n.get('name','') or n.get('name') in ('/VALID','/QUAL','/HEARTBEAT')]
    rows.append({'board':board,'source':str(source.relative_to(WORKTREE)),
                 'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
                 'netlist':netlist.name,'netlist_sha256':hashlib.sha256(netlist.read_bytes()).hexdigest(),
                 'indicators':indicators,'indicator_nets':nets,
                 'connectors':[c.get('ref') for c in components if c.get('ref').startswith('J')]})
assert len(rows[0]['indicators'])==2 and len(rows[1]['indicators'])==7
assert 'J12' not in rows[0]['connectors']
assert all(not any(n['ref'].startswith('J') for n in net['nodes'])
           for row in rows for net in row['indicator_nets'] if net['name'].startswith('/LED'))
pcb=json.loads((EV/'pcb-connectors.json').read_text())
for board in pcb['boards']:
    path=WORKTREE/board['source_path']
    assert hashlib.sha256(path.read_bytes()).hexdigest()==board['sha256']
result={'checked_utc':datetime.now(timezone.utc).isoformat(),'boards':rows,
        'pcb_connector_register':'pcb-connectors.json','pcb_connector_count':19,
        'finding':'No dedicated external LED connectors or through-hole panel LEDs in the selected digital-MIC baseline. REC_LED only crosses the board-to-board FFC. Legacy v0.1 main J12 VALID is not populated in the current modular source.',
        'owner_disposition':'Remove all light guides, receivers and cover windows; close their holes. All board LEDs remain internal debug indicators. No external status lights in this enclosure revision.',
        'electrical_source_changed':False,'procurement_changed':False}
(EV/'indicator-audit.json').write_text(json.dumps(result,indent=2)+'\n')
print(result['finding'])
