"""Intrinsic residuals for valuation at a pole of k=K Kbar.

Normalize beta=k(a-b)/2=1 by a constant spatial dilation, take K=1, and
write l=Dk/k, a=x+1/k, b=x-1/k. Introduce z=k*(x^2+Dx-hF).
At a meromorphic place r0=(k d/dk)log(l), t0=(k d/dk)log(z) are bounded,
and their higher Euler derivatives r1,t1,... tend to zero.
"""
import argparse
from collections import defaultdict
from fractions import Fraction as Fr

from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp

from pole_symbols import PARAMS, RESIDUALS


class CurvaturePole:
    def __init__(self, order):
        self.order=order
        names=("k","ki","x","l","z")+tuple(f"r{j}" for j in range(order+1))+tuple(
            f"t{j}" for j in range(order+1))+tuple(sorted(PARAMS))
        self.ring=r=fmpq_mpoly_ctx.get(names)
        self.v=v=dict(zip(names,r.gens()))
        k,ki,x,l,z=list(v.values())[:5]
        self.unit=k*ki-1
        self.rhs=[k*l,-ki*l,v["hF"]-x*x+z*ki,v["r0"]*l*l,v["t0"]*l*z]
        for base in ("r","t"):
            self.rhs.extend([l*v[f"{base}{j+1}"] for j in range(order)]+[r.constant(0)])
        self.env=dict(v,K0=r.constant(1),Kb0=k,g0=x+ki,gb0=k*x-1,u0=r.constant(1),ub0=ki,
                      Q0=(ki*(2*x-l+ki+z))*fmpq(1,4),Qb0=(k*(2*x-l-ki-z))*fmpq(1,4))
        twist=l+ki-z
        for j in range(order):
            for base,sign in (("Q",1),("Qb",-1)):
                prev=self.env[f"{base}{j}"]
                self.env[f"{base}{j+1}"]=(self.D(prev)+sign*twist*prev)%self.unit
        self.cache={}

    def D(self,f):
        ans=self.ring.constant(0)
        for j,rhs in enumerate(self.rhs):
            if rhs:
                ans.iadd(f.derivative(j)*rhs)
        return ans % self.unit

    def eval(self,name):
        total=self.ring.constant(0)
        for n,d,mono in RESIDUALS[name]:
            term=self.ring.constant(fmpq(n,d))
            imag=0
            for v,e in mono:
                if v=="I":
                    imag=e
                    continue
                key=(v,e)
                if key not in self.cache:
                    self.cache[key]=self.env[v]**e%self.unit
                term=term*self.cache[key]%self.unit
            assert imag%2==int("_W" in name)
            total.iadd(-term if imag//2%2 else term)
        return total%self.unit

    def coefficients(self,f):
        groups=defaultdict(dict)
        for ex,co in f.terms():
            e=tuple(map(int,(ex[0]-ex[1],)+tuple(ex[2:5])))
            groups[e][(0,)*5+tuple(ex[5:])]=co
        return {e:self.ring.from_dict(group) for e,group in groups.items()}

    def highest(self,f,weights,show=True):
        groups=self.coefficients(f)
        degree=lambda key:sum(w*e for w,e in zip(weights,key))
        top=max(map(degree,groups))
        terms={e:g for e,g in groups.items() if degree(e)==top}
        if show:
            print("degree",top, "support",list(terms))
        return terms


def at_limits(C,terms,dl,dz):
    X,L,Z=sp.symbols("X L Z",nonzero=True)
    vals={p:sp.Symbol(p) for p in PARAMS}
    for j in range(C.order+1):
        vals[f"r{j}"]=dl if j==0 else 0
        vals[f"t{j}"]=dz if j==0 else 0
    out=0
    for (_,x,l,z),poly in terms.items():
        for ex,co in poly.terms():
            term=sp.Rational(int(co.p),int(co.q))*X**x*L**l*Z**z
            for name,e in zip(list(C.v)[5:],ex[5:]):
                if e: term*=vals[name]**int(e)
            out+=term
    return sp.factor(out)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--level",type=int,choices=(3,4,5),default=5)
    p.add_argument("--weights",nargs=3,help="pole exponents of x,l,z relative to k")
    args=p.parse_args()
    order={3:2,4:3,5:5}[args.level]
    C=CurvaturePole(order)
    rows={"C3":C.eval("C3")}
    if args.level>=4:
        rows["W11"]=C.eval("L4_W11")
    if args.level>=5:
        f,g=C.eval("L5_W12"),C.eval("L5_W21")
        # Frame K=1 has Kbar=k. In the Frenet frame W21/W12 gains 1/k.
        rows["W+"]=f+g*C.v["ki"]
        rows["W-"]=f-g*C.v["ki"]
    for name,f in rows.items():
        f=f%C.unit
        G=C.coefficients(f)
        print(name,len(f),"monomials",len(G),"spatial exponents, z degree",f.degrees()[4],flush=True)
        if args.weights:
            mx,dl,dz=map(Fr,args.weights)
            terms=C.highest(f,(1,mx,dl,dz))
            print(at_limits(C,terms,sp.Symbol("d"),sp.Symbol("q")),flush=True)
