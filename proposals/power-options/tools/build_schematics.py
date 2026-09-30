"""Build two independent TA proposal schematics from the immutable review tag.

Only proposal copies are written. The released mainboard path is never an output.
"""
from pathlib import Path
import subprocess, json, uuid, copy
from sexp import Atom as A, parse, dump, field, fields
HERE=Path(__file__).resolve().parent.parent
REPO=HERE.parents[1]
BASE='64f5387'
LIB=Path('/Applications/KiCad/KiCad.app/Contents/SharedSupport/symbols')
RFP='Resistor_SMD:R_0805_2012Metric'; CFP='Capacitor_SMD:C_0805_2012Metric'
SOT6='Package_TO_SOT_SMD:SOT-23-6'
def e(n,*x): return [A(n),*x]
def fx(size=1,hide=False):return e('effects',e('font',e('size',size,size)),*([e('hide',A('yes'))] if hide else []))
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'agentdock/ta-power/64f5387/'+s))
def read_symbol(lib,name):
    syms={s[1]:s for s in fields(parse((LIB/(lib+'.kicad_sym')).read_text()),'symbol')}
    def resolve(n):
        s=copy.deepcopy(syms[n]);p=field(s,'extends')
        if p:
            b=resolve(p[1]);keys={z[1] for z in fields(s,'property')}
            b=[z for z in b if not(isinstance(z,list) and z[0]=='property' and z[1] in keys)]
            for z in fields(b,'symbol'):z[1]=z[1].replace(p[1]+'_',n+'_',1)
            b.extend(fields(s,'property'));b[1]=n;s=b
        return s
    s=resolve(name);s[1]=lib+':'+name;return s

def ic_symbol(name,left,right):
    n=max(len(left),len(right));h=(n+1)*1.27
    s=e('symbol','PowerProposal:'+name,e('pin_names',e('offset',1.016)),e('in_bom',A('yes')),e('on_board',A('yes')),
        e('property','Reference','U',e('at',0,h+2.54,0),fx()),e('property','Value',name,e('at',0,h+5.08,0),fx()),
        e('symbol',name+'_0_1',e('rectangle',e('start',-10.16,h),e('end',10.16,-h),e('stroke',e('width',.254),e('type',A('default'))),e('fill',e('type',A('background'))))))
    pins=e('symbol',name+'_1_1')
    for side,arr in [(-1,left),(1,right)]:
        for i,(num,label,typ) in enumerate(arr):
            y=(len(arr)-1-2*i)*1.27
            pins.append(e('pin',A(typ),A('line'),e('at',side*15.24,y,0 if side<0 else 180),e('length',5.08),e('name',label,fx(.9)),e('number',str(num),fx(.9))))
    s.append(pins);return s
CUSTOM={
'TPS259470L':ic_symbol('TPS259470L',[(5,'IN','power_in'),(1,'EN_UVLO','input'),(2,'OVLO','input'),(9,'ILM','passive'),(10,'ITIMER','passive')],[(6,'OUT','power_out'),(3,'AUXOFF','open_collector'),(4,'FLT_N','open_collector'),(7,'DVDT','passive'),(8,'GND','power_in')]),
'TPS2553_1':ic_symbol('TPS2553_1',[(1,'IN','power_in'),(3,'EN','input'),(5,'ILIM','passive')],[(6,'OUT','power_out'),(4,'FAULT_N','open_collector'),(2,'GND','power_in')]),
'TPS22918':ic_symbol('TPS22918',[(1,'VIN','power_in'),(3,'ON','input'),(4,'CT','passive')],[(6,'VOUT','power_out'),(5,'QOD','passive'),(2,'GND','power_in')]),
'LDL1117S33':ic_symbol('LDL1117S33',[(3,'VIN','power_in'),(1,'GND','power_in')],[(2,'VOUT_TAB','power_out')])}

for option in ['option-a-buck','option-b-ldo']:
    out=HERE/option; p=out/'pcb';p.mkdir(exist_ok=True,parents=True)
    root=parse(subprocess.check_output(['git','show',BASE+':pcb/agentslot_g431.kicad_sch'],cwd=REPO).decode())
    rootid=field(root,'uuid')[1]; field(root,'paper')[1]='A1'
    items=[];insts=[];intent=[];libs={};parts=[]
    def comp(ref,lib,name,val,x,y,nets,fp,mpn=None,dnp=False):
        x=round(x/1.27)*1.27;y=round(y/1.27)*1.27;key=lib+':'+name
        s=copy.deepcopy(CUSTOM[name]) if lib=='PowerProposal' else read_symbol(lib,name);libs[key]=s
        inst=e('symbol',e('lib_id',key),e('at',x,y,0),e('unit',1),e('exclude_from_sim',A('no')),e('in_bom',A('yes')),e('on_board',A('yes')),e('dnp',A('yes' if dnp else 'no')),e('uuid',uid(ref)))
        tx=x+4 if name in ['R','C','C_Polarized'] else x;ty=y-1.27 if name in ['R','C','C_Polarized'] else y-12.7
        inst.extend([e('property','Reference',ref,e('at',tx,ty,0),fx(.95)),e('property','Value',val,e('at',tx,ty+2.54,0),fx(.85)),e('property','Footprint',fp,e('at',x,y,0),fx(hide=True))])
        for sub in fields(s,'symbol'):
            if int(sub[1].split('_')[-2]) not in [0,1]:continue
            for pin in fields(sub,'pin'):
                num=field(pin,'number')[1];a=field(pin,'at');px=round(x+a[1],4);py=round(y-a[2],4);net=nets.get(num)
                if net is None:items.append(e('no_connect',e('at',px,py),e('uuid',uid(ref+'/'+num+'/nc'))))
                else:
                    dx,dy={0:(-5.08,0),180:(5.08,0),90:(0,5.08),270:(0,-5.08)}[a[3]];end=(round(px+dx,4),round(py+dy,4))
                    items.append(e('wire',e('pts',e('xy',px,py),e('xy',*end)),e('stroke',e('width',0),e('type',A('default'))),e('uuid',uid(ref+'/'+num+'/wire'))))
                    items.append(e('label',net,e('at',*end,180 if a[3]==0 else 0),e('effects',e('font',e('size',.75,.75)),e('justify',A('left'))),e('uuid',uid(ref+'/'+num+'/label'))))
                inst.append(e('pin',num,e('uuid',uid(ref+'/'+num))))
                intent.append(dict(ref=ref,pin=num,pin_name=field(pin,'name')[1],net=net or 'NC',x=px,y=py))
        inst.append(e('instances',e('project','agentslot_g431',e('path','/'+rootid,e('reference',ref),e('unit',1)))));insts.append(inst)
        parts.append(dict(ref=ref,value=val,mpn=mpn,footprint=fp,dnp=dnp,nets=nets))
    def passive(ref,val,x,y,a,b,kind='R',fp=None,mpn=None):
        comp(ref,'Device',kind,val,x,y,{'1':a,'2':b},fp or (RFP if kind=='R' else CFP),mpn)
    def note(t,x,y,size=1):items.append(e('text',t,e('at',x,y,0),e('effects',e('font',e('size',size,size)),e('justify',A('left'))),e('uuid',uid('text/'+t))))
    note('TA POWER PROPOSAL '+('A / BUCK' if option=='option-a-buck' else 'B / LDO'),600,18,2)
    note('Independent base: 64f5387. DISCUSSION ONLY / NOT FOR FABRICATION.',600,25,1.2)
    note('09 INPUT eFUSE / OVLO / INRUSH / REVERSE BLOCK',600,35,1.5)
    comp('U5','PowerProposal','TPS259470L','TPS259470LRPWR',662,62,{'5':'VBUS_RAW','1':'INPUT_UVLO','2':'INPUT_OVLO','9':'INPUT_ILM','6':'5V_PROTECTED','4':'POWER_FAULT_RESERVED','7':'INPUT_DVDT','8':'GND'},'PowerProposal:TI_RPW0010A', 'TPS259470LRPWR')
    passive('R35','249k 1%',607,96,'VBUS_RAW','INPUT_UVLO');passive('R36','100k 1%',637,96,'INPUT_UVLO','GND')
    passive('R37','374k 1%',671,96,'VBUS_RAW','INPUT_OVLO');passive('R38','100k 1%',703,96,'INPUT_OVLO','GND')
    passive('R39','1.65k 1%',739,96,'INPUT_ILM','GND');passive('C16','10nF 25V',777,96,'INPUT_DVDT','GND','C')
    passive('C17','1uF 25V X7R',607,130,'VBUS_RAW','GND','C')
    comp('D5','Device','D_TVS','SMF6.0A-T13',650,130,{'1':'VBUS_RAW','2':'GND'},'Diode_SMD:D_SOD-123F','SMF6.0A-T13')
    passive('C18','1uF 16V X7R',696,130,'5V_PROTECTED','GND','C')
    passive('R40','10k',740,130,'3V3_LOGIC','POWER_FAULT_RESERVED')
    note('FLT_N wire-OR with motor FAULT_N. ITIMER open = fastest trip; AUXOFF unused.',600,151,.95)
    note('OVLO approx 5.69 V; UVLO approx 4.19 V. Do not request >5 V USB PD.',600,157,.95)
    note('10 3.3 V REGULATOR',600,175,1.5)
    if option=='option-a-buck':
        comp('U6','Regulator_Switching','AP63203WU','AP63203WU-7',663,201,{'1':'3V3_LOGIC','2':'5V_PROTECTED','3':'5V_PROTECTED','4':'GND','5':'BUCK_SW','6':'BUCK_BST'},'Package_TO_SOT_SMD:TSOT-23-6','AP63203WU-7')
        passive('C19','10uF 16V X7R',608,205,'5V_PROTECTED','GND','C', 'Capacitor_SMD:C_1206_3216Metric','GRM31CR71C106KA12L')
        passive('C20','100nF 25V X7R',709,185,'BUCK_BST','BUCK_SW','C')
        comp('L1','Device','L','4.7uH / 3.5A Isat',716,213,{'1':'BUCK_SW','2':'3V3_LOGIC'},'PowerProposal:Bourns_SRP4020TA','SRP4020TA-4R7M')
        for i,x in [(21,756),(22,792)]:passive('C'+str(i),'22uF 16V X5R',x,209,'3V3_LOGIC','GND','C','Capacitor_SMD:C_1210_3225Metric','GRM32ER61C226KE20L')
        note('Short CIN-VIN-GND loop; small SW copper; FB sense at COUT, away from SW.',600,240,.95)
    else:
        comp('U6','PowerProposal','LDL1117S33','LDL1117S33R',665,207,{'3':'5V_PROTECTED','2':'3V3_LOGIC','1':'GND'},'Package_TO_SOT_SMD:SOT-223-3_TabPin2','LDL1117S33R')
        passive('C19','10uF 16V X7R',608,205,'5V_PROTECTED','GND','C','Capacitor_SMD:C_1206_3216Metric','GRM31CR71C106KA12L')
        passive('C21','22uF 16V X5R',754,205,'3V3_LOGIC','GND','C','Capacitor_SMD:C_1210_3225Metric','GRM32ER61C226KE20L')
        note('TAB = 3V3 OUTPUT, NOT GND. Thermal acceptance required; not approved at 0.6 A.',600,240,.95)
    note('11 MOTOR SWITCH / LATCHED FAULT / CONTROLLED BULK',600,256,1.5)
    comp('U7','PowerProposal','TPS2553_1','TPS2553DBVR-1',662,280,{'1':'5V_PROTECTED','2':'GND','3':'MOTOR_EN_RESERVED','4':'POWER_FAULT_RESERVED','5':'MOTOR_ILIM','6':'5V_MOTOR'},SOT6,'TPS2553DBVR-1')
    passive('R41','100k',608,318,'MOTOR_EN_RESERVED','GND');passive('R42','26.1k 1%',648,318,'MOTOR_ILIM','GND')
    passive('C23','1uF 16V X7R',688,318,'5V_PROTECTED','GND','C')
    passive('C24','220uF 10V',735,318,'5V_MOTOR','GND','C_Polarized','Capacitor_SMD:C_Elec_8x6.2','EEE-FK1A221P')
    passive('C25','100nF 25V X7R',788,318,'5V_MOTOR','GND','C')
    note('EN default low. After 3 A qualification: enable rail, wait 20 ms, then energize coils.',600,341,.95)
    note('12 NFC SWITCH / OUTPUT DISCHARGE',600,358,1.5)
    comp('U8','PowerProposal','TPS22918','TPS22918DBVT',661,382,{'1':'3V3_LOGIC','2':'GND','3':'NFC_EN_RESERVED','4':'NFC_CT','5':'NFC_QOD','6':'3V3_NFC_RESERVED'},SOT6,'TPS22918DBVT')
    passive('R43','100k',608,418,'NFC_EN_RESERVED','GND');passive('R44','100R',648,418,'NFC_QOD','3V3_NFC_RESERVED')
    passive('C26','4.7nF 25V C0G',693,418,'NFC_CT','GND','C');passive('C27','1uF 16V X7R',736,418,'3V3_LOGIC','GND','C')
    passive('C28','10uF 16V X7R',787,418,'3V3_NFC_RESERVED','GND','C','Capacitor_SMD:C_1206_3216Metric','GRM31CR71C106KA12L')
    note('CS/SCK/MOSI/RST low or Hi-Z before OFF. Wait 30 ms after ON, then reader reset/init.',600,441,.95)
    note('13 USB / CC / HALL CONNECTOR ESD',600,458,1.5)
    for ref,x,y,ns in [('U9',619,480,{'1':'USB_D_P','2':'USB_D_N','3':'GND'}),('U10',674,480,{'1':'USB_CC1','2':'USB_CC2','3':'GND'}),('U11',729,480,{'1':'HALL1_RAW','2':'HALL2_RAW','3':'GND'}),('U12',784,480,{'1':'HALL3_RAW','3':'GND'})]:
        comp(ref,'Power_Protection','TPD2E2U06DCK','TPD2E2U06DCKR',x,y,ns,'Package_TO_SOT_SMD:SOT-323_SC-70','TPD2E2U06DCKR')
    note('ESD shunts only; CC DC short-to-VBUS protection is NOT provided. Keep returns short.',600,502,.95)
    note('14 PROTECTED VBUS PRESENCE / POWER-OFF SAFE BUFFER',40,465,1.5)
    comp('U13','74xGxx','74LVC1G17','SN74LVC1G17DBVT',134,494,{'2':'VBUS_DIV','3':'GND','4':'VBUS_PRESENT','5':'3V3_LOGIC'},'Package_TO_SOT_SMD:SOT-23-5','SN74LVC1G17DBVT')
    passive('R45','47k 1%',46,498,'5V_PROTECTED','VBUS_DIV');passive('R46','150k 1%',81,498,'VBUS_DIV','GND')
    passive('C29','100nF 25V X7R',186,498,'3V3_LOGIC','GND','C');passive('C30','1nF C0G',227,498,'VBUS_DIV','GND','C')
    note('PA15 input (new assignment); detects protected rail presence, not an ADC voltage/current meter.',40,522,.95)
    for i,(x1,y1,x2,y2) in enumerate([(595,31,822,164),(595,168,822,246),(595,249,822,348),(595,352,822,448),(595,452,822,509),(35,459,265,530)]):
        items.append(e('rectangle',e('start',x1,y1),e('end',x2,y2),e('stroke',e('width',.254),e('type',A('default'))),e('fill',e('type',A('none'))),e('uuid',uid('module-box/'+str(i)))))
    for i,net in enumerate(['VBUS_RAW','GND']+(['3V3_LOGIC'] if option=='option-a-buck' else [])):
        comp('#FLG'+str(i+1),'power','PWR_FLAG','PWR_FLAG',720+i*30,62,{'1':net},'')
    # PA15 was explicitly NC in the frozen baseline. Preserve every other MCU pin and reference.
    oldintent=json.loads((REPO/'validation/pin_net_intent.json').read_text())
    pa15=next(z for z in oldintent if z['ref']=='U1' and z['pin_name']=='PA15')
    px,py=pa15['x'],pa15['y']; removed=0
    kept=[]
    for z in root:
        if isinstance(z,list) and z[0]=='no_connect' and abs(field(z,'at')[1]-px)<1e-4 and abs(field(z,'at')[2]-py)<1e-4:removed+=1;continue
        if isinstance(z,list) and z[0]=='text':
            z[1]=z[1].replace('supply source still TBD','supply proposal at right').replace('Pending regulator / protected switches / ESD / final connectors / mechanical fit / manufacturing stackup.','Power proposal added; routing / final connectors / mechanical fit / manufacturing stackup pending.').replace('2026-09-28 | NOT FOR FABRICATION','2026-09-29 | TA POWER PROPOSAL / NOT FOR FABRICATION')
            z[1]=z[1].replace('Pending: regulator / protected switches / ESD / final connectors / mechanical fit / manufacturer stackup.','Power circuits proposed; routing / final connectors / mechanical fit / manufacturer stackup pending.')
            z[1]=z[1].replace('100nF at each remote sensor. C12-C14 optional DNP; cable ESD still pending.','100nF per remote sensor. C12-C14 optional DNP; Hall ESD proposal at right.')
            if z[1].startswith('Power / protection selection deferred'):z[1]='Power proposal circuits added at right; TA review required.'
            if z[1].startswith('No closed power path yet'):z[1]='USB 3 A qualification required before full-load enable.'
        kept.append(z)
    assert removed==1,('PA15 NC removal',removed,pa15)
    end=(px+5.08,py)
    items.extend([e('wire',e('pts',e('xy',px,py),e('xy',*end)),e('stroke',e('width',0),e('type',A('default'))),e('uuid',uid('PA15/wire'))),e('label','VBUS_PRESENT',e('at',*end,0),e('effects',e('font',e('size',.85,.85)),e('justify',A('left'))),e('uuid',uid('PA15/label')))])
    intent.append(dict(**{k:v for k,v in pa15.items() if k!='net'},net='VBUS_PRESENT'))
    # USB labels in the native baseline are the source of truth.
    available={z['net'] for z in oldintent}
    for name in ['USB_D_P','USB_D_N','USB_CC1','USB_CC2','HALL1_RAW','HALL2_RAW','HALL3_RAW']:
        assert name in available, (name,sorted(available))
    libnode=field(kept,'lib_symbols');have={s[1] for s in fields(libnode,'symbol')}
    libnode.extend(v for k,v in libs.items() if k not in have);kept.extend(items+insts)
    (p/'agentslot_g431.kicad_sch').write_text('(kicad_sch\n'+'\n'.join(dump(x) for x in kept[1:])+'\n)\n')
    slib=e('kicad_symbol_lib',e('version',20241209),e('generator',A('kicad_symbol_editor')))
    for s in CUSTOM.values():s=copy.deepcopy(s);s[1]=s[1].split(':')[1];slib.append(s)
    (p/'PowerProposal.kicad_sym').write_text(dump(slib)+'\n')
    (p/'sym-lib-table').write_text('(sym_lib_table (version 7) (lib (name "AgentDock") (type "KiCad") (uri "${KIPRJMOD}/AgentDock.kicad_sym") (options "") (descr "Baseline")) (lib (name "PowerProposal") (type "KiCad") (uri "${KIPRJMOD}/PowerProposal.kicad_sym") (options "") (descr "Datasheet-checked TA proposal symbols")))\n')
    (out/'new-pin-intent.json').write_text(json.dumps(intent,indent=2)+'\n')
    (out/'new-parts.json').write_text(json.dumps([z for z in parts if z['footprint']],indent=2)+'\n')
    print(option,len(parts),'new parts; PA15',pa15['pin'])
