"""One full transverse layer at the six physical half-wall rates, in Q[r]/(q6)."""
from collections import defaultdict
from contextlib import redirect_stdout
from functools import lru_cache
from io import StringIO
from itertools import combinations
from flint import fmpq_mpoly_ctx, fmpq
import sympy as s
from critical_actual import calculate
from tie_balance import PROFILE


def main(engine):
    r=s.Symbol('r')
    q=81*r**6-1041*r**5-2425*r**4+5010*r**3-2425*r**2-1041*r+81
    q4=9*r**4-192*r**3+806*r**2-192*r+9
    guard=(r-1)**2*(23*r**2+42*r+23)
    tau=-q4/guard
    chi=-(r+1)**3*(81*r**6-438*r**5-20057*r**4+32028*r**3-20057*r**2-438*r+81)/(512*r**2*(r-1)*guard)
    eta=-(111*r**6+17710*r**5-4063*r**4-31036*r**3-4063*r**2+17710*r+111)/(192*r*guard)
    assert s.gcd(q4,guard)==1 and s.gcd(q,q4*guard*chi.as_numer_denom()[0])==1
    names=['r','b','ib']+[u for u in PROFILE if u not in ('b','mGGG','lFF')]
    K=fmpq_mpoly_ctx.get(tuple(names));g=dict(zip(names,K.gens()))
    zero=K.constant(0);one=K.constant(1);bi=g['b']*g['ib']-1
    def embed(v):
        return K.from_dict({(i,)+(0,)*(len(names)-1):fmpq(int(a.p),int(a.q)) for (i,),a in s.Poly(v,r,domain='QQ').terms()})
    mod=embed(q)
    def red(v):return (v%mod)%bi
    def qratio(p):
        n,d=s.cancel(p).as_numer_denom()
        return embed(s.rem(s.rem(n,q,r)*s.invert(d,q,r),q,r))
    T,X,G=qratio(tau),qratio(chi),qratio(eta)
    pows={'r':g['r'],'tau':T,'lFF':G-g['hF']*(g['omG']**2+g['lGG']),
          'mGGG':X*g['ib']-g['omG']**3-3*g['omG']*g['lGG']}
    vals={**g,**pows}
    with redirect_stdout(StringIO()):_,field=calculate(engine,4,False,True)
    print('full physical field and rows at weight four',flush=True)
    keys=['H30','H41','H42','H43','H44','DW30','DW31','DH41','DH42','DH43','DH44','DH30']
    loc=dict(zip(names,s.symbols(' '.join(names))))
    def sp(v):
        v=v.to_dict()
        shift=max((a[2]-a[1] for a in v),default=0)
        out=0
        for a,cf in v.items():
            p=s.Rational(int(cf.numerator),int(cf.denominator))*r**a[0]*loc['b']**(a[1]-a[2]+shift)
            for i in range(3,len(names)):
                if a[i]:p*=loc[names[i]]**a[i]
            out+=p
        return out
    @lru_cache(None)
    def pw(k,i):return red(vals[k]**i)
    @lru_cache(None)
    def inverse(raw):
        ar=s.sympify(raw.replace('^','**'),locals={'r':r})
        assert ar.free_symbols<={r}
        return qratio(1/ar)
    res=[]
    for cp,dp in ((2,3),(3,5),(2,5)):
        @lru_cache(None)
        def weight(terms):
            v=one
            for k,i in terms:v=red(v*pw(k,i))
            return v
        def ev(p):
            p=p.subs({'c':cp,'d':dp});ns=p.context().names()
            v=zero
            for ex,cf in p.terms():
                ve=tuple((k,i) for k,i in zip(ns,ex) if i)
                v+=weight(ve)*cf
            return red(v)
        mat={}
        for k in keys:
            h=2 if k=='H30' else 3
            a,b=field[h][k],field[h+1][k]
            assert not ev(a.n),(k,'nonzero base')
            den=inverse(str(ev(a.d)))
            mat[k]=[red(ev(a.n.derivative(i))*den) for i in ('r','tau')]
            mat[k]+=[red(ev(b.n)*inverse(str(ev(b.d))))]
        pivot=None
        for ku,kv in combinations(keys,2):
            u,v=mat[ku],mat[kv]
            det=red(u[0]*v[1]-v[0]*u[1])
            if det and s.gcd(sp(det),q)==1:
                pivot=(ku,kv,det);break
        assert pivot
        ku,kv,de=pivot;u,v=mat[ku],mat[kv]
        print('positions',cp,dp,'pivot',ku,kv,flush=True)
        for k,row in mat.items():
            m=red(de*row[2]+row[0]*red(u[1]*v[2]-v[1]*u[2])+row[1]*red(v[0]*u[2]-u[0]*v[2]))
            if not m:continue
            eq=sp(m)
            fac=s.factor_list(eq)[1]
            coeff=s.prod(a**e for a,e in fac if not (a==loc['b'] or a.free_symbols<={r} and s.gcd(a,q)==1))
            if coeff not in res:res.append(coeff)
        vs=sorted(set.union(*(p.free_symbols for p in res))-{r},key=str)
        print('non-unit positional minors',len(res),'variables',vs,flush=True)
        if len(vs)<=6:
            gb=s.groebner(res+[q],*vs,r,order='grevlex')
            print('basis length',len(gb),'unit',list(gb)==[1],flush=True)
            if list(gb)==[1]:
                print('complete',flush=True);return
    print('remaining simultaneous minor equations after three position samples',len(res),flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
