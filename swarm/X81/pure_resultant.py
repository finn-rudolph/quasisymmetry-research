"""Exact nested resultants for the three-variable tilted horizontal Jordan screen."""
import argparse
from itertools import combinations
from math import gcd,lcm
from flint import fmpq,fmpq_mpoly_ctx,nmod_mpoly_ctx
from aligned_pure import build

def norm(f,p):
    if not f:return f
    if p:return f/f.leading_coefficient()
    num=gcd(*(int(v.p) for v in f.coeffs()))
    den=lcm(*(int(v.q) for v in f.coeffs()))
    return f*fmpq(den,num)

def clean(f,units,p):
    if not f:return f
    for u in units:
        assert not u.is_constant()
        while True:
            q,r=divmod(f,u)
            if r:break
            f=q
    return norm(f,p)

def necessary_res(f,g,variable):
    # FLINT's resultant of two degree-zero polynomials is the empty determinant.
    # Either original polynomial itself is necessary in that case.
    if not f.degrees()[variable] and not g.degrees()[variable]:return f
    return f.resultant(g,variable)

def projected(p,n=6,polar='shear'):
    names,rows=build(n,p,'tilt',polar)
    assert names==['ell','g','t']
    ell,g,t=rows[0][-1].context().gens()
    fs=[norm(f,p) for _,_,_,f in rows]
    print('original multidegrees',[tuple(map(int,f.degrees())) for f in fs],flush=True)
    ctx=nmod_mpoly_ctx.get(('ell','t'),p) if p else fmpq_mpoly_ctx.get(('ell','t'))
    for a,b in combinations(range(len(fs)),2):
        h=clean(necessary_res(fs[a],fs[b],1),(ell,t,ell-t),p)
        if h:
            v=ctx.from_dict({(i,k):c for (i,j,k),c in h.terms()})
            print('pair',a,b,'bidegree',v.degrees(),'terms',len(v),flush=True)
            yield v

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--count',type=int,default=5)
    ap.add_argument('--first-only',action='store_true')
    ap.add_argument('--polar',choices=['shear','diagonal'],default='shear')
    a=ap.parse_args()
    ps=[];out=None
    for h in projected(a.prime,polar=a.polar):
        if not a.first_only and ps:
            ell,t=h.context().gens()
            # Adjacent lower-degree pairs suffice as necessary equations.
            for z in ps[:2]:
                r=clean(necessary_res(z,h,1),(ell,ell+1),a.prime)
                if not r:continue
                out=r if out is None else norm(out.gcd(r),a.prime)
                print('outer degree',r.degrees()[0],'gcd degree',out.degrees()[0],flush=True)
                if out.is_constant():
                    print('PASS unit');raise SystemExit(0)
        ps.append(h)
        if len(ps)>=a.count:break
    if a.first_only:
        print('PASS projected rows');raise SystemExit(0)
    print('remaining gcd',out.factor() if out is not None and out.degrees()[0]<60 else 'large/empty',flush=True)
    print('UNFINISHED: no unit from these resultants');raise SystemExit(3)
