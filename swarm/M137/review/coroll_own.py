"""Referee: X73's h_FF formula, h_FFF count and real elliptic corollary from the referee's OWN faces (section K = 1)
of family B at (d, q) = (0, 1/2) and (0, 0), branch hF = X^2 (X = a0, L = R X, Y = Z^2).  Own algebra.

    swarm/sw run M137 swarm/M137/review/coroll_own.py > swarm/M137/review/coroll_own.txt
"""
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
import indep_faces as IF  # noqa: E402

X, L, Z, R, Y, hF, hFF, hFFF, omF, omG, lFG = sp.symbols("X L Z R Y hF hFF hFFF omF omG lFG")
lim = {"xi": X, "la": L, "ze": Z}


def faces(d, q):
    P = IF.Point(*IF.fam_B(F(d), F(q))[:3])
    Rw = P.rows()
    return {n: sp.expand(P.top(Rw[n], lim)[1].subs(hF, X ** 2)) for n in ("C3", "L4_H03")}


F12, F0 = faces(0, F(1, 2)), faces(0, 0)
c3 = sp.expand(F12["C3"].subs(L, R * X))
c3 = sp.expand(c3.subs(Z, sp.sqrt(Y)))
claim = X ** 2 * (6 + sp.Rational(3, 2) * R - omF - 2 * X * omG - (6 * R - 3) * Y / 4) - hFF
ratio = sp.cancel(c3 / claim)
print("C3 face at (0,1/2) / (X73 h_FF formula):", ratio)
c30 = sp.expand(F0["C3"].subs(L, R * X))
print("C3 face at (0,0) / (formula at Y = 0):", sp.cancel(c30 / claim.subs(Y, 0)))
h03 = sp.expand(F12["L4_H03"].subs(L, R * X).subs(Z, sp.sqrt(Y)))
print("H03 at (0,1/2): degree in hFFF", sp.degree(h03, hFFF), "coefficient", sp.Poly(h03, hFFF).coeffs()[0],
      "; even in Z:", sp.expand(F12['L4_H03'] - F12['L4_H03'].subs(Z, -Z)) == 0)
fR = sp.solve(h03, hFFF)[0]


def lin_coeff(expr):
    """write expr (polynomial in X over the profile ring, possibly divided by a power of X) as c0 + c1 X modulo
    X^2 = hF; return c1"""
    num, den = sp.fraction(sp.together(sp.expand(expr)))
    k = sp.degree(den, X)
    c = sp.expand(den / X ** k)
    assert not c.has(X)
    num = sp.expand(num * X ** k)  # num / (c X^k) = num X^k / (c hF^k)
    c0 = c1 = 0
    for (e,), co in sp.Poly(num, X).terms():
        if e % 2:
            c1 += co * hF ** (e // 2)
        else:
            c0 += co * hF ** (e // 2)
    return sp.factor(sp.expand(c1) / (c * hF ** k))


for Rv, Yv in ((1, 0), (sp.Rational(4, 3), 4)):
    print(f"R = {Rv}, Y = {Yv}: odd part of the h_FF formula: {sp.factor(sp.expand(claim.subs({R: Rv, Y: Yv})).coeff(X, 3))}"
          f" X^3 -> omG = 0; linear coefficient of f_R at omG = 0: {lin_coeff(fR.subs({R: Rv, Y: Yv, omG: 0}))}")
Ys = sp.solve(claim.subs(R, 2), Y)[0]
lin2 = lin_coeff(fR.subs(R, 2).subs(Y, Ys))
print("R = 2 (Y from the h_FF formula): linear coefficient of f_R:", lin2)
print("  = -8[81 hF lFG + 23 (hF omF + hFF) omG]/81:",
      sp.simplify(lin2 + 8 * (81 * hF * lFG + 23 * (hF * omF + hFF) * omG) / 81) == 0)
