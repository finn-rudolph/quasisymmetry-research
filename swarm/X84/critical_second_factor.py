"""Cubic equations on the augmented time graph at the second normal rank drop, F0=0."""
from contextlib import redirect_stdout
from io import StringIO
import sympy as s
from critical_actual import calculate
from critical_transverse import sympy

def main(engine):
    with redirect_stdout(StringIO()):_,fs=calculate(engine,3,False,True)
    r,c,d,t,e,x,b,og,lg,mg,lf,hf=s.symbols('r c d tau eta chi b omG lGG mGGG lFF hF')
    S2=r*r+4*r+1
    H=s.factor(sympy(fs[2]['H30']).subs(lf,e-hf*(og**2+lg)))
    t0=s.factor(-H.subs(t,0)/H.diff(t))
    def mod(y):
        n,d0=s.cancel(y).as_numer_denom();inv=s.invert(d0,S2,r)
        return s.factor(s.rem(n*inv,S2,r))
    print('T/A^2 at S2',mod(t0),flush=True)
    allc=[]
    for k in ('H41','H42','H43','H44','DW30','DW31','DH41','DH42','DH30','DDH30'):
        v=fs[3][k]
        if not v.n:continue
        form=sympy(v).subs(lf,e-hf*(og**2+lg))
        simp=s.factor(form.subs({b:1,og:0,lg:0,mg:x}))
        assert not s.cancel(form-simp.subs(x,b*(og**3+3*og*lg+mg)))
        val=s.factor(simp.subs(t,t0))
        coeff=s.Poly(val.as_numer_denom()[0],c,d).coeffs()
        assert s.gcd(val.as_numer_denom()[1],S2)==1,(k,s.factor(val.as_numer_denom()[1]))
        vals=[mod(y) for y in coeff]
        print(k,vals,flush=True)
        allc+=vals
    gb=s.groebner(allc+[S2],e,x,r,order='lex')
    print('basis',list(gb),flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
