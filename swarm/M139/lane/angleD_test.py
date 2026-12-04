"""Exploratory: strain curve c = c0 + t E/m + c2/m^2 + c3/m^3 (angleD.py).  At random rational jets, compare the
upper-edge coefficients of Z_a, Z_b with the invariants of the Theorem C edge polynomials:
   a1^2/(a2 a0) = 4T/t^2,   b2 b1/(b3 b0) = -9(3t^2+1)/(5t^2+3),   b2^2/(b3 b1) = -(3t^2+1)^2/(9 t^2 T)."""
import sys
from fractions import Fraction as Fr
import angleD as A
from lp import *
vv, mv = ("v", ()), ("m", ())
for seed in (1, 2, 3):
    planar, val = A.specialise(seed, 1)
    t = list(val[("t", (0, 0))].d.values())[0]; T = 1 + t * t
    Za, Zb, Delta, W, K = A.relations(seed, 1)
    out = []
    for Z in (Za, Zb):
        num = clear_neg(Z.num)[0]
        top = {}
        for mono, c in num.d.items():
            d = dict(mono); i, j = d.get(vv, 0), d.get(mv, 0)
            if i not in top or j > top[i][0]: top[i] = (j, c)
        out.append(top)
    a, b = out
    shape_a = [a[i][0] - a[0][0] for i in (3, 2, 1, 0)]; shape_b = [b[i][0] - b[0][0] for i in (3, 2, 1, 0)]
    ok = (shape_a == [-4, -2, -1, 0] and shape_b == [-3, -2, -1, 0])
    ok &= (a[1][1] ** 2 / (a[2][1] * a[0][1]) == 4 * T / t**2)
    ok &= (b[2][1] * b[1][1] / (b[3][1] * b[0][1]) == Fr(-9) * (3 * t * t + 1) / (5 * t * t + 3))
    ok &= (b[2][1] ** 2 / (b[3][1] * b[1][1]) == -(3 * t * t + 1) ** 2 / (9 * t * t * T))
    print("seed %d: t = %s; polygon shapes %s %s; edge invariants agree with Theorem C: %s" % (seed, t, shape_a, shape_b, ok))
