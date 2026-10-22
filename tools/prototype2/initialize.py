"""Explicit, hash-guarded schematic migration. Never invoked by validation.

Run once from the frozen baseline. Native CAD is authoritative thereafter.
"""
import json,hashlib,copy,xml.etree.ElementTree as ET
from schematic import *
FFC30=['GND','ADC_AUDIO','GND','I2S_DATA','GND','I2S_BCLK','GND','I2S_WS','GND','I2C3_SCL','I2C3_SDA','GND','IO_INT_N','PRESENT_N','NRST','GND','HALL1_RAW','HALL2_RAW','HALL3_RAW','GND','VOICE_EN','REC_LED','GND','SPARE_PC13','GND','3V3_LOGIC','3V3_LOGIC','GND','5V_PROTECTED','5V_PROTECTED']
FFC10=['GND','3V3_VOICE','GND','I2S_WS','GND','I2S_BCLK','GND','I2S_DATA','GND','GND']
def ffc(s,ref,n,nets,x,y):
    sym=block('FH12_'+str(n),[(str(i),str(i),'passive') for i in range(1,n//2+1)],[(str(i),str(i),'passive') for i in range(n//2+1,n+1)])
    s.add(ref,sym,'FH12-'+str(n)+'S-0.5SH(55)',f'Connector_FFC-FPC:Hirose_FH12-{n}S-0.5SH_1x{n}-1MP_P0.50mm_Horizontal',nets,x,y,mpn=f'FH12-{n}S-0.5SH(55)')
def powerflags(s,rails,x,y):
    for i,n in enumerate(rails):s.add('#FLG0'+str(i+1),library_symbol('power','PWR_FLAG'),'PWR_FLAG','',{'1':n},x+i*40,y)
def rp(s,ref,value,a,b,x,y,dnp=False):
    mp={'33':'RC0805FR-0733RL','100':'RC0805FR-07100RL','1k':'RC0805FR-071KL','4.7k':'RC0805FR-074K7L','10k':'RC0805FR-0710KL','100k':'RC0805FR-07100KL','150k':'RC0805FR-07150KL','6.49k':'RC0805FR-076K49L','9.09k':'RC0805FR-079K09L','2.2k':'RC0805FR-072K2L','0':'RC0805JR-070RL'}
    return s.passive(ref,value+' 1%' if value!='0' else '0R',a,b,x,y,mpn=mp[value],dnp=dnp)
def cp(s,ref,value,a,b,x,y,dnp=False):
    mp={'100nF':'C0805C104K5RAC7210','1uF':'GRM219R71E105KA88D','2.2uF':'GRM21BR71C225KA12L','470nF':'GRM21BR71H474KA88L','1nF':'C0805C102J5GACTU','3.3nF':'C0805C332J5GACTU','3.9nF':'C0805C392J5GACTU','6.8nF':'C0805C682J5GACTU'}
    return s.passive(ref,value+(' 50V C0G 5%' if value.endswith('nF') and value not in ['100nF','470nF'] else ' X7R'),a,b,x,y,kind='C',mpn=mp[value],dnp=dnp)
def header(s,ref,n,nets,x,y,dnp=False):
    s.add(ref,library_symbol('Connector_Generic',f'Conn_01x{n:02}'),f'REMOTE_{n}P',f'Connector_PinHeader_2.54mm:PinHeader_1x{n:02}_P2.54mm_Vertical',nets,x,y,mpn=f'61300{n}11121',dnp=dnp)
def tp(s,ref,net,x,y):s.add(ref,library_symbol('Connector','TestPoint'),net,'TestPoint:TestPoint_Pad_D1.0mm',{'1':net},x,y)
def finish(s):
    for i in range(1,5):
        s.add('H'+str(i),library_symbol('Mechanical','MountingHole'),'M2.5 NPTH','MountingHole:MountingHole_2.7mm_M2.5',{},360+i*25,390)
    folder=s.save();(folder/'initial-parts.json').write_text(json.dumps(s.parts,indent=2)+'\n')
    return s

def mainboard():
    s=Sheet('mainboard',P2/'mainboard/mainboard.kicad_sch')
    removed={'J9','J10','J11','U11','U12','R18','R19','R20','SW1','D3','D4','J12','R32','R33','R34'}
    instances={next(p[2] for p in fields(z,'property') if p[1]=='Reference'):z for z in fields(s.root,'symbol')}
    for ref in removed:
        z=instances[ref];s.disconnect(z);s.root.remove(z)
    tree=ET.parse(ROOT/'.local/prototype2/baseline.xml'); u1={}
    for n in tree.findall('.//nets/net'):
        for p in n.findall('node'):
            if p.get('ref')=='U1':u1[p.get('pin')]=None if n.get('name').startswith('unconnected-') else n.get('name').lstrip('/')
    u1.update({'5':'I2S_WS_MCU','6':'I2S_BCLK_MCU','37':'I2S_DATA','4':'NFC3_IRQ_N','18':'ADC_AUDIO_MCU','42':'I2C3_SCL','53':'I2C3_SDA','55':'M3_IN4','56':'IO_INT_N','54':'VOICE_EN','3':'PRESENT_N','17':'REC_LED','2':'SPARE_PC13'})
    z=instances['U1'];s.disconnect(z)
    sym=next(q for q in fields(s.libs,'symbol') if q[1]==field(z,'lib_id')[1])
    for num,x,y,a,pname in pins(sym,z):s.connect('U1',num,x,y,a,u1[num])
    ffc(s,'J13',30,{str(i+1):n for i,n in enumerate(FFC30)},760,160)
    for ref,v,a,b,x,y in [('R49','33','I2S_WS_MCU','I2S_WS',680,65),('R50','33','I2S_BCLK_MCU','I2S_BCLK',740,65),('R51','1k','ADC_AUDIO','ADC_AUDIO_MCU',680,95),('R52','10k','3V3_LOGIC','IO_INT_N',680,245),('R53','10k','3V3_LOGIC','PRESENT_N',740,245),('R54','100k','VOICE_EN','GND',680,285),('R55','100k','REC_LED','GND',740,285),('R56','4.7k','3V3_LOGIC','I2C3_SCL',680,325),('R57','4.7k','3V3_LOGIC','I2C3_SDA',740,325)]:rp(s,ref,v,a,b,x,y)
    cp(s,'C40','1nF','ADC_AUDIO_MCU','GND',740,95)
    for i in range(3):rp(s,'R'+str(58+i),'100k','HALL'+str(i+1)+'_RESERVED','GND',680+i*55,365)
    s.note('PROTOTYPE 2: 30-pin A/C interface. Power off before swapping.',660,35)
    s.note('PF0/PF1: I2S2 AF5, no HSE. PC11: I2C3 SDA AF8. PD2: M3_IN4.\nPC15: NFC3 IRQ. PB3: expander IRQ (SWD only). PC14: poll PRESENT_N.\nHall connectors, ESD, pull-ups and UI move to daughterboard.\nSignals 0.25 mm; local MCU supply 0.5 mm; power trunks 1 mm.',650,410)
    s.save();(P2/'mainboard/initial-parts.json').write_text(json.dumps(s.parts,indent=2)+'\n')
    (P2/'mainboard/mcu-pin-intent.json').write_text(json.dumps(u1,indent=2)+'\n')
    return s

def common(name):
    s=Sheet(name)
    s.note('AgentDock Prototype 2 / '+name+' / shared controls, Hall and audio power',20,15,1.8)
    nets={str(i+1):n for i,n in enumerate(FFC30)};nets['14']='GND';nets['24']=None
    for pin in ([2] if name=='voice-a' else [4,6,8]):nets[str(pin)]=None
    ffc(s,'J1',30,nets,65,65)
    tca=block('TCA9539PWR',[(24,'VCC','power_in'),(12,'GND','power_in'),(22,'SCL','input'),(23,'SDA','bidirectional'),(1,'INT_N','open_collector'),(3,'RESET_N','input'),(21,'A0','input'),(2,'A1','input')],[(i,'P'+('%02d'%p),'bidirectional') for i,p in [(4,0),(5,1),(6,2),(7,3),(8,4),(9,5),(10,6),(11,7),(13,10),(14,11),(15,12),(16,13),(17,14),(18,15),(19,16),(20,17)]])
    tn={'24':'3V3_LOGIC','12':'GND','22':'I2C3_SCL','23':'I2C3_SDA','1':'IO_INT_N','3':'NRST','21':'GND','2':'GND','4':'SEL1','5':'SEL2','6':'SEL3','7':'REC_KEY','8':'QUAL','9':'HEARTBEAT','10':'VALID','11':'SLOT1_LED','13':'SLOT2_LED','14':'SLOT3_LED','15':'BOARD_ID0','16':'BOARD_ID1'}
    for i in range(17,21):tn[str(i)]='IO_SPARE'+str(i-17)
    s.add('U1',tca,'TCA9539PWR','Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm',tn,170,68,mpn='TCA9539PWR')
    sch=block('SN74LVC14ADT',[(1,'1A','input'),(3,'2A','input'),(5,'3A','input'),(9,'4A','input'),(11,'5A','input'),(13,'6A','input'),(14,'VCC','power_in'),(7,'GND','power_in')],[(2,'1Y','output'),(4,'2Y','output'),(6,'3Y','output'),(8,'4Y','output'),(10,'5Y','output'),(12,'6Y','output')])
    s.add('U2',sch,'SN74LVC14ADT','Package_SO:SOIC-14_3.9x8.7mm_P1.27mm',{'1':'KEY1_RC','3':'KEY2_RC','5':'KEY3_RC','9':'KEY4_RC','11':'GND','13':'GND','14':'3V3_LOGIC','7':'GND','2':'SEL1','4':'SEL2','6':'SEL3','8':'REC_KEY'},320,65,mpn='SN74LVC14ADT')
    for i in range(1,5):
        x=40+(i-1)*125;y=150
        if i<4:
            sw=block('TL2201EEYA',[(1,'NC1','passive'),(2,'COM1','passive'),(3,'NO1_LOCKED','passive')],[(4,'NC2','passive'),(5,'COM2','passive'),(6,'NO2_LOCKED','passive')])
            s.add('SW'+str(i),sw,'TL2201EEYA','Prototype2:TL2201EEYA',{'2':f'KEY{i}_CONTACT','3':'GND'},x+15,y,mpn='TL2201EEYA')
        else:s.add('SW4',library_symbol('Switch','SW_Push'),'RECORD / STOP','Button_Switch_THT:SW_PUSH_6mm_H5mm',{'1':'KEY4_CONTACT','2':'GND'},x+15,y,mpn='TL1105AF100Q')
        rp(s,'R'+str(2*i-1),'10k','3V3_LOGIC',f'KEY{i}_RC',x,185)
        rp(s,'R'+str(2*i),'1k',f'KEY{i}_RC',f'KEY{i}_CONTACT',x+45,185)
        cp(s,'C'+str(i),'1uF',f'KEY{i}_RC','GND',x+75,185)
        header(s,'J'+str(4+i),2,{'1':f'KEY{i}_CONTACT','2':'GND'},x+75,150,True)
    s.add('SW5',library_symbol('Switch','SW_Push'),'RESET','Button_Switch_THT:SW_PUSH_6mm_H5mm',{'1':'NRST','2':'GND'},455,60,mpn='TL1105AF100Q')
    for i,n in enumerate(['SLOT1_LED','SLOT2_LED','SLOT3_LED','REC_LED','QUAL','HEARTBEAT','VALID'],1):
        x=35+(i-1)*75
        rp(s,'R'+str(8+i),'1k',n,f'LED{i}_A',x,240)
        s.add('D'+str(i),library_symbol('Device','LED'),'GREEN','LED_SMD:LED_0805_2012Metric',{'1':'GND','2':f'LED{i}_A'},x,270,mpn='LTST-C170KGKT')
        rp(s,'R'+str(15+i),'100k',n,'GND',x+25,240)
    for i in range(2):rp(s,'R'+str(23+i),'10k','BOARD_ID'+str(i),('3V3_LOGIC' if (i==0)==(name=='voice-a') else 'GND'),40+i*65,315)
    for i in range(4):rp(s,'R'+str(25+i),'100k','IO_SPARE'+str(i),'GND',175+i*65,315)
    for i in range(1,4):
        header(s,'J'+str(1+i),3,{'1':'3V3_LOGIC','2':'GND','3':'HALL'+str(i)+'_RAW'},45+(i-1)*90,360)
        rp(s,'R'+str(28+i),'4.7k','3V3_LOGIC','HALL'+str(i)+'_RAW',80+(i-1)*90,360)
    esd=library_symbol('Power_Protection','TPD2E2U06DRL')
    for i in range(2):s.add('U'+str(4+i),esd,'TPD2E2U06DRLR','Package_TO_SOT_SMD:SOT-553',{'4':'GND','3':'HALL'+str(1+i*2)+'_RAW','5':('HALL2_RAW' if i==0 else None)},330+i*90,350,mpn='TPD2E2U06DRLR')
    ldo=block('TPS7A2433DBVR',[(1,'IN','power_in'),(3,'EN','input'),(2,'GND','power_in')],[(5,'OUT','power_out'),(4,'NC_GND_OK','passive')])
    s.add('U3',ldo,'TPS7A2433DBVR','Package_TO_SOT_SMD:SOT-23-5',{'1':'5V_PROTECTED','3':'VOICE_EN','2':'GND','4':'GND','5':'3V3_VOICE'},65,430,mpn='TPS7A2433DBVR')
    for ref,val,net,x,y in [('C5','100nF','3V3_LOGIC',380,35),('C6','100nF','3V3_LOGIC',220,35),('C7','1uF','3V3_LOGIC',255,35),('C8','1uF','5V_PROTECTED',25,470),('C9','2.2uF','3V3_VOICE',85,470),('C10','100nF','3V3_VOICE',125,470)]:cp(s,ref,val,net,'GND',x,y)
    rp(s,'R32','100k','VOICE_EN','GND',175,430)
    powerflags(s,['GND','3V3_LOGIC','5V_PROTECTED'],220,430)
    s.note('0x74: A0=A1=GND. ID (ID1:ID0): A=01, C=10.\n4 x RC -> Schmitt; firmware requires 20 ms stable.\nBoard switches OR DNP remote connectors: fit one only.\nPRESENT_N is grounded at J1. Power off before swapping.\n3V3_VOICE is NOT connected to 3V3_LOGIC.',340,430)
    # A1 page accommodates analog sheet area without cramped component labels.
    field(s.root,'paper')[1]='A1'
    return s

def audio_a(s):
    ffc(s,'J9',10,{str(i+1):n for i,n in enumerate(FFC10)},620,70)
    s.note('A: Digital I2S mic carrier, 30 mm FFC initial length.\nClock source damping on mainboard; data damping on carrier.\n48 kHz nominal, 64 BCLK/frame = 3.072 MHz.\nDisable clocks and drive safe levels before audio power off.',560,130)
    for i,n in enumerate(['3V3_VOICE','GND','I2S_WS','I2S_BCLK','I2S_DATA','I2C3_SCL','I2C3_SDA','HALL1_RAW','HALL2_RAW','HALL3_RAW'],1):tp(s,'TP'+str(i),n,570+((i-1)%3)*65,220+((i-1)//3)*45)

def audio_c(s):
    header(s,'J9',2,{'1':'MIC_BIASED','2':'GND'},590,65)
    mic=library_symbol('Amplifier_Audio','MAX9814')
    nets={'1':'AGC_CT','2':'3V3_VOICE','3':'AGC_CG','4':'GND','5':'3V3_VOICE','6':'PREAMP_OUT','7':'GND','8':'MIC_IN','9':'GND','10':'3V3_VOICE','11':'GND','12':'AGC_BIAS','13':'MIC_BIAS_2V','14':'AGC_TH','15':'GND'}
    s.add('U6',mic,'MAX9814ETD+T','Package_DFN_QFN:TDFN-14-1EP_3x3mm_P0.4mm_EP1.78x2.35mm',nets,700,80,mpn='MAX9814ETD+T')
    rp(s,'R33','2.2k','MIC_BIAS_2V','MIC_BIASED',580,110)
    cp(s,'C11','100nF','MIC_BIASED','MIC_IN',625,110)
    for ref,val,net,x in [('C12','470nF','AGC_CT',575),('C13','2.2uF','AGC_CG',630),('C14','470nF','AGC_BIAS',685),('C15','100nF','3V3_VOICE',740),('C16','1uF','3V3_VOICE',790)]:cp(s,ref,val,net,'GND',x,165)
    rp(s,'R34','150k','MIC_BIAS_2V','AGC_TH',575,215);rp(s,'R35','100k','AGC_TH','GND',630,215)
    rp(s,'R36','0','AGC_TH','MIC_BIAS_2V',690,215,True)
    s.note('GAIN=VDD: 40 dB. A/R=GND: 1:500. CT=470 nF.\nAGC threshold 0.8 V peak. R36 AGC bypass DNP;\nremove R34/R35 before fitting R36. Preserve DC bias.\nElectret AOM-5024L-HD-R: + to J9.1; can to J9.2.\nShielded wire <=100 mm; preamp close to connector.',555,252)
    op=block('TLV9062IDR',[(3,'IN_A+','input'),(2,'IN_A-','input'),(5,'IN_B+','input'),(6,'IN_B-','input'),(8,'V+','power_in'),(4,'V-','power_in')],[(1,'OUT_A','output'),(7,'OUT_B','output')])
    s.add('U7',op,'TLV9062IDR','Package_SO:SOIC-8_3.9x4.9mm_P1.27mm',{'3':'LP1_Y','2':'LP1_OUT','5':'LP2_Y','6':'LP2_OUT','8':'3V3_VOICE','4':'GND','1':'LP1_OUT','7':'LP2_OUT'},650,320,mpn='TLV9062IDR')
    for ref,val,a,b,x,y in [('R37','6.49k','PREAMP_OUT','LP1_X',570,380),('R38','6.49k','LP1_X','LP1_Y',630,380),('R39','9.09k','LP1_OUT','LP2_X',570,445),('R40','9.09k','LP2_X','LP2_Y',630,445),('R41','100','LP2_OUT','ADC_AUDIO',760,445)]:rp(s,ref,val,a,b,x,y)
    for ref,val,a,b,x,y in [('C17','3.9nF','LP1_X','LP1_OUT',690,380),('C18','3.3nF','LP1_Y','GND',755,380),('C19','6.8nF','LP2_X','LP2_OUT',690,445),('C20','1nF','LP2_Y','GND',805,445),('C21','100nF','3V3_VOICE','GND',760,320)]:cp(s,ref,val,a,b,x,y)
    s.note('Unity-gain Sallen-Key x2: feedback C from X to output.\nNominal fc ~6.8 kHz; ~44 dB attenuation at 24 kHz.\nADC: 48 ksps, 12-bit data in 16-bit container.\nNo post-amplifier AC coupling; DC bias preserved.',560,500)
    for i,n in enumerate(['3V3_VOICE','GND','MIC_BIASED','PREAMP_OUT','LP1_OUT','LP2_OUT','ADC_AUDIO','I2C3_SCL','I2C3_SDA','HALL1_RAW','HALL2_RAW','HALL3_RAW'],1):tp(s,'TP'+str(i),n,35+((i-1)%6)*85,505+((i-1)//6)*45)

def micboard():
    s=Sheet('mic-a');field(s.root,'paper')[1]='A4'
    ffc(s,'J1',10,{str(i+1):n for i,n in enumerate(FFC10)},60,55)
    mic=block('DMM_4026_B_I2S_R',[(1,'LR','input'),(2,'CONFIG','input'),(3,'VDD','power_in'),(4,'GND','power_in')],[(5,'WS','input'),(6,'SCK','input'),(7,'SD','output')])
    s.add('MIC1',mic,'DMM-4026-B-I2S-R','Prototype2:DMM-4026-B-I2S-R',{'1':'GND','2':'GND','3':'3V3_VOICE','4':'GND','5':'I2S_WS','6':'I2S_BCLK','7':'MIC_DATA'},170,55,mpn='DMM-4026-B-I2S-R')
    rp(s,'R1','33','MIC_DATA','I2S_DATA',215,95);rp(s,'R2','100k','MIC_DATA','GND',155,95)
    cp(s,'C1','100nF','3V3_VOICE','GND',55,100);cp(s,'C2','1uF','3V3_VOICE','GND',105,100)
    powerflags(s,['GND','3V3_VOICE'],55,150)
    s.note('LEFT channel: LR=GND; CONFIG=GND.\nBottom acoustic port: keep solder, adhesive and copper clear.\n3 x 4 x 1 mm microphone; 0.6 mm PCB acoustic opening.\nWire <=50 mm (selected 30 mm). No hot-plugging.',45,175)
    s.save();(P2/'mic-a/initial-parts.json').write_text(json.dumps(s.parts,indent=2)+'\n');return s

if __name__=='__main__':
    baseline=json.loads((P2/'baseline.json').read_text())
    expected=baseline['files']['pcb/agentslot_g431.kicad_sch']
    assert hashlib.sha256((P2/'mainboard/mainboard.kicad_sch').read_bytes()).hexdigest()==expected,'Refusing to overwrite edited native schematic'
    assert not (P2/'voice-a/voice-a.kicad_sch').exists(),'Migration already applied'
    sheets=[mainboard()]
    for name,fn in [('voice-a',audio_a),('voice-c',audio_c)]:
        s=common(name);fn(s);sheets.append(finish(s))
    sheets.append(micboard())
    libs={}
    for s in sheets:
        for z in fields(s.libs,'symbol'):
            if z[1].startswith('Prototype2:'):
                z=copy.deepcopy(z);z[1]=z[1].split(':')[1];libs[z[1]]=z
    folder=P2/'libraries';folder.mkdir(exist_ok=True)
    (folder/'Prototype2.kicad_sym').write_text(dump(e('kicad_symbol_lib',e('version',20241209),e('generator',A('kicad_symbol_editor')),*libs.values()))+'\n')
    for s in sheets:
        path=P2/s.name
        st=path/'sym-lib-table';ft=path/'fp-lib-table'
        for file,typ,uri in [(st,'KiCad','${KIPRJMOD}/../libraries/Prototype2.kicad_sym'),(ft,'KiCad','${KIPRJMOD}/../libraries/Prototype2.pretty')]:
            tree=parse(file.read_text()) if file.exists() else e('sym_lib_table' if file==st else 'fp_lib_table',e('version',7))
            tree.append(e('lib',e('name','Prototype2'),e('type',typ),e('uri',uri),e('options',''),e('descr','Datasheet-reviewed Prototype 2 symbols and footprints')))
            file.write_text(dump(tree)+'\n')
        if s.name!='mainboard':
            pro=json.loads((P2/'mainboard/mainboard.kicad_pro').read_text())
            pro['meta']['filename']=s.name+'.kicad_pro'
            pro['net_settings']['netclass_patterns']=[{'netclass':'Power_1mm','pattern':'/5V_PROTECTED'},{'netclass':'MCU_Supply_0p5mm','pattern':'/3V3*'},{'netclass':'Power_1mm','pattern':'/GND'}]
            (path/(s.name+'.kicad_pro')).write_text(json.dumps(pro,indent=2)+'\n')
    (P2/'interface.json').write_text(json.dumps({'ffc30':{str(i+1):n for i,n in enumerate(FFC30)},'ffc10':{str(i+1):n for i,n in enumerate(FFC10)}},indent=2)+'\n')
    print('Created four native schematics. Native ERC and independent pin review pending.')
