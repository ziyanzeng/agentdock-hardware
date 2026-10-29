"""Apply only R31 panel-interface footprint changes; preserve FFC and other circuits."""
from pathlib import Path
import hashlib
import json
import xml.etree.ElementTree as ET
import pcbnew as k
from sexp import parse, field, fields

ROOT=Path(__file__).resolve().parents[2]
P2=ROOT/'pcb/r31'
LIB=Path('/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints')
def v(x,y):return k.VECTOR2I(k.FromMM(x),k.FromMM(y))
def mm(p):return (round(k.ToMM(p.x),6),round(k.ToMM(p.y),6))
def properties(s):return {z[1]:z[2] for z in fields(s,'property')}
def text(b,t,x,y,layer=k.F_SilkS,size=.8):
    d=k.PCB_TEXT(b);d.SetText(t);d.SetPosition(v(x,y));d.SetTextSize(v(size,size));d.SetTextThickness(k.FromMM(.12));d.SetLayer(layer);b.Add(d)
def signature(f):
    return {'at':mm(f.GetPosition()),'angle':f.GetOrientationDegrees(),'pads':sorted((p.GetNumber(),p.GetNetname(),mm(p.GetPosition())) for p in f.Pads())}

def build(name):
    path=P2/name/(name+'.kicad_pcb')
    if name=='voice-a':
        baseline=json.loads((P2/'source-baseline.json').read_text())
        assert hashlib.sha256(path.read_bytes()).hexdigest()==baseline['source_files_sha256']['voice-a/voice-a.kicad_pcb']
        b=k.LoadBoard(str(path));old={f.GetReference():f for f in b.GetFootprints()}
        ffc={r:signature(old[r]) for r in ['J1','J9']}
        replaced={'J5','J6','J7','J8'};removed={'D1','D2','D3','D4','R9','R10','R11','R12','SW4'}
        old_uuids={r:old[r].m_Uuid for r in replaced}
        touched=removed|replaced|{'R19'}
        remove_net={p.GetNetname() for r in touched for p in old[r].Pads()}-{'/GND','/3V3_LOGIC','/5V_PROTECTED',''}
        points={mm(p.GetPosition()) for r in touched for p in old[r].Pads()}
        for t in list(b.GetTracks()):
            if t.GetNetname() in remove_net or mm(t.GetStart()) in points or mm(t.GetEnd()) in points:b.RemoveNative(t)
        for r in removed|replaced:b.RemoveNative(old[r])
        positions={'J5':(59,58.5,90),'J6':(76,58.5,90),'J7':(93,58.5,90),'J8':(105,65,0),'R19':(102,63,90),'R33':(99,69,0)}
    else:
        assert not path.exists()
        b=k.BOARD();b.SetCopperLayerCount(2);ffc={};old_uuids={}
        ds=b.GetDesignSettings();ds.m_MinClearance=k.FromMM(.2);ds.m_TrackMinWidth=k.FromMM(.2);ds.m_ViasMinSize=k.FromMM(.6);ds.m_MinThroughDrill=k.FromMM(.3)
        for a,z in [((50,50),(80,50)),((80,50),(80,80)),((80,80),(50,80)),((50,80),(50,50))]:
            d=k.PCB_SHAPE(b);d.SetShape(k.SHAPE_T_SEGMENT);d.SetStart(v(*a));d.SetEnd(v(*z));d.SetLayer(k.Edge_Cuts);d.SetWidth(k.FromMM(.05));b.Add(d)
        positions={'SW1':(65,60,0),'J1':(60,77,90),'D1':(59,73,0),'D2':(71,73,180),'Q1':(58,68,0),'Q2':(72,68,180),'R1':(56,73,0),'R2':(74,73,0),'R3':(60.5,67,90),'R4':(69.5,67,90),'R5':(60.5,70.5,90),'R6':(69.5,70.5,90),'H1':(53,65,0),'H2':(77,65,0)}
    sch=parse(path.with_suffix('.kicad_sch').read_text());rid=field(sch,'uuid')[1]
    comps={properties(s)['Reference']:s for s in fields(sch,'symbol') if properties(s).get('Footprint')}
    netpins={};funcs={};nets={n.GetNetname():n for n in b.GetNetsByNetcode().values()}
    for n in ET.parse(ROOT/'.local'/f'r31-{name}.xml').findall('.//nets/net'):
        nn=n.get('name')
        if nn not in nets:q=k.NETINFO_ITEM(b,nn);b.Add(q);nets[nn]=q
        for node in n.findall('node'):
            key=(node.get('ref'),node.get('pin'));netpins[key]=nn;funcs[key]=(node.get('pinfunction',''),node.get('pintype','passive'))
    fps={f.GetReference():f for f in b.GetFootprints()}
    for ref,s in comps.items():
        pr=properties(s);ln,fn=pr['Footprint'].split(':')
        if ref not in fps:
            folder=P2/'libraries'/f'{ln}.pretty' if ln=='Prototype2' else LIB/f'{ln}.pretty'
            f=k.FootprintLoad(str(folder),fn);assert f,(ref,ln,fn)
            f.SetFPID(k.LIB_ID(ln,fn));f.SetReference(ref);f.SetValue(pr['Value']);f.Value().SetVisible(False)
            # A replaced physical connector receives a new PCB UUID; its
            # schematic instance path/reference remains the original identity.
            kp=k.KIID_PATH();kp.push_back(k.KIID(rid));kp.push_back(k.KIID(field(s,'uuid')[1]));f.SetPath(kp)
            f.SetSheetfile(name+'.kicad_sch');f.SetSheetname('');b.Add(f);fps[ref]=f
        f=fps[ref];f.SetDNP(field(s,'dnp',['dnp','no'])[1]=='yes');f.SetValue(pr['Value'])
        for pad in f.Pads():
            key=(ref,pad.GetNumber());nn=netpins.get(key)
            pad.SetNet(nets[nn] if nn else None)
            if key in funcs:pad.SetPinFunction(funcs[key][0]);pad.SetPinType(funcs[key][1])
        if ref in positions:
            x,y,angle=positions[ref];f.SetOrientationDegrees(angle);f.SetPosition(v(x,y))
            f.Reference().SetPosition(v(x+(5 if ref.startswith('J') and angle==90 else 0),y-2.5));f.Reference().SetTextAngle(k.EDA_ANGLE(0,k.DEGREES_T));f.Reference().SetTextSize(v(.7,.7));f.Reference().SetTextThickness(k.FromMM(.1))
    if name=='panel':
        # Connector is on the rear to keep the switch/indicator face unobstructed.
        f=fps['J1'];f.Flip(f.GetPosition(),False)
        for layer in [k.F_Cu,k.B_Cu]:
            zone=k.ZONE(b);zone.SetLayer(layer);zone.SetNet(nets['/GND']);zone.SetLocalClearance(k.FromMM(.2));zone.SetPadConnection(k.ZONE_CONNECTION_THERMAL);zone.SetThermalReliefGap(k.FromMM(.3));zone.SetThermalReliefSpokeWidth(k.FromMM(.3));zone.SetMinThickness(k.FromMM(.2))
            o=zone.Outline();o.NewOutline()
            for x,y in [(50.5,50.5),(79.5,50.5),(79.5,79.5),(50.5,79.5)]:o.Append(k.FromMM(x),k.FromMM(y))
            b.Add(zone)
        text(b,'R31 PANEL',65,52,size=.8);text(b,'A',59,75.2,size=.8);text(b,'B',71,75.2,size=.8)
    else:
        assert {r:signature(fps[r]) for r in ffc}==ffc,'FFC mutation prohibited'
        # Remove obsolete labels only; preserve all other board drawings.
        for d in list(b.GetDrawings()):
            if isinstance(d,k.PCB_TEXT) and any(s in d.GetText() for s in ['RECORD / STOP','SELECTOR','NKK','P2 VOICE-A']):b.RemoveNative(d)
        text(b,'R31 VOICE A',80,52,size=.9)
    k.ZONE_FILLER(b).Fill(b.Zones())
    pro=path.with_suffix('.kicad_pro').read_bytes();k.SaveBoard(str(path),b);path.with_suffix('.kicad_pro').write_bytes(pro)
    out=ROOT/'validation/r31';out.mkdir(parents=True,exist_ok=True)
    (out/f'{name}-placement.json').write_text(json.dumps({'board':name,'positions_mm':positions,'unchanged_ffc':ffc,'status':'placement; routing and DRC pending'},indent=2)+'\n')
    print(name,'placed',len(fps),'footprints; FFC unchanged')

if __name__=='__main__':
    import sys
    build(sys.argv[1])
