"""Compact the enclosure to 246 mm while preserving purchased hardware interfaces."""
from pathlib import Path
import hashlib,json,math,re,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion

TARGET='assemblies/R31-simple/native/AgentDock_R31_A12_Compact246.f3d'
SCALE=246/361.6
OLD_Z=106.4323238031622
NEW_Z=84.4
MOTOR_Z=55.003038133
IDLER_Y=144.5470011044985
IDLER_Z=68.2734093500658


def run(ns):
 A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
 out=cad/'assemblies/R31-simple/evidence/A12';out.mkdir(parents=True,exist_ok=True)
 (out/'stl').mkdir(exist_ok=True)
 R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H
 shell=ns['load']('r30_shell');shell.A,shell.C,shell.H,shell.M=A,C,H,M
 F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,shell
 oldparts=json.loads((cad/'assemblies/R31-simple/manufacturing/A11-labeled/evidence/packing.json').read_text(encoding='utf-8'))['parts']
 labels=json.loads((cad/'assemblies/R31-simple/evidence/A11/labels.json').read_text(encoding='utf-8'))['labels']
 font=ns['load']('r31_part_labels').FONT
 prints={p['path']:dict(p) for p in oldparts};print_bodies={};label_records=[];rigid=[];removed=[];leaf_info=[]
 handled=set();names={};new_motor=NEW_Z+(MOTOR_Z-OLD_Z)*SCALE
 new_idler=(94+(IDLER_Y-127)*SCALE,NEW_Z+(IDLER_Z-OLD_Z)*SCALE)
 def put(n,v):(out/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
 def progress(stage):put('build-status.json',{'state':'running','stage':stage});adsk.doEvents()
 def occ(name):return names[name]
 def transform(q,mat):assert M.transform(q,mat);return q
 def mat4(rot=None,shift=(0,0,0)):
  t=core.Matrix3D.create()
  if rot:
   for i in range(3):
    for j in range(3):t.setCell(i,j,rot[i][j])
  for i in range(3):t.setCell(i,3,shift[i]/10)
  return t
 def translated(o,delta,rot=None):
  before=[(b.name,b.volume*1000) for b in o.bRepBodies]
  d=mat4(rot,delta);old=o.transform2;t=core.Matrix3D.create()
  for i in range(4):
   for j in range(4):t.setCell(i,j,sum(d.getCell(i,k)*old.getCell(k,j) for k in range(4)))
  o.transform2=t;handled.add(o.component.name)
  assert all(abs(b.volume*1000-v)<1e-4 for b,(_,v) in zip(o.bRepBodies,before))
  rigid.append({'path':o.fullPathName,'translation_mm':delta,'rotation':rot,'direct_body_volumes_unchanged':True})
 def cx(x,y,z,r,length):return M.createCylinderOrCone(A.point(x,y,z),r/10,A.point(x+length,y,z),r/10)
 def cy(x,y,z,r,length):return M.createCylinderOrCone(A.point(x,y,z),r/10,A.point(x,y+length,z),r/10)
 def intersect(q,tool):
  b=M.copy(q);assert M.booleanOperation(b,M.copy(tool),fusion.BooleanTypes.IntersectionBooleanType);return b
 def volume(q,tool):
  b=M.copy(q)
  return b.volume*1000 if M.booleanOperation(b,M.copy(tool),fusion.BooleanTypes.IntersectionBooleanType) else 0
 def box_axes(x,y,z,w,h,d,axes):
  pts=[[xx*axes[0][i]+yy*axes[1][i]+zz*axes[2][i] for i in range(3)] for xx in (x,x+w) for yy in (y,y+h) for zz in (z,z+d)]
  lo=[min(p[i] for p in pts) for i in range(3)];hi=[max(p[i] for p in pts) for i in range(3)]
  return H.box(*lo,*[hi[i]-lo[i] for i in range(3)])
 def engrave(q,code,axes,cell=.65,margin=.65):
  rects=[];offset=0
  for ch in code:
   for row,s in enumerate(font[ch]):
    col=0
    while col<len(s):
     if s[col]=='0':col+=1;continue
     start=col
     while col<len(s) and s[col]=='1':col+=1
     rects.append(((offset+start)*cell,(6-row)*cell,(col-start)*cell+.08,cell+.08))
   offset+=len(font[ch][0])+1
  w=(offset-1)*cell+.08;h=7*cell+.08;placement=None
  for face in sorted(q.faces,key=lambda f:f.area,reverse=True):
   g=core.Plane.cast(face.geometry)
   if not g:continue
   normal=[(-1 if face.isParamReversed else 1)*v for v in (g.normal.x,g.normal.y,g.normal.z)]
   if sum(a*b for a,b in zip(normal,axes[2]))<.99999:continue
   bb=H.bounds(face);pts=[[sum(p[j]*axes[i][j] for j in range(3)) for i in range(3)] for p in [(x,y,z) for x in (bb['min'][0],bb['max'][0]) for y in (bb['min'][1],bb['max'][1]) for z in (bb['min'][2],bb['max'][2])]]
   lo=[min(p[i] for p in pts) for i in range(3)];hi=[max(p[i] for p in pts) for i in range(3)];z=sum(v*10*a for v,a in zip((g.origin.x,g.origin.y,g.origin.z),axes[2]))
   if hi[0]-lo[0]<w+2*margin or hi[1]-lo[1]<h+2*margin:continue
   for y in [hi[1]-h-margin]+[lo[1]+margin+j*2 for j in range(1+int((hi[1]-lo[1]-h-2*margin)/2))]:
    for x in [lo[0]+margin+j*2 for j in range(1+int((hi[0]-lo[0]-w-2*margin)/2))]:
     guard=box_axes(x-margin,y-margin,z-1.6,w+2*margin,h+2*margin,1.59,axes)
     if abs(volume(q,guard)-guard.volume*1000)<.0001:placement=(x,y,z);break
    if placement:break
   if placement:break
  assert placement,('label',code)
  x,y,z=placement
  for dx,dy,ww,hh in rects:H.cut(q,box_axes(x+dx,y+dy,z-.4,ww,hh,.41,axes))
  label_records.append({'code':code,'axes':axes,'placement_mm':placement,'cell_mm':cell,'depth_mm':.4,'width_mm':w,'height_mm':h})
  return q
 def replace(name,q,code=None,axes=None,cell=.65,margin=.65):
  o=occ(name);assert q.isSolid and q.lumps.count==1,(name,'invalid solid',q.lumps.count)
  if code:engrave(q,code,axes or [[1,0,0],[0,1,0],[0,0,1]],cell,margin)
  t=o.transform2.copy();assert t.invert();transform(q,t)
  b=R.replace_body_in_place(o.component.bRepBodies.item(0),q);handled.add(name)
  o.component.attributes.add('AgentDock','modified_revision','R31-A12')
  if code:o.component.attributes.add('AgentDock','assembly_id',code)
  if o.fullPathName in prints:
   prints[o.fullPathName]['assembly_code']=code or prints[o.fullPathName]['assembly_code'];print_bodies[o.fullPathName]=o.bRepBodies.item(0)
  return b
 def remove(name):
  o=occ(name);removed.append(o.fullPathName);prints.pop(o.fullPathName,None);handled.add(name);assert o.deleteMe()
 def shrink_strip(q,axis,lo,hi,amount):
  pieces=[]
  for a,b in ((-1000,lo),(lo,hi),(hi,1000)):
   low=[-1000]*3;size=[2000]*3;low[axis]=a;size[axis]=b-a
   pieces.append(intersect(q,H.box(*low,*size)))
  t=core.Matrix3D.create();s=(hi-lo+amount)/(hi-lo);t.setCell(axis,axis,s);t.setCell(axis,3,lo*(1-s)/10);transform(pieces[1],t)
  delta=[0,0,0];delta[axis]=amount;H.moved(pieces[2],*delta)
  H.union(pieces[0],pieces[1]);H.union(pieces[0],pieces[2]);return pieces[0]
 try:
  progress('copy A11')
  if A.APP.activeDocument and A.APP.activeDocument.name.startswith('AgentDock_R31_A12_Compact246'):
   assert A.APP.documents.count==1;assert A.APP.activeDocument.close(False)
  ns['load']('cloud_sync').close_launcher(A.APP,require_empty=True)
  tx=R.begin_revision(ns,'R31-A12',TARGET);H.WORK=A.ROOT;A.colors();A.REPORT={}
  names={o.component.name:o for o in A.ROOT.occurrences};original_roots=set(names)
  old=shell.visible()
  tongues=[intersect(M.copy(occ(f'AD-R31_FLIP_TOP_BEAM_{i}').bRepBodies.item(0)),H.box(120*(i-1)+53.55,118.1,132.9,6,2.3,10.2)) for i in (1,2,3)]
  progress('shorten leaves; rigidly relocate motor and Hall electronics')
  for n in range(3):
   root=occ(f'AD-MA-105_COMPACT_FLIP_SLOT{n+1}');prefix=root.fullPathName+'+'
   for sub in [o for o in A.ROOT.allOccurrences if o.fullPathName.startswith(prefix) and o.bRepBodies.count]:
    source_path=sub.fullPathName;leaf='flap_24_' in source_path
    o,c=A.component(f'AD-R31_A12_S{n+1}_{sub.component.name}', 'R31_A12_COMPACT')
    for body in sub.bRepBodies:
     q=M.copy(body)
     if leaf:
      face=max((f for f in q.faces if core.Plane.cast(f.geometry)),key=lambda f:f.area);normal=face.geometry.normal
      hy,hz=normal.z,-normal.y;length=math.hypot(hy,hz);hy/=length;hz/=length
      found=None
      for sign in (1,-1):
       yy,zz=hy*sign,hz*sign;ny,nz=-zz,yy;vs=[v.geometry for v in q.vertices]
       hp=[(p.y*yy+p.z*zz)*10 for p in vs];np=[(p.y*ny+p.z*nz)*10 for p in vs]
       hh=min(hp)+.25;nn=(min(np)+max(np))/2;py,pz=yy*hh+ny*nn,zz*hh+nz*nn
       if abs(math.hypot(py-127,pz-OLD_Z)-6.5)<.04:found=(yy,zz,ny,nz,py,pz);break
      assert found,source_path
      yy,zz,ny,nz,py,pz=found;t=core.Matrix3D.create();t.setWithCoordinateSystem(A.point(0,py,pz),core.Vector3D.create(1,0,0),core.Vector3D.create(0,yy,zz),core.Vector3D.create(0,ny,nz));inv=t.copy();inv.invert();transform(q,inv)
      q=shrink_strip(q,0,25+120*n,85+120*n,-30);q=shrink_strip(q,1,2,27,-9.6)
      transform(q,t);H.moved(q,-3.15-38*n,-33,NEW_Z-OLD_Z)
      b=C.writebody(c,'Compact_leaf_52x20.4_preserved_hinge',q,'light')
      row=prints.pop(source_path);row.update(path=o.fullPathName,name=b.name);prints[o.fullPathName]=row;print_bodies[o.fullPathName]=b
      leaf_info.append({'path':o.fullPathName,'hinge_radius_mm':6.5,'width_mm':52,'height_mm':20.4,'thickness_mm':.5})
     else:
      motor='28BYJ' in source_path;delta=(-3.15-38*n,-33,new_motor-MOTOR_Z) if motor else (-35.4-38*n,-33,NEW_Z-OLD_Z)
      oldvol=q.volume;H.moved(q,*delta);assert abs(q.volume-oldvol)<1e-8
      C.writebody(c,body.name,q,'gray' if motor else 'green')
   remove(root.component.name)
  assert len(leaf_info)==72
  progress('relocate unchanged hardware')
  for name,o in list(names.items()):
   if name in handled:continue
   match=re.search(r'(?:_S|SLOT|probe)([123])',name);n=int(match.group(1))-1 if match else None
   if name.startswith('AD-PCB-MAIN') or name.startswith('AD-R21_USB') or (name.startswith('AD-EC-') and ('mainboard' in name or '_MAIN_' in name)) or name=='AD-R31_VOICE_A_R31':translated(o,(0,-1,0))
   elif name.startswith('AD-R31_PANEL_'):
    i=int(name[-1])-1;translated(o,([41,123,205,164][i]-[60,180,300,229][i],-12,-11))
   elif name.startswith('AD-R30A15_MIC_'):translated(o,(-19.8,-.4,-1.5))
   elif name.startswith('AD-MP-080_FOOT_'):
    i=int(name.split('_')[2])-1;translated(o,([-6,-6,-108,-108][i],[-6,-50,-6,-50][i],0))
   elif name.startswith('AD-R18_MOTOR_'):translated(o,(-3.15-38*n,-33,new_motor-MOTOR_Z))
   elif name.startswith(('AD-R19_BEARING_L_','AD-R19_DRUM_L_')):translated(o,(-3.15-38*n,-33,NEW_Z-OLD_Z))
   elif name.startswith(('AD-R19_BEARING_R_','AD-R19_DRUM_R_')):translated(o,(-33.15-38*n,-33,NEW_Z-OLD_Z))
   elif name.startswith('AD-R20_') and 'GEAR' not in name:translated(o,(-3.15-38*n,new_idler[0]-IDLER_Y,new_idler[1]-IDLER_Z))
   elif name.startswith(('AD-R25_','AD-R30A16_HALL_KEEPER_')) or (name.startswith('AD-EC-') and n is not None):translated(o,(-35.4-38*n,-33,NEW_Z-OLD_Z))
   elif name.startswith('AD-R30A21_DRIVER_S'):translated(o,(-12-38*n,-56.25,-4.6))
   elif name.startswith('AD-R30A25_READER_PCB_'):
    rot=[[0,0,1],[0,1,0],[-1,0,0]];translated(o,((15+82*n) if n<2 else 159,-37.6 if n==1 else -21.72,106+120*n),rot)
  progress('one-piece base and covers')
  base=H.box(0,0,0,246,124,3)
  for q in (H.box(0,0,2.9,246,2,54.1),H.box(0,122,2.9,246,2,54.1),H.box(0,2,2.9,2,120,54.1),H.box(244,2,2.9,2,120,54.1)):H.union(base,q)
  H.cut(base,H.box(-.1,33,9,6.1,19,10));H.cut(base,transform(H.box(-1.25,-.1,-1.25,2.5,2.2,2.5),mat4([[math.sqrt(.5),0,math.sqrt(.5)],[0,1,0],[-math.sqrt(.5),0,math.sqrt(.5)]],(222,0,20))))
  for xx,yy,top,r in [(x,y,10,1.4) for x in (13,103) for y in (14,64)]+[(x,y,12,1.15) for x in (141,193) for y in (14,66)]:
   H.union(base,H.cyl(xx,yy,2.9,3.5,top-2.9));H.union(base,H.cyl(xx,yy,top-.05,r,1.85))
  for x,w in ((3,4),(110,6),(225,8)):H.union(base,H.box(x,19,2.9,w,10,37.5))
  H.cut(base,H.box(.9,102.8,55.8,1.2,6.3,1.3))
  replace('AD-R30A34_BASE_L',base,'A-1',[[1,0,0],[0,1,0],[0,0,-1]])
  remove('AD-R30A34_BASE_R')
  front=H.box(0,0,57,246,72,4)
  for x in (41,123,205,164):H.cut(front,H.box(x-15.2,9.8,56.9,30.4,30.4,4.2))
  for n,x in enumerate((41,123,205)):
   y=54 if n==1 else 65
   H.cut(front,H.box(x-19.2,y-.2,56.9,38.4,3.68,4.2))
   H.cut(front,H.box(x-20.2 if n<2 else x-40.2,y-1.8 if n==1 else y+3.08,56.9,60.4,2,4.2))
  for n in range(3):H.cut(front,H.box(7.9+82*n,69.7,56.9,4.4,2.4,4.2))
  replace('AD-R30A14_FRONT_L',front,'B-1');remove('AD-R30A29_FRONT_R')
  rear=H.box(0,72.2,57,246,51.8,4)
  for n in range(3):H.cut(rear,H.box(.9+82*n,72.1,56.9,80.6,46.2,4.2))
  replace('AD-R30A14_REAR_L',rear,'B-2',margin=.4);remove('AD-R30A14_REAR_R')
  beam=H.box(3,19,40.4,234,17,10)
  for x in (41,123,205,164):
   H.cut(beam,H.box(x-4,26.5,40.3,8,7,10.2))
   for xx in (x-12,x+12):H.union(beam,H.cyl(xx,25,50.35,1.15,1.85))
  replace('AD-R31_CONTROL_BEAM_1',beam,'C-1',[[1,0,0],[0,1,0],[0,0,-1]])
  remove('AD-R31_CONTROL_BEAM_2');remove('AD-R31_CONTROL_BEAM_GLUE_SPLICE')
  progress('compact straight frames, native interfaces and card pockets')
  for n in range(3):
   i=n+1;dx=82*n
   left=H.box(dx+8.2,70,3,3.8,48,109)
   for y,z,r in ((94,NEW_Z,5.1),(94,new_motor,5),(new_idler[0],new_idler[1],1.7),(108.419589046988-33,50.0011554356244+new_motor-MOTOR_Z,1.7),(142.939585100791-33,44.224489230500495+new_motor-MOTOR_Z,1.7)):
    H.cut(left,cx(dx+8.1,y,z,r,4.1))
   for y,z in ((108.419589046988-33,50.0011554356244+new_motor-MOTOR_Z),(142.939585100791-33,44.224489230500495+new_motor-MOTOR_Z)):H.cut(left,cx(dx+8.1,y,z,3.5,.3))
   H.cut(left,cx(dx+9.6,*new_idler,3.3,2.9));H.cut(left,H.cyl(dx+10.05,92.5,109.1,1.7,3))
   replace(f'AD-R31_FLIP_LEFT_PLATE_{i}',left,f'D-{i}',[[0,1,0],[0,0,1],[1,0,0]])
   right=H.box(dx+64.7,78,3,3.85,26,109);H.cut(right,cx(dx+63.95,94,NEW_Z,5.1,5.2));H.cut(right,H.cyl(dx+66.55,92.5,109.1,1.7,3))
   replace(f'AD-R31_FLIP_RIGHT_COLUMN_{i}',right,f'E-{i}',[[0,1,0],[0,0,1],[1,0,0]])
   replace(f'AD-R31_FLIP_BOTTOM_BEAM_{i}',H.box(dx+12,78,3,52.7,5,5),f'F-{i}',cell=.55,margin=.4)
   top=H.box(dx+4.4,85.1,112,68,11.4,3);H.union(top,H.moved(tongues[n],-18.15-38*n,-33,NEW_Z-OLD_Z-9.6))
   H.union(top,H.box(dx+35.4,85.1,111.3,6,2.3,.8))
   for x in (dx+10.05,dx+66.55):H.union(top,H.cyl(x,92.5,109.3,1.5,2.8))
   replace(f'AD-R31_FLIP_TOP_BEAM_{i}',top,f'G-{i}')
   replace(f'AD-R31_HALL_SHELF_{i}',H.box(dx+68.55,102,119.5+NEW_Z-OLD_Z,9.94,16.5,2.93),f'P-{i}',cell=.6,margin=.6)
   hub=cx(dx+68.95,94,NEW_Z,10,4);bore=intersect(cx(dx+68.85,94,NEW_Z,1.6,4.3),H.box(dx+68.75,92.9,NEW_Z-2,4.5,4,4));H.cut(hub,bore);H.cut(hub,H.box(dx+69.85,92.4,NEW_Z+5.4,3.2,3.2,2.7))
   replace(f'AD-R26_INDEX_HUB_S{i}',hub)
   shaft=intersect(cx(dx+2.4,94,NEW_Z,1.49,74),H.box(dx+2.3,93,NEW_Z-2,74.2,4,4));replace(f'AD-R19_D_SHAFT_S{i}',shaft)
   ns['load']('r31_compact_nfc').build(ns,n,replace,remove,prints,print_bodies,engrave)
   replace(f'AD-R30A21_DRIVER_CARRIER_S{i}',H.box(dx+31.75,83.3,3,32.5,35.2,3),f'M-{i}',[[1,0,0],[0,1,0],[0,0,-1]])
  progress('scale gear tooth fields and restore original bores')
  for n in range(3):
   for kind,prefix,oy,oz,rr in (('MOTOR','AD-R19_',127,MOTOR_Z,3),('DRUM','AD-R19_',127,OLD_Z,1.8),('IDLER','AD-R20_',IDLER_Y,IDLER_Z,2.6)):
    name=f'{prefix}GEAR_{kind}_S{n+1}';o=occ(name);q=M.copy(o.bRepBodies.item(0));bb=H.bounds(q);xmin,xmax=bb['min'][0],bb['max'][0]
    # Capture the original aperture before scaling, including the motor's double flat.
    aperture=cx(xmin,oy,oz,rr,xmax-xmin);H.cut(aperture,M.copy(q));t=mat4();t.setCell(0,0,1.2);t.setCell(0,3,-.2*(xmin+xmax)/20);transform(aperture,t)
    for lab in labels:
     if lab['path']==o.fullPathName:
      x,y,z=lab['placement_in_label_axes_mm']
      for a,b,w,h in lab['stroke_rectangles_mm']:H.union(q,box_axes(x+a,y+b,z-.4,w,h,.4,lab['label_axes']))
    H.union(q,cx(xmin,oy,oz,rr,xmax-xmin))
    neck=None
    if kind=='DRUM':
     neck=intersect(q,H.box(xmin+1.999,oy-2,oz-2,xmax-xmin-1.999,4,4))
     q=intersect(q,H.box(xmin-.01,oy-40,oz-40,2.01,80,80))
    ny=94+(oy-127)*SCALE;nz=NEW_Z+(oz-OLD_Z)*SCALE
    matrix=mat4([[1,0,0],[0,SCALE,0],[0,0,SCALE]],(-3.15-38*n,ny-oy*SCALE,nz-oz*SCALE));transform(q,matrix)
    if neck:H.union(q,H.moved(neck,-3.15-38*n,ny-oy,nz-oz))
    if kind=='IDLER':
     # Fill the 0.25 mm lower collar step to make one face printable flat.
     bb=H.bounds(q);H.union(q,H.moved(M.copy(q),-.25,0,0));q=intersect(q,H.box(*bb['min'],*[bb['max'][j]-bb['min'][j] for j in range(3)]))
    H.moved(aperture,-3.15-38*n,ny-oy,nz-oz);H.cut(q,aperture)
    replace(name,q,f'T-{n+1}' if kind=='DRUM' else None,[[0,1,0],[0,0,1],[1,0,0]])
  # A11's MIC ribbon is tied to its old endpoints. Do not carry invalid geometry.
  for o in list(A.ROOT.occurrences):
   if len(o.meshBodies):
    assert 'FFC' in o.component.name,o.component.name
    removed.append(o.fullPathName);handled.add(o.component.name);assert o.deleteMe()
  assert original_roots<=handled,sorted(original_roots-handled)
  assert len(prints)==128,len(prints)
  progress('export changed printable solids and check static interfaces')
  for path,row in prints.items():
   o=next(o for o in A.ROOT.allOccurrences if o.fullPathName==path);assert o.bRepBodies.count==1
   b=o.bRepBodies.item(0);file=out/'stl'/(row['id']+'.stl');opt=A.DESIGN.exportManager.createSTLExportOptions(b,str(file));opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh;assert A.DESIGN.exportManager.execute(opt)
   row.update(source_stl=str(file.relative_to(cad)),source_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),bounds_mm=H.bounds(b))
  put('parts.json',{'parts':list(prints.values()),'retired_ids':[p['id'] for p in oldparts if p['id'] not in {x['id'] for x in prints.values()}]})
  fixed=shell.visible();pnames=set(prints);new=[r for r in fixed if r[0].rsplit('/',1)[0] in pnames];hits=[]
  for i,row in enumerate(new):
   rest=[r for r in fixed if r[0]!=row[0] and (r not in new or new.index(r)>i)]
   hits+=F.pairs([row],rest)
   if i%10==0:adsk.doEvents()
  readers=[r for r in fixed if r[0].startswith('AD-R30A25_READER_PCB_')]
  for row in readers:hits+=F.pairs([row],[r for r in fixed if r[0]!=row[0] and r not in new])
  for row in [r for r in fixed if r[0].startswith('AD-R31_A12_RC522_')]:
   hits+=F.pairs([row],[r for r in fixed if r[0]!=row[0] and r not in new and not r[0].startswith('AD-R31_A12_RC522_') and not r[0].startswith('AD-R30A25_READER_PCB_')])
  put('static-interference.json',{'hits':hits,'physical_validation':False})
  cables_ok=ns['load']('r31_compact_cables').apply(ns,out) if (out/'cable-candidates.json').exists() else False
  inventory=G.rows(A.ROOT);put('output-inventory.json',{'revision':'R31-A12','bodies':inventory})
  put('design-delta.json',{'external_body_mm':[246,124,115],'foot_pad_height_mm':2,'exterior_scale':SCALE,'rigid_moves':rigid,'leaves':leaf_info,'labels':label_records,'removed':removed,'gear_module_mm':SCALE,'gear_teeth':[20,24,60],'shaft_cut_length_mm':74,'nfc_card_mm':[32,42,3.28],'nfc_pocket_mm':[26,2],'FFC_routes_complete':cables_ok,'physical_validation':False})
  for orient,name in ((core.ViewOrientations.IsoTopRightViewOrientation,'assembly-iso'),(core.ViewOrientations.TopViewOrientation,'assembly-top')):
   cam=A.APP.activeViewport.camera;cam.viewOrientation=orient;cam.isFitView=True;cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh();A.APP.activeViewport.saveAsImageFile(str(out/(name+'.png')),1800,1200)
  # Keep this candidate separate until the interference and cable review is complete.
  candidate=out/'compact-working-candidate.f3d';assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(candidate)))
  put('build-status.json',{'state':'candidate_saved','native':str(candidate.relative_to(cad)),'interference_count':len(hits),'print_parts':len(prints),'cables_complete':cables_ok,'not_promoted':True})
  A.APP.userInterface.messageBox(f'Compact candidate saved: 246 mm, {len(prints)} printed parts; {len(hits)} interface findings for review.')
 except Exception:
  error=traceback.format_exc();put('build-status.json',{'state':'failed','error':error});A.APP.userInterface.messageBox(error)
