"""Eliminate two high variables by a Macaulay matrix, then a third by minors.

Compare a universal assignment upper bound on t-degree with an evaluated
minor's actual polynomial degree. If one reaches its bound and the tested
maximal minors are coprime, their homogeneous forms have no common projective
point on the tested fibre. That proves generic emptiness over the remaining
characteristic-zero head-parameter field.
"""

import argparse
import itertools
import json
from math import comb

import numpy as np
from flint import nmod_mat, nmod_poly
from scipy.optimize import linear_sum_assignment

from head_macaulay import build, exponents


def matrix_rows(eqs, D):
    high = list(exponents([1,1],D))
    hi = {v:i for i,v in enumerate(high)}
    support, numeric, labels = [], [], []
    for z,(s,f) in enumerate(eqs):
        hdeg=max(a+b for _,a,b in s)
        if hdeg>D:
            continue
        for i,j in exponents([1,1],D-hdeg):
            row=[[] for _ in high]
            actual=[{} for _ in high]
            for k,a,b in s:
                row[hi[a+i,b+j]].append(k)
            for (k,a,b),v in f.items():
                actual[hi[a+i,b+j]][k]=v
            support.append(row)
            numeric.append(actual)
            labels.append((z,i,j))
    return support,numeric,labels


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--next",default="s1")
    ap.add_argument("--n",type=int,default=13)
    ap.add_argument("--D",type=int,default=3)
    ap.add_argument("--prime",type=int,default=40009)
    ap.add_argument("--sample-cap",type=int,default=3000)
    ap.add_argument("--exact-support")
    args=ap.parse_args()
    p=args.prime
    eqs=build(args.n,[args.next,"v1","s2"],p,False,args.exact_support)
    supp, vals, labels = matrix_rows(eqs,args.D)
    n,m=len(vals),len(vals[0])
    assert n>=m
    bad=-10**5
    costs=np.array([[max(v) if v else bad for v in row] for row in supp],dtype=int)
    ab=max(sum(sorted(ww,reverse=True)[:1]) for ww in costs) * m
    powers=[[pow(t,j,p) for j in range(ab+1)] for t in range(ab+1)]
    vand=nmod_mat(powers,p).inv()
    mats=[[[sum(val*vv[k] for k,val in f.items())%p for f in row] for row in vals]
          for vv in powers]
    print("variables",args.next,"v1 s2","shape",n,m,"maximal minors",comb(n,m),
          "absolute degree cap",ab,flush=True)
    selected = []
    gcd=None
    best=None
    tight=False
    for count,keep in enumerate(itertools.combinations(range(n),m)):
        if count>=args.sample_cap:
            break
        sub=costs[list(keep),:]
        ii,jj=linear_sum_assignment(sub,maximize=True)
        upper=int(sub[ii,jj].sum())
        if upper<0:
            continue
        values=[int(nmod_mat([mat[i] for i in keep],p).det()) for mat in mats]
        if not any(values):
            continue
        coeff=vand*nmod_mat([[v] for v in values],p)
        f=nmod_poly([int(x) for x in coeff.entries()],p)
        d=f.degree()
        assert d<=upper
        gap=upper-d
        first_tight=(d==upper and not tight)
        tight |= d==upper
        newg=f if gcd is None else gcd.gcd(f)
        if first_tight or gcd is None or newg.degree()<gcd.degree():
            selected.append(dict(rows=keep,degree=d,bound=upper,gcd_degree=newg.degree()))
        gcd=newg
        record=(gap,upper,d,keep)
        if best is None or record<best:
            best=record
        if tight and gcd.degree()==0:
            print(json.dumps(dict(certificate=selected,labels=labels)),flush=True)
            print("PASS: coprime univariate minors and one tight degree bound.")
            return 0
    print("best",best,"gcd degree",None if gcd is None else gcd.degree(),"tight",tight,
          "selected",selected,flush=True)
    print("UNFINISHED: no projective maximal-minor certificate inside the specified test.")
    return 3


if __name__=="__main__":
    raise SystemExit(main())
