"""Use the small barred slope b and the Frenet quadrupole components at k=0.

rho=1/k, beta=k(a-b)/2=1, so g=rho^(-1/2)*(b+2*rho),
gbar=rho^(-1/2)*b. The raw rows are collected before assigning pole orders.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import comb

import sympy as sp

from pole_symbols import PARAMS,RESIDUALS


@lru_cache(None)
def rows(name):
    groups=defaultdict(F)
    for n,d,mon in RESIDUALS[name]:
        factors=dict(mon)
        ga,gb=factors.pop("g0",0),factors.pop("gb0",0)
        rho=F(-factors.pop("K0",0)-factors.pop("Kb0",0)+factors.pop("u0",0)
              +factors.pop("ub0",0)-ga-gb,2)
        for j in range(ga+1):
            key=(rho+j,ga+gb-j,tuple(sorted(factors.items())))
            groups[key]+=F(n,d)*comb(ga,j)*2**j
    return {key:v for key,v in groups.items() if v}


def super_degree(key,d,n,t):
    rho,b,mon=key
    return rho+n*b+sum(((int(v.lstrip("Qb"))+int(not v.startswith("Qb")))*d+
                         t*int(v.startswith("Qb")))*e for v,e in mon if v.startswith("Q"))


def super_top(name,at,d,n,t):
    L,B,V=sp.symbols("L B V",nonzero=True)
    vals={p:sp.Symbol(p) for p in PARAMS}
    vals["I"]=sp.I
    c,v=-L/2,V
    for j in range(7):
        vals[f"Q{j}"],vals[f"Qb{j}"]=c,v
        c*=L*(1-(1+j)*d)
        v*=-L*(1+t+j*d)
    data=rows(name)
    top=max(super_degree(key,*at) for key in data)
    total=0
    for key,co in data.items():
        if super_degree(key,*at)!=top:continue
        rho,b,mon=key
        term=sp.Rational(co)*B**b
        for v,e in mon:term*=vals[v]**e
        total+=term
    return top,sp.factor(total)
