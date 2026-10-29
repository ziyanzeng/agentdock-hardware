"""Explicit, hash-guarded R31 control-interface migration; never a check side effect."""
from pathlib import Path
import copy
import hashlib
import json
from schematic import Sheet, block, library_symbol, e, uid, pins, P2
from sexp import field, fields, dump, Atom as A

ROOT = Path(__file__).resolve().parents[2]
HEADER = 'Connector_PinHeader_2.54mm:PinHeader_1x05_P2.54mm_Vertical'
HEADER_MPN = '61300511121'


def props(inst):
    return {x[1]: x[2] for x in fields(inst, 'property')}


def remove(sheet, ref):
    inst = next(x for x in fields(sheet.root, 'symbol') if props(x)['Reference'] == ref)
    sheet.disconnect(inst)
    sheet.root.remove(inst)
    return inst


def main():
    baseline = json.loads((P2/'source-baseline.json').read_text())
    source = P2/'voice-a/voice-a.kicad_sch'
    assert hashlib.sha256(source.read_bytes()).hexdigest() == baseline['source_files_sha256']['voice-a/voice-a.kicad_sch'], 'Already migrated or edited; inspect native source instead of rerunning'
    assert not (P2/'panel/panel.kicad_sch').exists()
    sheet = Sheet('voice-a', source)
    for ref in ['SW4', 'D1', 'D2', 'D3', 'D4', 'R9', 'R10', 'R11', 'R12']:
        remove(sheet, ref)
    connector = block('PANEL5', [(1,'GND','passive'),(2,'CONTACT','passive'),(3,'5V_LED','passive'),(4,'LED_A_EN','passive'),(5,'LED_B_EN','passive')], [])
    for i in range(1,5):
        ref = 'J'+str(i+4)
        old = remove(sheet, ref)
        x,y,_ = field(old, 'at')[1:]
        net = {'1':'GND','2':f'KEY{i}_CONTACT','3':'5V_PROTECTED','4':f'SLOT{i}_LED' if i<4 else 'POWER_LED_EN','5':'GND' if i<4 else 'REC_LED'}
        added = sheet.add(ref, connector, f'PANEL_{i}_5P', HEADER, net, x,y, HEADER_MPN)
        field(added,'uuid')[1] = field(old,'uuid')[1]
    sheet.passive('R33','1k 1%','3V3_LOGIC','POWER_LED_EN',480.06,199.39,mpn='RC0805FR-071KL')
    for txt in fields(sheet.root,'text'):
        if 'AgentDock Prototype' in txt[1]: txt[1] = 'AgentDock R31 / Voice A / four remote latched controls + five external white LEDs'
        if 'J8 optional' in txt[1]: txt[1] = '0x74: A0=A1=GND. Digital A board ID unchanged.\nFour RC -> Schmitt inputs; require >=20 ms stable in firmware.\nJ5-J8 fitted; remote TL2201EEYA switches only.\nPRESENT_N, FFC pin assignments and audio power are unchanged.'
        if txt[1].startswith('SLOT INPUTS:'): txt[1] = 'J5-J8: 1 GND / 2 CONTACT / 3 protected 5V / 4 LED A enable / 5 LED B enable.\nSlot panels: channel A fitted, channel B DNP and enable grounded. Master: A power, B actual capture.\nSwitch latched -> CONTACT grounded -> Schmitt output HIGH. Never auto-start recording on boot.'
    sheet.note('R31 CONTROL CHANGE ONLY: FFC locations, directions and pin assignments unchanged.\nWrite LED output registers LOW before configuring TCA9539 output directions.\nRecording indication follows actual acquisition; switch position alone is not recording status.',310,391,1.2)
    sheet.save()

    p = P2/'panel';p.mkdir()
    panel = Sheet('panel')
    field(panel.root,'paper')[1] = 'A4'
    panel.add('J1',connector,'PANEL_5P',HEADER,{'1':'GND','2':'KEY_CONTACT','3':'5V_LED','4':'LED_A_EN','5':'LED_B_EN'},40.64,50.8,HEADER_MPN)
    switch = block('TL2201_LATCH',[(1,'NC_A','passive'),(2,'COM_A','passive'),(3,'NO_A_LATCHED','passive')],[(4,'NC_B','passive'),(5,'COM_B','passive'),(6,'NO_B_LATCHED','passive')])
    panel.add('SW1',switch,'TL2201EEYA','Prototype2:TL2201EEYA',{'1':None,'2':'KEY_CONTACT','3':'GND','4':None,'5':None,'6':None},40.64,104.14,'TL2201EEYA')
    for i,x in [(1,130.81),(2,227.33)]:
        ch = 'A' if i==1 else 'B'
        panel.passive('R'+str(i),'3.3k 1%','5V_LED',f'LED_{ch}_A',x,40.64,mpn='RC0805FR-073K3L')
        panel.add('D'+str(i),library_symbol('Device','LED'),'WHITE SMLMN2WB1CW1','LED_SMD:LED_0805_2012Metric',{'1':f'LED_{ch}_K','2':f'LED_{ch}_A'},x,59.69,'SMLMN2WB1CW1')
        panel.add('Q'+str(i),library_symbol('Transistor_FET','AO3400A'),'AO3400A','Package_TO_SOT_SMD:SOT-23',{'1':f'GATE_{ch}','2':'GND','3':f'LED_{ch}_K'},x,88.9,'AO3400A')
        panel.passive('R'+str(i+2),'1k 1%',f'LED_{ch}_EN',f'GATE_{ch}',x-20.32,109.22,mpn='RC0805FR-071KL')
        panel.passive('R'+str(i+4),'100k 1%',f'GATE_{ch}','GND',x,130.81,mpn='RC0805FR-07100KL')
    for ref,x in [('H1',40.64),('H2',66.04)]:
        panel.add(ref,library_symbol('Mechanical','MountingHole'),'M2.5 NPTH','MountingHole:MountingHole_2.7mm_M2.5',{},x,147.32)
    for i,net in enumerate(['GND','5V_LED']):
        panel.add('#FLG0'+str(i+1),library_symbol('power','PWR_FLAG'),'PWR_FLAG','',{'1':net},20.32+i*20.32,172.72)
    panel.note('AgentDock R31 reusable panel / 30 x 30 mm / 2 layers / 1.6 mm FR-4\nFOUR PCBs: three slot panels fit channel A only; master fits A + B.\nSlot DNP: D2 Q2 R2 R4 R6. Same bare PCB and connector for all four.\nTL2201: latch closes COM 2 to NO 3; second pole unused.\nLED supply is protected 5V; 3.3V signals drive MOSFET gates only.',72.39,174,1.05)
    panel.save()
    project = json.loads((P2/'mic-a/mic-a.kicad_pro').read_text())
    project['meta']['filename']='panel.kicad_pro'
    project['board']['design_settings']['drc_exclusions']=[]
    (p/'panel.kicad_pro').write_text(json.dumps(project,indent=2)+'\n')
    for f in ['fp-lib-table','sym-lib-table']:
        (p/f).write_bytes((P2/'voice-a'/f).read_bytes())
    lib = P2/'libraries/Prototype2.kicad_sym'
    data = __import__('sexp').parse(lib.read_text())
    for symbol in [connector,switch]:
        symbol = copy.deepcopy(symbol); symbol[1]=symbol[1].split(':')[1];data.append(symbol)
    lib.write_text(dump(data)+'\n')
    fp = P2/'libraries/Prototype2.pretty/TL2201EEYA.kicad_mod'
    fp.write_text(fp.read_text().replace('drawing P021509','drawing P010354 Rev H'))
    print('Migrated only Voice A controls; created panel schematic. FFC circuits untouched.')


if __name__=='__main__':
    main()
