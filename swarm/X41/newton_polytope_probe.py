# Last updated 2026-11-22 21:18 by X41 (Codex)
"""Exploratory mixed-volume calculation from source supports.
Qhull proposes triangulations; integer determinants give volumes. This initial
probe is not a certified polytope-bound theorem without a triangulation audit.
"""
import hashlib,itertools,json,resource,subprocess,time
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
from flint import fmpz_mat
from qslib.msolve import parse_input
HERE=Path(__file__).resolve().parent;start=time.monotonic()
source=HERE/'cluster/inputs/regular11_p0.ms';d=parse_input(source.read_text())
supports=[sorted({tuple(m[1:]) for m in f}) for f in d.polys[:4]]
records={};vertices={}
for mask in range(1,16):
    bits=[i for i in range(4) if mask>>i&1]
    first=bits[-1];previous=mask^(1<<first)
    if previous:
        pts=sorted({tuple(x+y for x,y in zip(a,b)) for a in vertices[previous] for b in supports[first]})
    else:pts=supports[first]
    arr=np.array(pts,dtype=np.int64);hull=ConvexHull(arr)
    old=list(map(int,hull.vertices));vv=[pts[i] for i in old];index={i:j for j,i in enumerate(old)}
    simplices=[tuple(index[int(i)] for i in simplex) for simplex in hull.simplices]
    base=vv[0];volume=0
    for simplex in simplices:
        matrix=[[int(vv[i][j]-base[j]) for j in range(4)] for i in simplex]
        volume+=abs(int(fmpz_mat(matrix).det()))
    vertices[mask]=vv
    records[str(mask)]={'summands':bits,'vertices':vv,'boundary_tetrahedra':simplices,
                        'normalized_volume':volume,'source_point_count':len(pts)}
    print('POLYTOPE',mask,'vertices',len(vv),'facets',len(simplices),'normalized_volume',volume,flush=True)
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<200000
mixed=sum(((-1)**(4-mask.bit_count()))*r['normalized_volume'] for s,r in records.items() for mask in [int(s)])
assert mixed%24==0
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
     'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'coordinate_order':list(d.variables[1:]),
     'supports':supports,'polytopes':records,'mixed_volume':mixed//24,
     'has_pure_hg_monomial':[any(m[0]==m[1]==0 for m in support) for support in supports],
     'scope':'Exploratory Qhull triangulations plus exact integer volumes; full convex-boundary certificate still required.',
     'seconds':time.monotonic()-start,'rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
dest=HERE/'runs/newton_polytope_probe.json';dest.write_text(json.dumps(out,separators=(',',':'))+'\n');assert dest.stat().st_size<1900000
print('MIXED_VOLUME',mixed//24,'seconds',round(out['seconds'],3),'rss_kb',out['rss_kb'],'bytes',dest.stat().st_size,flush=True)
