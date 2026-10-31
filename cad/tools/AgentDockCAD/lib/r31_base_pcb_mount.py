"""Base-mounted removable NFC pin clamps and reversible mounting for remaining PCBs."""
from pathlib import Path
import hashlib,json,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion

def run(ns):
 A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
 out=cad/'assemblies/R31-simple/evidence/A15';(out/'stl').mkdir(parents=True,exist_ok=True)
 R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H
 S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
 F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
 def put(n,v):(out/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 def progress(s):put('build-status.json',dict(state='running',stage=s));adsk.doEvents()
 def cy(x,y,z,r,l):return M.createCylinderOrCone(A.point(x,y,z),r/10,A.point(x,y+l,z),r/10)
 def cx(x,y,z,r,l):return M.createCylinderOrCone(A.point(x,y,z),r/10,A.point(x+l,y,z),r/10)
 def volume(q,tool):
  b=M.copy(q)
  return b.volume*1000 if M.booleanOperation(b,M.copy(tool),fusion.BooleanTypes.IntersectionBooleanType) else 0
 font=ns['load']('r31_part_labels').FONT;label_records=[]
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
 changed=set();removed=[];fasteners=[];nfc=[]
 def replace(name,q,code=None,axes=None,cell=.5,margin=.5):
  o=names[name];assert q.isSolid and q.lumps.count==1,(name,q.lumps.count)
  if code:engrave(q,code,axes or [[1,0,0],[0,0,1],[0,-1,0]],cell=cell,margin=margin)
  t=o.transform2.copy();assert t.invert();assert M.transform(q,t)
  R.replace_body_in_place(o.component.bRepBodies.item(0),q);changed.add(name)
 def remove(name):
  o=names[name];removed.append(o.fullPathName);prints.pop(o.fullPathName,None);assert o.deleteMe()
 def screw(name,start,axis,dia,length,head_d,head_h,pilot,board):
  end=[start[k]-axis[k]*length for k in range(3)]
  q=M.createCylinderOrCone(A.point(*end),pilot/20-.001,A.point(*start),pilot/20-.001)
  H.union(q,M.createCylinderOrCone(A.point(*start),head_d/20,A.point(*[start[k]+axis[k]*head_h for k in range(3)]),head_d/20))
  o,c=A.component('AD-R31_A15_'+name,'NONPRINTABLE_PURCHASED_FASTENER_ENVELOPE');C.writebody(c,name,q,'gray');changed.add(o.component.name)
  fasteners.append(dict(name=name,board=board,start_mm=start,axis=axis,screw=f'M{dia:g}x{length:g}',head_diameter_mm=head_d,head_height_mm=head_h,pilot_diameter_mm=pilot,thread_geometry='root envelope; owner taps plain bores'))
 def foot(q,x,y,tag):
  H.union(q,H.box(x-4,y-4,6,8,8,3));H.cut(q,H.cyl(x,y,5.9,1.45,3.2))
  H.union(base,H.cyl(x,y,2.9,3.6,3.1));H.cut(base,H.cyl(x,y,-.1,1.025,6.2))
  screw(tag,[x,y,9],[0,0,1],2.5,8,4.5,2.5,2.05,'NFC base attachment')
 try:
  C.activate();H.WORK=A.ROOT
  assert A.APP.activeDocument.name.startswith('AgentDock_R31_A15_')
  # A failed candidate is preserved outside the maintained native before a fresh retry.
  if any(o.component.name.startswith('AD-R31_A15_') for o in A.ROOT.occurrences):
   recovery=cad.parent/'.local/A15-candidates';recovery.mkdir(parents=True,exist_ok=True)
   from datetime import datetime,timezone
   assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(recovery/(datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')+'.f3d'))))
   assert A.APP.activeDocument.close(False)
   tx=json.loads((out/'transaction.json').read_text())
   assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/tx['parent'])))
   C.activate();H.WORK=A.ROOT;A.APP.activeDocument.name=Path(tx['target']).stem
   A.ROOT.attributes.add('AgentDock','revision','R31-A15');A.ROOT.attributes.add('AgentDock','parent_sha256',tx['parent_sha256'])
  names={o.component.name:o for o in A.ROOT.occurrences};A.colors()
  parts=json.loads((cad/'assemblies/R31-simple/evidence/A14/parts.json').read_text())['parts'];prints={r['path']:dict(r) for r in parts}
  before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT)
  base=M.copy(names['AD-R30A34_BASE_L'].bRepBodies.item(0));cover=M.copy(names['AD-R30A14_FRONT_L'].bRepBodies.item(0))
  progress('NFC bottom supports, two through-pins and cover-only registration')
  for n,x in enumerate((41,123,205)):
   i=n+1;y=79 if n==1 else 90;sign=-1 if n==1 else 1
   pcb_front=y if n==1 else y+3.28;pcb_back=pcb_front+sign*1.6
   def slab(x0,z0,w,h,t0,t1):return H.box(x0,min(pcb_front+sign*t0,pcb_front+sign*t1),z0,w,abs(t1-t0),h)
   def rod(xx,zz,r,t0,t1):return cy(xx,min(pcb_front+sign*t0,pcb_front+sign*t1),zz,r,abs(t1-t0))
   board_left=x-20 if n<2 else x-40;hole_x=board_left+45 if n<2 else board_left+15
   antenna_x=board_left+7.61 if n<2 else board_left+52.39
   holes=[(antenna_x,17.545),(antenna_x,42.455),(hole_x,13),(hole_x,47)]
   pcb=M.copy(names[f'AD-R30A25_READER_PCB_S{i}'].bRepBodies.item(0))
   for xx,zz in holes:H.cut(pcb,rod(xx,zz,1.5,-.1,1.7))
   replace(f'AD-R30A25_READER_PCB_S{i}',pcb)
   # Preserve the component reservation except for the measured-photo hole lands.
   reserve=M.copy(names[f'AD-R31_A13_RC522_{i}_COMPONENT_RESERVE'].bRepBodies.item(0))
   for zz in (13,47):H.cut(reserve,rod(hole_x,zz,2.7,-6,.1))
   replace(f'AD-R31_A13_RC522_{i}_COMPONENT_RESERVE',reserve)
   back=y+3.48 if n==1 else y-2.2
   guide=H.box(x-19,back,6,38,2,50.5)
   H.union(guide,H.box(x-19,y+.2 if n==1 else y-.2,12.6,38,3.28,2.4))
   for xx in (x-19,x+16.3):H.union(guide,H.box(xx,y+.2 if n==1 else y-.2,14.9,2.7,3.28,41.6))
   # Bridges run outside the card's X footprint. Both pegs use the header-end holes.
   edge=x+18 if n<2 else x-18
   tback=(back-pcb_front)*sign
   for zz in (13,47):
    H.union(guide,H.box(min(edge,hole_x),back,zz-1,abs(hole_x-edge)+.1,2,2))
    H.union(guide,rod(hole_x,zz,2.5,min(tback,tback+sign*2),0))
    H.union(guide,rod(hole_x,zz,1.2,-.1,4.4))
   gy=back+6 if n==1 else back-4
   for j,xx in enumerate((x-13,x+13),1):
    H.union(guide,H.box(xx-4,min(gy-4,back),6,8,max(gy+4,back+2)-min(gy-4,back),3));foot(guide,xx,gy,f'NFC{i}_GUIDE_FOOT_{j}')
   replace(f'AD-R31_NFC_GUIDE_{i}',guide,f'H-{i}',[[1,0,0],[0,0,1],[0,sign*-1,0]])
   frame=slab(board_left,6,60,44,1.6,4.8)
   H.union(frame,slab(board_left,7.6,60,2.4,0,4.8))
   for zz in (13,47):H.cut(frame,rod(hole_x,zz,1.5,1.5,4.9))
   fy=pcb_front+sign*7.8;fx=(x-11,x+9) if n==1 else (board_left+20,board_left+49)
   for j,xx in enumerate(fx,1):
    ya=pcb_front+sign*1.6;yb=fy+sign*4
    H.union(frame,H.box(xx-4,min(ya,yb),6,8,abs(yb-ya),3));foot(frame,xx,fy,f'NFC{i}_FRAME_FOOT_{j}')
   replace(f'AD-R30A25_READER_FRAME_S{i}',frame,f'L-{i}',[[1,0,0],[0,0,1],[0,sign,0]])
   # Four small locating surfaces touch neither the PCB nor the antenna face.
   for xx in (x-20.9,x+19.3):H.union(cover,H.box(xx,back-.3,53.5,1.6,2.6,3.6))
   yy=back+2.3 if n==1 else back-1.9
   H.union(cover,H.box(x-19,yy,53.5,38,1.6,3.6))
   nfc.append(dict(slot=i,pcb_mm=[60,40,1.6],hole_pattern_xz_mm=holes,used_holes_xz_mm=[(hole_x,13),(hole_x,47)],pin_diameter_mm=2.4,socket_diameter_mm=3,pin_rear_engagement_mm=2.8,card_face_unchanged=True,pcb_screws=0,glue_on_pcb=False,frame_base_screws=4,cover_gap_mm=.5,measurement_status='Nominal manufacturer drawing and photo topology; user board lot unmeasured'))
  replace('AD-R30A14_FRONT_L',cover)
  progress('four screw seats for each driver PCB')
  probe=json.loads((out/'pcb-holes.json').read_text())['boards']
  for n in range(3):
   i=n+1;remove(f'AD-R30A21_DRIVER_CARRIER_S{i}')
   board=next(r for r in probe if r['path']==f'AD-R30A21_DRIVER_S{i}:1')
   holes=[r['origin_mm'] for r in board['cylinders'] if abs(r['radius_mm']-1.5)<.001]
   assert len(holes)==4
   for j,(xx,yy,_) in enumerate(holes,1):
    H.union(base,H.cyl(xx,yy,2.9,2.8,4.9));H.cut(base,H.cyl(xx,yy,-.1,1.025,8))
    screw(f'DRIVER{i}_{j}',[xx,yy,9.4001],[0,0,1],2.5,8,4.5,2.5,2.05,f'DRIVER{i}')
  progress('removable Hall edge clamps on screw-attached shelves')
  for n in range(3):
   i=n+1;dx=82*n
   p=H.box(68.55+dx,114,95.5,6,24,7)
   H.union(p,H.box(72.94+dx,128,97.4676761968,5.55,28,2.93))
   H.union(p,H.box(74.54+dx,132.75,95.7,2.4,18,1.9))
   H.union(p,H.box(74.54+dx,150.75,84.1,2.4,2.25,13.5))
   H.union(p,H.box(74.54+dx,132.75,85.146961867,2.4,18,1.2))
   H.union(p,H.box(74.54+dx,132.75,84.1,3.91,18,1.046961867))
   plate=H.box(78.49+dx,132.75,84.1,2.5,18,13.1)
   H.cut(plate,H.box(78.3+dx,133,86.5,2.9,17.5,8.9))
   H.union(plate,H.box(78.49+dx,128,95.4,2.5,28,3.8))
   for yy in (130,154):
    H.union(p,H.box(70.94+dx,yy-2,94.6,6,4,5.7976761968));H.cut(p,cx(70.8+dx,yy,96,.8,6.3))
    H.union(plate,H.box(76.94+dx,yy-2.75,93.3,4.05,5.5,5.9));H.cut(plate,cx(76.8+dx,yy,96,1.15,4.4));H.cut(plate,cx(79.2+dx,yy,96,2.2,1.9))
    screw(f'HALL{i}_CLAMP_{yy}',[79.2+dx,yy,96],[1,0,0],2,8,4,1.6,1.6,f'HALL{i}')
   col=M.copy(names[f'AD-R31_FLIP_RIGHT_COLUMN_{i}'].bRepBodies.item(0))
   for yy in (117,134):
    H.cut(p,cx(68.4+dx,yy,100,1.15,6.3));H.cut(col,cx(64.5+dx,yy,100,.8,4.2))
    H.cut(p,cx(74.55+dx,yy,100,2.2,2.0))
    screw(f'HALL{i}_SHELF_{yy}',[74.55+dx,yy,100],[1,0,0],2,10,4,1.6,1.6,f'HALL{i} shelf')
   H.cut(plate,M.copy(p))
   replace(f'AD-R31_HALL_SHELF_{i}',p,f'P-{i}',[[0,1,0],[0,0,1],[1,0,0]])
   replace(f'AD-R30A16_HALL_KEEPER_S{i}',plate,f'N-{i}',[[0,1,0],[0,0,1],[1,0,0]],cell=.35,margin=.3)
   replace(f'AD-R31_FLIP_RIGHT_COLUMN_{i}',col)
  progress('two screw ears retain the microphone keeper')
  mic=M.copy(names['AD-R30A15_MIC_KEEPER'].bRepBodies.item(0))
  for xx in (204,234):
   zz=9 if xx==204 else 20
   H.union(base,H.box(xx-3,1.9,2.9,6,7.1,zz+4-2.9));H.cut(base,cy(xx,1.8,zz,1.025,7.4))
   H.union(mic,H.box(xx-3,9,zz-3,6,2.4,6));H.cut(mic,cy(xx,8.9,zz,1.45,2.6))
   connect_x=xx if xx==204 else 228
   H.union(mic,H.box(connect_x,4.5,10.5,4 if xx==204 else 6,6.9,2))
   if xx!=204:H.union(mic,H.box(xx-2,9,10.5,4,2.4,6.6))
   screw(f'MIC_{xx}',[xx,11.4,zz],[0,1,0],2.5,8,4.5,2.5,2.05,'MIC edge clamp')
  H.cut(mic,H.box(230,4.5,10.5,4,4.5,2))
  replace('AD-R30A15_MIC_KEEPER',mic)
  H.cut(base,H.box(201,1.9,10.5,6,7.1,2.5))
  replace('AD-R30A34_BASE_L',base)
  progress('static geometry and cable checks')
  fixed=S.visible();changed_rows=[r for r in fixed if r[0].split(':')[0] in changed];hits=[]
  for j,row in enumerate(changed_rows):
   hits+=F.pairs([row],[r for r in fixed if r[0]!=row[0] and r[0].split('/')[0]!=row[0].split('/')[0] and (r not in changed_rows or changed_rows.index(r)>j)])
   if j%10==0:adsk.doEvents()
  put('static-interference.json',dict(hits=hits,physical_validation=False))
  checks=[]
  for i,x in enumerate((41,123,205),1):
   y=79 if i==2 else 90;q=H.box(x-16,y,15,32,3.28,160)
   checks.append(dict(name=f'card_{i}_withdrawal',hits=F.pairs([('card',q,H.bounds(q))],[r for r in fixed if not r[0].startswith((f'AD-R31_NFC_CARD_{i}:',f'AD-R31_A12_NFC_CARD_{i}_B:'))])))
  put('card-clearance.json',dict(pass_all=not any(r['hits'] for r in checks),checks=checks))
  cable_results=[];prior=cad/'assemblies/R31-simple/evidence/A12'
  selected={r['id'] for r in json.loads((prior/'selected-cables.json').read_text())['routes']}
  for route in json.loads((prior/'cable-candidates.json').read_text())['routes']:
   if route['id'] not in selected:continue
   ch=[]
   for b in route['boxes']:
    q=M.createBox(core.OrientedBoundingBox3D.create(A.point(*b['center']),core.Vector3D.create(*b['d']),core.Vector3D.create(*b['w']),*[v/10 for v in b['size']]))
    ch+=F.pairs([(route['id'],q,H.bounds(q))],changed_rows)
   cable_results.append(dict(id=route['id'],hits=ch))
  put('cable-clearance.json',dict(unchanged_reference_meshes=meshes==R.mesh_inventory(A.ROOT),changed_solids_checked=cable_results))
  progress('export changed print solids')
  for path,row in prints.items():
   if path.split(':')[0] not in changed:continue
   o=names[path.split(':')[0]];b=o.bRepBodies.item(0);file=out/'stl'/(row['id']+'.stl')
   opt=A.DESIGN.exportManager.createSTLExportOptions(b,str(file));opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh;assert A.DESIGN.exportManager.execute(opt)
   row.update(source_stl=str(file.relative_to(cad)),source_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),bounds_mm=H.bounds(b))
  put('parts.json',dict(parts=list(prints.values())))
  put('nfc-mounts.json',dict(slots=nfc,authority='User amendment: RC522 two-hole pin clamp instead of screw heads; base-mounted with top-cover registration only.',source_photo='/Users/tomzeng/Downloads/IMG_7679.HEIC',drawing='https://asset.conrad.com/media10/add/160267/c1/-/gl/001503746IN01/informacije-1503746-joy-it-sbc-rfid-rc522-rfid-komplet-1-kos.pdf',physical_validation=False))
  put('fasteners.json',dict(inherited='assemblies/R31-simple/evidence/A14/fasteners.json',added=fasteners,printed_threads=False,owner_taps_holes=True))
  put('design-delta.json',dict(changed=sorted(changed),removed=removed,labels=label_records,part_count=len(prints),body_mm=[246,158,57]))
  put('output-inventory.json',dict(revision='R31-A15',bodies=G.rows(A.ROOT)));put('mesh-inventory.json',R.mesh_inventory(A.ROOT))
  recovery=cad.parent/'.local/A15-candidates';recovery.mkdir(parents=True,exist_ok=True)
  assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(recovery/'latest.f3d')))
  put('build-status.json',dict(state='candidate_saved',static_hits=len(hits),cable_hits=sum(len(r['hits']) for r in cable_results),card_hits=sum(len(r['hits']) for r in checks)))
  A.APP.userInterface.messageBox('A15 candidate saved; review mounting and clearance evidence.')
 except Exception:
  put('build-status.json',dict(state='failed',error=traceback.format_exc()));A.APP.userInterface.messageBox(traceback.format_exc())
