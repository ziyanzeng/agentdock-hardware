"""Generate board-qualified BOMs from native CAD, preserving historical inventory."""
import json, hashlib
from pathlib import Path
from collections import defaultdict
from sexp import parse, field, fields
ROOT=Path(__file__).resolve().parents[2]
P2=ROOT/'pcb/prototype2';OUT=ROOT/'bom/prototype2'
PROJECTS=['mainboard','voice-a','voice-c','mic-a']
def read(p):return json.loads((ROOT/p).read_text())
def write(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def props(x):return {str(z[1]):str(z[2]) for z in fields(x,'property')}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def generate():
 legacy=read('bom/procurement-v0.1.0.json')['lines']
 old={r:x for x in legacy for r in x.get('assembly_refs',[])}
 catalog={r:x for x in read('bom/catalog.json') for r in x.get('assembly_refs',[])}
 sourcing={x['mpn']:x for x in read('bom/prototype2/procurement.json')}
 allrows=[];inputs={}
 for name in PROJECTS:
  sch=P2/name/(name+'.kicad_sch');pcb=P2/name/(name+'.kicad_pcb')
  s=parse(sch.read_text());b=parse(pcb.read_text());footprints={props(f)['Reference']:f for f in fields(b,'footprint')}
  rows=[];seen=set()
  for x in fields(s,'symbol'):
   pp=props(x);ref=pp.get('Reference','')
   if ref in seen or ref.startswith('#'):continue
   seen.add(ref)
   if str(field(x,'on_board')[1])!='yes':continue
   assert ref in footprints,(name,ref,'missing footprint')
   fp=footprints[ref];p=props(fp);assert p['Value']==pp['Value'],(name,ref,'value mismatch')
   footprint=pp.get('Footprint','');assert str(fp[1])==footprint,(name,ref,'footprint mismatch')
   excluded=ref.startswith(('TP','H'));dnp=field(x,'dnp')[1]=='yes'
   assert bool(field(fp,'attr') and any(str(z)=='dnp' for z in field(fp,'attr')))==dnp,(name,ref,'DNP mismatch')
   hist=old.get('main:'+ref,{}) if name=='mainboard' else {};cat=catalog.get('main:'+ref,{}) if name=='mainboard' else {}
   mpn=pp.get('MPN') or hist.get('mpn') or cat.get('mpn') or ('C0805C102J5GACTU' if name=='mainboard' and ref in ['C12','C13','C14'] else '')
   assert mpn or excluded,(name,ref,'missing exact MPN')
   src=sourcing.get(mpn,hist)
   row=dict(component_id=f'p2:{name}:{ref}',board=name,ref=ref,value=pp['Value'],mpn=mpn,footprint=footprint,assembly='excluded' if excluded else 'DNP' if dnp else 'fitted',quantity=0 if excluded or dnp else 1,
    procurement_status='not_ordered_for_prototype2' if not excluded else 'PCB_feature',school_availability='unconfirmed; TA form required, nothing collected',source_url=src.get('url',cat.get('source')),source_checked=src.get('checked'),
    historical_prototype1_status=hist.get('procurement_status',cat.get('procurement_status')) or None,historical_ordered=hist.get('ordered_quantity',cat.get('ordered_quantity')),historical_received=hist.get('received_quantity',cat.get('received_quantity')),
    inventory_credit=0,inventory_note='No unallocated physical stock count: do not subtract Prototype 1 orders from this kit.',
    symbol=str(field(x,'lib_id')[1]),schematic_uuid=str(field(x,'uuid')[1]))
   rows.append(row)
  rows.sort(key=lambda z:(z['ref'].rstrip('0123456789'),int(''.join(c for c in z['ref'] if c.isdigit()) or 0)))
  inputs[str(sch.relative_to(ROOT))]=sha(sch);inputs[str(pcb.relative_to(ROOT))]=sha(pcb)
  write(OUT/(name+'.json'),rows);allrows+=rows
  for zh in [False,True]:
   title=f'{name} BOM';lines=['# '+title,'','[English]('+name+'.md) · [中文]('+name+'.zh-CN.md)', '',
    '由原生 CAD 生成。数量为本板拟装数量；DNP 与测试点/安装孔不计采购。旧采购记录不代表本轮可用库存。' if zh else 'Generated from native CAD. Quantity is fitted demand; DNP and PCB features are excluded. Historical purchases are not credited as available inventory.', '',
    '| ID | '+('数目 | 装配 | 规格 | 精确 MPN | 封装' if zh else 'Qty | Assembly | Value | Exact MPN | Footprint')+' |','|---|---:|---|---|---|---|']
   for r in rows:
    if r['assembly']=='excluded':continue
    lines.append('| '+' | '.join([r['component_id'],str(r['quantity']),r['assembly'],r['value'],r['mpn'],r['footprint']])+' |')
   (OUT/(name+('.zh-CN' if zh else '')+'.md')).write_text('\n'.join(lines)+'\n')
 groups=defaultdict(list)
 for r in allrows:
  if r['assembly']=='fitted':groups[r['mpn']].append(r)
 kit=[]
 for mpn,rr in sorted(groups.items()):
  src=sourcing.get(mpn,{})
  if not src:src=next((x for x in legacy if x['mpn']==mpn),{})
  kit.append(dict(mpn=mpn,quantity=len(rr),component_ids=[r['component_id'] for r in rr],source_url=src.get('url',rr[0]['source_url']),source_checked=src.get('checked'),school_status='not_collected; submit TA form if school route is chosen',inventory_credit=0,quantity_to_secure=len(rr),price_usd=src.get('unit_price_usd'),procurement_status='not_ordered_for_prototype2'))
 external=[('0150200323',1,'Shared 127 mm / 30-way FFC; power-off A/C swap'),('0150200095',1,'30 mm / 10-way FFC for A microphone carrier'),('AOM-5024L-HD-R',1,'C offboard microphone; shielded lead <=100 mm'),('320.08BLK',6,'Optional caps for six TL2201 Y actuators; confirm final enclosure clearance')]
 for mpn,q,note in external:
  src=sourcing[mpn];kit.append(dict(mpn=mpn,quantity=q,component_ids=[],source_url=src['url'],source_checked=src['checked'],inventory_credit=0,quantity_to_secure=q,price_usd=src['unit_price_usd'],procurement_status='not_ordered_for_prototype2',note=note,optional=mpn=='320.08BLK'))
 write(OUT/'validation-kit.json',dict(configuration='1 mainboard + 1 voice-a + 1 voice-c + 1 mic-a; operate A or C, never both',cad_sha256=inputs,parts=kit,reuse=[dict(item='Prototype 1 Hall probe + lead',quantity=3,new_purchase=0),dict(item='Motor + external ULN2003 module',quantity=3,new_purchase=0),dict(item='NFC reader module',quantity=3,new_purchase=0)],notes=['Existing module receipts are user-reported, not newly counted.','External shielded microphone wire, mating sockets and enclosure hardware are assembly supplies; choose wire length after enclosure positioning.','Procurement quantities are gross demand. Review physical spares and Prototype 1 allocation before any order.']))
 print('BOM:',len(allrows),'positions;',sum(x['quantity'] for x in allrows),'fitted PCB components;',len(kit),'kit MPNs')
if __name__=='__main__':generate()
