"""Compare the raw depth-seven table with original M23 rows at exact Laurent germs."""
import json
from pathlib import Path

from flint import Ordering,fmpq,fmpq_mpoly,fmpq_mpoly_ctx

from boozer import STRENGTH
from half_m23 import HalfChart
from pole_paths import SCRATCH
from review.m23_laurent_compare import LOWER,UPPER


class FullChart(HalfChart):
    def __init__(self,seed,source):
        self.names=["tinv","J","u","v","k"]
        self.ctx=fmpq_mpoly_ctx.get(self.names,Ordering.lex)
        self.g=g=dict(zip(self.names,self.ctx.gens()))
        self.idx={s:i for i,s in enumerate(self.names)}
        self.one,self.zero=self.ctx.constant(1),self.ctx.constant(0)
        t,k,J=g["tinv"],g["k"],g["J"]
        h=t**2
        self.relL=t*k-1
        self.relJ=J**2+1
        self.eta=fmpq(1)
        self.u,self.v=g["u"],g["v"]
        self.q=self.u**2+self.v**2
        self.cnames=LOWER+UPPER
        self.nu=nu=self.ctx.constant(fmpq(2*seed+1,seed+1))
        self.nui=self.ctx.constant(fmpq(seed+1,2*seed+1))
        odd={s for group in STRENGTH.values() for s in group[1::2]}
        params={s:self.ctx.constant(fmpq((7*i+3*seed)%17-8,1+(i+seed)%3)) for i,s in enumerate(self.cnames)}
        g.update({s:self.red(v*(J if s in odd else 1)) for s,v in params.items()})
        g.update(nu=nu,nui=self.nui,k0=k,L=t)
        params.update(J=J,nu=nu,ni=self.nui)
        xs={1:self.ctx.constant(2 if seed==1 else -1),2:self.ctx.constant(-1),3:self.ctx.constant(fmpq(seed,3))}
        ps={1:self.ctx.constant(1-seed),2:self.ctx.constant(3),3:self.ctx.constant(fmpq(2,5))}
        x=J*(1+sum((v*h**j for j,v in xs.items()),self.zero))
        p=J*sum((v*h**j for j,v in ps.items()),self.zero)
        ell=self.red(p-x)
        self.dtab={"k":self.red(nu*ell*k),"tinv":self.red(-nu*ell*t)}
        self.a,self.d,self.kap=t,k,k
        self.sig,self.b=-x,self.red(-k*x)
        self.tau=self.red(g["I2"]-(self.dphi(self.sig)+nu*(1+x**2+h**2))*k**2/2)
        spin=self.red((self.tau-g["I2"])*self.nui+h)
        assert self.power(spin,0)==0
        for j in range(1,8):
            params[f"X{j}"]=xs.get(j,self.zero)
            params[f"P{j}"]=ps.get(j,self.zero)
            params[f"T{j}"]=self.power(spin,-2*j)
        self.images=[params.get(s,self.zero) for s in source.names()]
        g.update(P0=self.red(nu*p),k1=self.dtab["k"])
        self.iota={0:nu,2:g["j2"],4:g["j4"]}
        self.V,self.f,self.cond={},{},{}


def check():
    file=SCRATCH/"full7.json"
    data=json.loads(file.read_text())
    src=fmpq_mpoly_ctx.get(data["names"],Ordering.lex)
    raw={k:fmpq_mpoly(s,src) for k,s in data["raw"].items() if not k.startswith("Ric")}
    for seed in (1,2):
        E=FullChart(seed,src)
        E.setB()
        E.first_order()
        for m in range(2,6):
            cs,ode=E.level(m)
            rows={**{f"C{m}{j}":cs[j] for j in range(2,m)},f"Q{m}":ode}
            for nm,p in rows.items():
                phases=[E.one,E.g["J"]]
                for j in range(8):
                    actual=E.power(p,2*m-2*j)
                    stored=raw.get(f"{nm}_h{j}")
                    expr=E.zero if stored is None else E.red(stored.compose(*E.images,ctx=E.ctx))
                    phases=[u for u in phases if actual==E.red(u*expr)]
                    assert phases,(seed,nm,j,str(actual),str(expr))
                assert len(phases)==1
                print("seed",seed,nm,"matched 8 coefficients, phase",phases[0],flush=True)
    print("M23_FULL_SPEED_TWO_EXACT_JETS_MATCH")


if __name__=="__main__":
    check()
