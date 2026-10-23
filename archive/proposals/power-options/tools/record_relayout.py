"""Bind the full-placement revision to its baseline and native check outputs.

Does not run checks or approve fabrication; fails if evidence is missing or the
frozen root native design, connector positions, or baseline net intent changed.
"""
from pathlib import Path
import hashlib,json,subprocess,datetime,collections,math
import pcbnew as k
H=Path(__file__).resolve().parent.parent;R=H.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):
 b=k.LoadBoard(str(p));fps={f.GetReference():f for f in b.GetFootprints()};pads={}
 for f in fps.values():
  for pad in f.Pads():pads.setdefault(f.GetReference()+'.'+pad.GetNumber(),set()).add(pad.GetNetname())
 return b,fps,{n:sorted(v) for n,v in pads.items()}
def xy(v):return [k.ToMM(v.x),k.ToMM(v.y)]
b0,fp0,pads0=load(R/'pcb/agentslot_g431.kicad_pcb');base={}
for fn in ['agentslot_g431.kicad_pcb','agentslot_g431.kicad_sch','agentslot_g431.kicad_pro']:
 data=subprocess.check_output(['git','show','64f5387:pcb/'+fn],cwd=R);assert data==(R/'pcb'/fn).read_bytes(),fn;base['pcb/'+fn]=hashlib.sha256(data).hexdigest()
doc=dict(base_commit=subprocess.check_output(['git','rev-parse','64f5387'],cwd=R,text=True).strip(),base_tag='r1-pre-power-tbd-20260928',previous_proposal_commit='5bac4c65af4efd50eb2d300fb8dcd081c2029032',branch='modeling/two-power-options-leaded-protection-relayout',recorded_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),kicad_version=k.GetBuildVersion(),root_native_unchanged=True,baseline_sha256=base,options={},fabrication_ready=False,physical_validation_performed=False)
proc=json.loads((H/'procurement-evidence.json').read_text())['sources']
for o in ['option-a-buck','option-b-ldo']:
 h=H/o;p=h/'pcb';q=h/'review/relayout';b,fps,pads=load(p/'agentslot_g431.kicad_pcb');changes={n:[v,pads.get(n)] for n,v in pads0.items() if v!=pads.get(n)}
 assert set(changes)=={'U1.51'},changes;assert changes['U1.51'][1]==['/VBUS_PRESENT']
 assert set(fp0)<=set(fps)
 moved=[r for r,f in fp0.items() if fps[r].GetPosition()!=f.GetPosition() or fps[r].GetOrientationDegrees()!=f.GetOrientationDegrees()]
 assert b.GetCopperLayerCount()==4
 edge=[z for z in b.GetDrawings() if z.GetLayer()==k.Edge_Cuts];xx=[v.x for z in edge for v in [z.GetStart(),z.GetEnd()]];yy=[v.y for z in edge for v in [z.GetStart(),z.GetEnd()]]
 outline=[k.ToMM(max(xx)-min(xx)),k.ToMM(max(yy)-min(yy))];assert outline==[60,100]
 expected={'H1':[55,55],'H2':[105,55],'H3':[55,145],'H4':[105,145],'U1':[80,80],'J2':[82.975,56.1],'J3':[106.5,85],'J4':[106.5,106],'J5':[106.5,127]}
 for r,xy0 in expected.items():assert xy(fps[r].GetPosition())==xy0,(r,xy(fps[r].GetPosition()))
 placement={r:xy(f.GetPosition())+[f.GetOrientationDegrees()] for r,f in sorted(fps.items())};(h/'placement.json').write_text(json.dumps(placement,indent=2)+'\n')
 parts=json.loads((h/'new-parts.json').read_text());assert set(fps)-set(fp0)=={z['ref'] for z in parts}
 for z in parts:
  assert fps[z['ref']].GetValue()==z['value'],z['ref'];assert z['mpn'] in proc and proc[z['mpn']]['observed_stock']>0
  for pn,net in z['nets'].items():assert pads[z['ref']+'.'+pn]==['/'+net],(z['ref'],pn,net)
 drc=json.loads((q/'drc.json').read_text());erc=json.loads((q/'erc.json').read_text());ec=[v for sh in erc['sheets'] for v in sh['violations']]
 assert not ec and not drc['unconnected_items'] and not drc['schematic_parity'];assert all(v['severity']=='warning' and v['type']=='silk_edge_clearance' for v in drc['violations'])
 widths=collections.Counter();exceptions=[];rail={'/VBUS_RAW','/VBUS_IDEAL','/5V_PROTECTED','/5V_MOTOR','/3V3_NFC_RESERVED','/3V3_LOGIC'};ground_signal=[]
 for t in b.GetTracks():
  if isinstance(t,k.PCB_VIA):continue
  n=t.GetNetname();w=k.ToMM(t.GetWidth());a=xy(t.GetStart());z=xy(t.GetEnd());ll=math.dist(a,z);widths[w]+=1;assert w>=.249999,(n,w)
  if t.GetLayer()==k.In1_Cu and n!='/GND':ground_signal.append(dict(net=n,length_mm=ll,start_mm=a,end_mm=z,uuid=t.m_Uuid.AsString()))
  if n in rail and w<.9999:
   if n=='/3V3_LOGIC' and w>=.4999 and max(a[1],z[1])<=95:reason='MCU-region supply branch at 0.5 mm; general regulator/NFC/Hall distribution uses 1 mm'
   elif n=='/VBUS_RAW' and w>=.4999 and a[1]<58 and z[1]<58 and 77<a[0]<83 and 77<z[0]<83:reason='USB4085 fine-pitch power-pin neck; four VBUS pins join 1 mm distribution'
   elif n=='/VBUS_RAW' and w<.5:reason='U14 low-current Kelvin/enable lead escape; not the main load path'
   else:reason='Local package/pad neck or short routing constriction; individual current-density review remains required'
   exceptions.append(dict(uuid=t.m_Uuid.AsString(),net=n,width_mm=w,start_mm=a,end_mm=z,length_mm=round(ll,6),reason=reason))
 policy=dict(schema_version=2,source='User CAD-assignment widths; full 60 mm relayout on 2026-09-29',signal_width_mm=.25,power_width_mm=1,mcu_supply_width_mm=.5,mcu_supply_region_mm=[67,67,96,95],power_nets=sorted(rail|{'/GND'}),exceptions=exceptions,measured_segment_counts_by_width_mm=dict(widths),ground_layer_signal_segments=ground_signal,rule='General power trunks 1 mm; MCU supply branches 0.5 mm; data 0.25 mm. Pad necks are enumerated, not hidden by DRC exclusions.',not_current_capacity_certification=True)
 (p/'routing-policy.json').write_text(json.dumps(policy,indent=2)+'\n')
 gui=json.loads((q/'visual-review.json').read_text())
 files=[f for f in p.rglob('*') if f.is_file() and not f.name.startswith('~') and f.suffix not in ['.kicad_prl','.lck']]+[f for f in q.rglob('*') if f.is_file()]+[h/'placement.json',h/'new-parts.json',h/'new-pin-intent.json']
 doc['options'][o]=dict(independent_start_commit=doc['base_commit'],footprints=len(fps),new_parts=len(parts),baseline_footprint_positions_preserved=not moved,baseline_footprints_moved=moved,baseline_pad_net_changes=changes,new_part_pad_map_checked=True,all_added_mpn_digikey_listing_checked=True,live_stock_guaranteed=False,copper_layers=4,board_outline_mm=outline,mounting_holes_mm={r:expected[r] for r in ['H1','H2','H3','H4']},mcu_center_mm=[80,80],usb_body_center_x_mm=80,motor_header_x_mm=106.5,erc_findings=len(ec),drc_warning_findings=len(drc['violations']),drc_other_findings=0,unconnected=0,schematic_parity=0,drc_types=dict(collections.Counter(z['type'] for z in drc['violations'])),routing_complete=True,ground_layer_signal_length_mm=round(sum(t['length_mm'] for t in ground_signal),6),gui_review=gui,sha256={str(f.relative_to(H)):sha(f) for f in files})
(H/'verification.json').write_text(json.dumps(doc,indent=2)+'\n');print(json.dumps({o:{k:v for k,v in d.items() if k not in ['sha256','baseline_footprints_moved']} for o,d in doc['options'].items()},indent=2))
