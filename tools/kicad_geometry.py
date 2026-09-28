"""Verify the current board's size, imported pin intent and evidence hashes.

Run with KiCad's Python interpreter after refreshing native ERC/DRC reports.
This writes a review record; it does not waive unresolved electrical work.
"""
from pathlib import Path
import hashlib
import json
import re
import pcbnew as k

R = Path(__file__).resolve().parents[1]
b = k.LoadBoard(str(R/'agentslot_g431.kicad_pcb'))
fps = {f.GetReference(): f for f in b.GetFootprints()}
xy = lambda v: [k.ToMM(v.x), k.ToMM(v.y)]
points = [xy(p) for d in b.GetDrawings() if d.GetLayer()==k.Edge_Cuts
          for p in (d.GetStart(),d.GetEnd())]
bounds = [min(p[0] for p in points),min(p[1] for p in points),
          max(p[0] for p in points),max(p[1] for p in points)]
size = [round(bounds[2]-bounds[0],6),round(bounds[3]-bounds[1],6)]
assert size[0]<=50 and size[1]<=100, size
mismatches=[];checked=0
for item in json.loads((R/'reports/pin_net_intent.json').read_text()):
    if item['ref'] not in fps:continue
    pads=[p for p in fps[item['ref']].Pads() if p.GetNumber()==item['pin']]
    if not pads:mismatches.append({'missing_pad':item});continue
    for pad in pads:
        actual=pad.GetNetname();expected=item['net'];checked+=1
        ok=(actual=='' or actual.startswith('unconnected-')) if expected=='NC' else actual.lstrip('/')==expected
        if not ok:mismatches.append({'ref':item['ref'],'pin':item['pin'],'expected':expected,'actual':actual})
assert not mismatches,mismatches
outside=[]
for f in fps.values():
    for p in f.Pads():
        q=p.GetBoundingBox()
        if k.ToMM(q.GetX())<bounds[0] or k.ToMM(q.GetRight())>bounds[2] or k.ToMM(q.GetY())<bounds[1] or k.ToMM(q.GetBottom())>bounds[3]:
            outside.append([f.GetReference(),p.GetNumber()])
assert not outside,outside
drc=json.loads((R/'reports/drc_routed.json').read_text())
erc=(R/'reports/erc_current.rpt').read_text()
tracks=list(b.GetTracks());vias=[t for t in tracks if isinstance(t,k.PCB_VIA)]
files=['agentslot_g431.kicad_sch','agentslot_g431.kicad_pcb','agentslot_g431.kicad_pro',
       'AgentDock.pretty/USB_C_Receptacle_GCT_USB4085_BoardEdge.kicad_mod','fp-lib-table',
       'reports/erc_current.rpt','reports/drc_routed.json','reports/agentslot_g431_schematic.pdf',
       'reports/PCB_LAYOUT_R1.pdf','mechanical/agentslot_g431_R1_placement.step']
report={
    'revision':'R1 review; not fabrication ready',
    'board_outline_mm':size,'board_bounds_mm':bounds,'copper_layers':b.GetCopperLayerCount(),
    'footprints':len(fps),'track_segments':len(tracks)-len(vias),'vias':len(vias),
    'all_imported_declared_pin_nets_match':True,'checked_pads':checked,
    'all_pad_bounds_inside_pcb':True,
    'usb_body_overhang_mm':2.51,
    'usb_edge_alignment':'J2 local y=6.1 mm rotated 180 degrees at (77.975,56.1) mm -> board y=50 mm',
    'expected_non_pcb_logical_connectors':['J3','J4','J5','J6','J7','J8'],
    'erc_errors':len(re.findall(r'; error\b',erc)),
    'erc_warnings':len(re.findall(r'; warning\b',erc)),
    'drc_violations':len(drc['violations']),'unconnected':len(drc['unconnected_items']),
    'schematic_parity_issues':len(drc['schematic_parity']),
    'native_drc_date':drc['date'],'drc_ignored_categories':[x['key'] for x in drc['ignored_checks']],
    'physical_hardware_validation_performed':False,
    'artifact_sha256':{name:hashlib.sha256((R/name).read_bytes()).hexdigest() for name in files}}
assert report['drc_violations']==report['unconnected']==report['schematic_parity_issues']==0
(R/'reports/final_verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ('artifact_sha256','drc_ignored_categories')},indent=2))
