"""Transverse matrix on the exceptional fibre p(r)=g=0 in the finite-F chart."""
from level4 import Algebra,read_basis,unipoly
from affine_graph import raw
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from flint import fmpq_poly as Poly, fmpq as Q
import sympy as sp
import sys


def parameters(source):
    basis=read_basis(source)
    x,w,o,eta,chi=sp.symbols("x w o eta chi")
    u=sp.Symbol("zz") if any(sp.Symbol("zz") in v.free_symbols for v in basis) else w
    q=next(v for v in basis if v.free_symbols=={u})
    vals={u:u}
    for k in (x,w,o,eta,chi):
        if k==u:continue
        p=next(v for v in basis if k in v.free_symbols and v.free_symbols<={u,k})
        assert sp.degree(p,k)==1
        vals[k]=sp.cancel(-p.subs(k,0)/p.diff(k))
    return u,q,{str(k):v for k,v in vals.items()}


def solve_at(engine,ring,params,pos,dg,dz):
    keys=("W30","W31","H30","DH30","H41","H42","DW30","DW31","DH41","DH42")
    ch,rows=raw("graded_"+engine,4,keys)
    plus,minus,mul=ring.add,lambda a,b:ring.add(a,ring.scale(b,Poly([-1]))),ring.mul
    scaled=lambda a,b:ring.scale(a,Poly([Q(b)]))
    cst=lambda f:ring.const(ring.val(f))
    q=(ring.zero,ring.one)+ring.szero[2:]
    x=ring.val(params["x"]);w=ring.val(params["w"])
    r0=ring.const(x)
    Z0=((4*(sp.Symbol("x")-1)*(4*sp.Symbol("x")+11)*sp.Symbol("w")
         -sp.Symbol("x")**2+16*sp.Symbol("x")-7)/(32*(3*sp.Symbol("x")-1)))
    Z=plus(cst(Z0.subs({sp.Symbol("x"):params["x"],sp.Symbol("w"):params["w"]},simultaneous=True)),scaled(q,dz))
    g=scaled(q,dg);z=mul(q,Z)
    c,d=pos
    known={"c":ring.val(c),"d":ring.val(d),"ic":ring.val(sp.Rational(1,c)),"id":ring.val(sp.Rational(1,d)),
           "L":ring.one,"omF":ring.val(params["o"]),"eta":ring.val(params["eta"]),"chi":ring.val(params["chi"])}
    var=("n","z","A","T","U","V")
    ix=[ch.r.names.index(k) for k in var]
    @lru_cache(None)
    def factor(ex):
        v=ring.one
        for k,p in ex:v=ring.red(v*ring.power(ring.const(known[k]),p)[0])
        return v
    tabs={}
    for k,p in rows.items():
        tab=defaultdict(lambda:ring.zero)
        for ex,cf in p.terms():
            i,j,a,t,u,v=(int(ex[l]) for l in ix)
            if i+j+a+2*t>4:continue
            mon=(i,j,a,t,u,v)
            unit=tuple((nm,int(e)) for nm,e in zip(ch.r.names,ex) if e and nm not in var)
            tab[mon]=ring.red(tab[mon]+factor(unit)*cf)
        tabs[k]={e:cf for e,cf in tab.items() if cf}
    def evaluate(N,r):
        h=mul(plus(plus(ring.sone,r),g),ring.inverse(minus(scaled(r,3),ring.sone)))
        U=ring.scale(plus(ring.sone,r),Poly([Q(1,16)]))
        V=ring.scale(plus(ring.sone,h),Poly([Q(1,16)]))
        n=mul(q,N)
        F=plus(ring.scale(minus(ring.sone,mul(r,h)),Poly([Q(1,16)])),n)
        T=mul(mul(q,q),mul(cst(4-params["o"]),ring.inverse(F)))
        vals=(n,z,q,T,U,V)
        @lru_cache(None)
        def power(i,j):return ring.power(vals[i],j)
        @lru_cache(None)
        def mon(e):
            v=ring.sone
            for i,j in enumerate(e):
                if j:v=mul(v,power(i,j))
            return v
        return {k:sumseries([(mon(e),v) for e,v in tab.items()]) for k,tab in tabs.items()}
    def sumseries(terms):
        out=ring.szero
        for a,b in terms:out=plus(out,ring.scale(a,b))
        return out
    W,B="W30","W31"
    base=evaluate(ring.szero,r0);test=evaluate(ring.sone,r0)
    N=ring.const(ring.red(-base[W][1]*ring.inv(test[W][1]-base[W][1])))
    r=r0
    base=evaluate(N,r)
    assert not base[W][1] and not base[B][1]
    qN=evaluate(plus(N,q),r);qr=evaluate(N,plus(r,q))
    m={k:(qN[k][2]-base[k][2],qr[k][2]-base[k][2]) for k in (W,B)}
    inv=ring.inv(ring.red(m[W][0]*m[B][1]-m[W][1]*m[B][0]))
    for j in range(1,4):
        b=evaluate(N,r)
        dn=ring.red(inv*(m[W][1]*b[B][j+1]-m[B][1]*b[W][j+1]))
        dr=ring.red(inv*(m[B][0]*b[W][j+1]-m[W][0]*b[B][j+1]))
        N=N[:j]+(dn,)+N[j+1:]
        r=r[:j]+(dr,)+r[j+1:]
    vals=evaluate(N,r)
    assert all(not v for k in (W,B) for v in vals[k])
    out={}
    for k,y in vals.items():
        if k in (W,B):continue
        d=2 if k=="H30" else 3
        assert all(not v for v in y[:d+1]),k
        out[k]=y[d+1]
    return out


def main(engine,source):
    u,q,pars=parameters(source)
    alg=Algebra(u,q,4)
    print("angular quotient degree",alg.mod.degree(),flush=True)
    common=alg.mod
    for pos in ((2,3),(3,5),(2,7)):
        a,b,c=[solve_at(engine,alg,pars,pos,*step) for step in ((0,0),(1,0),(0,1))]
        m={k:(b[k]-a[k],c[k]-a[k],a[k]) for k in a}
        for i,j,k in combinations(m,3):
            p,q,s=m[i];f,g,h=m[j];l,v,t=m[k]
            det=alg.red(p*(g*t-h*v)-q*(f*t-h*l)+s*(f*v-g*l))
            d=common.gcd(det)
            if d.degree()<common.degree():
                common=d
                print("positions",pos,"rows",(i,j,k),"remaining degree",common.degree(),flush=True)
                if not common.degree():print("complete");return
    print("unexcluded",common)
    print("complete")


if __name__=="__main__":main(*sys.argv[1:])
