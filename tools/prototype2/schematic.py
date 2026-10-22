"""Scoped KiCad construction helpers; native files remain the editing authority.

These helpers are used by explicit migration steps, never by repository checks.
Existing projects are not regenerated as a side effect of validation.
"""
from pathlib import Path
import copy
import math
import uuid
from sexp import Atom as A, parse, dump, field, fields

ROOT = Path(__file__).resolve().parents[2]
LIB = Path('/Applications/KiCad/KiCad.app/Contents/SharedSupport/symbols')
P2 = ROOT / 'pcb/prototype2'

def e(name, *args): return [A(name), *args]
def uid(key): return str(uuid.uuid5(uuid.NAMESPACE_URL, 'agentdock/prototype2/' + key))
def fx(size=1, hide=False):
    return e('effects', e('font', e('size', size, size)), *([e('hide', A('yes'))] if hide else []))

def library_symbol(lib, name):
    all_symbols = {s[1]: s for s in fields(parse((LIB/(lib+'.kicad_sym')).read_text()), 'symbol')}
    def resolve(n):
        s = copy.deepcopy(all_symbols[n]); parent = field(s, 'extends')
        if parent:
            b = resolve(parent[1]); keys = {z[1] for z in fields(s, 'property')}
            b = [z for z in b if not (isinstance(z, list) and z[0]=='property' and z[1] in keys)]
            for sub in fields(b, 'symbol'): sub[1] = sub[1].replace(parent[1]+'_', n+'_', 1)
            b.extend(fields(s, 'property')); b[1] = n; s = b
        return s
    s = resolve(name); s[1] = lib+':'+name
    return s

def block(name, left, right):
    h = (max(len(left), len(right))+1)*1.27
    s = e('symbol', 'Prototype2:'+name, e('pin_names', e('offset', 1.016)),
          e('in_bom', A('yes')), e('on_board', A('yes')),
          e('property', 'Reference', 'U', e('at', 0,h+2.54,0),fx()),
          e('property', 'Value', name,e('at',0,h+5.08,0),fx()),
          e('symbol',name+'_0_1',e('rectangle',e('start',-12.7,h),e('end',12.7,-h),
              e('stroke',e('width',.254),e('type',A('default'))),e('fill',e('type',A('background'))))))
    p = e('symbol', name+'_1_1')
    for side, pins in [(-1,left),(1,right)]:
        for i,(num,label,kind) in enumerate(pins):
            p.append(e('pin', A(kind), A('line'),e('at',side*17.78,(len(pins)-1-2*i)*1.27,0 if side<0 else 180),
              e('length',5.08),e('name',label,fx(.85)),e('number',str(num),fx(.85))))
    s.append(p); return s

def pins(symbol, instance):
    x,y,angle=field(instance,'at')[1:]; unit=field(instance,'unit')[1]
    assert angle == 0, 'Migration only handles unrotated schematic symbols'
    for sub in fields(symbol,'symbol'):
        if int(sub[1].split('_')[-2]) not in (0,unit):continue
        for p in fields(sub,'pin'):
            a=field(p,'at');yield str(field(p,'number')[1]),round(x+a[1],4),round(y-a[2],4),a[3],field(p,'name')[1]

class Sheet:
    def __init__(self,name,base=None):
        self.name=name;self.parts=[]
        self.root=parse(base.read_text()) if base else e('kicad_sch',e('version',20250114),e('generator',A('eeschema')),
            e('uuid',uid(name)),e('paper','A2'),e('lib_symbols'))
        self.rootid=field(self.root,'uuid')[1]
        self.libs=field(self.root,'lib_symbols')

    def connect(self,ref,num,x,y,angle,net):
        key=self.name+'/'+ref+'/'+num
        if net is None:
            self.root.append(e('no_connect',e('at',x,y),e('uuid',uid(key+'/nc'))));return
        dx,dy={0:(-5.08,0),180:(5.08,0),90:(0,5.08),270:(0,-5.08)}[angle]
        ex,ey=round(x+dx,4),round(y+dy,4)
        self.root.extend([e('wire',e('pts',e('xy',x,y),e('xy',ex,ey)),e('stroke',e('width',0),e('type',A('default'))),e('uuid',uid(key+'/wire'))),
            e('label',net,e('at',ex,ey,180 if angle==0 else 0),e('effects',e('font',e('size',.8,.8)),e('justify',A('left'))),e('uuid',uid(key+'/label')))])

    def add(self,ref,symbol,value,fp,nets,x,y,mpn='',dnp=False,unit=1):
        x=round(x/1.27)*1.27;y=round(y/1.27)*1.27
        key=symbol[1]
        if not any(s[1]==key for s in fields(self.libs,'symbol')):self.libs.append(copy.deepcopy(symbol))
        inst=e('symbol',e('lib_id',key),e('at',x,y,0),e('unit',unit),e('exclude_from_sim',A('no')),
            e('in_bom',A('yes')),e('on_board',A('yes')),e('dnp',A('yes' if dnp else 'no')),e('uuid',uid(self.name+'/'+ref)))
        pp=list(pins(symbol,inst));top=min(z[2] for z in pp) if pp else y
        for label,val,yy,hide in [('Reference',ref,top-5.08,False),('Value',value,top-2.54,False),('Footprint',fp,y,True),('MPN',mpn,y,True)]:
            inst.append(e('property',label,val,e('at',x,yy,0),fx(.95 if label=='Reference' else .8,hide)))
        for num,px,py,a,pn in pp:
            self.connect(ref,num,px,py,a,nets.get(num))
            inst.append(e('pin',num,e('uuid',uid(self.name+'/'+ref+'/'+num))))
        inst.append(e('instances',e('project',self.name,e('path','/'+self.rootid,e('reference',ref),e('unit',unit)))))
        self.root.append(inst)
        if fp:self.parts.append(dict(ref=ref,value=value,mpn=mpn,footprint=fp,dnp=dnp,nets=nets,uuid=field(inst,'uuid')[1]))
        return inst

    def passive(self,ref,value,a,b,x,y,kind='R',mpn='',dnp=False):
        fp=('Resistor_SMD:R_0805_2012Metric' if kind=='R' else 'Capacitor_SMD:C_0805_2012Metric')
        return self.add(ref,library_symbol('Device',kind),value,fp,{'1':a,'2':b},x,y,mpn,dnp)

    def note(self,text,x,y,size=1.2):
        self.root.append(e('text',text,e('at',x,y,0),e('effects',e('font',e('size',size,size)),e('justify',A('left'))),e('uuid',uid(self.name+'/text/'+text))))

    def disconnect(self,inst):
        sym=next(s for s in fields(self.libs,'symbol') if s[1]==field(inst,'lib_id')[1])
        points={(x,y) for _,x,y,_,_ in pins(sym,inst)}; remove=[]
        for z in self.root:
            if isinstance(z,list) and z[0]=='wire':
                pts=[tuple(p[1:]) for p in fields(field(z,'pts'),'xy')]
                if any(p in points for p in pts):remove.append(z);points.update(pts)
        for z in self.root:
            if isinstance(z,list) and z[0] in ('label','no_connect','junction'):
                if tuple(field(z,'at')[1:3]) in points:remove.append(z)
        self.root=[z for z in self.root if z not in remove]
        self.libs=field(self.root,'lib_symbols')

    def save(self):
        folder=P2/self.name;folder.mkdir(exist_ok=True)
        for s in fields(self.root,'symbol'):
            ins=field(s,'instances')
            if ins:
                for p in fields(ins,'project'):p[1]=self.name
        (folder/(self.name+'.kicad_sch')).write_text('(kicad_sch\n'+'\n'.join(dump(z) for z in self.root[1:])+'\n)\n')
        return folder
