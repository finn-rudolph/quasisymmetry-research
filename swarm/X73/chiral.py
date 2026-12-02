"""Principal equations with one small Frenet quadrupole at a common slope pole.

b is the large parameter, kappa^2~k^2*b^s and Frenet Qbar~V*b^t, t<1.
The displayed coefficient uses the nominal order, allowing a vanishing jet
coefficient at an integral exponent. This module uses the collected F,G rows.
"""
from collections import defaultdict
from fractions import Fraction as Fr

import sympy as sp

from coincident import collected
from pole_symbols import PARAMS


def spatial(key):
    k,x,beta,mono=key
    t=sum(e for v,e in mono if v.startswith("Qb"))
    n=x+sum((int(v.lstrip("Qb"))+int(not v.startswith("Qb")))*e
            for v,e in mono if v.startswith("Q"))
    return (Fr(k,2),t,n)


def top(name, s0,t0,s,t,zero=()):
    k,beta,V=sp.symbols("k beta V",nonzero=True)
    vals={p:sp.Symbol(p) for p in PARAMS}
    vals["I"]=sp.I
    upper,lower=1+s/2,V
    for j in range(7):
        vals[f"Q{j}"]=upper
        vals[f"Qb{j}"]=lower
        upper*=-(1+j)-(2+s)
        lower*=-(t+j)+(2+s)
    rows=[(key,c) for key,c in collected(name) if not any(v in zero for v,e in key[3])]
    degree=lambda key:spatial(key)[0]*s0+spatial(key)[1]*t0+spatial(key)[2]
    maximum=max(degree(key) for key,c in rows)
    terms=defaultdict(lambda:0)
    for (kp,x,bp,mono),co in rows:
        if degree((kp,x,bp,mono))==maximum:
            terms[(kp,bp,mono)]+=co
    total=0
    for (kp,bp,mono),co in terms.items():
        value=sp.Rational(co)*k**kp*beta**bp
        for v,e in mono: value*=vals[v]**e
        total+=value
    return maximum,sp.factor(total)


def bounded_center(name,d0,t0,d,t):
    # k is squared curvature, l~L*k^d, small barred quadrupole~V*k^t,
    # with the two slopes bounded, d>1/2 and t<d.
    L,V,a,beta=sp.symbols("L V a beta",nonzero=True)
    vals={p:sp.Symbol(p) for p in PARAMS}
    vals["I"]=sp.I
    upper,lower=-L/2,V
    for j in range(7):
        vals[f"Q{j}"]=upper
        vals[f"Qb{j}"]=lower
        upper*=L*((j+1)*d+1)
        lower*=L*(t+j*d-1)
    def degree(key):
        k,x,b,mono=key
        return Fr(k,2)+sum(((j+int(not v.startswith("Qb")))*d0+
               int(v.startswith("Qb"))*t0)*e
               for v,e in mono if v.startswith("Q") for j in (int(v.lstrip("Qb")),))
    rows=collected(name)
    maximum=max(degree(key) for key,c in rows)
    total=0
    for key,co in rows:
        if degree(key)!=maximum:continue
        k,x,b,mono=key
        term=sp.Rational(co)*a**x*beta**b
        for v,e in mono:term*=vals[v]**e
        total+=term
    return maximum,sp.factor(total)


if __name__=="__main__":
    import sys
    s,t=sp.symbols("s t")
    s0,t0=map(Fr,sys.argv[1:3])
    for name in sys.argv[3:] or ["C3","L4_W11","L5_W12","L5_W21"]:
        print(name,top(name,s0,t0,s,t),flush=True)
