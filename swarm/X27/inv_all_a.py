"""Invariant vacuum equations with a,h,r,t variable, k=1, localized a!=0.

The symbolic top-symbol elimination is over Q(a).  The converter accepts
only denominators c*a^j, represented exactly with ia*a=1.  Encountering
any other denominator stops explicitly; it never discards that component.
"""
import argparse
import json
import time
from pathlib import Path
import numpy as np
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from inv_model import InvariantModel
from model import Model, q, laurent_reduce, constant_eliminate, span_reduce


class AllAModel(InvariantModel):
    def __init__(self,L,prime=0,rankchart=False,localize_rank=False,generic=False,umbilic=False):
        assert not (generic and umbilic)
        super().__init__(L,['1','0','1','0','0'],free2=True,prime=prime,
                         rankchart=rankchart,freea=True,unit_k=True,
                         localize_rank=localize_rank or generic or umbilic,
                         strain_coords=generic or umbilic,
                         localize_generic=generic or umbilic,zero_h=umbilic)
        self.sym_a=sp.Symbol('a')
        self.symbol_denominators={}

    def scalar(self,v):
        if hasattr(v,'compose'):return v
        return Model.scalar(self,v)

    def coefficient(self,v):
        v=sp.cancel(v)
        num,den=map(lambda z:sp.Poly(z,self.sym_a),sp.fraction(v))
        dt=den.terms()
        if len(dt)!=1:
            raise ValueError(f'Unhandled symbol denominator (no result): {den.as_expr()}')
        (power,),dc=dt[0]
        C=self.ctx; a=C.gen(self.names.index('a')); ia=C.gen(self.names.index('ia'))
        out=C.constant(0)
        for (j,),c in num.terms():
            coeff=self.scalar(str(c/dc))
            out+=coeff*(a**(j-power) if j>=power else ia**(power-j))
        return out

    def symbol(self,lev):
        S=self.S; ri=np.flatnonzero((S.rowlev==lev)&self.rm)
        ci=np.flatnonzero((S.collev==lev)&self.cm)
        rm={int(v):i for i,v in enumerate(ri)}; cm={int(v):i for i,v in enumerate(ci)}
        nr=len(ri); nc=len(ci); a=self.sym_a
        A=sp.zeros(nr,nc+nr)
        for i in range(nr):A[i,nc+i]=1
        for (r,c,u),v in self.terms.items():
            if r not in rm:continue
            sv=sp.Rational(v.numerator,v.denominator)
            if c in cm and S.collev[u]==1:
                uq=[0,a,1][S.cols[u][2]]
                A[rm[r],cm[c]]+=sv*uq
            if u in cm and S.collev[c]==1:
                bq=int(S.R.harmonic_basis()[2][S.cols[c][2]]==(0,0,1))
                A[rm[r],cm[u]]+=sv*bq
        for r,c,v in self.linear:
            if r in rm and c in cm:A[rm[r],cm[c]]+=v
        rr,piv=DomainMatrix.from_Matrix(A).to_field().rref()
        R=rr.to_Matrix()
        piv=[j for j in piv if j<nc]
        assert nc-len(piv)==lev//2+3
        out=np.empty(R.shape,dtype=object)
        for i in range(nr):
            for j in range(nc+nr):out[i,j]=self.coefficient(R[i,j])
        denoms=sorted(set(str(sp.denom(sp.cancel(v))) for v in R if v))
        self.symbol_denominators[lev]=denoms
        print(json.dumps(dict(symbol_level=lev,denominators=denoms)),flush=True)
        return out,piv,ci

    def step(self,lev,compatibility_only=False):
        start=time.time(); C=self.ctx; zero=C.constant(0)
        red=lambda e:laurent_reduce(e,self.pairs,C)
        b=self.residual(lev); M,piv,ci=self.symbol(lev)
        rank=len(piv);nc=len(ci);nr=len(b)
        free=[j for j in range(nc) if j not in piv]
        self.kernel_coordinates[lev]=[
            dict(name=self.names[k],column=int(ci[j]),descriptor=list(self.S.cols[ci[j]]))
            for j,k in zip(free,self.kvars[lev])]
        if not compatibility_only:
            for j,k in zip(free,self.kvars[lev]):self.X[ci[j]]=C.gen(k)
            for i,p in enumerate(piv):
                value=-sum((red(M[i,nc+j]*b[j]) for j in range(nr) if M[i,nc+j]),zero)
                value-=sum((red(M[i,j]*self.X[ci[j]]) for j in free if M[i,j]),zero)
                self.X[ci[p]]=red(value)
        self.eqs.extend(red(sum((red(M[i,nc+j]*b[j]) for j in range(nr) if M[i,nc+j]),zero))
                         for i in range(rank,nr))
        if compatibility_only:
            self.X=[f if self.S.collev[j]<=3 else zero for j,f in enumerate(self.X)]
        protect=[j for pair in self.pairs for j in pair]
        self.eqs,self.X,nsub=constant_eliminate(self.eqs,self.X,C,protect,[],self.pairs)
        if self.span:
            while True:
                self.eqs=span_reduce(self.eqs,C,self.prime)
                self.eqs,self.X,ns=constant_eliminate(self.eqs,self.X,C,protect,[],self.pairs)
                nsub+=ns
                if not ns:break
        active=sorted(set(j for e in self.eqs for j,d in enumerate(e.degrees()) if d>0))
        info=dict(level=lev,compatibility_only=compatibility_only,equations=len(self.eqs),
                  active=len(active),substitutions=nsub,
                  max_degree=max([int(e.total_degree()) for e in self.eqs] or [0]),
                  terms=sum(len(e) for e in self.eqs),Xterms=sum(len(e) for e in self.X),
                  seconds=time.time()-start)
        self.stats.append(info);print(json.dumps(info),flush=True)
        return info

    def use_rank_chart(self):
        C=self.ctx; W=self.ranktwo(); target=C.gen(self.names.index('rankW'))
        self.eqs.append(W-target)
        low_names=('a','ia','h','s','omega','rankW') if self.strain_coords else ('a','ia','h','r','t','rankW')
        protected=[self.names.index(name) for name in low_names if name in self.names]
        protected+= [j for pair in self.pairs for j in pair]
        self.eqs,self.X,_=constant_eliminate(self.eqs,self.X,C,protected,[],self.pairs)
        assert laurent_reduce(self.ranktwo()-target,self.pairs,C)==0
        self.chart_substitution={'description':'W=rankW via exact localized monomial pivot'}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--stage',type=int,default=7)
    ap.add_argument('--prime',type=int,default=32003)
    ap.add_argument('--tag',default='inv_alla')
    ap.add_argument('--rankchart',action='store_true')
    ap.add_argument('--localize-rank',action='store_true')
    ap.add_argument('--span',action='store_true')
    ap.add_argument('--generic',action='store_true',help='Use s,omega and localize a*h*s*W!=0')
    ap.add_argument('--umbilic',action='store_true',help='Set h=0, use s,omega and localize a*s*W!=0')
    ap.add_argument('--stop-terms',type=int,default=300000)
    args=ap.parse_args()
    M=AllAModel(args.stage,args.prime,args.rankchart,args.localize_rank,args.generic,args.umbilic);M.span=args.span
    for lev in (1,2):assert not any(M.residual(lev))
    Path('swarm/X27/runs').mkdir(exist_ok=True)
    for lev in range(3,args.stage+1):
        info=M.step(lev,lev==args.stage and lev>=4)
        if lev==3 and M.rankchart:M.use_rank_chart()
        M.export(f'swarm/X27/runs/{args.tag}_L{lev}')
        if info['terms']+info['Xterms']>args.stop_terms:
            print('Explicit term cap reached; not an emptiness result.',flush=True);break
    Path(f'swarm/X27/runs/{args.tag}_denominators.json').write_text(json.dumps(M.symbol_denominators,indent=2))


if __name__=='__main__':main()
