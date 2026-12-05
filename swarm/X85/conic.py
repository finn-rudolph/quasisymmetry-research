"""Necessary conditions on P^2+T^2=A, including the two A=0 lines."""

import sympy as s

from cc_jets import CCJets
from puiseux import symbols, k, n, I, J

A, z, x = s.symbols('A z x')
b20, b02, b11, pp, B = s.symbols('b20 b02 b11 pp B')


def tosym(E, p, vals):
    vl = [vals[name] for name in E.names]
    return sum((s.Rational(int(c.p), int(c.q))*s.prod(a**int(e) for a, e in zip(vl, m) if e)
                for m, c in p.to_dict().items()), s.S.Zero)


def conic():
    E = CCJets()
    R = dict(E.rows(2))['Q2']
    # T=z, P=x, x^2=A-z^2. Only the first two derivatives of T occur in Q2.
    V = A-z**2 + n**2*(1-k**(-4)) + 2*n*z/k**2
    z1 = -x*V/z
    z2 = -V**2/z + (A-z**2)*V*s.diff(V/z, z)/z
    vals = symbols(E)
    vals.update(x=x, h0=z, h1=z1, h2=z2)
    q = tosym(E, R, vals).subs(b20, (B+2*b02-pp)/4)
    num = s.cancel(q*3*k**10*z**2)
    reduced = s.rem(num, x**2+z**2-A, x).expand()
    print('3 k^10 z^2 Q2 on the conic, split by x and z')
    for (i,j), c in s.Poly(reduced, x, z).terms():
        print((i,j), s.factor(c))


def lines():
    E = CCJets('iso')
    vals = symbols(E)
    vals.update({v: 0 for v in E.jets})
    vals.update(x=x, J=s.I)
    for name, row in E.rows():
        d = row.subs({v: 0 for v in E.jets})
        e = tosym(E, d, vals).subs(b20, (B+2*b02-pp)/4)
        poly = s.Poly(e, x)
        print(name, 'degree', poly.degree(), flush=True)
        for (d,), cf in poly.terms()[:4]:
            print(' ', d, s.factor(cf), flush=True)


if __name__ == '__main__':
    conic()
    lines()
