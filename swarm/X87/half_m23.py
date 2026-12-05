"""A second recurrence on two off-class Gaussian-rational Laurent jet charts.

The first calculation supplies the admissible lower jets. The actual rows
come from the M23 recurrence with Riccati used to define torsion exactly.
"""
from flint import Ordering, fmpq, fmpq_mpoly_ctx

from bounded_six import check
from review.m23_laurent_compare import LOWER, UPPER, LaurentEngine


class HalfChart(LaurentEngine):
    def __init__(self,calc,seed):
        self.names=["tinv","J","u","v","k"]
        self.ctx=fmpq_mpoly_ctx.get(self.names,Ordering.lex)
        self.g=g=dict(zip(self.names,self.ctx.gens()))
        self.idx={s:i for i,s in enumerate(self.names)}
        self.one,self.zero=self.ctx.constant(1),self.ctx.constant(0)
        t,k,J=g["tinv"],g["k"],g["J"]
        self.relL=t*k-1
        self.relJ=J**2+1
        self.eta=fmpq(1)
        self.u,self.v=g["u"],g["v"]
        self.q=self.u**2+self.v**2
        self.cnames=LOWER+UPPER
        nu=seed+1
        params={s:self.ctx.constant((seed+3*i)%5-2) for i,s in enumerate(calc.r.names)}
        params.update(J=J,nu=self.ctx.constant(nu),ni=self.ctx.constant(fmpq(1,nu)))
        images=[params[s] for s in calc.r.names]
        self.image=lambda p:self.red(p.compose(*images,ctx=self.ctx))
        g.update({s:self.image(calc.val[s]) for s in self.cnames})
        self.nu=g["nu"]=params["nu"]
        self.nui=g["nui"]=params["ni"]
        x=J+self.image(calc.val["x2"])*t**2+self.image(calc.val["x4"])*t**4
        l=-J/2+self.image(calc.val["l2"])*t**2+self.image(calc.val["l4"])*t**4
        self.dtab={"k":self.red(nu*l*k),"tinv":self.red(-nu*l*t)}
        self.a,self.d,self.kap=t,k,k
        self.sig,self.b=-x,self.red(-k*x)
        self.tau=self.red(g["I2"]-(self.dphi(self.sig)+nu*(1+x**2+t**4))*k**2/2)
        g["P0"]=self.red(nu*(l+x))
        g.update(k0=k,L=t,k1=self.dtab["k"])
        self.iota={0:self.nu,2:g["j2"],4:g["j4"]}
        self.V,self.f,self.cond={},{},{}

    def red(self,p):
        return divmod(divmod(p,self.relL)[1],self.relJ)[1]

    def power(self,p,degree):
        vals={}
        for mon,c in p.to_dict().items():
            ik,it=self.idx["k"],self.idx["tinv"]
            if mon[ik]-mon[it]==degree:
                exp=list(mon)
                exp[ik]=exp[it]=0
                vals[tuple(exp)]=c
        return self.ctx.from_dict(vals)


def run():
    calc,predicted=check()
    for seed in (1,2):
        E=HalfChart(calc,seed)
        E.setB()
        E.first_order()
        for m in range(2,6):
            cs,q=E.level(m)
            rows={**{f"C{m}{j}":cs[j] for j in range(2,m)},f"Q{m}":q}
            for nm,p in rows.items():
                assert all(E.power(p,2*m-j)==0 for j in range(6))
                if nm in ("Q2","C32","C42","C43","Q4"):
                    assert E.power(p,2*m-6)==0,nm
                if m==5:
                    a=E.power(p,4)
                    assert a==E.image(predicted[nm]),(nm,a,E.image(predicted[nm]))
                    print("M23",seed,nm,"k^4",a,flush=True)
    print("M23_TWO_COMPLEX_HALF_JETS_MATCH")


if __name__=="__main__":
    run()
