"""Constant squared curvature, with (a-b)/2=1 by a spatial dilation.

u=c-d is the difference of Frenet quadrupoles, v=Du. The level-three
equation solves for Dv on u!=0. The variables a,b are the two metric slopes.
"""
import argparse
import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx

from pole_symbols import RESIDUALS, PARAMS


class ConstantCurvature:
    def __init__(self):
        names=("x","u","ui","v","p","k","ki")+tuple(sorted(PARAMS))
        self.ring=r=fmpq_mpoly_ctx.get(names)
        self.v=q=dict(zip(names,r.gens()))
        x,u,ui,v,p,k,ki=list(q.values())[:7]
        self.units=(u*ui-1,k*ki-1)
        self.dx=q["hF"]-1-x*x+2*u
        self.twist=2*(1-u)
        self.env=dict(q,K0=r.constant(1),Kb0=k,g0=x+1,gb0=k*(x-1),u0=r.constant(1),ub0=ki,
                      Q0=ki*(x+u)*fmpq(1,2),Qb0=k*(x-u)*fmpq(1,2))
        self.acc=p
        self.jets(2)
        c3=self.eval("C3")
        assert c3.derivative(4)==-4*k*u
        self.acc=self.reduce((c3+4*k*u*p)*ki*ui*fmpq(1,4))
        self.jets(2)
        assert not self.eval("C3")

    def reduce(self,f):
        for unit in self.units:
            f=f%unit
        return f

    def D(self,f):
        x,u,ui,v=list(self.v.values())[:4]
        return self.reduce(self.dx*f.derivative(0)+v*(f.derivative(1)-ui**2*f.derivative(2))
                           +self.acc*f.derivative(3))

    def jets(self,to):
        for j in range(to):
            for base,sign in (("Q",1),("Qb",-1)):
                prev=self.env[f"{base}{j}"]
                self.env[f"{base}{j+1}"]=self.reduce(self.D(prev)+sign*self.twist*prev)

    def eval(self,name):
        total=self.ring.constant(0)
        powers={}
        for n,d,mono in RESIDUALS[name]:
            term=self.ring.constant(fmpq(n,d))
            imag=0
            for var,e in mono:
                if var=="I":
                    imag=e
                    continue
                key=(var,e)
                if key not in powers: powers[key]=self.reduce(self.env[var]**e)
                term=self.reduce(term*powers[key])
            assert imag%2==int("_W" in name)
            total.iadd(-term if imag//2%2 else term)
        return self.reduce(total)

    def top(self,f,values,wx=1,wu=1,wv=2):
        degree=lambda e:wx*e[0]+wu*(e[1]-e[2])+wv*e[3]
        d=max(degree(e) for e,co in f.terms())
        total=0
        for ex,co in f.terms():
            if degree(ex)!=d: continue
            term=sp.Rational(int(co.p),int(co.q))
            for var,e in zip(self.v,ex):
                if e: term*=values.get(var,sp.Symbol(var))**int(e)
            total+=term
        return int(d), sp.factor(total)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--level",type=int,default=4,choices=(4,5))
    args=p.parse_args()
    O=ConstantCurvature()
    print("Dv =",O.acc,flush=True)
    O.jets(4 if args.level==4 else 6)
    k,v=sp.symbols("k v",nonzero=True)
    vals=dict(k=k,ki=1/k,x=1,u=2,ui=sp.Rational(1,2),v=v)
    for name in ("L4_W11","L4_H03","L4_H30","L5_W12","L5_W21"):
        if int(name[1])>args.level:break
        f=O.eval(name)
        d,e=O.top(f,vals)
        print(name,"terms",len(f),"v degree",f.degrees()[3],"top degree",d,"top on point",e,flush=True)
