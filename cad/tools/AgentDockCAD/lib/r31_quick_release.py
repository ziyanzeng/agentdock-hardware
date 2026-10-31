"""Restore serviceable covers and make a recessed, connector-sized USB opening."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion
TARGET='assemblies/R31-simple/native/AgentDock_R31_A14_QuickRelease_RecessedUSB.f3d'

def run(ns):
 A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
 out=cad/'assemblies/R31-simple/evidence/A14';out.mkdir(parents=True,exist_ok=True);(out/'stl').mkdir(exist_ok=True)
 R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H
 S=ns['load']('r30_shell');S.A,S.C,S.H,S.M=A,C,H,M
 F=ns['load']('r30_flip_mount');F.A,F.C,F.H,F.M,F.S=A,C,H,M,S
 sig=ns['load']('r30_shell_check').signature
 def put(n,v):(out/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
 def progress(stage):put('build-status.json',dict(state='running',stage=stage));adsk.doEvents()
 def yz(profile,x,length):return S.yz_prism(profile,x,length)
 def side(q,right):
  if right:
   t=core.Matrix3D.create();t.setCell(0,0,-1);t.setCell(0,3,24.6);assert M.transform(q,t)
  return q
 def clip(right,rear,release=0):
  if rear:
   # A straight rear tongue clears the nearby idler; its root is on the back corner pad.
   pts=[(3+release*(i/25)**2*(3-i/25)/2,57-18*i/25) for i in range(26)]
   b=H.polygon(pts+[(x+1.2,z) for x,z in reversed(pts)],0,6)
   t=core.Matrix3D.create();t.setWithCoordinateSystem(A.point(0,149.5,0),core.Vector3D.create(1,0,0),core.Vector3D.create(0,0,1),core.Vector3D.create(0,1,0));assert M.transform(b,t)
   profile=[(3+release,39),(1.2+release,40.8),(1.2+release,42.2),(2+release,42.2),(3+release,43.2),(3.1+release,43.2),(3.1+release,39)]
   q=H.polygon(profile,0,6);assert M.transform(q,t);H.union(b,q)
   H.union(b,H.box(3,149.5,56.9,1.2,6,.2))
  else:
   pts=[(3+release*(i/30)**2*(3-i/30)/2,45+i) for i in range(31)]
   b=H.polygon(pts+[(x+1.2,y) for x,y in reversed(pts)],57,4)
   H.union(b,H.box(3,44.6,57,1.2,.8,4));H.union(b,H.box(3+release,74.9,51.8,1.2,6.1,9.2))
   profile=[(3+release,51.8),(1.2+release,53.6),(1.2+release,55),(2+release,55),(3+release,56),(3.1+release,56),(3.1+release,51.8)]
   q=H.polygon(profile,0,6);t=core.Matrix3D.create();t.setWithCoordinateSystem(A.point(0,75,0),core.Vector3D.create(1,0,0),core.Vector3D.create(0,0,1),core.Vector3D.create(0,1,0));assert M.transform(q,t);H.union(b,q)
  return side(b,right)
 def cover_shape(original,rear,release=0):
  b=M.copy(original)
  for right in (False,True):
   if rear:H.union(b,side(H.box(0,149.5,57,6,8.5,4),right))
   else:H.cut(b,side(H.box(2.4,45.4,56.9,3.6,36.2,4.2),right))
   H.union(b,clip(right,rear,release))
   if not rear:H.union(b,side(H.box(2.3,88,53.5,1.2,6,3.6),right))
  return b
 try:
  progress('preserve the open A13 review and copy the registered revision')
  if A.APP.documents.count:
   C.activate();d=A.APP.activeDocument
   if d.name.startswith('AgentDock_R31_A14_'):
    dest=cad.parent/'.local/A14-working-preserved';dest.mkdir(parents=True,exist_ok=True)
    assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(dest/('working-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d'))))
    assert d.close(False)
  if A.APP.documents.count:
   C.activate();d=A.APP.activeDocument
   if A.ROOT.occurrences.count:
    assert d.name.startswith('AgentDock_R31_A13_InternalNFC_ScrewMount'), 'An unrelated design is open; preserve it'
    dest=cad.parent/'.local/A14-user-review-preserved';dest.mkdir(parents=True,exist_ok=True);file=dest/('A13-review-'+datetime.now(timezone.utc).strftime('%H%M%S')+'.f3d')
    assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(file)))
    expected=json.loads((cad/'assemblies/R31-simple/evidence/A13/output-inventory.json').read_text())['bodies']
    actual=[dict(path=o.fullPathName,name=b.name,bounds=H.bounds(b),volume_mm3=b.volume*1000,solid=b.isSolid,lumps=b.lumps.count) for o in A.ROOT.allOccurrences for b in o.bRepBodies]
    put('open-review-inventory.json',dict(bodies=actual))
    same=sig(actual)==sig(expected)
    put('user-review-preserved.json',dict(path=str(file.relative_to(cad.parent)),sha256=hashlib.sha256(file.read_bytes()).hexdigest(),geometry_matches_registered=same))
    assert same,'Open review has different geometry; recovery archived before continuing'
    assert d.close(False)
  tx=R.begin_revision(ns,'R31-A14',TARGET);put('transaction.json',tx);H.WORK=A.ROOT;A.colors();A.REPORT={}
  names={o.component.name:o for o in A.ROOT.occurrences};before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT)
  originals={k:M.copy(names[k].bRepBodies.item(0)) for k in ('AD-R30A34_BASE_L','AD-R30A14_FRONT_L','AD-R30A14_REAR_L')}
  base=M.copy(originals['AD-R30A34_BASE_L'])
  progress('four left/right cover clips and sidewall release windows')
  for right in (False,True):
   H.cut(base,side(H.box(-.1,74.6,51.4,2.2,6.8,4),right))
   H.cut(base,side(H.box(-.1,149.1,38.6,2.2,6.8,4),right))
  progress('recess the USB wall and narrow the opening around the receptacle')
  # Close the old 19x10 aperture before forming an inward pocket, with a 1.2 mm inner bezel.
  H.union(base,H.box(0,27,4.315,5.8,26,18))
  footprint=H.polygon([(-.1,28.9), (4.6,31.7),(4.6,46.3),(-.1,49.1)],0,30)
  vertical=H.polygon([(-.1,6.215),(4.6,8.915),(4.6,17.715),(-.1,20.415)],0,30)
  t=core.Matrix3D.create();t.setWithCoordinateSystem(A.point(0,24,0),core.Vector3D.create(1,0,0),core.Vector3D.create(0,0,1),core.Vector3D.create(0,1,0));assert M.transform(vertical,t)
  assert M.booleanOperation(footprint,vertical,fusion.BooleanTypes.IntersectionBooleanType);H.cut(base,footprint)
  # Rounded Type-C aperture, 9.6 wide x 4.1 high, centered on the current native connector.
  hole=H.box(4.5,36.25,11.265,1.5,5.5,4.1)
  for y in (36.25,41.75):H.union(hole,M.createCylinderOrCone(A.point(4.5,y,13.315),.205,A.point(6,y,13.315),.205))
  H.cut(base,hole)
  progress('top screws into plain tapping pilot holes; replace all former nuts')
  removed=[]
  for name,o in list(names.items()):
   if name.startswith(('AD-R31_A13_MAIN_FASTENER_','AD-R31_A13_VOICE_FASTENER_')):removed.append(name);assert o.deleteMe()
  fasteners=[]
  def screw(board,index,x,y,top,d,pilot):
   o,c=A.component(f'AD-R31_A14_{board}_SCREW_{index}','NONPRINTABLE_THREAD_ROOT_AND_HEAD_ENVELOPE')
   z=top+1.51;q=H.cyl(x,y,z-8,pilot/2-.02,8.01);H.union(q,H.cyl(x,y,z,3 if d==3 else 2.5,2.4 if d==3 else 2.1))
   C.writebody(c,f'M{d:g}x8_screw_threads_omitted',q,'gray')
   fasteners.append(dict(board=board,center_mm=[x,y],support_top_mm=top,screw=f'M{d:g}x8',pilot_diameter_mm=pilot,pilot_depth_mm=10 if board.startswith('PANEL') else top,pilot_bottom_mm=40.4 if board.startswith('PANEL') else 0,thread_engagement_mm=6.49,thread_geometry='head and thread-root envelope only; tap manually after printing'))
  for board,xs,ys,top,d,pilot in (('MAIN',(13,103),(14,64),10,3,2.5),('VOICE',(141,193),(14,66),12,2.5,2.05)):
   for i,(x,y) in enumerate([(x,y) for x in xs for y in ys],1):
    H.union(base,H.cyl(x,y,0,3.5,top));H.cut(base,H.cyl(x,y,-.1,pilot/2,top+.2));screw(board,i,x,y,top,d,pilot)
  # Edge stops locate each board while allowing the main board to slide left into USB.
  for y in (20,56):H.union(base,H.box(5.8,y,2.9,2,4,8.4))
  H.union(base,H.box(60,7,2.9,6,1.8,8.4))
  for y in (25,50):H.union(base,H.box(134.8,y,2.9,2,4,10.4))
  H.union(base,H.box(163,8,2.9,6,1.8,10.4))
  beam=M.copy(names['AD-R31_CONTROL_BEAM_1'].bRepBodies.item(0))
  for n,x in enumerate((41,123,205,164),1):
   for i,xx in enumerate((x-12,x+12),1):
    H.cut(beam,H.cyl(xx,25,50.4,1.3,2));H.cut(beam,H.cyl(xx,25,40.3,1.025,10.2));screw(f'PANEL{n}',i,xx,25,50.4,2.5,2.05)
   # Two short left stops and a rear stop register the 30 mm square without printed pins.
   for y in (20,31):H.union(beam,H.box(x-17,y,49.3,1.8,3,2.5))
   H.union(beam,H.box(x-3,35.9,49.3,6,6.3,1.1));H.union(beam,H.box(x-3,40.2,50.3,6,2,1.5))
  put('fasteners.json',dict(fasteners=fasteners,removed_nut_hardware=removed,printed_threads=False,owner_taps_holes=True,pilot_reference='https://guhring.com/ProductsServices/SizeDetails?EDP=9008150025000'))
  changed={'AD-R31_CONTROL_BEAM_1':beam,'AD-R30A34_BASE_L':base,'AD-R30A14_FRONT_L':cover_shape(originals['AD-R30A14_FRONT_L'],False),'AD-R30A14_REAR_L':cover_shape(originals['AD-R30A14_REAR_L'],True)}
  for name,b in changed.items():
   assert b.isSolid and b.lumps.count==1,(name,b.lumps.count)
   o=names[name];q=M.copy(b);t=o.transform2.copy();assert t.invert();assert M.transform(q,t);R.replace_body_in_place(o.component.bRepBodies.item(0),q);o.component.attributes.add('AgentDock','modified_revision','R31-A14')
  progress('check changed geometry, clip release and USB cable access')
  fixed=S.visible();hits=[]
  for name in changed:
   row=next(r for r in fixed if r[0].startswith(name+':'));hits+=F.pairs([row],[r for r in fixed if r[0]!=row[0]])
  put('static-interference.json',dict(hits=hits,physical_validation=False))
  checks=[]
  for rear,label in ((False,'FRONT'),(True,'REAR')):
   own='AD-R30A14_'+label+'_L:'
   for right in (False,True):
    for i in range(13):
     d=i*.1;b=clip(right,rear,d);checks.append(dict(name=f'{label}_{right}_release_{d:.1f}',hits=F.pairs([('deflected clip',b,H.bounds(b))],[r for r in fixed if not r[0].startswith(own)])))
   b=cover_shape(originals[own[:-1]],rear,1.2)
   carriers=('AD-R31_NFC_GUIDE_','AD-R30A25_READER_FRAME_','AD-R30A25_READER_PCB_','AD-R31_A12_RC522_','AD-R31_A13_RC522_')
   moving=[('released cover',b,H.bounds(b))]+([r for r in fixed if r[0].startswith(carriers)] if not rear else [])
   exclusions=(own,'AD-R31_NFC_CARD_','AD-R31_A12_NFC_CARD_')+(carriers if not rear else ())
   rest=[r for r in fixed if not r[0].startswith(exclusions)]
   lift=20 if rear else 60
   samples=[(0,0,i*2) for i in range(lift//2+1)]+[(0,(1 if rear else -1)*i*4,lift) for i in range(1,31)]
   for delta in samples:
    moved=[(name,H.moved(M.copy(q),*delta),None) for name,q,bb in moving];moved=[(name,q,H.bounds(q)) for name,q,_ in moved]
    checks.append(dict(name=f'{label}_withdraw_{delta}',hits=F.pairs(moved,rest)))
   adsk.doEvents()
  put('cover-release.json',dict(pass_all=not any(r['hits'] for r in checks),checks=checks,prescribed_deflection_mm=1.2,front_beam_length_mm=30,rear_tongue_length_mm=18,thickness_mm=1.2,force_and_fatigue_verified=False,removal='Both covers release at LEFT/RIGHT side windows. Remove cards, disconnect readers, lift front cover with reader carriers 60mm before pulling forward; lift rear cover 20mm before moving rearward.'))
  # Check the whole PCB assembly sliding into the port; screws are installed afterwards.
  main=[r for r in fixed if r[0].startswith(('AD-PCB-MAIN_','AD-R21_USB_')) or r[0].startswith('AD-EC-') and ('mainboard' in r[0] or '_MAIN_' in r[0])]
  main_names={r[0] for r in main};rest=[r for r in fixed if r[0] not in main_names and not r[0].startswith(('AD-R31_A14_MAIN_SCREW_','AD-R30A14_FRONT_L:','AD-R31_PANEL_','AD-R31_CONTROL_BEAM_1:','AD-R31_A14_PANEL'))]
  installation=[]
  for dx,dz in [(.9,z) for z in (52,40,25,10,2,0)]+[(v,0) for v in (.9,.6,.3,0)]:
   moved=[(name,H.moved(M.copy(q),dx,0,dz),None) for name,q,bb in main];moved=[(name,q,H.bounds(q)) for name,q,_ in moved]
   installation.append(dict(offset_mm=[dx,0,dz],hits=F.pairs(moved,rest)))
  put('pcb-installation.json',dict(main_slide_x_mm=.9,checks=installation,pass_all=not any(r['hits'] for r in installation),pcb_layouts_unchanged=True,physical_validation=False))
  plug=H.box(-30,32,9.315,34.3,14,8);usb_hits=F.pairs([('nominal plug overmold',plug,H.bounds(plug))],[r for r in fixed if r[0].startswith('AD-R30A34_BASE_L:')])
  put('usb-recess.json',dict(aperture_mm=[9.6,4.1],center_yz_mm=[39,13.315],recess_face_x_mm=4.6,bezel_thickness_mm=1.2,receptacle_front_x_mm=5.49,nominal_plug_overmold_mm=[14,8],plug_overmold_front_x_mm=4.3,hits=usb_hits,actual_cable_unmeasured=True,native_reference='AD-PCB-MAIN_R04_ACTUAL/USB_C_Receptacle_GCT_USB4085',manufacturer_drawing='https://gct.co/files/drawings/usb4085.pdf'))
  routes=json.loads((cad/'assemblies/R31-simple/evidence/A12/cable-candidates.json').read_text())['routes'];selected={r['id'] for r in json.loads((cad/'assemblies/R31-simple/evidence/A12/selected-cables.json').read_text())['routes']};cables=[]
  for route in routes:
   if route['id'] not in selected:continue
   ch=[]
   for b in route['boxes']:
    q=M.createBox(core.OrientedBoundingBox3D.create(A.point(*b['center']),core.Vector3D.create(*b['d']),core.Vector3D.create(*b['w']),*[v/10 for v in b['size']]))
    ch+=F.pairs([(route['id'],q,H.bounds(q))],[r for r in fixed if r[0].split(':')[0] in changed])
   cables.append(dict(id=route['id'],hits=ch))
  put('cable-clearance.json',dict(unchanged_reference_meshes=meshes==R.mesh_inventory(A.ROOT),changed_solids_checked=cables,physical_validation=False))
  after=G.rows(A.ROOT);unchanged=lambda rows:[r for r in rows if r['path'].split(':')[0] not in changed and not r['path'].startswith(('AD-R31_A13_MAIN_FASTENER_','AD-R31_A13_VOICE_FASTENER_','AD-R31_A14_'))]
  assert sig(unchanged(before))==sig(unchanged(after))
  parts=json.loads((cad/'assemblies/R31-simple/evidence/A13/parts.json').read_text())['parts']
  for row in parts:
   name=row['path'].split(':')[0]
   if name not in changed:continue
   b=names[name].bRepBodies.item(0);file=out/'stl'/(row['id']+'.stl');opt=A.DESIGN.exportManager.createSTLExportOptions(b,str(file));opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh;assert A.DESIGN.exportManager.execute(opt)
   row.update(source_stl=str(file.relative_to(cad)),source_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),bounds_mm=H.bounds(b))
  put('parts.json',dict(parts=parts));put('output-inventory.json',dict(revision='R31-A14',bodies=after));put('mesh-inventory.json',meshes)
  put('design-delta.json',dict(changed_components=list(changed),all_other_native_solids_unchanged=True,removed_hardware=removed,new_top_screw_count=16,mesh_geometry_unchanged=meshes==R.mesh_inventory(A.ROOT),body_mm=[246,158,57],integral_cover_clip_count=4,no_cover_base_glue=True,print_part_count=128,physical_validation=False))
  assert A.DESIGN.exportManager.execute(A.DESIGN.exportManager.createFusionArchiveExportOptions(str(out/'a14-working-candidate.f3d')))
  put('build-status.json',dict(state='candidate_saved',static_hits=len(hits),clip_motion_hits=sum(len(r['hits']) for r in checks),usb_hits=len(usb_hits),cable_hits=sum(len(r['hits']) for r in cables)))
  A.APP.userInterface.messageBox('A14 candidate saved; inspect clip and USB evidence before finalizing.')
 except Exception:
  put('build-status.json',dict(state='failed',error=traceback.format_exc()));A.APP.userInterface.messageBox(traceback.format_exc())
