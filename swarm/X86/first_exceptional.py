"""Limit of the ordinary affine normal graph on the exceptional fibre of the first rank factor."""
from affine_graph import Scalars,tables,graph,sym,Q
from flint import fmpq_mpoly_ctx
from functools import lru_cache
from math import comb
import sympy as sp
import sys


def main(engine,mode="all"):
    # Only the angular coefficients below are used. They depend exactly on
    # eta, chi, omF, as checked on the full ordinary chart in X84.
    # The homogeneous field also derives this fact directly for these coefficients.
    sc=Scalars({"kap":0,"rho":0})
    keys=("W30","W31","H30","DH30","H41","H42","DW30","DW31","DH41","DH42")
    r,h,x,e,w,c,d=sp.symbols("r h x ep w c d")
    p=2*x**2+11*x-3
    syms=sp.symbols("x w c d o eta chi gamma")
    ring=fmpq_mpoly_ctx.get(tuple(map(str,syms)))
    xx,ww,*_=ring.gens()
    mod=2*xx**2+11*xx-3
    O=ring.constant(1);Z=ring.constant(0)
    def convert(poly):
        return ring.from_dict({k:Q(int(v.p),int(v.q)) for k,v in sp.Poly(poly,*syms,domain="QQ").terms()})
    @lru_cache(None)
    def coeff(i,j,m,n):
        # Only up to the pole order in e matters. Reduce x after every product.
        out=Z
        for a in range(min(i,n)+1):
            for b in range(min(j,n-a)+1):
                k=n-a-b
                if k>m:continue
                v=(xx**(i-a))%mod
                v=v*((1+xx)**(j-b)%mod)%mod
                v=v*((3*xx-1)**(m-k)%mod)%mod
                out+=comb(i,a)*comb(j,b)*comb(m,k)*v*ww**a*(1+ww)**b*(3*ww)**k
        return out%mod
    def expand_at(f,cap):
        f=sp.Poly(f,r,h);md=f.degree(h)
        terms=[(i,j,convert(a)) for (i,j),a in f.terms()]
        for n in range(cap+1):
            cf=sum((a*coeff(i,j,md-j,n) for i,j,a in terms),Z)%mod
            if cf:return n,sp.sympify(str(cf).replace("^","**")),md
        return None,sp.S.Zero,md
    def limit(v):
        n,b=sp.fraction(v)
        j,b,l=expand_at(b,10)
        assert j is not None
        i,n,k=expand_at(n,j)
        assert i is None or i>=j,(i,j)
        if i is None or i>j:return sp.S.Zero
        return sp.factor(n*(3*x-1)**l/(b*(3*x-1)**k))
    if mode=="lower":
        from halfwall import run
        from contextlib import redirect_stdout
        from io import StringIO
        with redirect_stdout(StringIO()):_,_,rows=run(engine,"full")
        hf,og,om,gamma,oo=sp.symbols("hF omG omF gamma o")
        vals={}
        for k in ("H31","H32","H33"):
            full=sym(rows[k]).subs(om,oo)
            v=full.subs({hf:1,og:gamma})
            assert sp.cancel(v.subs(gamma,hf*og)-full)==0
            vals[k]=v
    else:
        if mode=="short":keys=keys[:6]
        t=tables("graded_"+engine,3,sc,keys)
        _,_,out=graph(t,sc,3,("W30","W31"))
        vals={k:sym(out[2 if k=="H30" else 3][k]) for k in keys[2:]}
    for k,value in vals.items():
        # Before specializing the position variables take coefficients of the
        # numerator. Its denominator consists of position monomials and rate guards.
        num,den=sp.fraction(value)
        forms=[]
        for power,c0 in sp.Poly(num,c,d).terms():
            if not c0:continue
            f=limit(sp.factor(c0/den))
            if f:
                n=sp.factor(sp.rem(sp.fraction(f)[0],p,x))
                forms.append(n)
        print(k,"position coefficients",forms,flush=True)
    print("complete")


if __name__=="__main__":main(*sys.argv[1:])
