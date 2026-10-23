"""Place two revised options; preserve MCU-local escapes, reroute all other copper.

Only run on the modeling branch. Root pcb/ is an immutable reference, never output.
"""
import pcbnew as k
from pathlib import Path
import subprocess,json,sys
from sexp import parse,field,fields,dump
H=Path(__file__).resolve().parent.parent;R=H.parents[1];O='5bac4c65af4efd50eb2d300fb8dcd081c2029032'
o=sys.argv[1];assert o in ['option-a-buck','option-b-ldo'];P=H/o/'pcb';Q=H/o/'review/relayout';Q.mkdir(exist_ok=True)
assert subprocess.check_output(['git','branch','--show-current'],cwd=R,text=True).strip()=='modeling/two-power-options-leaded-protection-relayout'
assert not (P/'~agentslot_g431.kicad_pcb.lck').exists(),'Close stale PCB editor before rebuilding.'
def vv(x,y):return k.VECTOR2I(k.FromMM(x),k.FromMM(y))
raw=subprocess.check_output(['git','show',O+':proposals/power-options/'+o+'/pcb/agentslot_g431.kicad_pcb'],cwd=R).decode()
root=parse(raw);kept=[]
# Preserve only the central MCU/decoupling escapes, translating the whole group.
for z in root:
    if isinstance(z,list) and z[0]=='gr_text':continue
    if not isinstance(z,list) or z[0] not in ['segment','via']:
        kept.append(z);continue
    pts=[field(z,a)[1:3] for a in (['at'] if z[0]=='via' else ['start','end'])]
    if all(61<=x<=89 and 67<=y<=92 for x,y in pts):
        for a in (['at'] if z[0]=='via' else ['start','end']):field(z,a)[1]+=6
        kept.append(z)
tmp=R/'.local/relayout'/('place-'+o+'.kicad_pcb');tmp.write_text(dump(kept))
b=k.LoadBoard(str(tmp));fps={f.GetReference():f for f in b.GetFootprints()};nets={n.GetNetname():n for n in b.GetNetsByNetcode().values()}
sch=parse((P/'agentslot_g431.kicad_sch').read_text());rid=field(sch,'uuid')[1];intent=json.loads((H/o/'new-pin-intent.json').read_text());parts=json.loads((H/o/'new-parts.json').read_text())
for n in sorted({z['net'] for z in intent if z['net']!='NC'}):
    if '/'+n not in nets:
        q=k.NETINFO_ITEM(b,'/'+n);b.Add(q);nets['/'+n]=q
lib=Path('/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints')
for z in parts:
    ref=z['ref'];fp=z['footprint'];old=fps.get(ref);ln,fn=fp.split(':')
    if old and str(old.GetFPID().GetLibNickname())+':'+str(old.GetFPID().GetLibItemName())==fp:
        f=old
    else:
        f=k.FootprintLoad(str(P/(ln+'.pretty') if ln=='PowerProposal' else lib/(ln+'.pretty')),fn);assert f,fp
        f.SetFPID(k.LIB_ID(ln,fn));f.SetReference(ref)
        if old:f.SetUuid(old.m_Uuid);b.RemoveNative(old)
        s=next(s for s in fields(sch,'symbol') if any(p[1]=='Reference' and p[2]==ref for p in fields(s,'property')))
        path=k.KIID_PATH();path.push_back(k.KIID(rid));path.push_back(k.KIID(field(s,'uuid')[1]));f.SetPath(path);b.Add(f);fps[ref]=f
    f.SetValue(z['value'])
    if ref in ['U9','U10','U11','U12']:
        for pad in f.Pads():pad.SetLocalClearance(k.FromMM(.15))
    for pad in f.Pads():
        nn=z['nets'].get(pad.GetNumber())
        if nn:pad.SetNet(nets['/'+nn])
        else:
            name='unconnected-('+ref+('-PG' if ref=='U6' else '-NC' if ref in ['U9','U10','U11','U12','U13'] and pad.GetNumber() in ['1','2'] else '')+'-Pad'+pad.GetNumber()+')'
            if name not in nets:q=k.NETINFO_ITEM(b,name);b.Add(q);nets[name]=q
            pad.SetNet(nets[name])
positions={r:[k.ToMM(f.GetPosition().x),k.ToMM(f.GetPosition().y),f.GetOrientationDegrees()] for r,f in fps.items()}
for ref in ['U1','R1','R2','J1']+['C'+str(i) for i in range(1,12)]:positions[ref][0]+=6
positions.update({
'H1':[55,55,0],'H2':[105,55,0],'H3':[55,145,0],'H4':[105,145,0],
'J2':[82.975,56.1,180],'J3':[106.5,85,0],'J4':[106.5,106,0],'J5':[106.5,127,0],
'J6':[54.5,72,0],'J7':[54.5,97,0],'J8':[54.5,122,0],
'J9':[65,145,90],'J10':[80,145,90],'J11':[93,145,90],'J12':[106.5,77,0],
'SW1':[60,95,0],'TP6':[61,62,0],'TP1':[70,55,0],'TP2':[64,55,0],
'TP3':[90,114,0],'TP4':[89,132,0],'TP5':[101.5,136,0],
'U5':[97,65,0],'C17':[93,54,90],'D5':[96.5,57.5,0],'U14':[88,62,0],'Q1':[88,56,0],
'C31':[85,66,90],'C32':[92,58.5,90],'R35':[94,74,0],'R36':[98,74,0],
'R37':[102,72.5,0],'R38':[106,72.5,0],'R39':[104,65,90],'C16':[92,69,0],
'C18':[101,70,0],'R40':[98,79,0],
'U6':[79,121,0],'C19':[73,121,90],'C20':[78,117.5,0],'L1':[85.5,120,0],
'C21':[84,125,0],'C22':[84,128.5,0],'R47':[78,128,0],'R48':[74,128,0],
'U7':[98,116,0],'C23':[94,113,90],'R41':[95,121,0],'R42':[101,121,0],
'C24':[98.5,128,0],'C25':[102,116,90],
'U8':[64,127,0],'C27':[61,123,90],'C28':[66.5,121,90],
'R43':[61,131,0],'R44':[66,131,0],'C26':[69,127,90],
'U4':[66,113,0],'C15':[67.5,107,0],'R15':[61,103,0],'R16':[65,103,0],'R17':[69,103,0],
'R27':[59.5,108,0],'R28':[59.5,112,0],'R29':[59.5,116,0],
'R24':[60,136,90],'R25':[74,136,90],'R26':[89,137,90],
'U9':[82.25,61,0],'U10':[86,59,0],
'U11':[73,142,0],'U12':[94,141,0],
'U13':[75,63,0],'R45':[70,63,90],'R46':[71,67,0],'C29':[79,65,0],'C30':[66,66,0],
})
for ch in range(3):
    positions['R'+str(18+ch)]=[65+15*ch,137,90]
    positions['R'+str(21+ch)]=[68+15*ch,138.5,90]
    positions['C'+str(12+ch)]=[71+15*ch,140.5 if ch==2 else 138.5,90]
    for j in range(4):positions['R'+str(3+ch*4+j)]=[80+j*4,98+ch*4,0]
for i in range(4):
    positions['D'+str(i+1)]=[99.5,85+i*6,0]
    positions['R'+str(30+i)]=[96,85+i*6,90]
positions['R34']=[102,78,90]
if o=='option-b-ldo':positions.update({'U6':[80,122,0],'C19':[73,122,90],'C21':[86,123,90]})
for ref,f in fps.items():
    x,y,a=positions[ref];f.SetOrientationDegrees(a);f.SetPosition(vv(x,y));f.SetLocked(False)
    f.Value().SetVisible(False);f.Reference().SetTextSize(vv(.8,.8));f.Reference().SetTextThickness(k.FromMM(.12));f.Reference().SetPosition(vv(x,y-2));f.Reference().SetTextAngle(k.EDA_ANGLE(0,k.DEGREES_T))
# Remove old module labels and regenerate labels at the new interfaces.
def label(txt,x,y,size=.8):
    d=k.PCB_TEXT(b);d.SetText(txt);d.SetPosition(vv(x,y));d.SetTextSize(vv(max(.8,size),max(.8,size)));d.SetTextThickness(k.FromMM(.12));d.SetLayer(k.F_SilkS);b.Add(d)
for i,ref in enumerate(['J3','J4','J5']):
    x,y,a=positions[ref];label('MOTOR '+str(i+1),100,y-3)
    for j,name in enumerate(['IN1','IN2','IN3','IN4','5V','GND']):label(name,102.8,y+j*2.54,.65)
for i,ref in enumerate(['J6','J7','J8']):label('NFC '+str(i+1),57.5,positions[ref][1]-3)
for i,ref in enumerate(['J9','J10','J11']):label('HALL '+str(i+1),positions[ref][0]+2.5,148,.65)
label(('A BUCK' if o=='option-a-buck' else 'B LDO')+' / TA REVIEW',80,52,.7)
for ref,txt in [('TP1','VBUS'),('TP2','GND'),('TP3','3V3'),('TP4','GND'),('TP5','MOTOR'),('TP6','NRST')]:
    x,y,_=positions[ref];label(txt,x,y+3,.65)
# Remove obsolete local footprint; historical version remains in Git.
for f in b.GetFootprints():
    if f.GetReference()=='U5':assert f.GetFPID().GetLibItemName()=='TI_SO-PowerPAD-8_ThermalVias'
for zone in b.Zones():zone.UnFill()
pro=(P/'agentslot_g431.kicad_pro').read_bytes()
k.SaveBoard(str(P/'agentslot_g431.kicad_pcb'),b);(P/'agentslot_g431.kicad_pro').write_bytes(pro)
# Copy schematic custom fields, keeping native parity explicit.
rr=parse((P/'agentslot_g431.kicad_pcb').read_text())
for ff in fields(rr,'footprint'):
    ref=next(v[2] for v in fields(ff,'property') if v[1]=='Reference')
    sy=next((v for v in fields(sch,'symbol') if any(p[1]=='Reference' and p[2]==ref for p in fields(v,'property'))),None)
    if sy:
        for prop in fields(sy,'property'):
            if prop[1]=='MPN':
                ff[:]=[p for p in ff if not(isinstance(p,list) and p[0]=='property' and p[1]=='MPN')]
                from sexp import Atom as A
                ff.append([A('property'),'MPN',prop[2],[A('at'),0,0,0],[A('layer'),'F.Fab'],[A('hide'),A('yes')],[A('effects'),[A('font'),[A('size'),1,1],[A('thickness'),.15]]]])
(P/'agentslot_g431.kicad_pcb').write_text(dump(rr))
(H/o/'placement.json').write_text(json.dumps({r:positions[r] for r in fps},indent=2)+'\n')
(Q/'placement-audit.json').write_text(json.dumps({'source_commit':O,'outline_mm':[60,100],'mounting_hole_centers_mm':{r:positions[r][:2] for r in ['H1','H2','H3','H4']},'mcu_center_mm':positions['U1'][:2],'usb_body_center_x_mm':80,'baseline_components_retained':78,'footprints':len(fps),'layout_reviewed':False},indent=2)+'\n')
print(o,'placed',len(fps),'footprints;',len(b.GetTracks()),'MCU-local copper items retained')
