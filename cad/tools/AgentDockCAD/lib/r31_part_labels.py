"""Engrave assembly IDs into shallow, locally thick faces of the A10 printed parts."""
from pathlib import Path
import hashlib
import json
import traceback
import adsk
import adsk.core as core
import adsk.fusion as fusion

TARGET='assemblies/R31-simple/native/AgentDock_R31_A11_AssemblyLabels.f3d'
DEPTH=.4
FONT={'A': ['01110', '10001', '10001', '11111', '10001', '10001', '10001'], 'B': ['11110', '10001', '10001', '11110', '10001', '10001', '11110'], 'C': ['01111', '10000', '10000', '10000', '10000', '10000', '01111'], 'D': ['11110', '10001', '10001', '10001', '10001', '10001', '11110'], 'E': ['11111', '10000', '10000', '11110', '10000', '10000', '11111'], 'F': ['11111', '10000', '10000', '11110', '10000', '10000', '10000'], 'G': ['01111', '10000', '10000', '10111', '10001', '10001', '01111'], 'H': ['10001', '10001', '10001', '11111', '10001', '10001', '10001'], 'J': ['00111', '00010', '00010', '00010', '10010', '10010', '01100'], 'K': ['10001', '10010', '10100', '11000', '10100', '10010', '10001'], 'L': ['10000', '10000', '10000', '10000', '10000', '10000', '11111'], 'M': ['10001', '11011', '10101', '10101', '10001', '10001', '10001'], 'N': ['10001', '11001', '11001', '10101', '10011', '10011', '10001'], 'P': ['11110', '10001', '10001', '11110', '10000', '10000', '10000'], 'R': ['11110', '10001', '10001', '11110', '10100', '10010', '10001'], 'T': ['11111', '00100', '00100', '00100', '00100', '00100', '00100'], '-': ['000', '000', '000', '111', '000', '000', '000'], '1': ['010', '110', '010', '010', '010', '010', '111'], '2': ['111', '001', '001', '111', '100', '100', '111'], '3': ['111', '001', '001', '111', '001', '001', '111'], '4': ['101', '101', '101', '111', '001', '001', '001']}


def dot(a,b):return sum(x*y for x,y in zip(a,b))


def run(ns):
 A,C,H,M,cad=(ns[k] for k in ('A','C','H','M','CAD'))
 out=cad/'assemblies/R31-simple/evidence/A11';out.mkdir(parents=True,exist_ok=True)
 (out/'stl').mkdir(exist_ok=True);(out/'labels').mkdir(exist_ok=True)
 def put(name,data):(out/name).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
 R=ns['load']('revision_copy');G=ns['load']('r30_service');G.H=H
 signature=ns['load']('r30_shell_check').signature
 plan=json.loads((cad/'assemblies/R31-simple/evidence/A11/label-plan.json').read_text(encoding='utf-8'))
 def world(p,axes):return [sum(p[i]*axes[i][j] for i in range(3)) for j in range(3)]
 def oriented_bounds(body,axes):
  bb=H.bounds(body);pts=[[dot(p,a) for a in axes] for p in [(x,y,z) for x in (bb['min'][0],bb['max'][0]) for y in (bb['min'][1],bb['max'][1]) for z in (bb['min'][2],bb['max'][2])]]
  return [min(p[i] for p in pts) for i in range(3)],[max(p[i] for p in pts) for i in range(3)]
 def box(x,y,z,w,h,d,axes):
  pts=[world((xx,yy,zz),axes) for xx in (x,x+w) for yy in (y,y+h) for zz in (z,z+d)]
  lo=[min(p[i] for p in pts) for i in range(3)];hi=[max(p[i] for p in pts) for i in range(3)]
  return H.box(*lo,*[hi[i]-lo[i] for i in range(3)])
 def intersection(a,b):
  q=M.copy(a)
  return q.volume*1000 if M.booleanOperation(q,M.copy(b),fusion.BooleanTypes.IntersectionBooleanType) else 0
 def glyph_rects(code,cell):
  rects=[];offset=0
  for ch in code:
   glyph=FONT[ch]
   for row,s in enumerate(glyph):
    col=0
    while col<len(s):
     if s[col]=='0':col+=1;continue
     start=col
     while col<len(s) and s[col]=='1':col+=1
     rects.append(((offset+start)*cell,(6-row)*cell,(col-start)*cell,cell))
   offset+=len(glyph[0])+1
  # Positive overlap joins diagonal pixels into printable recesses instead of
  # leaving non-manifold corner-only contacts in the exported mesh.
  return [(x,y,w+.08,h+.08) for x,y,w,h in rects],(offset-1)*cell+.08,7*cell+.08
 def union_area(rects):
  xs=sorted({v for x,y,w,h in rects for v in (x,x+w)});area=0
  for left,right in zip(xs,xs[1:]):
   mid=(left+right)/2;intervals=sorted((y,y+h) for x,y,w,h in rects if x<mid<x+w)
   end=None;length=0
   for bottom,top in intervals:
    length+=top-max(bottom,end if end is not None else bottom) if end is None or top>end else 0
    end=max(end if end is not None else top,top)
   area+=(right-left)*length
  return area
 try:
  put('build-status.json',{'state':'running'})
  ns['load']('cloud_sync').close_launcher(A.APP,require_empty=True)
  tx=R.begin_revision(ns,'R31-A11',TARGET)
  before=G.rows(A.ROOT);meshes=R.mesh_inventory(A.ROOT);records=[];changed=set()
  for row in plan['labels']:
   put('build-status.json',{'state':'running','current':row['code'],'completed':len(records)})
   occ=next(o for o in A.ROOT.occurrences if o.fullPathName==row['path']);assert occ.component.bRepBodies.count==1
   body=occ.component.bRepBodies.item(0);q=M.copy(body);axes=row['label_axes'];lo,hi=oriented_bounds(q,axes)
   rects,width,height=glyph_rects(row['code'],row['cell_mm']);margin=row.get('margin_mm',.8)
   candidates=[]
   for face in q.faces:
    plane=core.Plane.cast(face.geometry)
    if not plane:continue
    sign=-1 if face.isParamReversed else 1;normal=[sign*v for v in (plane.normal.x,plane.normal.y,plane.normal.z)]
    if dot(normal,axes[2])<.99999:continue
    fl,fh=oriented_bounds(face,axes);z=dot([v*10 for v in (plane.origin.x,plane.origin.y,plane.origin.z)],axes[2])
    if fh[0]-fl[0]>=width+2*margin-.001 and fh[1]-fl[1]>=height+2*margin-.001:candidates.append((face.area,fl,fh,z))
   placement=None
   for _,fl,fh,z in sorted(candidates,reverse=True):
    preferred=[lo[i]+row['preferred_xy_mm'][i] for i in range(2)]
    positions=[preferred]
    for iy in range(max(1,int((fh[1]-fl[1]-height-2*margin)/2)+1)):
     for ix in range(max(1,int((fh[0]-fl[0]-width-2*margin)/2)+1)):
      positions.append((fl[0]+margin+ix*2,fl[1]+margin+iy*2))
    for x,y in positions:
     if not(fl[0]+margin-.001<=x<=fh[0]-width-margin+.001 and fl[1]+margin-.001<=y<=fh[1]-height-margin+.001):continue
     guard=box(x-margin,y-margin,z-DEPTH-1.2,width+2*margin,height+2*margin,DEPTH+1.19,axes)
     if abs(intersection(q,guard)-guard.volume*1000)>.0001:continue
     air=box(x,y,z+.01,width,height,.5,axes)
     if intersection(q,air)>.0001:continue
     placement=(x,y,z);break
    if placement:break
   assert placement,('No suitable non-through marking patch',row['code'])
   x,y,z=placement;old_volume=q.volume*1000;old_bounds=H.bounds(q)
   for dx,dy,w,h in rects:H.cut(q,box(x+dx,y+dy,z-DEPTH,w,h,DEPTH+.01,axes))
   removed=union_area(rects)*DEPTH
   assert q.isSolid and q.lumps.count==1
   assert abs(old_volume-q.volume*1000-removed)<.001,(row['code'],'engraving volume')
   assert all(abs(H.bounds(q)[side][i]-old_bounds[side][i])<.00001 for side in ('min','max') for i in range(3))
   new=R.replace_body_in_place(body,q);occ.component.attributes.add('AgentDock','assembly_id',row['code']);occ.component.attributes.add('AgentDock','modified_revision','R31-A11')
   path=out/'stl'/(row['id']+'.stl');opt=A.DESIGN.exportManager.createSTLExportOptions(new,str(path));opt.unitType=fusion.DistanceUnits.MillimeterDistanceUnits;opt.meshRefinement=fusion.MeshRefinementSettings.MeshRefinementHigh
   assert A.DESIGN.exportManager.execute(opt)
   changed.add(row['path']);records.append(dict(row,stl=str(path.relative_to(cad)),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
     placement_in_label_axes_mm=placement,label_width_mm=width,label_height_mm=height,depth_mm=DEPTH,
     minimum_backing_mm=1.2,patch_edge_margin_mm=margin,removed_volume_mm3=removed,original_volume_mm3=old_volume,
     bounds_unchanged=True,stroke_rectangles_mm=rects))
   put('labels.json',{'revision':'R31-A11','labels':records,'physical_validation':False})
  assert len(records)==46
  after=G.rows(A.ROOT)
  assert signature([r for r in before if r['path'] not in changed])==signature([r for r in after if r['path'] not in changed])
  assert meshes==R.mesh_inventory(A.ROOT)
  put('output-inventory.json',{'revision':'R31-A11','bodies':after})
  put('checks.json',{'label_count':len(records),'all_bounds_unchanged':True,'subtractive_only':True,'minimum_local_backing_mm':1.2,
   'all_changed_bodies_single_solid':True,'all_other_geometry_summary_equal':True,'retained_mesh_equal':True,
   'NFC_pockets_unchanged':True,'PCB_and_FFC_unchanged':True,'physical_validation':False})
  cam=A.APP.activeViewport.camera;cam.viewOrientation=core.ViewOrientations.IsoTopRightViewOrientation;cam.isFitView=True;cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam
  adsk.doEvents();A.APP.activeViewport.refresh();A.APP.activeViewport.saveAsImageFile(str(out/'assembly-iso.png'),1800,1200)
  put('export.json',R.finish_revision(ns,tx))
  for row in records:
   for occ in A.ROOT.occurrences:occ.isLightBulbOn=occ.fullPathName==row['path']
   x,y,z=row['placement_in_label_axes_mm'];axes=row['label_axes'];center=world((x+row['label_width_mm']/2,y+row['label_height_mm']/2,z),axes)
   cam=A.APP.activeViewport.camera;cam.cameraType=core.CameraTypes.OrthographicCameraType;cam.eye=A.point(*[center[i]+axes[2][i]*60 for i in range(3)]);cam.target=A.point(*center);cam.upVector=core.Vector3D.create(*axes[1]);cam.setExtents(2.0,1.35);cam.isSmoothTransition=False;A.APP.activeViewport.camera=cam
   adsk.doEvents();A.APP.activeViewport.refresh();A.APP.activeViewport.saveAsImageFile(str(out/'labels'/(row['code']+'.png')),900,600)
  assert A.APP.activeDocument.close(False)
  assert A.APP.importManager.importToNewDocument(A.APP.importManager.createFusionArchiveImportOptions(str(cad/TARGET)))
  C.activate();assert signature(G.rows(A.ROOT))==signature(after);R.check_current_only(A.ROOT,[]);assert A.APP.activeDocument.close(False)
  (out/'executed-builder.py').write_bytes(Path(__file__).read_bytes());put('build-status.json',{'state':'complete','native_reopen_equal':True,'label_count':46})
  A.APP.userInterface.messageBox('A11 complete: 46 engraved assembly IDs, unchanged envelopes and preserved NFC pockets. Saved and reopened locally.')
 except Exception:
  error=traceback.format_exc();put('build-status.json',{'state':'failed','error':error});A.APP.userInterface.messageBox(error)
