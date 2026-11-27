# Last updated 2026-11-27 12:13 by X49
"""Polynomial normal-matrix data for the bounded g1-edge."""
from functools import reduce
from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0, "swarm/X47")
from gcone import expand

CORE = Path("swarm/X47/scratch/coreq.pkl")
P = 65521


def cross(A,B):
    return [A[(i+1)%3]*B[(i+2)%3]-A[(i+2)%3]*B[(i+1)%3] for i in range(3)]


def strip(f):
    if not f:
        return f
    m = f.term_content().monoms()[0]
    R = f.context()
    return f/(R.gen(1)**m[1]*R.gen(2)**m[2])


def integrals(seq):
    assert all(int(c.q)%P for f in seq for c in f.coeffs())


def model():
    R, rows = expand(CORE, limit=3)
    z = R.constant(0)
    assert not any(row.get((0,0,0),z) for row in rows)
    M = [[row.get(e,z) for e in ((1,0,0),(0,1,0),(0,0,1))] for row in rows]
    A = cross(M[5], M[6])
    a = reduce(lambda x,y:x.gcd(y), A)
    V = [q/a for q in A]
    assert all(not sum((v*u for v,u in zip(V,r)),z) for r in M)
    mul = []
    for A,B in combinations(M,2):
        W = cross(A,B)
        if not any(W):
            continue
        f = next(w/v for w,v in zip(W, V) if v)
        assert all(w==f*v for w,v in zip(W,V))
        f = strip(f)
        if f not in mul:
            mul.append(f)
    integrals(V+mul+[q for r in rows for q in r.values()])
    return R,rows,M,V,mul


if __name__ == "__main__":
    R,rows,M,V,mul = model()
    print("V:", V)
    for i,r in enumerate(M):
        print(i,"linear",[(len(k), [str(f) if len(f)<18 else f.degrees() for f,e in k.factor()[1]]) if k else None for k in r])
    print("Cross-product multiplier factorizations")
    for f in mul:
        print([(str(q) if len(q)<18 else q.degrees(),e) for q,e in f.factor()[1]])
