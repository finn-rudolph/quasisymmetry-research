# Last updated 2026-11-27 14:21 by X49
"""Ranks of the level-six finite charts over their exact residue algebras."""
import argparse
from math import prod
from functools import lru_cache
from pathlib import Path

from flint import fmpq, fmpq_poly, nmod_poly
from qslib import msolve,singular

from raw49 import P, load_raw
from scaled49 import load_partial
from six49 import rows_and_columns


def parse_shape(branch, names):
    text=Path(f"swarm/X49/scratch/six_{branch}_0_lex.txt").read_text().strip()
    N=["g1"]+[n for n in names if n!="g1"]
    shape=[msolve.parse_polynomial(f,N) for f in text.split(",")]
    poly=lambda values:fmpq_poly([values.get((a,),0) for a in range(max((e[0] for e in values),default=0)+1)])
    assert len(shape)==len(N)
    h=poly({(m[0],):c for m,c in shape[0].items() if not any(m[1:])})
    coords={"g1":fmpq_poly([0,1])}
    for f in shape[1:]:
        terms={m:c for m,c in f.items() if any(m[1:])}
        assert len(terms)==1
        (m,c),=terms.items()
        i=next(i for i in range(1,len(m)) if m[i])
        assert m[i]==1 and sum(m)==1
        coords[N[i]]=-poly({(m[0],):d for m,d in f.items() if not any(m[1:])})/c
    assert set(coords)==set(N)
    return h,coords


def mod(p):
    return nmod_poly([int(a.p)*pow(int(a.q),-1,P)%P for a in p.coeffs()],P)


def eval_grad(G,fs,ds,branch,H,pt,Q):
    names=list(G)
    z=H-H
    one=H**0
    nn=["h","s"]+list(pt)
    gidx=[names.index(n) for n in nn[2:]]
    base=[pt[n] for n in nn[2:]]
    @lru_cache(maxsize=None)
    def power(j,e):
        if not Q:
            return pow(base[j],e,H)
        if e==0:
            return one
        t=power(j,e//2)
        t=(t*t)%H
        return (t*base[j])%H if e%2 else t
    @lru_cache(maxsize=None)
    def value(m):
        t=one
        for j,e in enumerate(m):
            if e:
                t=(t*power(j,e))%H
        return t
    def evalp(f):
        acc=z
        for m,c in f.terms():
            coeff=int(c.p)*pow(int(c.q),-1,P)%P if not Q else c
            acc=(acc+coeff*value(tuple(m[k] for k in gidx)))%H
        return acc
    assert not any(evalp(f) for f in fs)
    rows=[[evalp(f) for f in (dh,dt)+tuple(f.derivative(n) for n in nn[2:])]
          for f,(dh,dt) in zip(fs,ds)]
    return nn,rows


def row_reduce(H, M):
    # Normal variables first. Return the two residual parameter columns.
    R=[[v for v in row] for row in M]
    for j in range(2,len(R[0])):
        for i,row in enumerate(R):
            cof,u,v=row[j].xgcd(H)
            if cof.degree()==0:
                R.pop(i)
                u/=cof[0]
                R=[[(a-a0*b*u)%H for a,b in zip(r,row)] for r in R if (a0:=r[j])]+[r for r in R if not r[j]]
                break
        else:
            return j-2,R
    return len(R[0])-2,[r[:2] for r in R]


def ranks(H,M):
    rank,D=row_reduce(H,M)
    if rank!=len(M[0])-2:
        return rank,"normal rank deficient",[]
    nonzero=[(a,b) for a,b in D if a or b]
    two=any((a*d-b*c)%H for a,b in nonzero for c,d in nonzero)
    return rank,2 if two else int(bool(nonzero)),[
        ("dh",str(a)[:180],"ds",str(b)[:180]) for a,b in nonzero[:2]
    ]


def control(H,M):
    names=[f"d{i}" for i in range(len(M[0]))]
    pr=lambda f:str(f).replace("x","tt")
    code=[singular.ring(P,names,params=["tt"]),f"minpoly={pr(H)};"]
    polys=[]
    for row in M:
        pieces=[f"({pr(f%H)})*{n}" for f,n in zip(row,names) if f%H]
        if pieces:
            polys.append("+".join(pieces))
    code+=["ideal J="+",\n".join(polys)+";ideal B=std(J);",singular.emit("dimension","dim(B)"),
           singular.emit("basisSize","size(B)")]
    ans=singular.run("\n".join(code),timeout=30,max_rss_gb=2.4,cores="4-7")
    print("Singular linear control",ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
    if not ans.ok:
        raise SystemExit(3)
    return int(ans.values["dimension"])

if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("branch",choices=("z0","z8"))
    a.add_argument("--q",action="store_true")
    args=a.parse_args()
    C,G,_=load_raw()
    F=load_partial(C,G,6)
    f,ds,n=rows_and_columns(C,G,F,args.branch)
    H,point=parse_shape(args.branch,n+["ig"])
    point={k:v for k,v in point.items() if k!="ig"}
    Hp=mod(H)
    _,factors=Hp.factor()
    assert all(e==1 for _,e in factors)
    if args.q:
        _,M=eval_grad(G,f,ds,args.branch,H,point,True)
        print("exact graph and first derivatives",ranks(H,M),flush=True)
    else:
        _,M=eval_grad(G,f,ds,args.branch,Hp,{k:mod(v) for k,v in point.items()},False)
        for sub,_ in factors:
            m=[[v%sub for v in r] for r in M]
            rk=ranks(sub,m)
            print("component",sub,"normal rank, parameter rank, samples",rk,flush=True)
            if sub.degree()>1:
                assert control(sub,m)==len(m[0])-rk[0]-rk[1]
