"""Exact certificate for the pressure constant-curvature theorem. Repository root:

SW_MEM_GB=2 swarm/sw run X85 swarm/X85/cc_certificate.py
"""

from fractions import Fraction as F

import sympy as s
from boozer_direct import Direct
from cc_jets import CCJets
from conic_pole import pole_coefficients
from pole_algebra import Reduced
from puiseux import H, J, form, k, n, regions, symbols, t, tosym


def eq(left, right):
    assert s.cancel(left-right) == 0, (left, right)


def checked_rows(E, nmax):
    out = dict(Direct(E).rows(nmax))
    assert out == dict(E.rows(nmax))
    return out


def interval(E, p, expected, weights, top, lo, hi):
    """All weights are intercept/slope pairs. Check both ends of the interval."""
    mid = (lo+hi)/2 if hi is not None else lo+1
    selected = {}
    for m, c in p.to_dict().items():
        a = top[0]-sum(int(m[E.idx[v]])*w[0] for v, w in weights.items())
        b = top[1]-sum(int(m[E.idx[v]])*w[1] for v, w in weights.items())
        assert a+b*lo >= 0 and (b >= 0 if hi is None else a+b*hi >= 0)
        if a+b*mid == 0:
            assert a == b == 0
            selected[m] = c
    assert E.ctx.from_dict(selected) == expected


def algebra_and_growth(E, rows):
    R = Reduced(E, rows)
    g = E.g
    v, mu = s.symbols('v mu')
    vals = dict(x=1,h0=s.S.One,h1=v)
    fs = []
    for name, deg, weight in [('C3',3,F(9,2)),('DC3',4,F(11,2))]:
        p = R.R[name]
        w, f = R.face(p,F(1,2),F(3,2),vals)
        assert w == weight and int(p.degrees()[E.idx['h1']]) == s.degree(f,v) == deg
        fs.append(f)
    eq(fs[0], -3*v**3+13*v**2-28*v+9)
    eq(fs[1], (30*v**4-129*v**3+229*v**2-264*v+44)/2)
    eq(s.resultant(*fs,v), -s.Rational(1538193267,8))
    print('C3 and DC3: full degrees 3,4 and leading resultant -1538193267/8.')

    x, T, U = g['x'], g['h0'], g['h1']
    acc = R.red(T*R.acc)
    assert acc.degrees()[E.idx['Ti']] == 0
    interval(E,acc,(x**2*T**2+5*x*T*U)/2-U**2,
             {'x':(1,0),'h0':(0,1),'h1':(1,1)},(2,2),F(0),F(2))
    interval(E,acc,-U**2,{'x':(1,0),'h0':(0,1),'h1':(-1,2)},(-2,4),F(2),None)
    interval(E,acc,-U**2,{'x':(0,0),'h0':(0,1),'h1':(1,2)},(2,4),F(0),None)
    w, f = R.face(R.R['C3'],1,2,dict(x=1,h0=H,h1=H))
    assert w == 5
    eq(f,-9*H*(H**2+1))
    h = (mu-1)*k**2/(2*n)
    vals = dict(x=1,h0=h,h1=2*mu*h)
    w, f = R.face(R.acc,2,3,vals)
    assert w == 4
    eq((6*mu**2*h-f)*4/h,40*mu**2-23*mu+1)
    w, f = R.face(R.R['C3'],2,3,vals)
    assert w == 8
    eq(f,-31*h**3*mu/2)
    print('All positive exponent intervals and finite-P torsion poles checked.')


def bounded(E, rows):
    g = E.g
    d3, q3 = E.bounded_limit(rows['Q3'])
    d4, q4 = E.bounded_limit(rows['Q4'])
    assert (d3,d4) == (6,10)
    k2, n, T, I = g['k0']**2,g['nu'],g['h0'],g['I2']
    a, b = E.red(k2*n*q3/4), E.red(5*n**3*q4/108)
    assert a == 13*k2*I-14*k2*T-37*n
    assert b == -91*k2*I+98*k2*T-61*n
    assert 7*a+b == -320*n
    print('Bounded T: Q3 and Q4 have weights 6,10; normalized limits sum with weights 7,1 to -320 nu.')


def isotropic(E, rows):
    gp = E.weight_parts(rows['Q2'])
    assert list(regions(gp))[-1] == (F(-1),F(1),((3,1),))
    eq(form(E,gp,[(3,1)]),4*J*H*(t-1)*(2*t+3)/3)
    print('T = J P+h: for -1<t<1 the Q2 face is (4/3) J H (t-1)(2t+3).')

    z, y, b, m, cur = s.symbols('z y b m I2')
    b20, b02, pp, B = s.symbols('b20 b02 pp B')
    vals = symbols(E)
    vals.update(A=z*k**2, I2=cur, J=s.I, b11=-s.I*b*k**2)
    def normalized(cf):
        ex = tosym(E, cf, vals).subs(b20,(B+2*b02-pp)/4)
        return s.rem(ex.expand(),cur**2-y*k**2,cur).expand()
    co = {}
    for name, depth in [('Q2',5),('C3',2),('Q3',3)]:
        co[name] = {d: normalized(p) for d,p in pole_coefficients(E,rows[name],depth).items()}
    E0 = -4*z-B+4*y+12*b-2
    E1 = 8*z-2*B-2*y+3*m-6*b+4
    E2 = -260*z-25*B+20*y+6*m+60*b-19
    for lhs,rhs in [(3*co['Q2'][2]/k**2,E0),(-3*co['Q2'][1]/(2*s.I*n),E1),
                    (12*co['C3'][3]/(s.I*k**2),E2)]:
        eq(lhs,rhs.subs(m,b*k**4))
    M, rhs = s.linear_eq_to_matrix([E0,E1,E2],[B,y,m])
    assert M.det() == -180
    sol = list(M.inv()*rhs)
    eq(sol[0],-1-84*z/5)
    eq(sol[1],s.Rational(1,4)-16*z/5-3*b)
    eq(sol[2],-16*z-s.Rational(11,6))
    q34 = co['Q3'][4].subs({B:sol[0],y:sol[1]}).subs(b,sol[2]/k**4)
    eq(q34,6+171*z/5)
    eq(co['Q2'][-2],-z**2*b*k**6/2)
    z0 = s.solve(q34,z)
    assert z0 == [-s.Rational(10,57)]
    eq(sol[2].subs(z,z0[0]),s.Rational(37,38))
    print('Conic: Q3[P^4] = 6+171 z/5 after three coefficient equations.')
    print('Conic: z=-10/57, b k^4=37/38, whereas Q2[P^-2] = -k^6 z^2 b/2. Inconsistent.')


def main():
    E = CCJets(extra=['Ti'])
    rows = checked_rows(E,4)
    print('All six undivided rows agree between X28 and direct E1-E5, full symbolic jets and constants.')
    algebra_and_growth(E,rows)
    bounded(E,rows)
    E = CCJets('iso',extra=['A'])
    rows = checked_rows(E,3)
    isotropic(E,rows)
    print('All constant-curvature certificate checks passed over Q and Q[J]/(J^2+1).')


if __name__ == '__main__':
    main()
