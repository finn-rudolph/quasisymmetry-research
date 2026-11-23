# Last updated 2026-11-22 21:23 by X41 (Codex)
"""Exact generator changes, exploratory polytope volumes for their supports.
Enumerates all constant H1/H2 combinations capable of cancelling a vertex.
The geometry remains a CLAIM until the proposed boundary meshes are checked.
"""
import hashlib,itertools,json,resource,subprocess,time
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
from flint import fmpz_mat
from qslib.msolve import parse_input
HERE=Path(__file__).resolve().parent;start=time.monotonic()
source=HERE/'cluster/inputs/regular11_p0.ms';d=parse_input(source.read_text())
polys=[{tuple(m[1:]):Fraction(c) for m,c in f.items()} for f in d.polys[:4]]
def shape(points):
    points=sorted(set(points));hull=ConvexHull(np.array(points,dtype=np.int64))
    old=list(map(int,hull.vertices));vv=[points[i] for i in old];ix={i:j for j,i in enumerate(old)}
    tt=[tuple(ix[int(i)] for i in face) for face in hull.simplices]
    base=vv[0];volume=sum(abs(int(fmpz_mat([[vv[i][j]-base[j] for j in range(4)] for i in face]).det())) for face in tt)
    return {'vertices':vv,'boundary_tetrahedra':tt,'normalized_volume':volume,'source_point_count':len(points)}
common=shape(set(polys[2])|set(polys[3]))
ratios=sorted({-polys[3][m]/polys[2][m] for m in common['vertices'] if m in polys[2] and m in polys[3]})
labels=['F','G','H1','H2']+[str(r) for r in ratios if r]
coeffs=[None,None,[Fraction(1),Fraction(0)],[Fraction(0),Fraction(1)]]+[[r,Fraction(1)] for r in ratios if r]
supports=[list(polys[0]),list(polys[1])]
for a,b in coeffs[2:]:supports.append([m for m in set(polys[2])|set(polys[3]) if a*polys[2].get(m,0)+b*polys[3].get(m,0)])
cache={}
def get(ids):
    ids=tuple(sorted(ids))
    if ids in cache:return cache[ids]
    if len(ids)==1:points=supports[ids[0]]
    else:
        vv=get(ids[:-1])['vertices'];ww=get((ids[-1],))['vertices']
        points=[tuple(a+b for a,b in zip(v,w)) for v in vv for w in ww]
    cache[ids]=shape(points);return cache[ids]
records=[];best=None
for i,j in itertools.combinations(range(2,len(labels)),2):
    a,b=coeffs[i];c,e=coeffs[j]
    if a*e-b*c==0:continue
    ids=[0,1,i,j];numerator=0
    for mask in range(1,16):
        subset=[ids[k] for k in range(4) if mask>>k&1]
        numerator+=(-1)**(4-mask.bit_count())*get(subset)['normalized_volume']
    assert numerator%24==0;mv=numerator//24
    records.append({'H_indices':[i,j],'labels':[labels[i],labels[j]],'mixed_volume':mv})
    if best is None or mv<best['mixed_volume']:
        best=records[-1];print('NEW_BEST',best,'seconds',round(time.monotonic()-start,3),flush=True)
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<200000
i,j=best['H_indices'];ids=[0,1,i,j]
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
     'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'coordinate_order':list(d.variables[1:]),
     'all_choices':records,'best':best,'H_transformation':[[str(q) for q in coeffs[k]] for k in (i,j)],
     'supports':[supports[k] for k in ids],
     'polytopes':{str(mask):get([ids[k] for k in range(4) if mask>>k&1]) for mask in range(1,16)},
     'mixed_volume':best['mixed_volume'],'has_pure_hg_monomial':[any(m[0]==m[1]==0 for m in supports[k]) for k in ids],
     'scope':'Exact invertible constant generator changes; Qhull boundary meshes remain unverified geometrically. A mixed-volume bound still requires the deformation/coordinate-boundary argument.',
     'seconds':time.monotonic()-start,'rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
dest=HERE/'runs/newton_polytope_basis_probe.json';dest.write_text(json.dumps(out,separators=(',',':'))+'\n');assert dest.stat().st_size<1900000
print('COMPLETE','choices',len(records),'best',best,'seconds',round(out['seconds'],3),'rss_kb',out['rss_kb'],'bytes',dest.stat().st_size,flush=True)
