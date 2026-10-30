"""Replace engraved meshes while preserving A10's nine checked plate placements."""
from pathlib import Path
import argparse, hashlib, json, shutil
import prepare_r31_a10_print as previous
import package_r29 as mesh
from review_r31_print import transform, assess, write_stl

CAD = Path(__file__).resolve().parents[1]
BASE = CAD/'assemblies/R31-simple/manufacturing/A10-full'
OUT = CAD/'assemblies/R31-simple/manufacturing/A11-labeled'


def prepare():
    for folder in ('stl','plates','projects','print','profiles','images','evidence'):
        (OUT/folder).mkdir(parents=True, exist_ok=True)
    packing = json.loads((BASE/'evidence/packing.json').read_text())
    labels = json.loads((CAD/'assemblies/R31-simple/evidence/A11/labels.json').read_text())
    marked = {r['id']:r for r in labels['labels']}
    meshes = {}
    for part in packing['parts']:
        dest = OUT/'stl'/(part['id']+'.stl')
        original = CAD/part['stl']
        assert hashlib.sha256(original.read_bytes()).hexdigest() == part['sha256']
        if part['id'] in marked:
            row = marked[part['id']]
            source = CAD/row['stl']
            assert hashlib.sha256(source.read_bytes()).hexdigest() == row['sha256']
            vertices, triangles, qa = mesh.read_stl(source)
            orientation = assess(vertices, triangles, part['orientation']['matrix'])
            vertices, _ = transform(vertices, part['orientation']['matrix'])
            write_stl(dest, vertices, triangles)
            part.update(assembly_code=row['code'],description_en=row['description_en'],description_zh=row['description_zh'],
                        source_stl=row['stl'],source_sha256=row['sha256'],orientation=orientation)
        else:
            shutil.copyfile(original,dest)
            part['assembly_code'] = ''
        data = mesh.read_stl(dest)
        assert all(abs(data[2]['max_mm'][i]-part['dimensions_mm'][i])<.001 for i in range(3)),part['id']
        part.update(stl=str(dest.relative_to(CAD)),sha256=data[2]['sha256'])
        meshes[part['id']] = data
    mesh.OUT = OUT
    for plate in packing['plates']:
        plate['code'] = plate['code'].replace('R31-A10','R31-A11')
        plate_meshes = {}; placements=[]
        for row in plate['parts']:
            vertices,triangles,qa=meshes[row['id']]
            if row['rotate_90']:vertices=[(qa['max_mm'][1]-y,x,z) for x,y,z in vertices]
            plate_meshes[row['id']]=(vertices,triangles,qa)
            placements.append({'name':row['id'],'xy_mm':row['xy_mm']})
        mesh.three_mf(plate['code'],placements,plate_meshes)
    for name in ('machine.json','filament.json','faster.json'):
        shutil.copyfile(BASE/'profiles'/name,OUT/'profiles'/name)
    packing.update(revision='R31-A11',engraved_part_count=len(marked),
                   source_packing=str((BASE/'evidence/packing.json').relative_to(CAD)),
                   placement_and_orientation_unchanged=True)
    (OUT/'evidence/packing.json').write_text(json.dumps(packing,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Prepared 46 engraved parts and 87 unchanged parts on the same 9 plates.',flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--slice-only',action='store_true');args=parser.parse_args()
    if args.slice_only:
        previous.OUT=OUT
        previous.slice_all(('project','faster'))
    else:prepare()
