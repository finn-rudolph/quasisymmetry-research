"""Check the variable-curvature coefficient matrix twice and its rank reductions.

SW_MEM_GB=2 swarm/sw run X85 swarm/X85/rank_certificate.py
"""

import sys

import sympy as s
from flint import fmpq

from cc_jets import HERE, NEW
from level5_matrix import response

sys.path.insert(0, str(HERE.parent/'M23'))
from engine_p import EngineP
from engine_hel import EngineHel


class Variation(EngineP):
    setB = EngineHel.setB
    Tinv3 = EngineHel.Tinv3


def generic():
    E = Variation()
    E.setB()
    E.first_order()
    # In the new-constant part, V2,V3 disappear: they do not vary; V4
    # couples only to V1 in the terminal residual of total degree five.
    E.V.update({2:[E.zero]*3,3:[E.zero]*3})
    c, q = E.level(4)
    zero_new = {name:fmpq(0) for name in NEW}
    x28 = [p-p.subs(zero_new) for p in [c[2],c[3],q]]
    direct = response(E)
    assert x28 == direct
    g, red = E.g, E.red
    k, n, L, U, T = g['k0'],g['nu'],g['L'],g['P0']-g['k1']*g['L'],g['T0']
    h = L**2
    v = red(U**2+n**2*h**2)
    r, e, d = g['pp2'],g['e22'],g['e13']
    a, b, c = g['e40']-e/4+r/8, g['e31']-2*d/3, 8*e-12*g['e04']+r
    A = 24*n**2*a+18*n*U*b+v*c-2*h*r
    B = 3*n**2*b+fmpq(2,3)*n*U*c+5*v*d
    La = 12*(8*n*h*T-n**2-2*v)
    Lb = 18*g['nui']*(E.dphi(v)/2-U*v)
    C = La*a+Lb*b-15*n**2*e-(fmpq(15,2)*n**2+6*h)*r
    expected = [A,B,C]
    for i,p in enumerate(direct):
        fac = 5*L**2*(n if i < 2 else 1)
        assert red(fac*p-expected[i]).is_zero()
        assert p.degrees()[E.idx['j4']] == 0
    assert red(La-12*(4*E.dphi(U)-8*U**2-5*n**2+2*v)).is_zero()
    print('Direct E1-E5 variation and X28 terminal variation agree identically for variable curvature.')
    print('Both give the three displayed normalized rows in level5_structure.md; j4 has zero column.')


def ranks():
    n,h,u,v,up,vp,T,L = s.symbols('n h u v up vp T L', nonzero=True)
    a,b,c,d,r,e = s.symbols('a b c d r e')
    A = 24*n**2*a+18*n*u*b+v*c-2*h*r
    B = 3*n**2*b+2*n*u*c/3+5*v*d
    La = 12*(8*n*h*T-n**2-2*v)
    C = La*a+18*(vp/2-u*v)*b/n-15*n**2*e-(15*n**2/2+6*h)*r
    mat = s.linear_eq_to_matrix([A,B,C],[a,b,e])[0]
    assert s.factor(mat.det()) == -1080*n**6

    kernel = {a:h*r/(12*n**2),b:0,c:0,d:0,v:u**2+n**2*h**2}
    assert s.expand(A.subs(kernel)) == s.expand(B.subs(kernel)) == 0
    G = u**2-4*n*h*T
    assert s.cancel(C.subs(kernel)+15*n**2*e+(15*n**2/2+7*h+2*h**3+2*h*G/n**2)*r) == 0

    v0,v1 = s.symbols('v0 v1')
    kernel = {v:v0+v1*u,b:-5*v0*d/(3*n**2),c:-15*v1*d/(2*n)}
    assert s.expand(B.subs(kernel)) == 0
    assert s.factor(s.diff(A.subs(kernel),u) + 15*(4*v0+v1**2)*d/(2*n)) == 0

    # Stationary complex slope L. The sign of h = +/- i (u-L)/nu drops out.
    spec = {a:-5*L**3/(8*n**3), b:5*L**2/(3*n**2),c:-15*L/n,d:1,r:0,
            v:2*L*u-L**2, vp:2*L*up, e:L**5/n**5+5*L**3/(2*n**3)}
    C = C.subs(La,12*(4*up-8*u**2-5*n**2+2*v))
    assert all(s.cancel(row.subs(spec)) == 0 for row in [A,B,C])
    print('Pointwise 3x3 minor = -1080 nu^6. Constant-curvature and stationary-slope kernels verified.')


def recovery():
    # Substitute compatible offsets for arbitrary symbolic profiles and a free T(x).
    x = s.Symbol('x')
    T = s.Function('T')(x)
    h, n = s.symbols('h n', nonzero=True)
    a,b,c,d,e,r = s.symbols('a b c d e r')
    v = x**2+n**2*h**2
    V = x**2+n**2*(1-h**2)+2*n*h*T
    La = 12*(8*n*h*T-n**2-2*v)
    Lb = 18*(V*s.diff(v,x)/2-x*v)/n
    f1 = -(24*n**2*a+18*n*x*b+v*c-2*h*r)
    f2 = -(3*n**2*b+2*n*x*c/3+5*v*d)
    f3 = -(La*a+Lb*b-15*n**2*e-(15*n**2/2+6*h)*r)
    G = x**2-4*n*h*T
    K = -(15*n**2/2+7*h+2*h**3+2*h*G/n**2)
    d0 = -s.diff(f2,x,2)/10
    c0 = -3*(s.diff(f2,x)+10*x*d0)/(2*n)
    b0 = -(f2+2*n*x*c0/3+5*v*d0)/(3*n**2)
    alpha = s.cancel(-f1-18*n*x*b0-v*c0)
    r0 = -s.cancel((s.diff(f3,x)+s.diff(La,x)*alpha/(24*n**2)+s.diff(Lb,x)*b0)/s.diff(K,x))
    a0 = (alpha+2*h*r0)/(24*n**2)
    e0 = (f3+La*alpha/(24*n**2)+Lb*b0+K*r0)/(15*n**2)
    assert all(s.cancel(i-j) == 0 for i,j in zip((a,b,c,d,e,r),(a0,b0,c0,d0,e0,r0)))
    print('The explicit rational recovery returns all six constant-curvature profile combinations.')


if __name__ == '__main__':
    generic()
    ranks()
    recovery()
    print('All pressure level-5 matrix checks passed.')
