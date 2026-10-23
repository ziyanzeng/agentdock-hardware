#!/usr/bin/env python3
"""Build a separate, electrically identical review view; never overwrite the design.

Coordinates are in 50 mil grid units. The original instances and embedded library
symbols are retained; only the review copy's drawing geometry is reconstructed.
"""
from pathlib import Path
import copy, math, uuid, json, hashlib, argparse, xml.etree.ElementTree as ET
from sexp import Atom as A, parse, dump, field, fields
ROOT=Path(__file__).resolve().parents[1]
PCB=ROOT/'option-b-ldo/pcb'
SRC=PCB/'agentslot_g431.kicad_sch'
DST=PCB/'agentslot_g431_readability_improvement.kicad_sch'
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--replace-review-copy',action='store_true',help='Replace only the generated readability view after closing its editor')
args=parser.parse_args()
if DST.exists() and not args.replace_review_copy:
 parser.error('Review copy exists; use --replace-review-copy only to discard edits to the generated review view.')
if (PCB/('~'+DST.name+'.lck')).exists():
 parser.error('Close the readability schematic editor before rebuilding its file.')
if hashlib.sha256(SRC.read_bytes()).hexdigest()!='8a090437f30b04cb78e15c1e239bb36423e103b8789478480f15e80b494c874a':
 parser.error('The source schematic changed. Reconcile the module layout and re-export its netlist before updating this snapshot builder.')
NET=ROOT/'option-b-ldo/review/readability_improvement/source.net'
src=parse(SRC.read_text()); s=copy.deepcopy(src)
libs={x[1]:x for x in fields(field(s,'lib_symbols'),'symbol')}
refs={}
for sym in fields(s,'symbol'):
 ref=next(p[2] for p in fields(sym,'property') if p[1]=='Reference')
 refs[(ref,field(sym,'unit')[1])]=sym
nets={}
for net in ET.parse(NET).findall('.//nets/net'):
 for n in net.findall('node'): nets[(n.get('ref'),n.get('pin'))]=net.get('name').removeprefix('/')
for ref,net in [('#FLG1','VBUS_RAW'),('#FLG2','GND'),('#FLG4','VBUS_IDEAL')]:nets[(ref,'1')]=net
s=[x for x in s if not isinstance(x,list) or x[0] not in ('symbol','wire','label','global_label','junction','no_connect','text','rectangle','polyline')]
field(s,'paper')[1]='A2'
field(s,'title_block')[:]=parse('(title_block (title "AgentDock LDO | readability improvement | REVIEW COPY") (date "2026-09-29") (rev "B-view-2") (company "ECE445 / Project 17"))')
# Use the native KiCad ground symbol, matching the assignment convention.
powerlib=parse(Path('/Applications/KiCad/KiCad.app/Contents/SharedSupport/symbols/power.kicad_sym').read_text())
gndlib=copy.deepcopy(next(x for x in fields(powerlib,'symbol') if x[1]=='GND'))
gndlib[1]='power:GND';field(s,'lib_symbols').append(gndlib)
placed={}; used=set(); wires=[]; labels=[]; grounds=[]; off=(0,0)
def uid():return [A('uuid'),str(uuid.uuid4())]
def mm(n):return round(n*1.27,6)
def pt(p):return (round(p[0]+off[0],6),round(p[1]+off[1],6))
def effects(size=1,justify='left'):
 return [A('effects'),[A('font'),[A('size'),mm(size),mm(size)]],[A('justify'),A(justify)]]
def text(t,x,y,size=1):
 x,y=pt((x,y));s.append([A('text'),t,[A('at'),mm(x),mm(y),0],effects(size),uid()])
def box(x,y,w,h,title,note=''):
 global off
 off=(x,y)
 s.append([A('rectangle'),[A('start'),mm(x),mm(y)],[A('end'),mm(x+w),mm(y+h)],[A('stroke'),[A('width'),.254],[A('type'),A('default')]],[A('fill'),[A('type'),A('none')]],uid()])
 text(title,3,5,1.2)
 if note:text(note,4,h-5,.9)
def place(ref,x,y,a=0,u=1):
 sym=refs[(ref,u)];x,y=pt((x,y));field(sym,'at')[1:]=[mm(x),mm(y),a]
 if field(sym,'mirror'):sym.remove(field(sym,'mirror'))
 for p in fields(sym,'property'):
  field(p,'at')[1:]=[mm(x+3),mm(y-1.5 if p[1]=='Reference' else y+1.5),0]
  if p[1] in ('Reference','Value'):
   e=field(p,'effects');e[:]=effects(.82 if p[1]=='Reference' else .72)
  else:
   if not field(p,'hide'):p.append([A('hide'),A('yes')])
 if (ref.startswith('R') and a==90) or ref.startswith('D'):
  for p in fields(sym,'property'):
   if p[1] in ('Reference','Value'):field(p,'at')[1:]=[mm(x-3),mm(y-5.5 if p[1]=='Reference' else y-3.5),0]
 # IC/connector properties are above the body; values below the reference.
 if ref.startswith(('U','J')):
  for p in fields(sym,'property'):
   if p[1] in ('Reference','Value'):field(p,'at')[1:]=[mm(x-8),mm(y-12 if p[1]=='Reference' else y-10),0]
 if ref=='U1':
  for p in fields(sym,'property'):
   if p[1] in ('Reference','Value'):field(p,'at')[1:]=[mm(x-10),mm(y-43 if p[1]=='Reference' else y-40.5),0]
 # KiCad stores field rotation relative to the rotated symbol for quarter-turns.
 for p in fields(sym,'property'):
  if p[1] in ('Reference','Value'):field(p,'at')[3]=a%180
 if ref=='U1':
  for p in fields(sym,'property'):
   if p[1] in ('Reference','Value'):field(p,'at')[1:]=[mm(x+17),mm(y+41 if p[1]=='Reference' else y+44),0]
 if ref=='J2':
  for p in fields(sym,'property'):
   if p[1] in ('Reference','Value'):field(p,'at')[1:]=[mm(x-8),mm(y-24 if p[1]=='Reference' else y-21),0]
 if False:
  for p in fields(sym,'property'):
   if p[1] in ('Reference','Value'):field(p,'at')[1:]=[mm(x+5),mm(y+3 if p[1]=='Reference' else y+6),0]
 # Keep fields next to their own body, clear of supply pins and neighboring groups.
 if ref=='U4':
  for p in fields(sym,'property'):
   if p[1]=='Reference':field(p,'at')[1:]=[mm(x+6 if u==5 else x-3),mm(y-3 if u==5 else y-7),0]
   if p[1]=='Value' and u==5:field(p,'at')[1:]=[mm(x+6),mm(y),0]
 if ref=='U14':
  for p in fields(sym,'property'):
   if p[1] in ('Reference','Value'):field(p,'at')[1:]=[mm(x+12),mm(y-2 if p[1]=='Reference' else y+1),0]
 if ref=='Q1':
  for p in fields(sym,'property'):
   if p[1] in ('Reference','Value'):field(p,'at')[1:]=[mm(x+9),mm(y-8 if p[1]=='Reference' else y-6),90]
 if ref in ('J9','J10','J11'):
  for p in fields(sym,'property'):
   if p[1] in ('Reference','Value'):field(p,'at')[1:]=[mm(x+4),mm(y-2 if p[1]=='Reference' else y+1),0]
 if ref=='U13':
  for p in fields(sym,'property'):
   if p[1] in ('Reference','Value'):field(p,'at')[1:]=[mm(x-23),mm(y-26 if p[1]=='Reference' else y-23),0]
 if ref=='U12':
  for p in fields(sym,'property'):
   if p[1] in ('Reference','Value'):field(p,'at')[1:]=[mm(x+8),mm(y-3 if p[1]=='Reference' else y),0]
 if ref in ('R15','R16','R17'):
  for p in fields(sym,'property'):
   if p[1] in ('Reference','Value'):field(field(p,'effects'),'justify')[1]=A('right')
 if ref=='C24':
  for p in fields(sym,'property'):
   if p[1] in ('Reference','Value'):
    field(p,'at')[1:]=[mm(x-3),mm(y-1.5 if p[1]=='Reference' else y+1.5),0]
    field(field(p,'effects'),'justify')[1]=A('right')
 for inst in fields(field(sym,'instances'),'project'):inst[1]=DST.stem
 s.append(sym);pins={}
 lib=libs[field(sym,'lib_id')[1]]
 for sub in fields(lib,'symbol'):
  unit=int(sub[1].rsplit('_',2)[1])
  if unit not in (0,u):continue
  for pin in fields(sub,'pin'):
   px,py,ang=field(pin,'at')[1:];r=math.radians(a)
   p=(round(x+(px*math.cos(r)-py*math.sin(r))/1.27,6),round(y-(px*math.sin(r)+py*math.cos(r))/1.27,6))
   pins[str(field(pin,'number')[1])]=(p,(ang+a)%360)
 placed[(ref,u)]=pins
 return sym
def pin(ref,n,u=1):
 p=placed[(ref,u)][str(n)][0];used.add((ref,u,str(n)));return p
def rawpin(ref,n,u=1):return placed[(ref,u)][str(n)][0]
def netof(ref,n):return nets[(ref,str(n))]
def seg(net,*ps):
 for a,b in zip(ps,ps[1:]):
  a=tuple(round(v,6) for v in a);b=tuple(round(v,6) for v in b)
  if a==b:continue
  assert a[0]==b[0] or a[1]==b[1],(net,a,b)
  wires.append((net,a,b))
def wire(ref,n,*points,u=1):
 seg(netof(ref,n),pin(ref,n,u),*(pt(p) for p in points))
def join(r,n,t,m,*points,u=1,v=1):
 assert netof(r,n)==netof(t,m),(r,n,t,m,netof(r,n),netof(t,m))
 seg(netof(r,n),pin(r,n,u),*(pt(p) for p in points),pin(t,m,v))
def bus(net,points):seg(net,*(pt(p) for p in points))
def ground(p,angle=0):
 # Ground orientation follows short connector stubs. Hide only the repeated
 # text on sideways symbols; the standard ground graphic remains visible.
 ref=f'#PWR{101+len(grounds):03d}';x,y=p
 sym=[A('symbol'),[A('lib_id'),'power:GND'],[A('at'),mm(x),mm(y),angle],
      [A('unit'),1],[A('exclude_from_sim'),A('no')],[A('in_bom'),A('yes')],
      [A('on_board'),A('yes')],[A('dnp'),A('no')],uid()]
 for name,val in [('Reference',ref),('Value','GND'),('Footprint',''),('Datasheet','')]:
  prop=[A('property'),name,val,[A('at'),mm(x),mm(y+3 if name=='Value' else y),0],effects(.7)]
  prop[-1].pop() # centered field
  if name!='Value' or angle:prop.append([A('hide'),A('yes')])
  sym.append(prop)
 sym.append([A('pin'),'1',uid()])
 sym.append([A('instances'),[A('project'),DST.stem,[A('path'),'/'+field(s,'uuid')[1],[A('reference'),ref],[A('unit'),1]]]])
 s.append(sym);grounds.append({'reference':ref,'at':p,'angle':angle});labels.append(('GND',p))
def label(net,x,y,angle=0):
 if net=='GND':ground(pt((x,y)));return
 p=pt((x,y));labels.append((net,p));s.append([A('label'),net,[A('at'),mm(p[0]),mm(p[1]),angle],effects(.85,'right' if angle==180 else 'left'),uid()])
def port(ref,n,length=8,u=1):
 p=pin(ref,n,u);a=placed[(ref,u)][str(n)][1];r=math.radians(a)
 q=(round(p[0]-math.cos(r)*length,6),round(p[1]+math.sin(r)*length,6))
 seg(netof(ref,n),p,q)
 if netof(ref,n)=='GND':ground(q,(a-90)%360);return
 labels.append((netof(ref,n),q))
 s.append([A('label'),netof(ref,n),[A('at'),mm(q[0]),mm(q[1]),0],effects(.85,'right' if a==0 else 'left'),uid()])
def powerpair(ref,x,top,bottom):
 wire(ref,1,(x,top));wire(ref,2,(x,bottom))
def nc(ref,n,u=1):
 p=pin(ref,n,u);s.append([A('no_connect'),[A('at'),mm(p[0]),mm(p[1])],uid()])

# Compact islands stay inside their functional module. Only short local paths
# are wired; named ports replace connections that would wrap around a group.
def localpin(r,n,u=1):
 p=rawpin(r,n,u);return (p[0]-off[0],p[1]-off[1])
def short(r,n,length=2,u=1):port(r,n,length,u)
def pair_group(items,x,y,pitch=16):
 for i,r in enumerate(items):
  xx=x+i*pitch;place(r,xx,y);wire(r,1,(xx,y-5));wire(r,2,(xx,y+5))
 bus(netof(items[0],1),[(x,y-5),(x+(len(items)-1)*pitch,y-5)])
 bus(netof(items[0],2),[(x,y+5),(x+(len(items)-1)*pitch,y+5)])
 label(netof(items[0],1),x,y-5);label(netof(items[0],2),x,y+5)
def esd(r,x,y):
 place(r,x,y);short(r,3);short(r,5) if not netof(r,5).startswith('unconnected') else nc(r,5)
 short(r,4);nc(r,1);nc(r,2)

box(8,18,82,76,'01  USB-C / ESD')
place('J2',22,39)
for n in ['A4','A9','B4','B9']:wire('J2',n,(38,27))
label('VBUS_RAW',38,27);place('TP1',38,23);wire('TP1',1,(38,27))
for n in ['A1','A12','B1','B12']:wire('J2',n,(22,59))
wire('J2','SH',(16,59));bus('GND',[(16,59),(28,59)]);label('GND',28,59)
place('TP2',28,55);wire('TP2',1,(28,59))
for a,b,x in [('A7','B7',38),('A6','B6',42)]:
 pa=localpin('J2',a);pb=localpin('J2',b);wire('J2',a,(x,pa[1]),(x,pb[1]));wire('J2',b,(x,pb[1]));label(netof('J2',a),x,pb[1])
for n in ['A5','B5']:short('J2',n,2)
for n in ['A8','B8']:nc('J2',n)
esd('U9',66,29);esd('U10',66,61)
text('CC -> MCU UCPD',5,71,.8)

box(94,18,94,76,'02  TVS / REVERSE CURRENT')
place('U14',51,53);place('Q1',51,34,90);join('Q1',1,'U14',5)
short('Q1',2);short('Q1',3);short('U14',6);short('U14',4)
place('C31',23,57);wire('U14',1,(34,55),(34,54),(23,54));short('C31',2)
wire('U14',3,(38,57),(38,65));label('VBUS_RAW',38,65);short('U14',2)
place('C17',13,23);place('D5',33,23,270);place('C32',79,23)
for r in ['C17','D5','C32']:short(r,1);short(r,2)
place('#FLG1',13,18);pin('#FLG1',1);place('#FLG2',13,28);pin('#FLG2',1);place('#FLG4',79,18);pin('#FLG4',1)
text('C31 -> RAW (ANODE); Q1 S=RAW / D=IDEAL.',4,71,.8)

box(192,18,116,76,'03  eFUSE / LIMITS / FAULT')
place('U5',70,33)
for rt,rb,x,net in [('R35','R36',15,'INPUT_UVLO'),('R37','R38',37,'INPUT_OVLO')]:
 place(rt,x,26);place(rb,x,38);join(rt,2,rb,1);label(net,x,32);short(rt,1);short(rb,2)
for n in [3,4,8,6]:short('U5',n)
place('C16',56,54);wire('U5',2,(56,39),(56,51));short('C16',2)
place('R39',87,54);wire('U5',7,(87,39),(87,51));short('R39',2)
place('C18',102,34);wire('U5',5,(102,27),(102,31));short('C18',2);label('5V_PROTECTED',102,27)
for n in [1,9]:wire('U5',n,(70,45))
label('GND',70,45)
place('R40',20,61);short('R40',1);short('R40',2)
text('FAULT pull-up',32,61,.8)

box(312,18,67,76,'04  3.3 V LDO')
place('U6',34,37);place('C19',15,43);place('C21',49,44)
wire('U6',3,(12,36));wire('C19',1,(15,36));label('5V_PROTECTED',12,36)
wire('U6',2,(59,37));wire('C21',1,(49,37));label('3V3_LOGIC',52,37)
short('U6',1);short('C19',2);short('C21',2);label('GND',34,54)
place('TP3',54,32);wire('TP3',1,(54,37));place('TP4',34,50);wire('TP4',1,(34,54))
text('Tab = VOUT. Thermal review open.',4,68,.8)

box(383,18,77,76,'05  VBUS DETECTION')
place('U13',49,43);place('R45',14,30);place('R46',14,54);place('C30',32,54)
join('R45',2,'R46',1);wire('U13',2,(14,43));wire('C30',1,(32,43));label('VBUS_DIV',20,43)
short('R45',1);short('U13',4);nc('U13',1)
wire('U13',3,(45,62));wire('R46',2,(14,62));wire('C30',2,(32,62));bus('GND',[(14,62),(45,62)]);label('GND',45,62)
place('C29',60,26);wire('U13',5,(45,20),(60,20),(60,23));label('3V3_LOGIC',45,20);short('C29',2)
text('Divider -> Schmitt input',4,71,.8)

box(8,98,182,108,'06  MCU / LOCAL DECOUPLING')
place('U1',42,61)
for n in [1,16,32,48,64,29]:
 p=localpin('U1',n);wire('U1',n,(p[0],19))
bus('3V3_LOGIC',[(38,19),(48,19)]);label('3V3_LOGIC',40,19)
for n in [15,31,47,63]:wire('U1',n,(42,102))
wire('U1',27,(44,102));bus('GND',[(42,102),(44,102)]);label('GND',42,102)
for n in placed[('U1',1)]:
 if ('U1',1,n) in used:continue
 if nets[('U1',n)].startswith('unconnected'):nc('U1',n)
 else:short('U1',n,2)
pair_group(['C1','C2','C3','C4'],100,32,16)
pair_group(['C5'],168,32,16)
text('VDD x4',100,43,.9);text('VBAT',168,43,.9)
pair_group(['C6','C9'],100,61,16);pair_group(['C7','C10'],136,61,16);pair_group(['C8'],168,61,16)
text('VDDA',100,73,.85);text('VREF+',136,73,.85);text('BULK',168,73,.85)
text('VREFBUF disabled.',96,82,.85)
text('Internal clocks retained.',96,91,.85)
text('CC1: PA9/PB6; CC2: PA10/PB4.',96,97,.85)

box(194,98,78,108,'07  RESET / BOOT / SWD')
place('J1',29,28)
for n in range(1,6):short('J1',n,2)
place('R2',58,29);short('R2',1);short('R2',2)
place('R1',22,55);place('C11',22,77);place('SW1',49,69);place('TP6',34,64)
short('R1',1);join('R1',2,'C11',1);wire('SW1',1,(22,69));wire('TP6',1,(34,69));label('NRST',22,69)
wire('C11',2,(22,87));wire('SW1',2,(61,69),(61,87));bus('GND',[(22,87),(61,87)]);label('GND',61,87)
text('Custom 1x5 SWD: follow labels.',4,100,.8)

box(276,98,92,108,'08  MOTOR POWER SWITCH')
place('U7',48,33);place('C23',15,39);place('C25',67,48);place('C24',84,58)
wire('U7',1,(12,31));wire('C23',1,(15,31));label('5V_PROTECTED',12,31);short('C23',2)
wire('U7',6,(84,31));wire('C25',1,(67,31));wire('C24',1,(84,31));label('5V_MOTOR',66,31)
wire('C25',2,(67,66));wire('C24',2,(84,66));bus('GND',[(67,66),(84,66)]);label('GND',84,66)
place('TP5',76,26);wire('TP5',1,(76,31));short('U7',4)
wire('U7',2,(62,35),(62,58));label('GND',62,58)
place('R41',22,70);place('R42',43,70)
wire('U7',3,(28,33),(28,57),(22,57),(22,67));label('MOTOR_EN_RESERVED',22,57)
wire('U7',5,(32,35),(32,61),(43,61),(43,67));label('MOTOR_ILIM',43,61)
wire('R41',2,(22,80));wire('R42',2,(43,80));bus('GND',[(22,80),(43,80)]);label('GND',43,80)
text('Default OFF; qualify USB-C source.',4,100,.8)

box(372,98,88,108,'09  NFC POWER SWITCH')
place('U8',48,33);place('C27',16,39);place('C28',71,49)
wire('U8',1,(12,31));wire('C27',1,(16,31));label('3V3_LOGIC',12,31);short('C27',2)
wire('U8',6,(82,31));wire('C28',1,(71,31));label('3V3_NFC_RESERVED',64,31);short('C28',2)
# QOD resistor and output capacitor are a second compact local circuit.
short('U8',5);place('R44',73,76);short('R44',1);short('R44',2)
wire('U8',2,(64,35),(64,54));label('GND',64,54)
place('R43',21,69);place('C26',45,69)
wire('U8',3,(28,33),(28,55),(21,55),(21,66));label('NFC_EN_RESERVED',21,55)
wire('U8',4,(32,35),(32,59),(45,59),(45,66));label('NFC_CT',45,59)
wire('R43',2,(21,78));wire('C26',2,(45,78));bus('GND',[(21,78),(45,78)]);label('GND',45,78)
text('Default OFF; reader sequencing required.',4,100,.8)

box(8,210,112,105,'10  EXTERNAL MOTOR INTERFACES')
for i in range(3):
 x=4+i*36;j='J'+str(3+i);place(j,x+20,29)
 for n in range(1,7):short(j,n,2)
 for k in range(4):
  r='R'+str(3+i*4+k);y=54+11*k;place(r,x+16,y,90);short(r,1,2);wire(r,2,(x+28,y))
 bus('GND',[(x+28,54),(x+28,92)]);label('GND',x+28,92)
text('IN1..4 / 5V / GND; external driver boards.',4,100,.8)

box(124,210,72,105,'11  LEDs / PANEL')
for i in range(4):
 y=22+17*i;r='R'+str(30+i);d='D'+str(i+1)
 place(r,30,y,90);place(d,47,y,180);short(r,1,2);join(r,2,d,2);short(d,1,2)
place('R34',30,90,90);place('J12',53,90);short('R34',1,2);join('R34',2,'J12',1);short('J12',2,2)
text('0805 LED MPNs TBD.',4,101,.8)

box(200,210,154,97,'13  NFC / CS-GATED MISO')
for i in range(3):
 x=4+i*50;j='J'+str(6+i);rc='R'+str(15+i);rr='R'+str(24+i);rm='R'+str(27+i)
 place(j,x+27,23)
 for n in range(1,9):short(j,n,2)
 place(rr,x+13,38);p=localpin(j,7);wire(j,7,(x+13,p[1]),(x+13,35));short(rr,2)
 place('U4',x+30,54,u=i+1);place(rm,x+13,64);place(rc,x+30,65,180)
 wire('U4',[2,5,9][i],(x+13,54),(x+13,61),u=i+1);label(netof(rm,1),x+13,54);short(rm,2)
 join('U4',[1,4,10][i],rc,2,u=i+1);label(netof(rc,2),x+30,60);short(rc,1)
 short('U4',[3,6,8][i],2,u=i+1)
place('U4',23,84,u=5);place('C15',47,84)
wire('U4',14,(23,72),(47,72),(47,81),u=5);label('3V3_NFC_RESERVED',23,72)
wire('U4',7,(23,91),(47,91),(47,87),u=5);label('GND',23,91)
place('U4',104,83,u=4);short('U4',12,2,u=4);short('U4',13,2,u=4);nc('U4',11,u=4)
text('External NFC modules',116,82,.7)

box(358,210,102,85,'12  REMOTE HALL / HOME')
for i in range(3):
 y=17+17*i;j='J'+str(9+i);r='R'+str(18+i);rs='R'+str(21+i);c='C'+str(12+i)
 place(j,19,y)
 for n in range(1,4):short(j,n,2)
 place(r,50,y-4);place(rs,63,y+4,90);place(c,78,y+10)
 short(r,1);wire(r,2,(50,y+4),(60,y+4));wire(rs,1,(60,y+4));label(netof(r,2),50,y+4)
 join(rs,2,c,1,(78,y+4));label(netof(rs,2),70,y+4);short(c,2)
esd('U11',28,73);esd('U12',72,73)
# Hall explanation stays on the same sheet but outside the compact circuitry.
off=(0,0)
text('HALL: C12-C14 DNP = optional 1nF filter, not fitted. Remote head = DRV5023 + local 100nF + 3-wire harness.',12,319,.8)

# Preserve names for local nets even though their pins now connect with wires.
for net in sorted(set(nets.values())):
 if net.startswith('unconnected') or any(n==net for n,_ in labels):continue
 candidates=[(a,b) for n,a,b in wires if n==net]
 if not candidates:continue
 a,b=max(candidates,key=lambda ab:abs(ab[0][0]-ab[1][0]) if ab[0][1]==ab[1][1] else -1)
 point=a if a[0]<b[0] else b
 label(net,point[0]-off[0],point[1]-off[1])

# A short connection drawn from the opposite component may terminate directly
# on this pin; count that only when its intended net also matches.
for (ref,u),ps in placed.items():
 for n,(p,a) in ps.items():
  if any(net==nets[(ref,n)] and p in (start,end) for net,start,end in wires):used.add((ref,u,n))
# Completeness guard: no instance may silently disappear or become label-only.
assert set(placed)==set(refs),(set(refs)-set(placed))
missing=[]
for (ref,u),pins in placed.items():
 for n in pins:
  if (ref,u,n) not in used:
   # Stacked pins share a physical endpoint and are explicitly marked used.
   if any(rawpin(ref,n,u)==rawpin(ref,m,u) and (ref,u,m) in used for m in pins):used.add((ref,u,n))
   else:missing.append((ref,u,n))
assert not missing,missing
# Split every wire at same-net endpoints. Junctions are explicit for every T.
points={}
for net,a,b in wires:points.setdefault(net,set()).update((a,b))
def on(p,a,b):return (a[0]==b[0]==p[0] and min(a[1],b[1])<=p[1]<=max(a[1],b[1])) or (a[1]==b[1]==p[1] and min(a[0],b[0])<=p[0]<=max(a[0],b[0]))
segments=set()
for net,a,b in wires:
 ps=sorted([p for p in points[net] if on(p,a,b)])
 for p,q in zip(ps,ps[1:]):segments.add((net,p,q))
# Remove open bus tails left beyond the final branch; preserve labelled ports.
anchors={(net,tuple(p)) for net,p in labels}
anchors.update((nets[(r,n)],p[0]) for (r,u),ps in placed.items() for n,p in ps.items())
while True:
 degree={}
 for net,a,b in segments:
  for p in (a,b):degree[(net,p)]=degree.get((net,p),0)+1
 tails={(net,a,b) for net,a,b in segments if any(degree[(net,p)]==1 and (net,p) not in anchors for p in (a,b))}
 if not tails:break
 segments-=tails
ends={}
for net,a,b in sorted(segments):
 for p in [a,b]:ends.setdefault(p,[]).append(net)
 s.append([A('wire'),[A('pts'),[A('xy'),mm(a[0]),mm(a[1])],[A('xy'),mm(b[0]),mm(b[1])]],[A('stroke'),[A('width'),0.2032],[A('type'),A('default')]],uid()])
for p,ns in ends.items():
 if len(ns)>=3 and len(set(ns))==1:s.append([A('junction'),[A('at'),mm(p[0]),mm(p[1])],[A('diameter'),1.016],[A('color'),0,0,0,0],uid()])
# Keep the builder's net intent separate from native KiCad connectivity for diagnostics.
report={'ground_symbols':grounds,'wires':[(n,a,b) for n,a,b in sorted(segments)],'labels':labels,'pins':{f'{r}:{u}:{n}':{'at':p[0],'net':nets[(r,n)]} for (r,u),ps in placed.items() for n,p in ps.items()}}
(ROOT/'option-b-ldo/review/readability_improvement/drawing-intent.json').write_text(json.dumps(report,indent=2)+'\n')
off=(0,0)
text('AgentDock  |  OPTION B - LDO  |  READABILITY IMPROVEMENT v2',12,12,1.3)
text('Assignment-style local groups: short wires within a circuit; labels between groups. Presentation only; original design and PCB unchanged.',12,16,.65)
assert SRC!=DST
DST.write_text('('+str(s[0])+'\n'+'\n'.join(dump(x) for x in s[1:])+'\n)\n')
proj=PCB/'agentslot_g431.kicad_pro';pdst=DST.with_suffix('.kicad_pro')
project=json.loads(proj.read_text())
project['meta']['filename']=pdst.name
project['sheets']=[[field(s,'uuid')[1],DST.stem]]
project['schematic']['top_level_sheets']=[{'filename':DST.name,'name':DST.stem,'uuid':field(s,'uuid')[1]}]
pdst.write_text(json.dumps(project,indent=2)+'\n')
print(DST)
print(f'{len(refs)} symbol instances; {len(segments)} wires; {len(fields(s,"label"))} net labels; {len(grounds)} native ground symbols')
