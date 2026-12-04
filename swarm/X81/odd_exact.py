"""Every asymmetric cubic on the resonant imaginary horizontal strain chart."""
import argparse
from itertools import combinations
from reflected_jordan import build
from pure_resultant import clean,norm,necessary_res
from higher import setup

def solve(p,n):
    names,rows,_=build(n,p,odd=True)
    assert names==['ell','g','h','s','j']
    raw,vs=setup(['ell','g','h','s','t'],p);ctx=vs[0].context()
    ell,g,h,s,t=vs
    units=[ell,g,4*g+1]
    pol=[]
    for m,k,y,f in rows:
        low=min(e[4] for e in f.monoms())
        assert all((e[4]-low)%2==0 for e in f.monoms())
        v=ctx.from_dict({e[:4]+((e[4]-low)//2,):c for e,c in f.terms()})
        pol.append((m,k,y,clean(v,units,p)))
    for z,tag in [(h,(4,'gs',1)),(t,(4,'real',0))]:
        i=vs.index(z)
        f=next(v for m,k,y,v in pol if (m,k,y)==tag)
        den=f.derivative(i);num=den*z-f
        assert den and not num.derivative(i) and clean(den,units,p).is_constant()
        print('pivot',tag,den.factor(),flush=True)
        def sub(F):
            M=int(F.degrees()[i]);cc=[{} for _ in range(M+1)]
            for e,c in F.terms():cc[e[i]][e[:i]+(0,)+e[i+1:]]=c
            v=sum((ctx.from_dict(b)*num**j*den**(M-j) for j,b in enumerate(cc) if b),ctx.constant(0))
            return clean(v,units,p)
        pol=[(m,k,y,v) for m,k,y,f in pol if (v:=sub(f))]
    projected=[]
    out=None
    print('lower rows (ell,g,s)',[(m,k,y,tuple(f.degrees()[i] for i in (0,1,3))) for m,k,y,f in pol],flush=True)
    for (ma,ka,ya,a),(mb,kb,yb,b) in combinations(pol,2):
        H=clean(necessary_res(a,b,3),units,p)
        if not H:continue
        print('s-resultant',ma,ka,ya,mb,kb,yb,'bidegree',H.degrees()[:2],flush=True)
        for v in projected[:3]:
            Z=clean(necessary_res(v,H,1),units+[ell+1],p)
            if not Z:continue
            out=Z if out is None else norm(out.gcd(Z),p)
            print('g-resultant degree',Z.degrees()[0],'gcd',out.degrees()[0],flush=True)
            if out.is_constant():
                print('PASS unit on every asymmetric resonant cubic');return True
        projected.append(H)
    print('UNFINISHED',out.factor() if out is not None and out.degrees()[0]<100 else None,flush=True);return False

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=0);ap.add_argument('--n',type=int,default=6)
    a=ap.parse_args()
    if not solve(a.prime,a.n):raise SystemExit(3)
