"""Initial equations when the two slopes have a common pole.

Write a=x+y, b=x-y, beta=y*kappa^2 (constant). Substitute g=kappa*(x+y),
gb=kappa*(x-y) and collect using beta before taking a weight. Outputs use
unreduced equations and retain every profile coefficient as an indeterminate.
"""
from collections import defaultdict
from fractions import Fraction as Fr
from functools import lru_cache
from math import comb
import argparse

import sympy as sp

from pole_symbols import RESIDUALS, PARAMS


@lru_cache(None)
def collected(name):
    if name.startswith("perp"):
        n,j=map(int,name[4:])
        totals=defaultdict(Fr)
        for i in range(n+1):
            coeff=sum(comb(i,p)*comb(n-i,j-p)*(-1)**(j-p)
                      for p in range(max(0,j-n+i),min(i,j)+1))
            for key,val in collected(f"L{n+1}_H{i}{n-i}"):
                totals[key]+=coeff*val
        return [(mon,c) for mon,c in totals.items() if c]
    totals = defaultdict(Fr)
    for n,d,monomial in RESIDUALS[name]:
        m = dict(monomial)
        g, gb = m.pop("g0",0), m.pop("gb0",0)
        k = m.pop("K0",0)+m.pop("Kb0",0)-m.pop("u0",0)-m.pop("ub0",0)+g+gb
        for l in range(g+1):
            for j in range(gb+1):
                power = l+j
                key = (k-2*power, g+gb-power, power, tuple(sorted(m.items())))
                totals[key] += Fr(n,d)*comb(g,l)*comb(gb,j)*(-1)**j
    return [(mon,c) for mon,c in totals.items() if c]


def degree_parts(term):
    k,x,beta,monomial = term
    jets = sum((int(v.lstrip("Qb"))+1)*e for v,e in monomial if v.startswith("Q"))
    return -Fr(k,2), x+jets


def regimes(name):
    # The upper envelope of degree functions on (-infinity,1).
    slopes = {}
    for mon,c in collected(name):
        m,b = degree_parts(mon)
        slopes[m] = max(slopes.get(m,b),b)
    cuts = set()
    for m,b in slopes.items():
        for n,a in slopes.items():
            if m == n:
                continue
            root = (a-b)/(m-n)
            if root < 1 and all(s*root+v <= m*root+b for s,v in slopes.items()):
                cuts.add(root)
    return sorted(cuts)


def regular_spin(r, spin):
    # z=(K'/K-Kb'/Kb)/2; z/x -> spin; Dx/x^2 -> -1.
    r=sp.sympify(r)
    vals = {p:sp.Symbol(p) for p in PARAMS}
    vals["I"] = sp.I
    for base, sign in (("Q",1),("Qb",-1)):
        jet = (1-r/2-sign*spin)/2
        for j in range(7):
            vals[f"{base}{j}"] = jet
            jet *= -(j+1)+sign*2*spin
    return vals


def top_coefficient(name, representative, r, spin):
    vals = regular_spin(r,spin)
    k,beta = sp.symbols("k beta", nonzero=True)
    terms = collected(name)
    degree = lambda m: degree_parts(m)[0]*representative+degree_parts(m)[1]
    top = max(degree(m) for m,c in terms)
    groups = defaultdict(lambda: 0)
    for mon,coef in terms:
        if degree(mon) != top:
            continue
        kp,_,bp,m = mon
        # Collect small coefficients before evaluating jet polynomials.
        groups[(kp,bp,m)] += coef
    total = 0
    for (kp,bp,m),coef in groups.items():
        term = sp.Rational(coef)*k**kp*beta**bp
        for v,e in m:
            term *= vals[v]**e
        total += term
    return top, sp.factor(total)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--value",help="representative weight r, or only compute ranges")
    parser.add_argument("--fixed",action="store_true",help="substitute the representative for r in coefficients")
    parser.add_argument("names",nargs="*",default=[])
    args=parser.parse_args()
    r,spin=sp.symbols("r z")
    for name in args.names or RESIDUALS:
        if args.value is None:
            print(name,"breaks",regimes(name),flush=True)
        else:
            rep=Fr(args.value)
            top,coeff=top_coefficient(name,rep,sp.Rational(rep) if args.fixed else r,spin)
            print(name,"degree at",rep,"=",top, "coefficient",coeff,flush=True)
