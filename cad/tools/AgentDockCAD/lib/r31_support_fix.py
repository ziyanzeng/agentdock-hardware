"""Plate 02 field repair: continuous NFC ribs, rear header relief and open Hall clamps."""
import hashlib,json,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion
TARGET='assemblies/R31-simple/native/AgentDock_R31_A20_Plate02_ServiceableMounts.f3d'

def run(ns,finish=False):
 A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'));out=cad/'assemblies/R31-simple/evidence/A20';(out/'stl').mkdir(parents=True,exist_ok=True)
 R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H;sig=ns['load']('r30_shell_check').signature
 S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
 F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
 def put(n,v):(out/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
 def read(n):return json.loads((out/n).read_text(encoding="utf-8"))
 def progress(s):put('build-status.json',dict(state='running',stage=s));adsk.doEvents()
 def photo(n,eye,target,ext):
  cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(*eye);cam.target=A.point(*target);cam.upVector=core.Vector3D.create(0,0,1);cam.setExtents(*ext);cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam;adsk.doEvents();A.APP.activeViewport.refresh();assert A.APP.activeViewport.saveAsImageFile(str(out/(n+'.png')),1800,1200)
 def replace(name,q):
  assert q.isSolid and q.lumps.count==1,(name,q.lumps.count)
  o=names[name];t=o.transform2.copy();assert t.invert();assert M.transform(q,t);R.replace_body_in_place(o.component.bRepBodies.item(0),q);changed.append(name)
 def cx(x,y,z,r,l):return M.createCylinderOrCone(A.point(x,y,z),r/10,A.point(x+l,y,z),r/10)
 def block(code,lo,hi,reason):blocks.append(dict(code=code,min_mm=lo,max_mm=hi,reason=reason))
 try:
  if finish:
   C.activate();assert A.APP.activeDocument.name.startswith('AgentDock_R31_A20_');assert read('build-status.json')['state']=='review_ready';assert sig(G.rows(A.ROOT))==sig(read('output-inventory.json')['bodies']);put('export.json',R.finish_revision(ns,read('transaction.json')));assert A.APP.activeDocument.close(False)
   assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/TARGET)));C.activate();assert sig(G.rows(A.ROOT))==sig(read('output-inventory.json')['bodies']);assert R.mesh_inventory(A.ROOT)==read('mesh-inventory.json');assert A.APP.activeDocument.close(False);put('finalize-status.json',dict(state='complete',native_reopen_equal=True,physical_validation=False));A.APP.userInterface.messageBox('A20 native saved and reopened; 01/03 geometry unchanged.');return
  if A.APP.activeDocument and A.APP.activeDocument.name.startswith('AgentDock_R31_A20_'):
   assert not (cad/TARGET).exists();recovery=cad.parent/'.local/A20-candidate.f3d';C.activate();assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(recovery)));assert A.APP.activeDocument.close(False)
  if A.APP.activeDocument and A.APP.activeDocument.name.startswith('AgentDock_R31_A19_'):
   assert read('probe.json')['differences']==[];assert A.APP.activeDocument.close(False)
  tx=R.begin_revision(ns,'R31-A20',TARGET);put('transaction.json',tx);H.WORK=A.ROOT;A.colors();before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT);names={o.component.name:o for o in A.ROOT.occurrences};changed=[];blocks=[];details=[]
  parts=json.loads((out.parent/'A19/parts.json').read_text(encoding="utf-8"))['parts'];colors=json.loads((out.parent/'A19/appearance-inventory.json').read_text(encoding="utf-8"))
  progress('continuous rear ribs and open header relief')
  for n,x in enumerate((41,123,205)):
   i=n+1;middle=n==1;sign=-1 if middle else 1;y=79 if middle else 90;front=y if middle else y+3.28;back=y+3.48 if middle else y-2.2;left=x-20 if n<2 else x-40;hx=left+45 if n<2 else left+15
   q=M.copy(names[f'AD-R31_NFC_GUIDE_{i}'].bRepBodies.item(0))
   # Carry each pin root across the full rear plate instead of terminating at a 2x2 arm.
   x0=min(x-19,hx-2.5);x1=max(x+19,hx+2.5)
   ya=back if middle else back-2.4;yb=back+4.4 if middle else back+2
   for zz in (13,47):
    z0=12 if zz==13 else zz-2.5;H.union(q,H.box(x0,ya,z0,x1-x0,yb-ya,zz+2.5-z0))
   H.cut(q,M.copy(names[f'AD-R31_A13_RC522_{i}_COMPONENT_RESERVE'].bRepBodies.item(0)))
   replace(f'AD-R31_NFC_GUIDE_{i}',q)
   gy=back+6 if middle else back-4
   for xx in (x-13,x+13):block(f'H-{i}',[xx-2.1,gy-2.1,5.4],[xx+2.1,gy+2.1,9.6],'M2.5 foot through bore; no support')
   q=M.copy(names[f'AD-R30A25_READER_FRAME_S{i}'].bRepBodies.item(0))
   nx=left+42 if n<2 else left-.1;nw=18.1
   H.cut(q,H.box(nx,min(front+sign*1.5,front+sign*5),17,nw,3.5,26));replace(f'AD-R30A25_READER_FRAME_S{i}',q)
   fy=front+sign*7.8;fx=(x-11,x+9) if middle else (left+20,left+49)
   for xx in fx:block(f'L-{i}',[xx-2.1,fy-2.1,5.4],[xx+2.1,fy+2.1,9.6],'M2.5 foot through bore; no support')
   for zz in (13,47):block(f'L-{i}',[hx-2.1,min(front+sign*1.3,front+sign*5.1),zz-2.1],[hx+2.1,max(front+sign*1.3,front+sign*5.1),zz+2.1],'locating-pin socket; no support')
   details.append(dict(slot=i,rib_heights_mm=[3.5,5],rib_total_depth_mm=4.4,old_arm_section_mm=[2,2],new_arm_sections_mm=[[4.4,3.5],[4.4,5]],rear_header_opening_mm=[18,26,3.2],pins_and_holes_unchanged=True,base_foot_datums_unchanged=True))
  progress('open Hall clamps without counterbores')
  font=ns['load']('r31_part_labels').FONT
  for n in range(3):
   i=n+1;dx=82*n;q=M.copy(names[f'AD-R31_HALL_SHELF_{i}'].bRepBodies.item(0))
   # The upper overhanging lip and recessed shelf screw head become open edges.
   H.cut(q,H.box(76.94+dx,127.9,97.3,2,28.2,3.2))
   for yy in (117,134):
    H.cut(q,H.box(74.55+dx,yy-2.2,97.8,2.5,4.4,5))
    block(f'P-{i}',[68.1+dx,yy-2,97.7],[77.5+dx,yy+2,103],'M2 shelf through bore and open head seat; no support')
   for yy in (130,154):block(f'P-{i}',[70.5+dx,yy-1.5,94.5],[77.5+dx,yy+1.5,97.5],'M2 plain pilot bore; no support')
   # Keep the board-edge datums and bottom ledge, but leave the component-side channel open.
   replace(f'AD-R31_HALL_SHELF_{i}',q)
   p=H.box(78.49+dx,127.25,95.4,2.5,29.5,3.8)
   H.union(p,H.box(78.49+dx,132.75,84.1,2.5,18,2.4))
   H.union(p,H.box(78.49+dx,149.5,84.1,2.5,1.25,13))
   for yy in (130,154):
    H.union(p,H.box(78.49+dx,yy-2.75,93.3,2.5,5.5,5.9));H.cut(p,cx(78.3+dx,yy,96,1.15,3))
    b=M.copy(names[f'AD-R31_A15_HALL{i}_CLAMP_{yy}'].bRepBodies.item(0));H.moved(b,1.79,0,0);replace(f'AD-R31_A15_HALL{i}_CLAMP_{yy}',b)
    block(f'N-{i}',[78.1+dx,yy-1.8,94.2],[81.5+dx,yy+1.8,97.8],'M2 through bore; no support')
   # Reuse the clear top bar for the original engraved identifier.
   off=0;cell=.35
   for ch in f'N-{i}':
    for row,bits in enumerate(font[ch]):
     for col,v in enumerate(bits):
      if v=='1':H.cut(p,H.box(80.59+dx,134.3+(off+col)*cell,96.37+(6-row)*cell,.41,cell+.04,cell+.04))
    off+=len(font[ch][0])+1
   replace(f'AD-R30A16_HALL_KEEPER_S{i}',p)
  progress('check retained interfaces and export replacement solids')
  after=G.rows(A.ROOT);stable=lambda rr:[r for r in rr if r['path'].split(':')[0] not in changed];assert sig(stable(before))==sig(stable(after));assert meshes==R.mesh_inventory(A.ROOT)
  frozen=read('frozen-plates.json');assert all(hashlib.sha256((cad/f).read_bytes()).hexdigest()==sha for f,sha in frozen['files_sha256'].items())
  allrows=S.visible();changes=[r for r in allrows if r[0].split(':')[0] in changed];hits=[]
  for j,r in enumerate(changes):hits+=F.pairs([r],[v for v in allrows if v[0]!=r[0] and (v not in changes or changes.index(v)>j)])
  put('static-interference.json',dict(hits=hits,physical_validation=False));assert not hits,hits[:15]
  clearance=[]
  for i,x in enumerate((41,123,205),1):
   y=79 if i==2 else 90
   q=H.box(x-16,y,15,32,3.28,160);hh=F.pairs([('card_withdrawal',q,H.bounds(q))],[r for r in changes]);clearance.append(dict(slot=i,hits=hh))
  assert not any(v['hits'] for v in clearance),clearance
  for r in parts:
   if r['path'].split(':')[0] not in changed:continue
   b=names[r['path'].split(':')[0]].bRepBodies.item(0);file=out/'stl'/(r['id']+'.stl');opt=A.DESIGN.exportManager.createSTLExportOptions(b,str(file));opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh;assert A.DESIGN.exportManager.execute(opt);r.update(source_stl=str(file.relative_to(cad)),source_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),bounds_mm=H.bounds(b));t=names[r['path'].split(':')[0]].transform2.copy();assert t.invert();r['assembly_to_source_cm']=list(t.asArray())
  put('parts.json',dict(parts=parts));put('appearance-inventory.json',colors);put('support-blockers.json',blocks);put('output-inventory.json',dict(revision='R31-A20',bodies=after));put('mesh-inventory.json',meshes);put('card-clearance.json',clearance)
  put('design-delta.json',dict(changed_components=changed,reprint_codes=[f'{c}-{i}' for c in ('H','L','N','P') for i in (1,2,3)],reuse_plate02_codes=['D-3','E-3','R-1'],nfc=details,Hall_clamp_screws='Existing M2x8: head outside at X80.99 + station offset; pilot engagement 3.95mm',Hall_board_and_magnet_unchanged=True,all_other_native_solids_unchanged=True,ffc_meshes_unchanged=True,frozen_plates=[1,3,4,5],physical_validation=False))
  state=[(o,o.isLightBulbOn) for o in A.ROOT.occurrences]
  try:
   for o,_ in state:o.isLightBulbOn=o.component.name in ('AD-R31_NFC_GUIDE_1','AD-R30A25_READER_FRAME_S1','AD-R30A25_READER_PCB_S1')
   photo('nfc-front',(130,-40,100),(49,92,30),(10,6.67));photo('nfc-back',(130,220,100),(49,92,30),(10,6.67))
   for o,_ in state:o.isLightBulbOn=o.component.name in ('AD-R31_HALL_SHELF_1','AD-R30A16_HALL_KEEPER_S1')
   photo('hall-open-clamps',(150,80,130),(75,135,94),(8,5.33))
  finally:
   for o,on in state:o.isLightBulbOn=on
  photo('assembly-iso',(370,-230,260),(123,79,55),(37,24.67));R.check_current_only(A.ROOT,[]);put('build-status.json',dict(state='review_ready',physical_validation=False));A.APP.userInterface.messageBox('A20 ready: 12 replacement parts; pins face up, hole support blockers, open Hall brackets.')
 except Exception:
  put('build-status.json',dict(state='failed',error=traceback.format_exc()));A.APP.userInterface.messageBox(traceback.format_exc())
