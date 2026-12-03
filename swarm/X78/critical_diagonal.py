"""Compact exact obstruction at U=V=1/8, independent of all profiles."""
from critical_syzygy import compute
import sympy as s
from flint import fmpq as Q

def main():
    m,rows,ws,ss=compute('diagonal')
    r=s.Symbol('r')
    expected=[{ 'H30':1,'H43':16*r**2-16,'H44':-s.Rational(32,3)*r**2+s.Rational(64,9)*r-s.Rational(32,3)}.get(n,0) for n in rows]
    assert all(s.cancel(a-b)==0 for a,b in zip(expected,ss[0]))
    print('Independent variable r=d/c; the first row of the evaluated rational syzygy space has nonzero entries',flush=True)
    print([(n,str(x)) for n,x in zip(rows,ss[0]) if x],flush=True)
    c,ic,d,id_,x,U,V,Z,b=m.r.gens()[:9]
    g=list(m.r.gens())
    g[5:8]=[m.one*Q(1,8),m.one*Q(1,8),m.zero]
    coeff={'H30':m.one,'H43':16*(d*ic)**2-16,
           'H44':-Q(32,3)*(d*ic)**2+Q(64,9)*d*ic-Q(32,3)}
    value=m.zero
    for w,(n,(p0,q1)) in zip(ws,rows.items()):
        assert not m.red(p0.compose(*g))
        if n in coeff:
            assert w<=0
            value+=coeff[n]*c**(-w)*m.red(q1.compose(*g))
    value=m.red(value)
    assert value==-c*c/6
    print('The complete first obstruction is',value,'over Q(c,d), with every profile and the center symbolic.')
if __name__=='__main__':main()
