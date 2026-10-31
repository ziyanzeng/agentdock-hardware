"""Serialize hole-specific support blockers as native Bambu 3MF volumes.

The subtype and part/component relationship follow BambuStudio Model.cpp and
Format/bbs_3mf.cpp. The slicer output is separately audited against these boxes.
"""
import json,zipfile,xml.etree.ElementTree as ET
import package_r29 as mesh
CORE='http://schemas.microsoft.com/3dmanufacturing/core/2015/02'
PROD='http://schemas.microsoft.com/3dmanufacturing/production/2015/06'
ET.register_namespace('',CORE);ET.register_namespace('p',PROD)
Q=lambda n:'{'+CORE+'}'+n
T=[(0,2,1),(0,3,2),(4,5,6),(4,6,7),(0,1,5),(0,5,4),(1,2,6),(1,6,5),(2,3,7),(2,7,6),(3,0,4),(3,4,7)]
def corners(lo,hi):
 x,y,z=lo;X,Y,Z=hi
 return [(x,y,z),(X,y,z),(X,Y,z),(x,Y,z),(x,y,Z),(X,y,Z),(X,Y,Z),(x,Y,Z)]
def patch(path,out,source):
 packing=json.loads((out/'evidence/packing.json').read_text());parts={p['id']:p for p in packing['parts']};locations={p['id']:p for b in packing['plates'] for p in b['parts']};blocks=json.loads((source/'support-blockers.json').read_text())
 with zipfile.ZipFile(path) as z:files={n:z.read(n) for n in z.namelist()}
 settings=json.loads(files['Metadata/project_settings.config']);settings['filament_colour']=['#315D7C'];files['Metadata/project_settings.config']=json.dumps(settings,indent=2).encode()
 root=ET.fromstring(files['3D/3dmodel.model']);cfg=ET.fromstring(files['Metadata/model_settings.config']);modelobjs={o.attrib['id']:o for o in root.find(Q('resources'))};edits={};records=[];bid=1000
 for obj in cfg.findall('object'):
  name=next(m.attrib['value'] for m in obj.findall('metadata') if m.attrib.get('key')=='name');part=parts[name];code=part['assembly_code'];loc=locations[name]
  ET.SubElement(obj,'metadata',{'key':'enable_support','value':'0' if code.startswith('N-') else '1'})
  ET.SubElement(obj,'metadata',{'key':'support_top_z_distance','value':'0.24'})
  if code.startswith('P-'):
   ET.SubElement(obj,'metadata',{'key':'support_style','value':'snug'})
   ET.SubElement(obj,'metadata',{'key':'support_type','value':'normal(manual)'})
  ET.SubElement(obj,'metadata',{'key':'support_object_xy_distance','value':'1.2' if code.startswith('P-') else '0.4'})
  group=modelobjs[obj.attrib['id']].find(Q('components'));component=group[0];file=component.attrib['{'+PROD+'}path'].lstrip('/');model=edits.setdefault(file,ET.fromstring(files[file]));resources=model.find(Q('resources'));original=next(o for o in resources if o.attrib['id']==component.attrib['objectid']);coords=[[float(v.attrib[a]) for a in ('x','y','z')] for v in original.find(Q('mesh')).find(Q('vertices'))];xmlmin=[min(v[k] for v in coords) for k in range(3)]
  vs,_,_=mesh.read_stl(out.parents[3]/part['source_stl']);m=part['orientation']['matrix'];rot=lambda v:[sum(v[j]*m[k][j] for j in range(3)) for k in range(3)];rr=[rot(v) for v in vs];affine=part['assembly_to_source_cm'];local=lambda v:[sum(affine[4*k+j]*v[j] for j in range(3))+10*affine[4*k+3] for k in range(3)];lo=[min(v[k] for v in rr) for k in range(3)];dims=part['dimensions_mm']
  specs=[dict(b,subtype='support_blocker') for b in blocks if b['code']==code]
  if code.startswith('P-'):
   dx=82*(int(code[-1])-1)
   for yy,YY,zz,ZZ in [(133,150,84.3,85.7),(150.9,151.8,85,97),(138,155.7,98.2,100.1),(152.2,152.7,94.7,97),(155.3,155.8,94.7,97)]:
    specs.append(dict(min_mm=[68+dx,yy,zz],max_mm=[77.5+dx,YY,ZZ],reason='accessible external Hall support only',subtype='support_enforcer'))
  for spec in specs:
   points=[]
   for v in corners(spec['min_mm'],spec['max_mm']):
    q=[a-b for a,b in zip(rot(local(v)),lo)]
    if loc['rotate_90']:q=[dims[1]-q[1],q[0],q[2]]
    points.append([q[k]+xmlmin[k] for k in range(3)])
   bmin=[min(v[k] for v in points) for k in range(3)];bmax=[max(v[k] for v in points) for k in range(3)];points=corners(bmin,bmax)
   # Native support volumes are nonprinting and share the part's centered coordinate frame.
   node=ET.SubElement(resources,Q('object'),{'id':str(bid),'type':'model'});mm=ET.SubElement(node,Q('mesh'));verts=ET.SubElement(mm,Q('vertices'));tri=ET.SubElement(mm,Q('triangles'))
   for v in points:ET.SubElement(verts,Q('vertex'),{k:f'{x:.8f}' for k,x in zip(('x','y','z'),v)})
   for t in T:ET.SubElement(tri,Q('triangle'),dict(zip(('v1','v2','v3'),map(str,t))))
   ET.SubElement(group,Q('component'),{'{'+PROD+'}path':'/'+file,'objectid':str(bid),'transform':'1 0 0 0 1 0 0 0 1 0 0 0'})
   p=ET.SubElement(obj,'part',{'id':str(bid),'subtype':spec['subtype']});ET.SubElement(p,'metadata',{'key':'name','value':code+' '+spec['subtype']+' '+str(bid)});ET.SubElement(p,'metadata',{'key':'matrix','value':'1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1'})
   build=next(e for e in root.find(Q('build')) if e.attrib['objectid']==obj.attrib['id']);shift=list(map(float,build.attrib['transform'].split()))[-3:]
   records.append(dict(part=name,code=code,reason=spec['reason'],min_mm=[bmin[k]+shift[k] for k in range(3)],max_mm=[bmax[k]+shift[k] for k in range(3)],subtype=spec['subtype']));bid+=1
 files['3D/3dmodel.model']=ET.tostring(root,encoding='utf-8',xml_declaration=True);files['Metadata/model_settings.config']=ET.tostring(cfg,encoding='utf-8',xml_declaration=True)
 for file,model in edits.items():files[file]=ET.tostring(model,encoding='utf-8',xml_declaration=True)
 with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
  for n,v in files.items():z.writestr(n,v)
 (out/'evidence/support-blockers-print.json').write_text(json.dumps(records,indent=2)+'\n')
