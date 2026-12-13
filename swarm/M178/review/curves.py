"""Exact checks on the decimal Fourier controls in test_closure.py:240-276.
Use SW_MEM_GB=1 swarm/sw run M178 swarm/M178/review/curves.py.
"""
from functools import reduce
import sympy as sp

z = sp.Symbol('z', nonzero=True)
i = sp.I


def derivative(p):
    return sp.expand(i*z*sp.diff(p, z))


def poly(p):
    # Clear negative powers, ignoring roots at zero.
    return sp.Poly(sp.cancel(p).as_numer_denom()[0], z, extension=i)


def check(m):
    plane = 100*z + (12+5*i)*z**-2 + (1-sp.Rational(3, 2)*i)*z**4
    height = (20+15*i)*z**3
    if m == 1:
        plane += (4-3*i)*z**2
        height += (10+20*i)*z+3*i*z**5
    else:
        height += 3*i*z**6
    star = lambda x: x.subs({i: -i, z: 1/z}, simultaneous=True).expand()
    # All three coordinates scaled by 100.
    coords = [plane, star(plane), (height+star(height))/2]
    assert all(star(star(p)) == p.expand() for p in coords)
    d = [derivative(f) for f in coords]
    dd = [derivative(f) for f in d]
    cross = [poly(d[j]*dd[j-1]-d[j-1]*dd[j]) for j in range(3)]
    cr = reduce(sp.gcd, cross)
    fiber = sp.gcd(*(poly(f-f.subs(z, 1)) for f in coords[:2]))
    speed2 = (d[0]*d[1]+d[2]**2).expand()
    cm, c2m = speed2.coeff(z, m), speed2.coeff(z, 2*m)
    phase = sp.im(cm**2*sp.conjugate(c2m)).expand()
    print('m', m, 'minor gcd', cr.as_expr(), 'fiber gcd', fiber.as_expr(),
          'speed^2 coefficients', cm, c2m, 'phase test', phase)
    assert cr.degree() == 0 and fiber.degree() == 1 and phase != 0


if __name__ == '__main__':
    check(1)
    check(3)
