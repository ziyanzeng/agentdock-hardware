"""Conservative planning envelopes, not vendor solids or solder/lead models.

Dimensions include explicit margin above the relevant datasheet package outline.
Origin is the centre of the body at PCB surface, not a footprint pad-1 origin.
"""
import cadquery as cq,json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'components/prototype2/models/envelopes';OUT.mkdir(exist_ok=True)
rows=[
 ('FFC30',[19.5,6.0,2.2],'Hirose-FH12.pdf p4; nominal C=19.1, depth5.6, height2; latch-open/finger space additional'),
 ('FFC10',[9.5,6.0,2.2],'Hirose-FH12.pdf p4; nominal C=9.1, depth5.6, height2; latch-open/finger space additional'),
 ('TCA9539_PW24',[8.1,6.7,1.3],'TCA9539PWR.pdf PW24 outline incl leads plus margin'),
 ('SN74LVC14A_D14',[9.0,6.5,1.9],'SN74LVC14ADR.pdf D14 outline incl leads plus margin; DT same package'),
 ('TLV9062_D8',[5.2,6.5,1.9],'TLV9062IDR.pdf D8 outline incl leads plus margin'),
 ('TPS7A24_DBV5',[3.2,3.2,1.6],'TPS7A2433DBVR.pdf DBV outline incl leads plus margin'),
 ('TPD2E2U06_DRL5',[2.0,2.0,.8],'TPD2E2U06DRLR.pdf DRL outline incl leads plus margin'),
 ('MAX9814_TDFN14',[3.2,3.2,.9],'MAX9814-Rev3-mirror.pdf 3x3 TDFN outline plus margin'),
 ('TL1105AF100Q',[8.7,7.0,5.4],'TL1105AF100Q.pdf J100019 B; overall lead/body reach and 5mm actuator plus tolerance margin'),
 ('WR_PHD_2',[5.6,2.9,9.0],'61300211121 official drawing: L5.08 +/-0.35, body2.54, mating6.0; above-board envelope'),
 ('WR_PHD_3',[8.1,2.9,9.0],'WR-PHD-61300311121.pdf: L7.62 +/-0.35, body2.54, mating6.0; above-board envelope'),
 ('R_0805',[2.2,1.5,.8],'YAGEO-RC.pdf 0805 series plus margin'),
 ('C_0805',[2.2,1.5,1.5],'KEMET-X7R/C0G and Murata GRM 2012 series; conservative common body envelope'),
 ('LED_0805',[2.2,1.5,1.3],'Inherited LTST-C170KGKT manufacturer mirror; body envelope with margin'),
 ('AOM_5024',[10.0,10.0,5.5],'AOM-5024L-HD-R.pdf; cylinder represented by bounding box; off-board')]
manifest=[]
for name,xyz,source in rows:
 shape=cq.Workplane('XY').box(*xyz,centered=(True,True,False));p=OUT/(name+'-envelope.step');cq.exporters.export(shape,str(p))
 manifest.append(dict(name=name,reserved_size_mm=xyz,source=source,path=str(p.relative_to(ROOT)),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),model_kind='conservative clearance envelope; not manufacturer STEP',origin='body centre at PCB surface; not pad-1',limitations='No pins, toleranced lead geometry, latch motion, button travel or cable bend. Do not use as a soldering/fabrication drawing.'))
(OUT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');print('Generated',len(manifest),'explicit envelope models')
