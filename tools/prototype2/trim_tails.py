"""Remove only native-DRC-reported free copper tails; rerun DRC afterwards."""
import json,sys,pcbnew as k
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];n=sys.argv[1];p=ROOT/'pcb/prototype2'/n/(n+'.kicad_pcb');b=k.LoadBoard(str(p));d=json.loads((ROOT/'.local/prototype2/checks'/n/'drc.json').read_text());ids={i['uuid'] for x in d['violations'] if x['type'] in ['track_dangling','via_dangling'] for i in x['items']}
removed=0
for t in list(b.GetTracks()):
 if t.m_Uuid.AsString() in ids:b.RemoveNative(t);removed+=1
k.ZONE_FILLER(b).Fill(b.Zones());k.SaveBoard(str(p),b);print(n,'removed',removed,'reported free copper tails')
