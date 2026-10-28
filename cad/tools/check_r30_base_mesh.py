"""Preserve failed edge counts and verify both repaired full-size base meshes."""
from pathlib import Path
from collections import Counter
import hashlib,json,struct
from package_r29 import read_stl

EV=Path(__file__).resolve().parents[1]/'assemblies/R30-serviceable/evidence/A37'


def main():
    results=[]
    for prefix in ('before','after'):
        for side in ('L','R'):
            path=EV/f'{prefix}_base_{side}.stl'
            try:
                _,_,row=read_stl(path);row['pass']=True
            except AssertionError as error:
                raw=path.read_bytes();edges=Counter()
                for i in range(struct.unpack_from('<I',raw,80)[0]):
                    t=struct.unpack_from('<12fH',raw,84+50*i)[3:12]
                    vs=[tuple(round(x,5) for x in t[j:j+3]) for j in (0,3,6)]
                    for a,b in zip(vs,vs[1:]+vs[:1]):edges[tuple(sorted((a,b)))]+=1
                row={'file':path.name,'sha256':hashlib.sha256(raw).hexdigest(),'pass':False,'error':str(error),
                     'non_manifold_edges':[{'vertices_mm':k,'incident_triangles':n} for k,n in edges.items() if n!=2]}
            results.append(row)
    assert all(not r['pass'] and len(r['non_manifold_edges'])==(8 if '_L' in r['file'] else 16) for r in results[:2])
    assert all(r['pass'] for r in results[2:])
    (EV/'mesh-repair-qa.json').write_text(json.dumps({'pass':True,'meshes':results,'self_intersection_scan':False,
                                                  'physical_validation':False},indent=2)+'\n')
    print('24 edge-only contacts in A36; zero non-manifold edges in both A37 base exports.')


if __name__=='__main__':main()
