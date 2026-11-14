"""Consistency check of tjf (floats) against tj (mod p) on the z-family jets: residual zero, Jacobian ranks."""
import numpy as np
from fractions import Fraction
import tjf
from tj import P
from zjet import zjet

# float jets of the z-family: map residues back to rationals is impossible; instead check the float code on a
# float solution: the pinch family rebuilt in floats.
M = 5
lay = tjf.Layout(M)
N = lay.N
r0 = 2.0
# build pinch in floats via direct Taylor expansion with numpy polynomial arithmetic (sympy)
import sympy as sp
x, y, z = sp.symbols('x y z')
X = x + r0
r = sp.sqrt(X**2 + y**2)
sn, cs = sp.Rational(3, 5), sp.Rational(4, 5)
eth = (-y / r, X / r, 0)
nv = [eth[0] * sn, eth[1] * sn, cs]
f = -2 * r * cs / sn
uv = [-f * y, f * X, r**2]


def taylor(expr):
    a = np.zeros((N + 1,) * 3)
    ser = sp.series(sp.series(expr, x, 0, N + 1).removeO(), y, 0, N + 1).removeO()
    poly = sp.Poly(sp.expand(ser), x, y, z)
    for (i, j, k), c in poly.terms():
        if i + j + k <= N:
            a[i, j, k] = float(c)
    return a


u = np.array([taylor(sp.sympify(e)) for e in uv])
n = np.array([taylor(sp.sympify(e)) for e in nv])
xv = lay.from_arrays(u, n)
res = tjf.residual(lay, xv)
print('pinch float residual max', np.abs(res).max())
Jm = tjf.jacobian(lay, xv)
# finite-difference check of the Jacobian
e = np.random.default_rng(0).standard_normal(len(xv))
h = 1e-6
fd = (tjf.residual(lay, xv + h * e) - tjf.residual(lay, xv - h * e)) / (2 * h)
print('Jacobian FD check', np.abs(fd - Jm @ e).max() / np.abs(fd).max())
print('invariants', tjf.invariants(lay, xv)[:3])
