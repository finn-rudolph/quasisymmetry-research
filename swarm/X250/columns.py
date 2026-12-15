"""Companion 28, extra full-speed column checks.

Run at the root with swarm/sw run X250 swarm/X250/columns.py
Use X165's exact setup, X162's exporter and the notation in X165/second.md.
The row order is Q,C,M,N. The last two minors use Q,C,M and Q,C,N.
"""
import sys
import traceback
import sympy as sym
sys.path.insert(0,'swarm/X165')
from modes import get, reduced, raw, term, columns, T, n, a, v, x, B, F, d, S


def verify(polys):
    r = sym.S.One
    g = T**2

    def minors(k):
        # k=0 is the unforced coefficient of H. Include Riccati's tilt.
        change = columns(polys,r,T,1)
        tilt = term(polys,r,T,k,k,1,True) if k else change.diff(x)
        src = term(polys,r,T,k+1,k)+2*T*tilt/n
        matrix = change.jacobian((a,v)).row_join(src)
        return [sym.factor(matrix[[0,1,i],:].det()) for i in (2,3)]

    m,n4 = minors(2)
    print('second',m,n4)
    assert sym.expand(m+4*T*(2*g-1)*(3*g+2))==0
    assert sym.expand(15*n4-32*T*(4*g**2+g-1))==0
    assert sym.gcd(m,n4)==T
    first,_ = minors(1)
    print('first',first)
    assert sym.expand(first-3*g*(g+1)*(2*g-1))==0
    m,n4 = minors(0)
    short = sym.factor(-n*(15*n4+4*m)/(2*T))
    print('unforced',short)
    for value,expected in [(sym.S.Half,-sym.S.Half),(-1,3*d-26-9*B)]:
        z = sym.factor(short.subs(g,value))
        print('g',value,z)
        assert z==expected
    # At Z^i t^2 for i=0,1 with g=-1. The constant source is present at i=1.
    for t in (sym.I,-sym.I):
        mat = columns(polys,r,t,S).jacobian((x,a,v)).subs({B:0,F:0,d:sym.Rational(26,3)})
        opp = term(polys,r,t,1,1,-1).subs({B:0,F:0,d:sym.Rational(26,3)})
        assert opp==sym.Matrix([0,0,2*t*n,-4*t*n/15])
        print('tilt and speed',t,mat.subs(S,2)[:2,:2])
        # Both dimensions give the same contradiction even allowing logs.
        ker = sym.Matrix([2*t/3,1])
        c = mat[:,1:]
        assert c.subs(S,2)*ker==sym.zeros(4,1)
        test = mat.subs(S,2)[:,:2].row_join(c.diff(S).subs(S,2)*ker).row_join(opp/n)
        print('augmented determinant with log',test.det())
        assert test.det()==-448*t/45


if __name__=='__main__':
    try:
        verify(get(reduced(raw(),width=4)))
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
