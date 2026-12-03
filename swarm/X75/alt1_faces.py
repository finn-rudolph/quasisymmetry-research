"""Polarized residuals at alternative 1, with X scaled to one when nonzero."""
from collections import defaultdict
from fractions import Fraction
from math import comb
from pathlib import Path
import argparse
import sys

import sympy as s
from functools import lru_cache

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "X73"))
from coincident import collected
from pole_symbols import PARAMS


def polar(n,j,v):
    return sum(comb(j,a)*comb(n-j,v-a)*(-1)**(v-a)
               for a in range(max(0,v-n+j),min(j,v)+1))


@lru_cache(None)
def raw(name):
    if name in ("C3", "L4_W11"):
        return dict(collected(name))
    typ, n, v = name[0], int(name[1]), int(name[2])
    level = n + (2 if typ == "W" else 1)
    js = range(1, n) if typ == "W" else range(n+1)
    sums = defaultdict(Fraction)
    for j in js:
        for key, value in collected(f"L{level}_{typ}{j}{n-j}"):
            sums[key] += polar(n,j,v)*value
    return {k:v for k,v in sums.items() if v}


def face(name, x, R, sqrt_spin):
    f = raw(name)
    def degree(key):
        k, _, _, mon = key
        return k + sum((1+int(a.lstrip("Qb")))*p for a,p in mon if sqrt_spin and a.startswith("Q"))
    top = max(map(degree, f))
    b,Z = s.symbols("b Z")
    env = {p:s.Symbol(p) for p in PARAMS}
    env.update(I=s.I, hF=x*x)
    for pref,sgn in (("Q",1),("Qb",-1)):
        val = sgn*Z/4 if sqrt_spin else (2*x-R*x+sgn*Z)/4
        for j in range(7):
            env[f"{pref}{j}"] = val
            val *= -sgn*Z
    out = 0
    for key,c in f.items():
        if degree(key) != top:
            continue
        _,xp,bp,mon = key
        t = s.Rational(c)*x**xp*b**bp
        for var,e in mon:
            t *= env[var]**e
        out += t
    return top, s.factor(out)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--sqrt",action="store_true")
    p.add_argument("--R",default="1")
    p.add_argument("--X",default="1")
    p.add_argument("--reduce",action="store_true")
    p.add_argument("--symmetric",action="store_true")
    p.add_argument("--Z")
    args=p.parse_args()
    names=["C3","L4_W11","W30","W31",*[f"H{n}{v}" for n in (3,4) for v in range(n+1)]]
    eqs=[]
    b,Z=s.symbols("b Z")
    X,R=s.Rational(args.X),s.Rational(args.R)
    for name in names:
        top,f=face(name,X,R,args.sqrt)
        f=s.cancel(f/(s.I if name.startswith("W") or name=="L4_W11" else 1))
        if args.symmetric:
            f=f.subs({s.Symbol("omG"):0,s.Symbol("lFG"):0})
        if args.sqrt and R==s.Rational(4,3):
            f=s.rem(s.expand(f), Z*Z-4,Z)
        if not args.sqrt and R==2 and X!=0:
            f=f.subs(Z,0)
        if args.Z is not None:
            f=f.subs(Z,s.Rational(args.Z))
        eqs.append((name,f))
        if not args.reduce:
            print(name,top,f,flush=True)
    if not args.reduce:
        return
    order="hFF lFF hFFF mFFF hFFFF lGG mFGG mFFG mGGG lFG omF omG".split()
    subs={}
    remaining=[]
    def simplify(f):
        f=s.factor(f.subs(list(subs.items())))
        numerator=s.fraction(f)[0]
        fac=s.factor_list(numerator)[1]
        return s.prod(t**e for t,e in fac if t!=b) if fac else numerator
    for name,f in eqs:
        f=simplify(f)
        if f==0:
            continue
        for key in order:
            var=s.Symbol(key)
            coeff=f.diff(var)
            if coeff and not coeff.free_symbols:
                subs[var]=s.factor(var-f/coeff)
                print("solve",name,var,subs[var],flush=True)
                break
        else:
            remaining.append((name,f))
    for name,f in remaining:
        val=simplify(f)
        if val:
            print("condition",name,val,flush=True)
    print("EXIT 0")


if __name__=="__main__":
    main()
