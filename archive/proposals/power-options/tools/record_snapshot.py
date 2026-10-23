"""Bind proposal review evidence to exact native files and the frozen baseline."""
from pathlib import Path
import hashlib,json,subprocess,datetime,collections
import pcbnew as k
H=Path(__file__).resolve().parent.parent;R=H.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def board(p):
 b=k.LoadBoard(str(p));fps={f.GetReference():f for f in b.GetFootprints()};pads={}
 for f in fps.values():
  for p in f.Pads():pads.setdefault(f.GetReference()+'.'+p.GetNumber(),set()).add(p.GetNetname())
 return b,fps,{n:sorted(v) for n,v in pads.items()}
b0,fp0,pads0=board(R/'pcb/agentslot_g431.kicad_pcb')
def edges(b):
 return sorted((int(z.GetShape()),z.GetStart().x,z.GetStart().y,z.GetEnd().x,z.GetEnd().y) for z in b.GetDrawings() if z.GetLayer()==k.Edge_Cuts)
baseline_edges=edges(b0)
base={}
for fn in ['agentslot_g431.kicad_pcb','agentslot_g431.kicad_sch','agentslot_g431.kicad_pro']:
 content=subprocess.check_output(['git','show','64f5387:pcb/'+fn],cwd=R);assert content==(R/'pcb'/fn).read_bytes(),fn
 base['pcb/'+fn]=hashlib.sha256(content).hexdigest()
doc=dict(base_commit=subprocess.check_output(['git','rev-parse','64f5387'],cwd=R,text=True).strip(),base_tag='r1-pre-power-tbd-20260928',recorded_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),kicad_version=k.GetBuildVersion(),root_native_unchanged=True,baseline_sha256=base,options={},fabrication_ready=False,physical_validation_performed=False)
for o in ['option-a-buck','option-b-ldo']:
 p=H/o/'pcb';b,fps,pads=board(p/'agentslot_g431.kicad_pcb');changes={n:[v,pads.get(n)] for n,v in pads0.items() if v!=pads.get(n)}
 assert set(changes)=={'U1.51'},changes;assert changes['U1.51'][1]==['/VBUS_PRESENT']
 moved=[r for r,f in fp0.items() if fps[r].GetPosition()!=f.GetPosition() or fps[r].GetOrientationDegrees()!=f.GetOrientationDegrees()]
 assert not moved,moved
 assert b.GetCopperLayerCount()==4
 ee=edges(b);xx=[p for z in ee for p in (z[1],z[3])];yy=[p for z in ee for p in (z[2],z[4])]
 outline=[(max(xx)-min(xx))/1e6,(max(yy)-min(yy))/1e6]
 assert outline==[60,100],outline
 parts=json.loads((H/o/'new-parts.json').read_text());assert set(fps)-set(fp0)=={z['ref'] for z in parts}
 for z in parts:
  assert fps[z['ref']].GetValue()==z['value'],z['ref']
  for pn,net in z['nets'].items():assert pads[z['ref']+'.'+pn]==['/'+net],(z['ref'],pn,net)
 drc=json.loads((H/o/'review/drc.json').read_text());erc=json.loads((H/o/'review/erc.json').read_text())
 ec=[v for s in erc['sheets'] for v in s['violations']]
 files=list(p.glob('*'))+[H/o/'review'/n for n in ['erc.json','drc.json','netlist.net','agentslot_g431.svg','pcb-60mm-render.png','pcb-60mm-front.svg','visual-review-60.json']]+[H/o/'new-parts.json',H/o/'new-pin-intent.json']
 files += list(p.glob('PowerProposal.pretty/*'))
 for name in ['pcb-3d-gui.png','schematic-gui.png']:
  if (H/o/'review'/name).exists():files.append(H/o/'review'/name)
 files=[f for f in files if f.is_file() and not f.name.startswith('~') and f.suffix not in ['.kicad_prl','.lck']]
 files += [f for f in (H/o/'review').glob('*60*.json')]
 files += [H/o/'review/resize.json',H/o/'placement.json']
 doc['options'][o]=dict(independent_start_commit=doc['base_commit'],previous_50mm_commit='f738acc434badcabb7b4a4ab435b441c2bdefe39',footprints=len(fps),new_parts=len(parts),baseline_footprint_positions_preserved=not moved,baseline_pad_net_changes=changes,new_part_pad_map_checked=True,copper_layers=b.GetCopperLayerCount(),board_outline_mm=outline,erc_findings=len(ec),drc_warning_findings=sum(z['severity']=='warning' for z in drc['violations']),drc_other_findings=sum(z['severity']!='warning' for z in drc['violations']),unconnected=len(drc['unconnected_items']),schematic_parity=len(drc['schematic_parity']),drc_types=dict(collections.Counter(z['type'] for z in drc['violations'])),sha256={str(f.relative_to(H)):sha(f) for f in files},gui_review=json.loads((H/o/'review/visual-review-60.json').read_text()),routing_complete=not drc['unconnected_items'])
(H/'verification.json').write_text(json.dumps(doc,indent=2)+'\n');print(json.dumps({k:{a:b for a,b in v.items() if a!='sha256'} for k,v in doc['options'].items()},indent=2))
