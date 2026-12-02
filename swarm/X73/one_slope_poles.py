"""Valuations at k=infinity in the stationary-slope branch."""
from collections import defaultdict
from fractions import Fraction as Fr
from functools import lru_cache
from math import comb
import argparse

import sympy as sp

from one_slope import OneSlope
from pole_symbols import RESIDUALS, PARAMS


@lru_cache(None)
def collected(name):
    # K=1, Kbar=k, g=a, gbar=ak+U, hF=a^2+U, Q=1/2.
    out=defaultdict(Fr)
    for num,den,monomial in RESIDUALS[name]:
        q=dict(monomial)
        q.pop("K0",0)
        q.pop("u0",0)
        k=q.pop("Kb0",0)-q.pop("ub0",0)
        a=q.pop("g0",0)
        b=q.pop("gb0",0)
        h=q.pop("hF",0)
        for j in range(b+1):
            for s in range(h+1):
                key=(k+j,a+j+2*s,b-j+h-s,tuple(sorted(q.items())))
                out[key]+=Fr(num,den)*comb(b,j)*comb(h,s)
    return [(key,c) for key,c in out.items() if c]


def degree_parts(key):
    k,a,U,q=key
    b=sum(e for v,e in q if v.startswith("Qb"))
    return b,k+sum(int(v.lstrip("Qb"))*e for v,e in q if v.startswith("Q"))


def breakpoints(name):
    slopes={}
    for key,c in collected(name):
        m,b=degree_parts(key)
        slopes[m]=max(slopes.get(m,b),b)
    cuts=set()
    for m,b in slopes.items():
        for n,a in slopes.items():
            if m==n:
                continue
            w=Fr(a-b,m-n)
            if w<2 and all(s*w+t<=m*w+b for s,t in slopes.items()):
                cuts.add(w)
    return sorted(cuts)


def small_bar(name,rep,power):
    # v=2 Qbar on the K=1 section, v~V k^m with m<2.
    s,V,a,U=sp.symbols("s V a U")
    vals={p:sp.Symbol(p) for p in PARAMS}
    vals["I"]=sp.I
    upper,lower=sp.Rational(1,2),V/2
    for j in range(7):
        vals[f"Q{j}"]=upper
        vals[f"Qb{j}"]=lower
        upper*=-(j+2)
        lower*=2-power-j
    rows=collected(name)
    degree=lambda key:degree_parts(key)[0]*rep+degree_parts(key)[1]
    top=max(degree(key) for key,c in rows)
    out=0
    for key,c in rows:
        if degree(key)!=top: continue
        k,ap,up,mono=key
        term=sp.Rational(c)*a**ap*U**up
        for v,e in mono:
            term*=vals[v]**e
        out+=term
    return top,sp.factor(out)


def bounded_l():
    O=OneSlope()
    O.jets(6)
    l,a,U=sp.symbols("l a U")
    for name in ("C3","L4_W11","L4_H03","L5_W12","L5_W21","L5_H22"):
        # Dn=o(1) in C3, or n=o(1) after the level-3 reduction.
        f=O.acc if name=="C3" else O.eval(name)
        top=max(ex[0]-ex[1] for ex,co in f.terms())
        out=0
        vals={p:sp.Symbol(p) for p in O.v}
        vals.update(l=l,n=0,a=a,U=U)
        for ex,co in f.terms():
            if ex[0]-ex[1]!=top: continue
            term=sp.Rational(int(co.p),int(co.q))
            for n,e in zip(tuple(O.v)[2:],ex[2:]):
                term*=vals[n]**e
            out+=term
        print(name,"k degree",top,"coefficient",sp.factor(out),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--small",help="representative m for v~V k^m")
    p.add_argument("--fixed",action="store_true")
    p.add_argument("--bounded",action="store_true")
    p.add_argument("names",nargs="*")
    args=p.parse_args()
    if args.bounded:
        bounded_l()
    else:
        for name in args.names or RESIDUALS:
            if args.small is None:
                print(name,breakpoints(name),flush=True)
            else:
                rep=Fr(args.small)
                print(name,small_bar(name,rep,sp.Rational(rep) if args.fixed else sp.Symbol("m")),flush=True)
