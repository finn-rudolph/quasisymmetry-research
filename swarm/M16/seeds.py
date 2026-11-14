"""Exact symmetric vacuum seeds for the bilinear witness system (vj.py), as stage-L unknown vectors.

axisym(L, a, cs, R0, z0, p): chi = a*phi + f(R, z), f = sum c_l P_l (axisymmetric harmonic polynomials), base point
(R0, 0, z0); u = d_phi / a = (-y, x, 0)/a exactly (polynomial), u.B = 1.
transl(L, c, g): chi = c z + g(x, y) (g a harmonic polynomial in the plane), u = d_z / c.
"""
from fractions import Fraction
import numpy as np
import sympy as sp
from vj import Ring, Stage, inv, P

x, y, z = sp.symbols('x y z')
R2 = x**2 + y**2
PL = [None, z, z**2 - R2 / 2, z**3 - sp.Rational(3, 2) * z * R2, z**4 - 3 * z**2 * R2 + sp.Rational(3, 8) * R2**2,
      z**5 - 5 * z**3 * R2 + sp.Rational(15, 8) * z * R2**2]


def _num(q, p):
    q = Fraction(q)
    if p:
        return q.numerator % p * inv(q.denominator, p) % p
    return float(q)


def phi_series(R, R0):
    """phi = atan2(Y, R0 + X) about (R0, 0, *) as a series (phi = 0 at Y = 0)"""
    p = R.p
    rho2 = R.from_poly((x + sp.Rational(R0))**2 + y**2)
    g = R.inverse(rho2)
    phiY = R.mul(R.from_poly(x + sp.Rational(R0)), g)
    phi = R.zero()
    for i, m in enumerate(R.mons):
        if m[1] >= 1:
            j = R.idx[(m[0], m[1] - 1, m[2])]
            phi[i] = (phiY[j] * inv(m[1], p) % p) if p else phiY[j] / m[1]
    return phi


def axisym(L, a, cs, R0, z0, p=P, stage=None):
    S = stage or Stage(L, p)
    R = S.R
    f = sum(sp.Rational(Fraction(c)) * PL[l] for l, c in enumerate(cs, start=1))
    chi = R.red(_num(a, p) * phi_series(R, R0) + R.from_poly(f, (sp.Rational(R0), 0, sp.Rational(z0))))
    ia = (inv(_num(a, p), p) if p else 1.0 / float(Fraction(a)))
    u = [R.red(R.from_poly(-y, (sp.Rational(R0), 0, 0)) * ia), R.red(R.from_poly(x, (sp.Rational(R0), 0, 0)) * ia),
         R.zero()]
    return S, S.pack(chi, u)


def transl(L, c, g, p=P, stage=None):
    S = stage or Stage(L, p)
    R = S.R
    chi = R.from_poly(sp.Rational(Fraction(c)) * z + g)
    ic = inv(_num(c, p), p) if p else 1.0 / float(Fraction(c))
    u = [R.zero(), R.zero(), R.zero()]
    u[2][0] = ic
    return S, S.pack(chi, u)
