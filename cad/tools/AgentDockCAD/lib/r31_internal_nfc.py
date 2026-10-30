"""Widen the enclosure for buried readers and reversible main/voice PCB fasteners."""
from pathlib import Path
import hashlib,json,math,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion
TARGET='assemblies/R31-simple/native/AgentDock_R31_A13_InternalNFC_ScrewMount.f3d'

def run(ns):
 A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
 out=cad/'assemblies/R31-simple/evidence/A13';out.mkdir(parents=True,exist_ok=True);(out/'stl').mkdir(exist_ok=True)
 R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H
 S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
 F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
 parts=json.loads((cad/'assemblies/R31-simple/evidence/A12/parts.json').read_text())['parts']
 prints={r['path']:dict(r) for r in parts};print_bodies={};names={};handled=set();rigid=[];label_records=[]
 font=ns['load']('r31_part_labels').FONT
 def put(n,v):(out/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
 def progress(stage):put('build-status.json',dict(state='running',stage=stage));adsk.doEvents()
 def occ(n):return names[n]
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
  o.component.attributes.add('AgentDock','modified_revision','R31-A13')
  if code:o.component.attributes.add('AgentDock','assembly_id',code)
  if o.fullPathName in prints:
   prints[o.fullPathName]['assembly_code']=code or prints[o.fullPathName]['assembly_code'];print_bodies[o.fullPathName]=o.bRepBodies.item(0)
  return b

 def hexagon(x,y,z,af,h):
  r=af/math.sqrt(3)
  return H.polygon([(x+r*math.cos(k*math.pi/3),y+r*math.sin(k*math.pi/3)) for k in range(6)],z,h)
 try:
  progress('copy verified A12')
  ns['load']('cloud_sync').close_launcher(A.APP)
  tx=R.begin_revision(ns,'R31-A13',TARGET);put('transaction.json',tx);H.WORK=A.ROOT;A.colors();A.REPORT={}
  names={o.component.name:o for o in A.ROOT.occurrences};before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT)
  progress('move display group rearward by 34 mm')
  for name,o in names.items():
   rear=name.startswith(('AD-R18_MOTOR_','AD-R19_','AD-R20_','AD-R25_','AD-R26_','AD-R30A16_HALL_','AD-R30A21_DRIVER_','AD-R31_FLIP_','AD-R31_HALL_','AD-R31_A12_S')) or (name.startswith('AD-EC-') and ('probe' in name or 'SLOT' in name))
   if rear or name=='AD-R30A14_REAR_L' or name.startswith(('AD-MP-080_FOOT_2_','AD-MP-080_FOOT_4_')):translated(o,(0,34,0))
   if name.startswith(('AD-MP-080_FOOT_1_','AD-MP-080_FOOT_3_')):translated(o,(0,16,0))
   if name.startswith(('AD-R30A25_READER_PCB_','AD-R31_A12_RC522_')):translated(o,(0,25,-16))
  progress('extend integral base and replace PCB pegs with through-bolts')
  old=M.copy(occ('AD-R30A34_BASE_L').bRepBodies.item(0))
  base=intersect(old,H.box(-1,-1,-3,248,76,61))
  H.union(base,H.moved(intersect(old,H.box(-1,75,-3,248,51,61)),0,34,0))
  H.union(base,H.box(0,74.9,0,246,34.2,3))
  for x in (0,244):H.union(base,H.box(x,74.9,2.9,2,34.2,54.1))
  fasteners=[]
  for board,xs,ys,top,dia,af,nh,ln,hd,hh in (('MAIN',(13,103),(14,64),10,3,5.5,2.4,12,6,2.4),('VOICE',(141,193),(14,66),12,2.5,5,2,14,5,2.1)):
   for index,(x,y) in enumerate([(x,y) for x in xs for y in ys],1):
    H.cut(base,H.cyl(x,y,top,1.6,2))
    H.cut(base,H.cyl(x,y,-.1,(dia+.4)/2,top+.2))
    H.cut(base,hexagon(x,y,-.1,af+.4,nh+.3))
    o,c=A.component(f'AD-R31_A13_{board}_FASTENER_{index}','NONPRINTABLE_PURCHASED_FASTENER_ENVELOPE')
    ztop=top+1.51;screw=H.cyl(x,y,ztop-ln,dia/2,ln+.01);H.union(screw,H.cyl(x,y,ztop,hd/2,hh))
    C.writebody(c,f'M{dia:g}x{ln}_pan_head_screw',screw,'gray')
    nut=hexagon(x,y,.2,af,nh);H.cut(nut,H.cyl(x,y,.1,dia/2+.01,nh+.2));C.writebody(c,f'M{dia:g}_hex_nut',nut,'gray')
    fasteners.append(dict(board=board,center_mm=[x,y],support_z_mm=top,pcb_top_z_mm=ztop,screw=f'M{dia:g}x{ln}',nut_af_mm=af,nut_height_mm=nh,pocket_af_mm=af+.4,pocket_depth_mm=nh+.2,shaft_clearance_diameter_mm=dia+.4,tip_z_mm=ztop-ln))
  beam=M.copy(occ('AD-R31_CONTROL_BEAM_1').bRepBodies.item(0))
  for x in (5,113,229):
   H.union(base,H.cyl(x,24,40.35,.9,1.85));H.cut(beam,H.cyl(x,24,40.3,1.1,2.1))
  replace('AD-R31_CONTROL_BEAM_1',beam)
  replace('AD-R30A34_BASE_L',base)
  front=H.box(0,0,57,246,106,4)
  for x in (41,123,205,164):H.cut(front,H.box(x-15.2,9.8,56.9,30.4,30.4,4.2))
  for n,x in enumerate((41,123,205)):
   y=79 if n==1 else 90
   H.cut(front,H.box(x-16.3,y-.2,56.9,32.6,3.68,4.2))
   H.cut(front,H.box(7.9+82*n,103.7,56.9,4.4,2.4,4.2))
  replace('AD-R30A14_FRONT_L',front,'B-1')
  progress('buried reader guides and longer centered-tag cards')
  for n,x in enumerate((41,123,205)):
   i=n+1;y=79 if n==1 else 90;back=y+3.48 if n==1 else y-2.2
   guide=H.box(x-19,back,12.6,38,2,44.4)
   H.union(guide,H.box(x-19,y+.2 if n==1 else y-.2,12.6,38,3.28,2.4))
   for xx in (x-19,x+16.3):H.union(guide,H.box(xx,y+.2 if n==1 else y-.2,14.9,2.7,3.28,42.1))
   replace(f'AD-R31_NFC_GUIDE_{i}',guide,f'H-{i}',[[1,0,0],[0,0,1],[0,1 if n==1 else -1,0]])
   replace(f'AD-R30A25_READER_FRAME_S{i}',H.box(x-19,y-4.2 if n==1 else y+5.08,10,38,2.4,47),f'L-{i}',[[1,0,0],[0,0,1],[0,-1 if n==1 else 1,0]])
   for side in (0,1):
    yy=y+1.64*side;q=H.box(x-16,yy,15,32,1.64,58)
    H.cut(q,cy(x,y+.64 if side==0 else y+1.63,30,13,1.01))
    for dx,dz in ((12.5,0),(-12.5,0),(0,12.5),(0,-12.5)):
     H.union(q,H.box(x+dx-.6,y+.63 if side==0 else y+1.94,30+dz-.6,1.2,.71,1.2))
    for xx,zz in ((x-13.8,64),(x+13.8,18)):
     if side==0:H.union(q,cy(xx,y+1.60,zz,.6,.54))
     else:H.cut(q,cy(xx,y+1.63,zz,.8,.72))
    name=f'AD-R31_NFC_CARD_{i}' if side==0 else f'AD-R31_A12_NFC_CARD_{i}_B'
    replace(name,q,f'K-{i}'+('A' if side==0 else 'B'),[[1,0,0],[0,0,1],[0,-1 if side==0 else 1,0]],cell=.55)
   o,c=A.component(f'AD-R31_A13_RC522_{i}_COMPONENT_RESERVE','NONPRINTABLE_UNMEASURED_COMPONENT_RESERVE')
   # Electronics occupy the header end, opposite the offset antenna footprint.
   bx=x+23 if n<2 else x-36
   C.writebody(c,'Nominal_3mm_header_end_components',H.box(bx,y+3.28 if n==1 else y+.28,12,13,3,36),'gray')
  progress('check native interfaces and existing FFC routes')
  fixed=S.visible();pnames=set(prints);new=[r for r in fixed if r[0].rsplit('/',1)[0] in pnames];hits=[]
  for j,row in enumerate(new):
   hits+=F.pairs([row],[r for r in fixed if r[0]!=row[0] and (r not in new or new.index(r)>j)])
   if j%10==0:adsk.doEvents()
  reserves=[r for r in fixed if r[0].startswith(('AD-R30A25_READER_PCB_','AD-R31_A12_RC522_','AD-R31_A13_RC522_','AD-R31_A13_MAIN_FASTENER_','AD-R31_A13_VOICE_FASTENER_'))]
  for row in reserves:
   hits+=F.pairs([row],[r for r in fixed if r[0]!=row[0] and r not in new and r[0].split('/')[0]!=row[0].split('/')[0] and not (row[0].startswith('AD-R31_A12_RC522_') and r[0].startswith('AD-R30A25_READER_PCB_'))])
  put('static-interference.json',dict(hits=hits,physical_validation=False))
  cable_results=[]
  routes=json.loads((cad/'assemblies/R31-simple/evidence/A12/cable-candidates.json').read_text())['routes']
  selected={r['id'] for r in json.loads((cad/'assemblies/R31-simple/evidence/A12/selected-cables.json').read_text())['routes']}
  changed_paths=handled|{o.component.name for o in A.ROOT.occurrences if o.component.name.startswith('AD-R31_A13_')}
  for route in routes:
   if route['id'] not in selected:continue
   ch=[]
   for b in route['boxes']:
    q=M.createBox(core.OrientedBoundingBox3D.create(A.point(*b['center']),core.Vector3D.create(*b['d']),core.Vector3D.create(*b['w']),*[v/10 for v in b['size']]))
    ch+=F.pairs([(route['id'],q,H.bounds(q))],[r for r in fixed if r[0].split(':')[0] in changed_paths])
   cable_results.append(dict(id=route['id'],hits=ch))
  put('cable-clearance.json',dict(unchanged_reference_meshes=meshes==R.mesh_inventory(A.ROOT),changed_solids_checked=cable_results,physical_validation=False))
  checks=[]
  for n,x in enumerate((41,123,205)):
   i=n+1;y=79 if n==1 else 90;q=H.box(x-16,y,15,32,3.28,150)
   checks.append(dict(name=f'card_{i}_withdrawal',hits=F.pairs([('card',q,H.bounds(q))],[r for r in fixed if not r[0].startswith((f'AD-R31_NFC_CARD_{i}:',f'AD-R31_A12_NFC_CARD_{i}_B:'))])))
  for row in fasteners:
   x,y=row['center_mm'];q=H.cyl(x,y,row['pcb_top_z_mm']+3,3,100)
   rest=[r for r in fixed if not r[0].startswith(('AD-R30A14_FRONT_L:','AD-R31_PANEL_'))]
   checks.append(dict(name=f"{row['board']}_{x}_{y}_driver_access_cover_and_controls_removed",hits=F.pairs([('driver',q,H.bounds(q))],rest)))
  for name,x,y,w,h,z in (('MAIN',8,9,100,60,10),('VOICE',137,10,60,60,12)):
   q=H.box(x,y,z,w,h,110)
   excluded=('AD-R30A14_FRONT_L:','AD-R31_PANEL_','AD-R31_CONTROL_BEAM_1:','AD-R31_A13_MAIN_FASTENER_','AD-R31_A13_VOICE_FASTENER_')
   excluded+=('AD-PCB-MAIN_','AD-R21_USB_','AD-EC-') if name=='MAIN' else ('AD-R31_VOICE_A_R31:',)
   checks.append(dict(name=name+'_PCB_vertical_service_envelope_cables_disconnected',hits=F.pairs([('PCB removal',q,H.bounds(q))],[r for r in fixed if not r[0].startswith(excluded)])))
  put('assembly-reserves.json',dict(checks=checks,pass_all=not any(r['hits'] for r in checks),physical_validation=False))
  put('fasteners.json',dict(fasteners=fasteners,thread_geometry='nominal envelopes; no printed threads',assembly='Insert hex nuts from underside and hold during first screw engagement; remove cover/control panels before PCB maintenance.',pcb_sources=['pcb/agentslot_g431.kicad_pcb','pcb/r31/voice-a/voice-a.kicad_pcb'],physical_validation=False))
  progress('export 128 printable bodies')
  for path,row in prints.items():
   o=next(o for o in A.ROOT.allOccurrences if o.fullPathName==path);b=o.bRepBodies.item(0);file=out/'stl'/(row['id']+'.stl')
   opt=A.DESIGN.exportManager.createSTLExportOptions(b,str(file));opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh;assert A.DESIGN.exportManager.execute(opt)
   row.update(source_stl=str(file.relative_to(cad)),source_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),bounds_mm=H.bounds(b))
  put('parts.json',dict(parts=list(prints.values())))
  put('output-inventory.json',dict(revision='R31-A13',bodies=G.rows(A.ROOT)));put('mesh-inventory.json',R.mesh_inventory(A.ROOT))
  put('design-delta.json',dict(body_mm=[246,158,57],cover_top_z_mm=61,display_top_z_mm=115,reader_z_mm=[10,50],reader_roof_clearance_mm=7,reader_lane_y_mm=[71.82,100.46],display_shift_y_mm=34,card_mm=[32,58,3.28],card_grip_above_cover_mm=12,rigid_moves=rigid,labels=label_records,physical_validation=False))
  assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(out/'a13-working-candidate.f3d')))
  put('build-status.json',dict(state='candidate_saved',static_hits=len(hits),cable_hits=sum(len(r['hits']) for r in cable_results),assembly_hits=sum(len(r['hits']) for r in checks)))
  A.APP.userInterface.messageBox('A13 candidate saved. Inspect evidence before finalizing.')
 except Exception:
  put('build-status.json',dict(state='failed',error=traceback.format_exc()));A.APP.userInterface.messageBox(traceback.format_exc())
