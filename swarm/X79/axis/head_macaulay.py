"""Support-bounded Macaulay test over the generic uneliminated head field.

No characteristic-zero upper rank is inferred from modular rank. We track an
outer bound on every support over Q(ell,g,other initial data). The structural
rank of the augmented matrix gives its characteristic-zero upper bound; an
ordinary modular specialization supplies a characteristic-zero lower bound
for the unaugmented matrix.
"""

import argparse
import itertools
import json
import time
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

import numpy as np
import sympy
from flint import nmod_mat
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import structural_rank

from higher import NAMES, polys, setup


class Support(frozenset):
    """Outer monomial support. Every nonzero coefficient-only expression is a unit."""
    arity = 1

    @classmethod
    def cast(cls, v):
        if isinstance(v, cls):
            return v
        return cls({(0,)*cls.arity}) if v != 0 else cls()

    def __add__(self, other):
        return Support(self.union(self.cast(other)))

    __radd__ = __add__
    __sub__ = __add__
    __rsub__ = __add__

    def __neg__(self):
        return self

    def __mul__(self, other):
        return minkowski(self, self.cast(other))

    __rmul__ = __mul__

    def __truediv__(self, other):
        assert self.cast(other) == self.cast(1)
        return self

    def __rtruediv__(self, other):
        assert self == self.cast(1)
        return self.cast(other)


@lru_cache(16384)
def minkowski(a, b):
    unit = (0,)*Support.arity
    if len(a)==1 and unit in a:
        return b
    if len(b)==1 and unit in b:
        return a
    return Support(tuple(i+j for i,j in zip(x,y)) for x in a for y in b)


def build(n, names, p, report, exact_support=None):
    Support.arity = len(names)
    minkowski.cache_clear()
    outer = []
    for name in NAMES:
        power = tuple(int(name==q) for q in names)
        outer.append(Support({power}))
    # Keep the new-profile response symbolic in the generic Hessian ratio;
    # vanishing of a particular rational specialization should not shrink
    # the support bound of this calculation.
    ell = sympy.Symbol("ell", positive=True)
    sups = polys(n, ell, Q(1), Support.cast, outer, lambda *x:None, verify_slots=False)
    cast, gens = setup(names,p)
    other = dict(zip(NAMES,[2,-3,1,2,-1,-2]))
    free = [gens[names.index(name)] if name in names else cast(other[name]) for name in NAMES]
    # This is the normalized w system at ell=3/2, g=4, independently of
    # the values assigned to the three or four lower data above.
    vals = polys(n,Q(3,2),Q(1),cast,free,lambda *x:None,slope_factor=4)
    improved = {}
    if exact_support:
        data = json.loads(Path(exact_support).read_text())
        assert data['prime']==0 and data['variables']==NAMES
        indices = [NAMES.index(q) for q in names]
        improved = {(row['m'],row['j']): {tuple(e[i] for i in indices) for e in row['exponents']}
                    for row in data['rows']}
    eqs = []
    for (m,j,f),(mm,jj,v) in zip(sups,vals):
        assert (m,j)==(mm,jj)
        if (m,j) in improved:
            assert improved[m,j].issubset(f)
            f = improved[m,j]
        q = {tuple(map(int,e)):int(c) for e,c in v.to_dict().items()}
        assert set(q).issubset(f)
        if report:
            print(json.dumps(dict(m=m,y=j,possible=len(f),observed=len(q))),flush=True)
        eqs.append((f,q))
    return eqs


def wt(e,w):
    return sum(a*b for a,b in zip(e,w))


def exponents(w,D):
    def gen(prefix,left):
        if len(prefix)==len(w):
            yield tuple(prefix)
            return
        a=w[len(prefix)]
        for i in range(left//a+1):
            yield from gen(prefix+[i],left-i*a)
    return gen([],D)


def check(eqs,w,D,p,maxcells):
    mulsets = []
    carrier = set()
    nr=0
    for f,q in eqs:
        deg = max(wt(e,w) for e in f)
        multiples = list(exponents(w,D-deg)) if D>=deg else []
        mulsets.append(multiples)
        nr += len(multiples)
        for v in multiples:
            carrier.update(tuple(a+b for a,b in zip(e,v)) for e in f)
    if not nr:
        return False
    cols = sorted(carrier)
    idx = {e:i for i,e in enumerate(cols)}
    assert (0,)*len(w) in idx
    count = nr*len(cols)
    if count>maxcells:
        print("BOUND",D,"rows",nr,"columns",len(cols),"cells",count,flush=True)
        return None
    # If there are too few rows for full support, a smaller structural
    # upper bound can still suffice. Test augmented matching before rank.
    indptr = [0]
    indices = []
    for (sup,_),multiples in zip(eqs,mulsets):
        for v in multiples:
            indices.extend(idx[tuple(a+b for a,b in zip(e,v))] for e in sup)
            indptr.append(len(indices))
    indices.append(idx[(0,)*len(w)])
    indptr.append(len(indices))
    graph = csr_matrix((np.ones(len(indices),dtype=np.int8),np.array(indices,dtype=np.int32),
                        np.array(indptr,dtype=np.int32)),shape=(nr+1,len(cols)))
    upper = int(structural_rank(graph))
    if upper>nr:
        print("D",D,"rows",nr,"cols",len(cols),"upper",upper,"not enough independent rows",flush=True)
        return False
    A = nmod_mat(nr,len(cols),p)
    i=0
    for (_,q),multiples in zip(eqs,mulsets):
        for v in multiples:
            for e,c in q.items():
                A[i,idx[tuple(a+b for a,b in zip(e,v))]] = c
            i+=1
    r = A.rank()
    print("D",D,"rows",nr,"cols",len(cols),"rank",r,"upper",upper,flush=True)
    return r==upper


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--names", default="f4,s1,v1,s2")
    ap.add_argument("--weights", default=None)
    ap.add_argument("--max-degree", type=int, default=20)
    ap.add_argument("--min-degree", type=int, default=0)
    ap.add_argument("--max-cells",type=int,default=3000000)
    ap.add_argument("--n",type=int,default=13)
    ap.add_argument("--prime",type=int,default=40009)
    ap.add_argument("--exact-support")
    args=ap.parse_args()
    names=args.names.split(",")
    w=[1]*len(names) if not args.weights else list(map(int,args.weights.split(",")))
    assert len(w)==len(names) and all(k>0 for k in w)
    t=time.time()
    eqs=build(args.n,names,args.prime,True,args.exact_support)
    print("variables",names,"weights",w,"degrees",[max(wt(e,w) for e in f) for f,q in eqs],
          "generation sec",round(time.time()-t,2),flush=True)
    for D in range(args.min_degree,args.max_degree+1):
        result=check(eqs,w,D,args.prime,args.max_cells)
        if result:
            print("PASS: rational-function unit by the structural upper bound and nonzero modular minor.")
            return 0
        if result is None:
            break
    print("UNFINISHED: no generic maximal-rank certificate inside the given caps.")
    return 3


if __name__=="__main__":
    raise SystemExit(main())
