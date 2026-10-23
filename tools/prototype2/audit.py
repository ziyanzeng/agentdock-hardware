"""Read-only independent native pad/interface, baseline and copper audit."""
import json,hashlib,math,sys
from pathlib import Path
from collections import Counter,defaultdict
import pcbnew as k
from sexp import parse,field,fields
ROOT=Path(__file__).resolve().parents[2];P=ROOT/'pcb/prototype2'
sys.path.insert(0,str(ROOT/'tools'))
from repository_paths import historical
def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def mm(p):return [k.ToMM(p.x),k.ToMM(p.y)]
boards={n:k.LoadBoard(str(P/n/(n+'.kicad_pcb'))) for n in ['mainboard','voice-a','voice-c','mic-a']}
pads={n:{f.GetReference():{p.GetNumber():p.GetNetname().lstrip('/') for p in f.Pads()} for f in b.GetFootprints()} for n,b in boards.items()}
checks=[]
def equal(name,actual,expected):
 checks.append(dict(name=name,passed=actual==expected,actual=actual,expected=expected))
def subset(name,b,ref,expect):equal(name,{pin:pads[b][ref].get(pin) for pin in expect},expect)
equal('STM32 LQFP64 physical pad map',pads['mainboard']['U1'],read(P/'mainboard/mcu-pin-intent.json'))
interface=read(P/'interface.json')
subset('Main 30-way connector', 'mainboard','J13',interface['ffc30'])
for n in ['voice-a','voice-c']:
 e=dict(interface['ffc30']);e['14']='GND';e['24']=None
 for pin in (['2'] if n=='voice-a' else ['4','6','8']):e[pin]=None
 # KiCad names explicit unconnected pins; they must not join an active interface net.
 a={pin:None if pads[n]['J1'][pin].startswith('unconnected-') else pads[n]['J1'][pin] for pin in e};equal(n+' 30-way mapped/unused pins',a,e)
 subset(n+' expander address/reset/interrupt',n,'U1',{'1':'IO_INT_N','2':'GND','3':'NRST','12':'GND','21':'GND','22':'I2C3_SCL','23':'I2C3_SDA','24':'3V3_LOGIC'})
 subset(n+' independent audio regulator',n,'U3',{'1':'5V_PROTECTED','2':'GND','3':'VOICE_EN','5':'3V3_VOICE'})
 for ix in range(1,4):subset(n+' Hall '+str(ix),n,'J'+str(ix+1),{'1':'3V3_LOGIC','2':'GND','3':f'HALL{ix}_RAW'})
 for f in boards[n].GetFootprints():
  nn={p.GetNetname().lstrip('/') for p in f.Pads()}
  checks.append(dict(name=n+':'+f.GetReference()+' no direct connection between regulator outputs',passed=not {'3V3_LOGIC','3V3_VOICE'}.issubset(nn)))
subset('A 10-way carrier connector','voice-a','J9',interface['ffc10'])
# DATA at the carrier connector is after a source-series resistor.
subset('Carrier connector power and clocks','mic-a','J1',interface['ffc10'])
for n,ref in [('mainboard','R51'),('voice-c','R41')]:
 vals={f.GetReference():f.GetValue() for f in boards[n].GetFootprints()};equal(n+' '+ref+' ADC isolation value',vals[ref],'1k 1%' if n=='mainboard' else '100 1%')
for n in ['voice-a','voice-c']:
 subset(n+' Schmitt channels and unused input bias',n,'U2',{'1':'KEY1_RC','2':'SEL1','3':'KEY2_RC','4':'SEL2','5':'KEY3_RC','6':'SEL3','7':'GND','8':'REC_KEY','9':'KEY4_RC','11':'GND','13':'GND','14':'3V3_LOGIC'})
 for i in range(1,4):
  subset(n+' external slot contact '+str(i),n,'J'+str(i+4),{'1':f'KEY{i}_CONTACT','2':'GND'})
  equal(n+' no board-mounted slot switch '+str(i),'SW'+str(i) in pads[n],False)
  equal(n+' external slot header fitted '+str(i),next(f for f in boards[n].GetFootprints() if f.GetReference()=='J'+str(i+4)).IsDNP(),False)
 subset(n+' ID bit 0',n,'R23',{'1':'BOARD_ID0','2':'3V3_LOGIC' if n=='voice-a' else 'GND'})
 subset(n+' ID bit 1',n,'R24',{'1':'BOARD_ID1','2':'GND' if n=='voice-a' else '3V3_LOGIC'})
 subset(n+' Hall ESD 1/2',n,'U4',{'3':'HALL1_RAW','4':'GND','5':'HALL2_RAW'})
 subset(n+' Hall ESD 3',n,'U5',{'3':'HALL3_RAW','4':'GND'})
subset('MAX9814 complete functional pad map','voice-c','U6',{'1':'AGC_CT','2':'3V3_VOICE','3':'AGC_CG','4':'GND','5':'3V3_VOICE','6':'PREAMP_OUT','7':'GND','8':'MIC_IN','9':'GND','10':'3V3_VOICE','11':'GND','12':'AGC_BIAS','13':'MIC_BIAS_2V','14':'AGC_TH','15':'GND'})
subset('TLV9062 unity-gain feedback and supplies','voice-c','U7',{'1':'LP1_OUT','2':'LP1_OUT','3':'LP1_Y','4':'GND','5':'LP2_Y','6':'LP2_OUT','7':'LP2_OUT','8':'3V3_VOICE'})
for r,a,z in [('R37','PREAMP_OUT','LP1_X'),('R38','LP1_X','LP1_Y'),('C17','LP1_X','LP1_OUT'),('C18','LP1_Y','GND'),('R39','LP1_OUT','LP2_X'),('R40','LP2_X','LP2_Y'),('C19','LP2_X','LP2_OUT'),('C20','LP2_Y','GND'),('R41','LP2_OUT','ADC_AUDIO')]:subset('Analog filter '+r,'voice-c',r,{'1':a,'2':z})
subset('Digital microphone functional pad map','mic-a','MIC1',{'1':'GND','2':'GND','3':'3V3_VOICE','4':'GND','5':'I2S_WS','6':'I2S_BCLK','7':'MIC_DATA'})
subset('Microphone DATA damping','mic-a','R1',{'1':'MIC_DATA','2':'I2S_DATA'})
subset('Main LDL1117 input/output/tab','mainboard','U6',{'1':'GND','2':'3V3_LOGIC','3':'5V_PROTECTED'})
subset('Main eFuse input/output/thermal pad','mainboard','U5',{'1':'GND','4':'VBUS_IDEAL','5':'5V_PROTECTED','9':'GND'})
for n,b in boards.items():
 s=parse((P/n/(n+'.kicad_sch')).read_text());root=str(field(s,'uuid')[1])
 paths=[str(path[1]) for x in fields(s,'symbol') for ins in fields(x,'instances') for project in fields(ins,'project') for path in fields(project,'path')]
 equal(n+' schematic instance root paths',sorted(set(paths)),['/'+root])
 equal(n+' copper layer count',b.GetCopperLayerCount(),2 if n=='mic-a' else 4)
 edge_points=[mm(pt) for g in b.GetDrawings() if g.GetLayer()==k.Edge_Cuts for pt in [g.GetStart(),g.GetEnd()]]
 equal(n+' board outline dimensions mm',[round(max(pt[i] for pt in edge_points)-min(pt[i] for pt in edge_points),3) for i in [0,1]],{'mainboard':[60.,100.],'voice-a':[60.,60.],'voice-c':[60.,100.],'mic-a':[15.,20.]}[n])
 if n!='mic-a':
  ident=[g for g in b.GetDrawings() if isinstance(g,k.PCB_TEXT) and g.GetText().startswith('Team 17')]
  equal(n+' version/date marking',[g.GetText() for g in ident],['Team 17\n'+{'mainboard':'v0.2.0','voice-a':'v0.2.1a','voice-c':'v0.2.1b'}[n]+'\n20261022'])
  equal(n+' inherited silk typography',[(mm(g.GetTextSize()),k.ToMM(g.GetTextThickness()),g.IsBold()) for g in ident],[([1.,1.],.25,True)])
 rules=read(P/n/(n+'.kicad_pro'))['board']['design_settings']
 equal(n+' no ignored DRC categories',[key for key,val in rules['rule_severities'].items() if val=='ignore'],[])
 equal(n+' no DRC exclusions',rules.get('drc_exclusions',[]),[])
legacy=k.LoadBoard(str(ROOT/'pcb/agentslot_g431.kicad_pcb'))
def signature(b,net):
 return sorted((isinstance(t,k.PCB_VIA),tuple(mm(t.GetStart())),tuple(mm(t.GetEnd())),t.GetLayer(),t.GetWidth(k.F_Cu) if isinstance(t,k.PCB_VIA) else t.GetWidth()) for t in b.GetTracks() if t.GetNetname()==net)
for net in ['/USB_D_P','/USB_D_N']:equal(net+' copper unchanged from frozen LDO baseline',signature(boards['mainboard'],net),signature(legacy,net))
base=read(P/'baseline.json');diff=[q for q,h in base['files'].items() if not historical(ROOT,q).exists() or sha(historical(ROOT,q))!=h]
equal('Frozen Prototype 1 file hashes',diff,[])
copper={}
for n,b in boards.items():
 tracks=[];bridges=[];counts=Counter();vias=Counter()
 for t in b.GetTracks():
  if isinstance(t,k.PCB_VIA):vias[str(k.ToMM(t.GetWidth(k.F_Cu)))+'/'+str(k.ToMM(t.GetDrill()))]+=1;continue
  row=dict(uuid=t.m_Uuid.AsString(),net=t.GetNetname(),layer=b.GetLayerName(t.GetLayer()),width_mm=k.ToMM(t.GetWidth()),start_mm=mm(t.GetStart()),end_mm=mm(t.GetEnd()),length_mm=k.ToMM(t.GetLength()))
  tracks.append(row);counts[str(row['width_mm'])]+=1
  if n=='mainboard' and t.GetLayer()==k.In1_Cu and t.GetNetname()!='/GND':bridges.append(row)
 zones=[dict(net=z.GetNetname(),layer=b.GetLayerName(z.GetLayer()),filled_outlines=z.GetFilledPolysList(z.GetLayer()).OutlineCount()) for z in b.Zones()]
 exceptions=[]
 for t in tracks:
  required=1.0 if t['net'] in ['/VBUS_RAW','/VBUS_IDEAL','/5V_PROTECTED','/5V_MOTOR'] else .5 if t['net'] in ['/3V3_LOGIC','/3V3_VOICE','/3V3_NFC_RESERVED'] else .25
  if t['net']=='/GND':required=.2
  if t['width_mm']+1e-6<required:
   reason='Bounded fine-pitch MAX9814 escape' if t['width_mm']<.25 else 'Bounded pad escape or low-current sense/indicator branch; wider distribution retained'
   exceptions.append(dict(**t,nominal_width_mm=required,reason=reason))
 equal(n+' bounded narrow trace segments over 2.6 mm',[t['uuid'] for t in exceptions if t['length_mm']>2.6],[])
 equal(n+' minimum trace width violations',[t['uuid'] for t in tracks if t['width_mm']<.1999],[])
 copper[n]=dict(track_width_counts=dict(counts),via_sizes=dict(vias),tracks=tracks,local_reference_layer_bridges=bridges,zones=zones,width_exceptions=exceptions)
report=dict(passed=all(x['passed'] for x in checks),checks=checks,copper=copper,input_sha256={str(p.relative_to(ROOT)):sha(p) for n in boards for p in [P/n/(n+'.kicad_pcb'),P/n/(n+'.kicad_sch')]},physical_validation_performed=False)
out=ROOT/'validation/prototype2/independent-audit.json';out.write_text(json.dumps(report,indent=2)+'\n')
for c in checks:
 if not c['passed']:print('FAIL',c)
print('Independent checks',len(checks),'pass',report['passed']);print({n:z['track_width_counts'] for n,z in copper.items()})
sys.exit(0 if report['passed'] else 1)
