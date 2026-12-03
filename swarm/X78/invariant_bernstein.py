"""Verify two sampled four-dimensional mixed volumes with integer polytope arithmetic."""
from argparse import ArgumentParser
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import subprocess
import numpy as np
from scipy.spatial import ConvexHull

from qslib import msolve
from fibre_ideal import LOWER, POSITIONS, orbit


def det3(m):
    return (m[:,0,0]*(m[:,1,1]*m[:,2,2]-m[:,1,2]*m[:,2,1])
           -m[:,0,1]*(m[:,1,0]*m[:,2,2]-m[:,1,2]*m[:,2,0])
           +m[:,0,2]*(m[:,1,0]*m[:,2,1]-m[:,1,1]*m[:,2,0]))


@lru_cache(None)
def facets(vertices):
    """Every facet contains four affinely independent vertices."""
    verts = np.array(vertices,dtype=np.int64)
    result = set()
    quadruples = np.array(list(combinations(range(len(verts)),4)))
    for batch in np.array_split(quadruples,1+len(quadruples)//8000):
        pts = verts[batch]
        diff = pts[:,1:,:]-pts[:,:1,:]
        normals = np.stack([(-1)**j*det3(diff[:,:,[k for k in range(4) if k!=j]])
                            for j in range(4)],axis=1)
        heights = (normals*pts[:,0,:]).sum(axis=1)
        tests = normals@verts.T-heights[:,None]
        pos,neg = tests.min(axis=1),tests.max(axis=1)
        active = ((pos==0)&(neg>0)) | ((neg==0)&(pos<0))
        n = normals[active].copy()
        h = heights[active].copy()
        reverse = neg[active]==0
        n[reverse]*=-1
        h[reverse]*=-1
        eqs = np.column_stack((n,h))
        if len(eqs):
            eqs//=np.gcd.reduce(np.abs(eqs),axis=1)[:,None]
            result.update(tuple(map(int,q)) for q in np.unique(eqs,axis=0))
    assert len(result)>=5
    return tuple(sorted(result))


def certify_hull(points):
    points = np.unique(points,axis=0)
    assert points.shape[1]==4 and np.max(np.abs(points))<90
    # Floating-point arithmetic proposes a subset. All supporting inequalities of that
    # subset are subsequently enumerated and checked on every original point.
    guess = points[ConvexHull(points).vertices]
    vertices = tuple(tuple(map(int,v)) for v in guess)
    hs = np.asarray(facets(vertices),dtype=np.int64)
    assert np.all(points@hs[:,:4].T >= hs[:,4])
    return vertices


def normalized_volume(vertices):
    verts = np.asarray(vertices,dtype=np.int64)
    sets = []
    for eq in facets(vertices):
        inds = np.where(verts@np.asarray(eq[:4])==eq[4])[0]
        sets.append(frozenset(map(int,inds)))

    @lru_cache(None)
    def pull(face):
        if len(face)==1:
            return [(next(iter(face)),)]
        valid = {face&s for s in sets if face&s and face&s!=face}
        maximal = [s for s in valid if not any(s<t for t in valid)]
        v = min(face)
        return [(v,*simplex) for s in maximal if v not in s for simplex in pull(s)]

    simplices = pull(frozenset(range(len(vertices))))
    assert all(len(s)==5 for s in simplices)
    simplex_vertices = verts[np.asarray(simplices)]
    diff = simplex_vertices[:,1:,:]-simplex_vertices[:,:1,:]
    det = sum(((-1)**j)*diff[:,0,j]*det3(diff[:,1:,[k for k in range(4) if k!=j]])
              for j in range(4))
    assert np.all(det!=0)
    return int(np.abs(det).sum())


def mixed_volume(rows):
    # Adding the origin also gives an affine upper bound under generic constant perturbation.
    polygons = [certify_hull(np.array(list(set(f.to_dict())|{(0,0,0,0)}),dtype=np.int64)) for f in rows]
    sums = {}
    acc = 0
    volumes = []
    for size in range(1,5):
        for key in combinations(range(4),size):
            if size==1:
                hull = polygons[key[0]]
            else:
                u=np.array(sums[key[:-1]]); v=np.array(polygons[key[-1]])
                hull=certify_hull((u[:,None,:]+v[None,:,:]).reshape((-1,4)))
            sums[key]=hull
            volume=normalized_volume(hull)
            volumes.append(volume)
            acc+=(-1)**(4-size)*volume
    assert acc%24==0
    print('normalized nonempty subset volumes',volumes,flush=True)
    return acc//24


def check_affine(lines):
    polys = [row.rstrip(',') for row in lines[2:7]]
    first = ','.join(polys[:4])
    script = ('ring R=65537,(a,u,v,e),dp; ideal G='+first+'; ideal B=std(G);'
              'print("AFFINE "+string(dim(B))+" "+string(vdim(B)));'
              'ideal K=G,a*u*v*e;ideal C=std(K);print("COORDINATE "+string(dim(C)));'
              'ideal L=G,'+polys[4]+';ideal D=std(L);print("WITH PSI "+string(dim(D)));quit;')
    proc=subprocess.run(['Singular','-q'],input=script,capture_output=True,text=True,timeout=120)
    assert proc.returncode==0 and not proc.stderr and '?' not in proc.stdout,proc.stdout[-300:]
    out=proc.stdout.splitlines()
    print(*out,sep='\n',flush=True)
    assert 'AFFINE 0 1226' in out and 'COORDINATE -1' in out and 'WITH PSI -1' in out


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    raw=args.input.read_bytes()
    assert sha256(raw).hexdigest()=='7dd6e35f3e6752b259bb3e42f52e8559df6d5c4f4477c6955fd7c2c819ac34d3'
    lines=raw.decode().splitlines()
    names=lines[0].split(',')
    p=int(lines[1])
    R,ts,_=orbit(p,POSITIONS,LOWER,0,3)
    fs=[R.from_dict({e[1:]:v for e,v in msolve.parse_polynomial(line.rstrip(','),names).items()})
        for line in lines[2:6]]
    value=mixed_volume(fs)
    print('original mixed volume',value,flush=True)
    assert value==1797
    a,u,v,e=R.gens()
    du=ts.state['Q2'][0]*pow(int(ts.state['Q0'][0].leading_coefficient()),-1,p)-u*u
    assert du.derivative(3)==1
    displacement=(du-e).compose(a,u,v-u,e)
    changed=[f.compose(a,u,v-u,e-displacement) for f in fs]
    changed[2]-=changed[1]
    second=mixed_volume(changed)
    print('changed mixed volume',second,flush=True)
    assert second==1486
    check_affine(lines)


if __name__=='__main__':
    main()
