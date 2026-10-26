"""Check Fusion STL exports and bundle generic, millimetre 3MF geometry plates."""
from pathlib import Path
from collections import Counter,defaultdict
import struct,json,hashlib,zipfile,xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'prototypes/R29-integrable'
NS='http://schemas.microsoft.com/3dmanufacturing/core/2015/02'
ET.register_namespace('',NS)

def read_stl(path):
    raw=path.read_bytes();count=struct.unpack_from('<I',raw,80)[0]
    assert len(raw)==84+50*count
    vertices=[];index={};triangles=[]
    for i in range(count):
        t=struct.unpack_from('<12fH',raw,84+i*50)[3:12];ids=[]
        for j in [0,3,6]:
            xyz=tuple(round(float(v),5) for v in t[j:j+3])
            if xyz not in index:index[xyz]=len(vertices);vertices.append(xyz)
            ids.append(index[xyz])
        assert len(set(ids))==3,(path.name,'degenerate triangle')
        triangles.append(tuple(ids))
    edges=Counter();directions=Counter();neighbors=defaultdict(set);volume=0
    for a,b,c in triangles:
        for x,y in [(a,b),(b,c),(c,a)]:
            edges[tuple(sorted((x,y)))]+=1;directions[(x,y)]+=1;neighbors[x].add(y);neighbors[y].add(x)
        x,y,z=vertices[a],vertices[b],vertices[c]
        volume+=(x[0]*(y[1]*z[2]-y[2]*z[1])+x[1]*(y[2]*z[0]-y[0]*z[2])+x[2]*(y[0]*z[1]-y[1]*z[0]))/6
    assert all(n==2 for n in edges.values()),(path.name,'non-manifold edge')
    assert all(directions[(a,b)]==directions[(b,a)] for a,b in edges),(path.name,'inconsistent winding')
    seen=set();stack=[0]
    while stack:
        v=stack.pop()
        if v in seen:continue
        seen.add(v);stack.extend(neighbors[v]-seen)
    assert len(seen)==len(vertices),(path.name,'disconnected shells')
    assert volume>0,(path.name,'inverted volume')
    mins=[min(v[i] for v in vertices) for i in range(3)];maxs=[max(v[i] for v in vertices) for i in range(3)]
    return vertices,triangles,{'file':path.name,'sha256':hashlib.sha256(raw).hexdigest(),'triangles':count,'vertices':len(vertices),'closed_manifold':True,'connected_shells':1,'volume_mm3':volume,'min_mm':mins,'max_mm':maxs}


def three_mf(code,placements,meshes):
    model=ET.Element('{'+NS+'}model',{'unit':'millimeter','{http://www.w3.org/XML/1998/namespace}lang':'en-US'})
    ET.SubElement(model,'{'+NS+'}metadata',{'name':'Title'}).text='AgentDock R29 '+code+' experimental print plate'
    resources=ET.SubElement(model,'{'+NS+'}resources');build=ET.SubElement(model,'{'+NS+'}build')
    ids={}
    for row in placements:
        name=row['name']
        if name not in ids:
            oid=len(ids)+1;ids[name]=oid
            o=ET.SubElement(resources,'{'+NS+'}object',{'id':str(oid),'type':'model','name':name})
            mesh=ET.SubElement(o,'{'+NS+'}mesh');vs=ET.SubElement(mesh,'{'+NS+'}vertices');ts=ET.SubElement(mesh,'{'+NS+'}triangles')
            vertices,triangles,_=meshes[name]
            for p in vertices:ET.SubElement(vs,'{'+NS+'}vertex',dict(zip(['x','y','z'],map(str,p))))
            for p in triangles:ET.SubElement(ts,'{'+NS+'}triangle',dict(zip(['v1','v2','v3'],map(str,p))))
        x,y=row['xy_mm'];ET.SubElement(build,'{'+NS+'}item',{'objectid':str(ids[name]),'transform':f'1 0 0 0 1 0 0 0 1 {x:.6f} {y:.6f} 0'})
    xml=ET.tostring(model,encoding='utf-8',xml_declaration=True)
    types=b'<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>'
    rels=b'<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>'
    path=OUT/'plates'/(code+'.3mf');path.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml',types);z.writestr('_rels/.rels',rels);z.writestr('3D/3dmodel.model',xml)
    with zipfile.ZipFile(path) as z:
        check=ET.fromstring(z.read('3D/3dmodel.model'))
        assert check.attrib['unit']=='millimeter'
        assert len(check.find('{'+NS+'}build'))==len(placements)
    return {'file':str(path.relative_to(OUT)),'object_count':len(ids),'print_instance_count':len(placements),'units':'mm','printer_profile_included':False,'layout_offset_from_native_mm':[0,0]}


def main():
    meshes={p.stem:read_stl(p) for p in sorted((OUT/'stl').glob('*.stl'))}
    plates=[]
    for code in ['N3','B3','S10','S14']:
        rows=json.loads((OUT/'evidence'/(code+'-plate.json')).read_text())
        placement=[]
        for row in rows:
            name=row['part'];dims=meshes[name][2]['max_mm'];bounds=row['bounds_mm']
            expected=[b-a for a,b in zip(bounds['min'],bounds['max'])]
            assert max(abs(a-b) for a,b in zip(dims,expected))<.01,(name,dims,expected)
            assert bounds['min'][0]>=18 or bounds['min'][1]>=28
            assert bounds['max'][0]<256 and bounds['max'][1]<256
            placement.append({'name':name,'xy_mm':row['xy_mm']})
        plates.append(three_mf(code,placement,meshes))
    report={'stl_count':len(meshes),'all_closed_single_shell':True,'all_mm_bounds_match_fusion':True,'files':[x[2] for x in meshes.values()],'plates':plates,'physical_prints':False,'slicer_validated':False,'mesh_bound_tolerance_mm':.01}
    (OUT/'evidence/mesh-qa.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'stls':len(meshes),'plates':len(plates),'mesh_pass':True}))
if __name__=='__main__':main()
