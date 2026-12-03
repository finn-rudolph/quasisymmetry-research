"""First transverse coefficient at the critical tangential scale. Q arithmetic."""
from pathlib import Path
from functools import lru_cache
from collections import defaultdict
from flint import fmpq as Q,fmpq_mpoly_ctx
from critical_speed import ROWS,raw,PARAMS

class Lift:
    def __init__(self):
        names=('c','C','d','D','x','U','V','Z','b',*sorted(PARAMS))
        self.r=fmpq_mpoly_ctx.get(names);self.g=dict(zip(names,self.r.gens()))
        self.zero=self.r.constant(0);self.one=self.r.constant(1)
        g=self.g;c,d,x,U,V,Z=(g[k] for k in ('c','d','x','U','V','Z'))
        self.dt=2*(c+d-x)
        self.e0={0:U,1:-g['C']**2*U,2:V,3:-g['D']**2*V,5:Z}
        self.e1={4:g['hF']-x**2}
        # Triangular solve for EV and EZ. The coefficient of EZ in W11
        # includes its contribution through E(EV).
        self.e0[6]=self.red((U+V-8*d*Z-16*U*V)*g['C']/8)
        simple=self.evaluate(['L4_W11'])
        self.e0[7]=self.red(-simple['L4_W11'][0]*g['D']/32)
        rr=self.evaluate(['C3'])
        self.e1[6]=self.red(-rr['C3'][1]*g['C']/8)
        rr=self.evaluate(['L4_W11'])
        self.e1[7]=self.red(-rr['L4_W11'][1]*g['D']/32)
        rr=self.evaluate(['C3','L4_W11'])
        assert all(not x for pair in rr.values() for x in pair)
    def red(self,f):
        store=defaultdict(lambda:Q(0))
        for e,co in f.terms():
            v=list(e)
            for i in (0,2):
                n=min(v[i],v[i+1]);v[i]-=n;v[i+1]-=n
            store[tuple(v)]+=co
        return self.r.from_dict({e:c for e,c in store.items() if c})
    def field(self,f,order):
        return self.red(sum((f.derivative(i)*a for i,a in (self.e0 if order==0 else self.e1).items()),self.zero))
    def jets(self,jmax):
        env={}
        for key,sgn in [('Q',1),('Qb',-1)]:
            q=self.g['c' if sgn==1 else 'd'];r=self.zero
            for j in range(jmax+1):
                env[key+str(j)]=(q,r)
                twist=-2*sgn*(self.g['c']-self.g['d'])-j*self.dt
                q,r=self.field(q,0),self.red(self.field(r,0)+self.field(q,1)+twist*q)
        return env
    @lru_cache(None)
    def groups(self,name):
        if name.startswith(('H5','W4')):
            from critical_level6 import six
            _,entries=six(2)[name]
            terms=dict(entries)
        else:
            terms=raw(name)
        def weight(m):return m[0]+2*sum(int(v.lstrip('Qb'))*e for v,e in m[3] if v.startswith("Q"))
        top=max(map(weight,terms))
        groups=defaultdict(lambda:self.zero)
        for key,val in terms.items():
            k,xp,bp,mon=key;gap=top-weight(key)
            assert gap%2==0
            if gap>2:continue
            co=Q(val.numerator,val.denominator)*self.g['x']**xp*self.g['b']**bp;factors=[]
            for v,e in mon:
                if v=='I':co*=(-1)**(e//2)
                elif v in PARAMS:co*=self.g[v]**e
                else:factors.extend([v]*e)
            groups[gap//2,tuple(sorted(factors))]+=co
        return {k:v for k,v in groups.items() if v}
    def evaluate(self,names):
        gm={n:self.groups(n) for n in names}
        jmax=max(int(v.lstrip('Qb')) for gs in gm.values() for (_,vs) in gs for v in vs)
        jets=self.jets(jmax)
        @lru_cache(None)
        def product(vs):
            if not vs:return self.one,self.zero
            a,b=product(vs[:-1]);g,h=jets[vs[-1]]
            return self.red(a*g),self.red(a*h+b*g)
        values={}
        for n,gs in gm.items():
            p=q=self.zero
            for (i,k),v in gs.items():
                f,g=product(k)
                if i==0:p+=v*f;q+=v*g
                else:q+=v*f
            values[n]=(self.red(p),self.red(q))
        return values
def main():
    m=Lift()
    rr=m.evaluate(ROWS)
    for n,(p,q) in rr.items():
        print(n,len(p),len(q),'parameters',sorted(k for k in PARAMS if q.degrees()[m.r.names().index(k)]>0),flush=True)
if __name__=='__main__':main()
