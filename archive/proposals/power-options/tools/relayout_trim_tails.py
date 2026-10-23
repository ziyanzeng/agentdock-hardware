"""Trim native-identified track tails at actual same-net junctions.

A dangling end does not mean the entire segment is unused. Preserve its connected
span, then require a new native DRC. Does not remove vias or alter net meaning.
"""
import sys,json,math
from pathlib import Path
from shapely.geometry import LineString,Point,box
from sexp import parse,fields,field,dump
H=Path(__file__).resolve().parent.parent;o,round_name=sys.argv[1:3];q=H/o/'review/relayout';d=json.loads((q/'geometry.json').read_text());r=json.loads((q/'drc.json').read_text());assert not r['unconnected_items'];assert not [v for v in r['violations'] if v['severity']=='error']
ids={i['uuid'] for v in r['violations'] if v['type']=='track_dangling' for i in v['items']};changes={}
for t in d['tracks']:
 if t['uuid'] not in ids:continue
 line=LineString([t['a'],t['z']]);ll=line.length;anchors=[]
 def take(g):
  if g.is_empty:return
  if hasattr(g,'geoms'):
   for z in g.geoms:take(z)
  elif hasattr(g,'coords'):
   for z in g.coords:anchors.append(line.project(Point(z)))
 for z in d['tracks']:
  if z['uuid']==t['uuid'] or z['net']!=t['net'] or not(z['via'] or z['layer']==t['layer']):continue
  geom=Point(z['a']) if z['via'] else LineString([z['a'],z['z']]);take(line.intersection(geom))
  if geom.distance(line)<(t['w']+z['w'])/2-.02:
   for x in [z['a'],z['z']]:
    if line.distance(Point(x))<(t['w']+z['w'])/2-.02:anchors.append(line.project(Point(x)))
 for z in d['pads']:
  if z['net']!=t['net'] or not(z['through'] or t['layer']=='F.Cu'):continue
  geom=Point(z['xy']).buffer((z['box'][2]-z['box'][0])/2) if z['shape']==0 else box(*z['box'])
  if geom.distance(line)<t['w']/2-.02:anchors.append(line.project(Point(z['xy'])))
 lo,hi=(min(anchors),max(anchors)) if anchors else (0,0)
 # End exactly at existing junction centers; never lengthen a segment.
 lo=max(0,lo);hi=min(ll,hi)
 if hi-lo<.061:new=None
 else:new=[list(line.interpolate(lo).coords[0]),list(line.interpolate(hi).coords[0])]
 if new and lo<.005 and ll-hi<.005:continue
 changes[t['uuid']]=dict(before=t,after=new);print(t['net'],round(ll,3),'->',round(hi-lo,3),new)
p=H/o/'pcb/agentslot_g431.kicad_pcb';s=parse(p.read_text())
for t in fields(s,'segment'):
 change=changes.get(field(t,'uuid')[1])
 if not change:continue
 if change['after'] is None:s.remove(t)
 else:
  field(t,'start')[1:]=change['after'][0];field(t,'end')[1:]=change['after'][1]
p.write_text(dump(s)+'\n');(q/('trim-tails-'+round_name+'.json')).write_text(json.dumps(changes,indent=2)+'\n')
