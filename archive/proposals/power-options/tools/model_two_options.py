"""One-shot, user-authorized relayout from 5bac4c6; never writes root pcb/.

Run with KiCad Python. Build the revised electrical sources first, then place
modules on the 60 x 100 mm outline. Routing and native checks are separate.
"""
from pathlib import Path
import sys, subprocess, json, copy, uuid
from sexp import Atom as A, parse, dump, field, fields
H=Path(__file__).resolve().parent.parent; R=H.parents[1]
OLD='5bac4c65af4efd50eb2d300fb8dcd081c2029032'
assert subprocess.check_output(['git','branch','--show-current'],cwd=R,text=True).strip()=='modeling/two-power-options-leaded-protection-relayout'
assert sys.argv[1]=='schematic'
LIB=Path('/Applications/KiCad/KiCad.app/Contents/SharedSupport/symbols')
def e(n,*a):return [A(n),*a]
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'agentdock/ta-power/64f5387/'+s))
def fx(s=.85,hide=False):return e('effects',e('font',e('size',s,s)),*([e('hide',A('yes'))] if hide else []))
def source(opt,name):return subprocess.check_output(['git','show',OLD+':proposals/power-options/'+opt+'/'+name],cwd=R).decode()
def standard(lib,name):
    ss={s[1]:s for s in fields(parse((LIB/(lib+'.kicad_sym')).read_text()),'symbol')}
    def read(n):
        s=copy.deepcopy(ss[n]);ex=field(s,'extends')
        if ex:
            b=read(ex[1]);keys={x[1] for x in fields(s,'property')}
            b=[x for x in b if not(isinstance(x,list) and x[0]=='property' and x[1] in keys)]
            for sub in fields(b,'symbol'):sub[1]=sub[1].replace(ex[1]+'_',n+'_',1)
            b.extend(fields(s,'property'));s=b
        return s
    s=read(name);s[1]=lib+':'+name;return s
RFP='Resistor_SMD:R_0805_2012Metric';CFP='Capacitor_SMD:C_0805_2012Metric'
for opt in ['option-a-buck','option-b-ldo']:
    p=H/opt/'pcb';root=parse(source(opt,'pcb/agentslot_g431.kicad_sch'));rid=field(root,'uuid')[1]
    parts=json.loads(source(opt,'new-parts.json'));intent=json.loads(source(opt,'new-pin-intent.json'))
    byref={z['ref']:z for z in parts};insts={next(z[2] for z in fields(s,'property') if z[1]=='Reference'):s for s in fields(root,'symbol')}
    def replace(ref,lib,name,value,x,y,nets,fp,mpn):
        nonlocal_dummy=None
        x=round(x/1.27)*1.27;y=round(y/1.27)*1.27
        old=insts.get(ref);s=standard(lib,name);key=lib+':'+name
        libs=field(root,'lib_symbols')
        if not any(z[1]==key for z in fields(libs,'symbol')):libs.append(s)
        oldnums=[str(i) for i in range(1,20)]
        owned={uid(ref+'/'+n+'/'+kind) for n in oldnums for kind in ['wire','label','nc']}
        root[:]=[z for z in root if z is not old and not(isinstance(z,list) and field(z,'uuid') and field(z,'uuid')[1] in owned)]
        intent[:]=[z for z in intent if z['ref']!=ref]
        inst=e('symbol',e('lib_id',key),e('at',x,y,0),e('unit',1),e('exclude_from_sim',A('no')),e('in_bom',A('yes')),e('on_board',A('yes')),e('dnp',A('no')),e('uuid',field(old,'uuid')[1] if old else uid(ref)))
        for title,text,yy,hidden in [('Reference',ref,y-12.7,False),('Value',value,y-10.16,False),('Footprint',fp,y,True),('MPN',mpn,y,True)]:
            inst.append(e('property',title,text,e('at',x,yy,0),fx(.85,hidden)))
        coords=set()
        for sub in fields(s,'symbol'):
            for pin in fields(sub,'pin'):
                num=field(pin,'number')[1];a=field(pin,'at');px=round(x+a[1],4);py=round(y-a[2],4);net=nets.get(num)
                if (px,py) not in coords:
                    if net is None:root.append(e('no_connect',e('at',px,py),e('uuid',uid(ref+'/'+num+'/nc'))))
                    else:
                        dx,dy={0:(-5.08,0),180:(5.08,0),90:(0,5.08),270:(0,-5.08)}[a[3]];end=(round(px+dx,4),round(py+dy,4))
                        root.extend([e('wire',e('pts',e('xy',px,py),e('xy',*end)),e('stroke',e('width',0),e('type',A('default'))),e('uuid',uid(ref+'/'+num+'/wire'))),e('label',net,e('at',*end,180 if a[3]==0 else 0),e('effects',e('font',e('size',.75,.75)),e('justify',A('left'))),e('uuid',uid(ref+'/'+num+'/label')))])
                    coords.add((px,py))
                inst.append(e('pin',num,e('uuid',uid(ref+'/'+num))))
                intent.append(dict(ref=ref,pin=num,pin_name=field(pin,'name')[1],net=net or 'NC',x=px,y=py))
        inst.append(e('instances',e('project','agentslot_g431',e('path','/'+rid,e('reference',ref),e('unit',1)))));root.append(inst);insts[ref]=inst
        rec=dict(ref=ref,value=value,mpn=mpn,footprint=fp,dnp=False,nets=nets)
        if ref in byref:parts[parts.index(byref[ref])]=rec
        else:parts.append(rec)
        byref[ref]=rec
    def passive(ref,val,x,y,n1,n2,kind='R',mpn=''):
        replace(ref,'Device',kind,val,x,y,{'1':n1,'2':n2},RFP if kind=='R' else CFP,mpn)
    replace('U5','Power_Management','TPS2596xx','TPS259630DDAR',662,62,{'1':'GND','2':'INPUT_DVDT','3':'INPUT_UVLO','4':'VBUS_IDEAL','5':'5V_PROTECTED','6':'POWER_FAULT_RESERVED','7':'INPUT_ILM','8':'INPUT_OVLO','9':'GND'},'Package_SO:TI_SO-PowerPAD-8_ThermalVias','TPS259630DDAR')
    passive('R35','249k 1%',607,96,'VBUS_IDEAL','INPUT_UVLO',mpn='RC0805FR-07249KL')
    passive('R37','374k 1%',671,96,'VBUS_IDEAL','INPUT_OVLO',mpn='RC0805FR-07374KL')
    passive('R39','464R 1%',739,96,'INPUT_ILM','GND',mpn='RC0805FR-07464RL')
    passive('C16','220nF 25V X7R',777,96,'INPUT_DVDT','GND','C',mpn='C0805C224K3RACTU')
    # The reverse-blocking stage precedes U5; it is a separate functional block.
    replace('U14','Power_Management','LM74700','LM74700QDBVTQ1',331,493,{'1':'IDEAL_VCAP','2':'GND','3':'VBUS_RAW','4':'VBUS_IDEAL','5':'IDEAL_GATE','6':'VBUS_RAW'},'Package_TO_SOT_SMD:SOT-23-6','LM74700QDBVTQ1')
    replace('Q1','Transistor_FET','Q_NMOS_GSD','AO3404A',385,482,{'1':'IDEAL_GATE','2':'VBUS_RAW','3':'VBUS_IDEAL'},'Package_TO_SOT_SMD:SOT-23','AO3404A')
    passive('C31','100nF 25V X7R',434,493,'IDEAL_VCAP','VBUS_RAW','C',mpn='C0805C104K3RACTU')
    passive('C32','100nF 25V X7R',475,493,'VBUS_IDEAL','GND','C',mpn='C0805C104K3RACTU')
    replace('#FLG4','power','PWR_FLAG','PWR_FLAG',525,490,{'1':'VBUS_IDEAL'},'','')
    for z in fields(root,'text'):
        if z[1].startswith('FLT_N wire-OR'):z[1]='SOIC-8 outer leads; underside GND thermal pad still requires reflow inspection.'
        if z[1].startswith('OVLO approx'):z[1]='UVLO ~4.19 V; OVLO ~5.69 V; ILIM ~1.95 A; dVdt ~0.20 V/ms. Latch-off.'
        if z[1].startswith('Short CIN-'):z[1]='TPS62160: short CIN-PGND loop; Kelvin FB/AGND and VOS sense at COUT; 2.2 uH.'
    root.extend([e('text','15 IDEAL DIODE / REVERSE-CURRENT BLOCK',e('at',290,459,0),fx(1.5),e('uuid',uid('relayout/reverse-title'))),e('text','Q1 SOURCE = raw VBUS; DRAIN = VBUS_IDEAL. LM74700 opens Q1 on reverse current.',e('at',290,526,0),fx(.85),e('uuid',uid('relayout/reverse-note')))])
    if opt=='option-a-buck':
        replace('U6','Regulator_Switching','TPS62160DGK','TPS62160DGKT',659,201,{'1':'GND','2':'5V_PROTECTED','3':'5V_PROTECTED','4':'GND','5':'BUCK_FB','6':'3V3_LOGIC','7':'BUCK_SW'},'Package_SO:MSOP-8_3x3mm_P0.65mm','TPS62160DGKT')
        passive('C20','100nF 25V X7R',699,185,'5V_PROTECTED','GND','C',mpn='C0805C104K3RACTU')
        replace('L1','Device','L','2.2uH / 4A',716,213,{'1':'BUCK_SW','2':'3V3_LOGIC'},'PowerProposal:Bourns_SRP4020TA','SRP4020TA-2R2M')
        passive('R47','49.9k 1%',721,227,'3V3_LOGIC','BUCK_FB',mpn='RC0805FR-0749K9L')
        passive('R48','16k 1%',770,227,'BUCK_FB','GND',mpn='RC0805FR-0716KL')
    for ref in ['U9','U10','U11','U12']:
        old=byref[ref]['nets'];ns={'3':old['1'],'4':'GND'}
        if '2' in old:ns['5']=old['2']
        x,y=field(insts[ref],'at')[1:3]
        replace(ref,'Power_Protection','TPD2E2U06DRL','TPD2E2U06DRLR',x,y,ns,'Package_TO_SOT_SMD:SOT-553','TPD2E2U06DRLR')
    for ref in ['C19','C28']:
        byref[ref]['mpn']='GRM31CR71C106KAC7L'
        insts[ref].append(e('property','MPN','GRM31CR71C106KAC7L',e('at',*field(insts[ref],'at')[1:3],0),fx(hide=True)))
    # Power flags are schematic evidence of a known physical source, not BOM parts.
    parts=[z for z in parts if z['footprint']]
    (p/'agentslot_g431.kicad_sch').write_text('(kicad_sch\n'+'\n'.join(dump(z) for z in root[1:])+'\n)\n')
    (H/opt/'new-parts.json').write_text(json.dumps(parts,indent=2)+'\n')
    (H/opt/'new-pin-intent.json').write_text(json.dumps(intent,indent=2)+'\n')
    print(opt,len(parts),'new circuit parts')
