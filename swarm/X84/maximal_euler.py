"""Euler symbols for the maximal-centre residue equations.

A bilinear monomial in c,d is encoded by c*d and two commuting Euler
operators on the individual factors. Differentiation multiplies its symbol
by their sum. The Euler operators are falling factorials in a raw D-jet.
"""
from functools import lru_cache
from pathlib import Path
import sys
import sympy as sp
from maximal import layers,NAMES

a,b,w,P,r=sp.symbols("a b w P r")
x0,y0,x1,y1=sp.symbols("x0 y0 x1 y1")  # markers c,d; only first pair used
symrows=('C3','H30','W31','H42','H40')
antirows=('L4_W11','H31','W30','H41')
@lru_cache(None)
def symbols():
    rr=dict(layers())
    val={}
    for k in (*symrows,*antirows):
        wt=min(rr[k])+(k=='H40')
        f=rr[k][wt]
        parts=[0,0,0]
        for ex,cc in f.terms():
            val0=sp.Rational(int(cc.numerator),int(cc.denominator))
            ops=[]
            powr=int(ex[1])
            for key,e in zip(NAMES[2:],ex[2:]):
                if not e:continue
                e=int(e)
                if key[0] in 'sy':
                    j=int(key[1:] or 0)
                    ops.extend([(j, 1 if key[0]=='s' else -1)]*e)
                    powr+=j*e
                else:
                    val0*=sp.Symbol(key)**e
            assert len(ops)<=2
            val0*=r**powr
            marker=[a,b]
            for i,(j,sign) in enumerate(ops):
                val0*=x0*sp.ff(marker[i],j)+sign*y0*sp.ff(marker[i],j)
            if len(ops)==2:
                # Both assignments of indices to c,d.
                ((i,si),(j,sj))=ops
                val0=sp.Rational(int(cc.numerator),int(cc.denominator))*r**powr*(
                    sj*sp.ff(a,i)*sp.ff(b,j)+si*sp.ff(b,i)*sp.ff(a,j))
            parts[len(ops)]+=val0
        const,one,two=[sp.expand(f) for f in parts]
        # Pure cc and dd terms through these faces cancel (checked separately below).
        deg=sp.degree(two,r)
        tw=sp.cancel(two/r**deg)
        assert r not in tw.free_symbols
        lin=sp.factor(one.coeff(x0)/r**(deg-1))
        sig=1 if k in symrows else -1
        assert sp.cancel(one.coeff(y0)/r**(deg-1)-sig*lin)==0
        # linear term is lin(E-3) applied to (c +/- d)/r
        lin=lin.subs(a,w-3)
        tw=sp.cancel(tw/(1 if sig==1 else (a-b)))
        assert sp.expand(tw-tw.subs({a:b,b:a},simultaneous=True))==0
        expr,err=sp.symmetrize(tw,[a,b],formal=True)[:2]
        assert err==0
        expr=expr.subs({'s1':w,'s2':P})
        val[k]=(sp.factor(expr),sp.factor(lin),sp.factor(const/r**deg),deg,wt)
    return val

def linear():
    vals=symbols()
    for k,(v,l,co,j,wt) in vals.items():
        print(k,'bilinear',v,'linear',l,'profile',co,flush=True)
    for mode,rows in [('s',symrows),('y',antirows)]:
        rows=list(rows)
        mx=max(sp.degree(vals[k][0],P) for k in rows)
        mat=sp.Matrix([[sp.expand(vals[k][0]).coeff(P,i) for i in range(mx+1)] for k in rows])
        print(mode,'size',mat.shape,'rank',mat.rank(),flush=True)
        for vec in mat.T.nullspace():
            scale=sp.lcm([sp.denom(sp.cancel(v)) for v in vec])
            coeff=[sp.factor(t*scale) for t in vec]
            lin=sp.factor(sum(t*vals[k][1] for t,k in zip(coeff,rows)))
            print('relation',coeff,'linear',lin,flush=True)
            co=0
            for t,k in zip(coeff,rows):
                for term in sp.Add.make_args(sp.expand(vals[k][2])):
                    e=term.as_powers_dict().get(r,0)
                    co+=t.subs(w,-3*e)*term
            print('forcing',sp.factor(co),flush=True)

if __name__=='__main__':
    linear()
    print('complete')
