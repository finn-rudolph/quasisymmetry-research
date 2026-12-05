"""Eliminate the one profile combination and the rate on the F0=0 cubic."""
from critical_jets import check
import sympy as s
from contextlib import redirect_stdout
from io import StringIO

def main(engine):
    with redirect_stdout(StringIO()):fs=check(engine)
    c,d,r,b,og,ell,m,h,z=s.symbols('c d r b omG lGG mGGG chi z')
    allc=[];along=[]
    for k,v in fs.items():
        if not v.n:continue
        orig=s.sympify(str(v.n).replace('^','**'),locals={'c':c,'d':d,'r':r,'b':b,'omG':og,'lGG':ell,'mGGG':m})
        e=s.expand(orig.subs({b:1,og:0,ell:0,m:h}))
        assert not s.expand(orig-e.subs(h,b*(og**3+3*og*ell+m)))
        assert e.free_symbols<={c,d,r,h}
        poly=s.Poly(e,c,d)
        assert len({sum(x) for x,cf in poly.terms()})==1
        allc+=poly.coeffs()
        value=s.cancel(e.subs({c:1,d:1/r})).as_numer_denom()[0]
        print(k,'along d/c=1/r',s.factor(value),flush=True)
        along.append(value)
    guard=r*(r-1)*(r+1)*(r*r+4*r+1)
    for title,vals in [('all position coefficients',allc),('constant position ratio',along)]:
        gb=s.groebner(vals+[guard*z-1],z,h,r,order='lex')
        print(title,[s.factor(g) for g in gb],flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
