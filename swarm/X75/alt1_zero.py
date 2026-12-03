"""Newton faces at hF=0, k=infinity, x and l=Dk/k tending to zero. beta=1."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import sys

from flint import fmpq, fmpq_mpoly_ctx
import sympy as s

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"swarm/X73"))
from curvature_pole import CurvaturePole
from pole_symbols import PARAMS


class ZeroBoundary(CurvaturePole):
    def __init__(self,order=5):
        self.order=order
        names=("k","ki","x","l")+tuple(f"{label}{j}" for label in ("p","r") for j in range(order+1))+tuple(sorted(PARAMS))
        self.ring=r=fmpq_mpoly_ctx.get(names)
        self.v=v=dict(zip(names,r.gens()))
        k,ki,x,l=list(v.values())[:4]
        self.unit=k*ki-1
        self.erhs=[k,-ki,x*v["p0"],l*v["r0"]]
        for label in ("p","r"):
            self.erhs += [v[f"{label}{j+1}"] for j in range(order)]+[r.constant(0)]
        z=k*x*(x+l*v["p0"])
        self.env=dict(v,hF=r.constant(0),K0=r.constant(1),Kb0=k,u0=r.constant(1),ub0=ki,
                      g0=x+ki,gb0=k*x-1,Q0=ki*(2*x-l+ki+z)*fmpq(1,4),Qb0=k*(2*x-l-ki-z)*fmpq(1,4))
        twist=l+ki-z
        for j in range(order):
            for base,sign in (("Q",1),("Qb",-1)):
                prev=self.env[f"{base}{j}"]
                self.env[f"{base}{j+1}"]=(l*self.E(prev)+sign*twist*prev)%self.unit
        self.cache={}

    def E(self,f):
        ans=self.ring.constant(0)
        for j,rhs in enumerate(self.erhs):
            if rhs:
                ans.iadd(f.derivative(j)*rhs)
        return ans%self.unit

    def groups(self,poly):
        groups=defaultdict(dict)
        for ex,c in poly.terms():
            groups[(int(ex[0]-ex[1]),int(ex[2]),int(ex[3]))][(0,)*4+tuple(ex[4:])]=c
        return {k:self.ring.from_dict(v) for k,v in groups.items()}

    def rows(self):
        k,ki=self.v["k"],self.v["ki"]
        c=(self.eval("C3")*ki**2)%self.unit
        w=(self.eval("L4_W11")*ki)%self.unit
        f=self.eval("L5_W12")
        g=(self.eval("L5_W21")*ki)%self.unit
        # K=1 section removes kappa^3 and kappa^4 from H03,H04.
        h=self.eval("L4_H03")
        coeffs={"C":c,"Cd":self.E(c),"W":w,"Wd":self.E(w),"P":f+g,"N":f-g,"H":h,"Hd":self.E(h)}
        return {n:self.groups(poly) for n,poly in coeffs.items()}

    def coefficient(self,parts,m,d,zero_x=False):
        X,L=s.symbols("X L",nonzero=True)
        exponents=list(parts)
        if zero_x:
            exponents=[(a,b,c) for a,b,c in parts if b==0]
        degree=lambda exp:exp[0]-m*exp[1]-d*exp[2]
        height=max(degree(e) for e in exponents)
        coeff=0
        p0=s.Symbol("m") if m!=0 else s.S.Zero
        d0=s.Symbol("d")
        env={p:s.Symbol(p) for p in PARAMS}
        for j in range(self.order+1):
            env[f"p{j}"]=-p0 if j==0 else 0
            env[f"r{j}"]=-d0 if j==0 else 0
        for a,b,c in exponents:
            if degree((a,b,c))!=height:
                continue
            for ex,co in parts[a,b,c].terms():
                term=s.Rational(int(co.p),int(co.q))*X**b*L**c
                for var,e in zip(list(self.v)[4:],ex[4:]):
                    if e:term*=env[var]**int(e)
                coeff+=term
        return height,s.factor(coeff)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("weights",nargs="+",help="m,d with x~X*k^-m, ell~L*k^-d. Use zero,d for x identically zero.")
    args=ap.parse_args()
    C=ZeroBoundary()
    rows=C.rows()
    print("support sizes",[(n,len(P)) for n,P in rows.items()],flush=True)
    for pair in args.weights:
        m,d=pair.split(",")
        zero_x=(m=="zero");m=F(0) if zero_x else F(m); d=F(d)
        print(f"x={'zero' if zero_x else m}, ell={d}",flush=True)
        for name,parts in rows.items():
            h,f=C.coefficient(parts,m,d,zero_x=zero_x)
            print(name,h,f,flush=True)


if __name__=="__main__":
    main()
