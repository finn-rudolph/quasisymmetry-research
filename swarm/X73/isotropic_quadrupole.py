"""Unreduced flow on the complex divisor Q=0, delta=1; v=Qbar on K=1."""
from flint import fmpq,fmpq_mpoly_ctx

from pole_symbols import PARAMS,RESIDUALS


class Isotropic:
    def __init__(self):
        names=("a","k","ki","v","p")+tuple(sorted(PARAMS))
        self.ring=ring=fmpq_mpoly_ctx.get(names)
        self.vars=vals=dict(zip(names,ring.gens()))
        a,k,ki,v,p=list(vals.values())[:5]
        self.unit=k*ki-1
        self.da=vals["hF"]-a*a
        self.dk=2*a*k+1-2*v
        self.dv=p
        self.env=dict(vals,K0=ring.constant(1),Kb0=k,g0=a,gb0=k*a+1,u0=ring.constant(1),ub0=ki)
        for j in range(7):self.env[f"Q{j}"]=ring.constant(0)
        self.env["Qb0"]=v
        self.jets(2)
        c3=self.eval("C3")
        assert c3.derivative(4)==-k
        self.dv=((c3+k*p)*ki)%self.unit
        self.jets(6)
        assert not self.eval("C3")

    def jets(self,order):
        a=self.vars["a"]
        for j in range(order):
            v=self.env[f"Qb{j}"]
            self.env[f"Qb{j+1}"]=(self.D(v)-2*a*v)%self.unit

    def D(self,f):
        ki=self.vars["ki"]
        return (self.da*f.derivative(0)+self.dk*(f.derivative(1)-ki**2*f.derivative(2))+
                self.dv*f.derivative(3))%self.unit

    def eval(self,name):
        result=self.ring.constant(0)
        cache={}
        for n,d,mon in RESIDUALS[name]:
            if any(v.startswith("Q") and not v.startswith("Qb") for v,e in mon):continue
            imag=0
            term=self.ring.constant(fmpq(n,d))
            for v,e in mon:
                if v=="I":imag=e;continue
                if (v,e) not in cache:cache[v,e]=self.env[v]**e%self.unit
                term=(term*cache[v,e])%self.unit
            assert imag%2==int("_W" in name)
            result.iadd(-term if imag//2%2 else term)
        return result%self.unit


if __name__=="__main__":
    O=Isotropic()
    print("Dv",O.dv)
    for row in RESIDUALS:
        if row!="C3":
            p=O.eval(row)
            print(row,len(p),"degrees",p.degrees()[:4],flush=True)
