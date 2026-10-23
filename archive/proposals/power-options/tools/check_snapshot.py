"""Read-only integrity check; a passing result is not electrical acceptance."""
from pathlib import Path
import hashlib,json,subprocess
H=Path(__file__).resolve().parent.parent;R=H.parents[1]
d=json.loads((H/'verification.json').read_text())
for name,expected in d['baseline_sha256'].items():
 assert hashlib.sha256((R/name).read_bytes()).hexdigest()==expected,'Root baseline changed: '+name
 assert hashlib.sha256(subprocess.check_output(['git','show',d['base_commit']+':'+name],cwd=R)).hexdigest()==expected
for option,v in d['options'].items():
 assert v['independent_start_commit']==d['base_commit']
 assert set(v['baseline_pad_net_changes'])=={'U1.51'} and v['new_part_pad_map_checked']
 for name,expected in v['sha256'].items():assert hashlib.sha256((H/name).read_bytes()).hexdigest()==expected,'Stale evidence: '+name
 assert v['routing_complete']==(v['unconnected']==0) and not d['fabrication_ready']
 assert v['board_outline_mm']==[60,100]
 print(option+': snapshot intact; '+str(v['unconnected'])+' unrouted; '+str(v['drc_warning_findings'])+' DRC warnings; not fabrication ready')
print('Frozen baseline and independent proposal integrity verified.')
