"""Open antenna-side guides, symmetric bonded cards, and explicit harness reserves."""
import copy,math

def build(ns,n,replace,remove,prints,print_bodies,engrave):
 A,C,H,M=(ns[k] for k in ('A','C','H','M'))
 i=n+1;x=41+82*n;y=54 if n==1 else 65
 def cy(x,y,z,r,d):return M.createCylinderOrCone(A.point(x,y,z),r/10,A.point(x,y+d,z),r/10)
 # Only the face away from the antenna has a wall. Side rails and a bottom stop locate the card.
 back=y+3.48 if n==1 else y-2.2
 guide=H.box(x-19,back,28.6,38,2,28.4)
 H.union(guide,H.box(x-19,y+.2 if n==1 else y-.2,28.6,38,3.28,2.4))
 for xx in (x-19,x+16.3):H.union(guide,H.box(xx,y+.2 if n==1 else y-.2,30.9,2.7,3.28,34.1))
 replace(f'AD-R31_NFC_GUIDE_{i}',guide,f'H-{i}',[[1,0,0],[0,0,1],[0,1 if n==1 else -1,0]])
 remove(f'AD-R31_NFC_FRONT_PLATE_{i}')
 # Both shells print with the exterior face on the bed: 0.64 mm skin and a 1 mm recess each.
 # Four symmetric edge pads leave a nominal 0.60 mm tag gap at the card's midplane.
 halves=[]
 for side in (0,1):
  yy=y+1.64*side;q=H.box(x-16,yy,31,32,1.64,42)
  H.cut(q,cy(x,y+.64 if side==0 else y+1.64-.01,46,13,1.01))
  for dx,dz in ((12.5,0),(-12.5,0),(0,12.5),(0,-12.5)):
   pad=H.box(x+dx-.6,y+.63 if side==0 else y+1.94,46+dz-.6,1.2,.71,1.2)
   H.union(q,pad)
  for xx,zz in ((x-13.8,64),(x+13.8,34)):
   if side==0:H.union(q,cy(xx,y+1.60,zz,.6,.54))
   else:H.cut(q,cy(xx,y+1.63,zz,.8,.72))
  halves.append(q)
 replace(f'AD-R31_NFC_CARD_{i}',halves[0],f'K-{i}A',[[1,0,0],[0,0,1],[0,-1,0]],cell=.55)
 first=next(v for k,v in prints.items() if k.startswith(f'AD-R31_NFC_CARD_{i}:'))
 first.update(description_en='NFC card shell A, exterior down',description_zh='NFC 卡片 A 半壳，外表面朝下')
 first['orientation']['matrix']=[[1,0,0],[0,0,-1],[0,1,0]]
 o,c=A.component(f'AD-R31_A12_NFC_CARD_{i}_B','PRINTED_BONDED_CARD_HALF')
 engrave(halves[1],f'K-{i}B',[[1,0,0],[0,0,1],[0,1,0]],cell=.55)
 b=C.writebody(c,f'NFC_CARD_{i}_B_064mm_skin',halves[1],'light')
 row=copy.deepcopy(first);row.update(id=f'R31-P{143+i}',path=o.fullPathName,name=b.name,assembly_code=f'K-{i}B',description_en='NFC card shell B, exterior down',description_zh='NFC 卡片 B 半壳，外表面朝下')
 row['orientation']['matrix']=[[1,0,0],[0,0,1],[0,-1,0]]
 prints[o.fullPathName]=row;print_bodies[o.fullPathName]=b
 # Flat backing plate bonds to the cover underside; it does not descend through the motherboard.
 bx=x-20 if n<2 else x-40
 replace(f'AD-R30A25_READER_FRAME_S{i}',H.box(x-19,y-4.2 if n==1 else y+5.08,26,38,2.4,31),f'L-{i}',[[1,0,0],[0,0,1],[0,-1 if n==1 else 1,0]])
 # Generic 2.54 mm right-angle connector + mated socket + 8 mm wire bends.
 # These are mechanical reserve dimensions, not a measurement of the owner's modules.
 sign=-1 if n==2 else 1;edge=bx if n==2 else bx+60
 hy=y+1.27 if n==1 else y+2.01
 o,c=A.component(f'AD-R31_A12_RC522_{i}_HEADER_SOCKET_WIRES','NONPRINTABLE_UNMEASURED_CONNECTOR_RESERVE')
 def box(a,b,yy,zz,dy,dz):return H.box(min(a,b),yy,zz,abs(b-a),dy,dz)
 C.writebody(c,'Right_angle_header_2p54',box(edge-3*sign,edge,hy-1.27,35.84,2.54,20.32),'gray')
 C.writebody(c,'Mated_socket_reserve',box(edge+3*sign,edge+16.5*sign,hy-1.47,35.64,2.94,20.72),'gray')
 for k in range(8):
  z=37.11+2.54*k
  C.writebody(c,f'Pin_{k+1}',box(edge-.1*sign,edge+8.5*sign,hy-.32,z-.32,.64,.64),'gray')
  toward=-1 if n==1 else 1;pts=[]
  for j in range(13):
   t=j*math.pi/24;pts.append((edge+sign*(16.5+8*math.sin(t)),hy+toward*8*(1-math.cos(t)),z))
  for j,(p,q) in enumerate(zip(pts,pts[1:])):
   wire=M.createCylinderOrCone(A.point(*p),.045,A.point(*q),.045)
   C.writebody(c,f'Wire_{k+1}_bend_{j+1}',wire,'orange')
