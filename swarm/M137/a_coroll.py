"""(A), optional part: X73's h_FF formula, h_FFF count and real elliptic corollary from the B-family faces.

Reads the faces printed by a_fam.py B (a_B.txt) at the vertices (d,q) = (0,0) (bounded torsion) and (0,1/2)
(torsion of order sqrt k), branch hF = X^2 (X = a0, R = L/X, Y = Z^2), and checks X73's statements exactly.
    python3 swarm/M137/a_coroll.py   (reads swarm/M137/a_B.txt)
"""
import re
from pathlib import Path

import sympy as sp

txt = Path(__file__).resolve().parent.joinpath("a_B.txt").read_text()
X, L, Z, R, Y = sp.symbols("X L Z R Y")
names = "hF hFF hFFF omF omG lFF lFG lGG".split()
S = {n: sp.Symbol(n) for n in names}
hFF, hFFF, omF, omG, lFG, hF = S["hFF"], S["hFFF"], S["omF"], S["omG"], S["lFG"], S["hF"]


def faces(vertex):
    m = re.search(r"== vertex \(d,q\)=\(" + re.escape(vertex) + r"\)\n   hF=X\^2: (.*)\n", txt)
    out = {}
    for part in m.group(1).split(" | "):
        n, f = part.split(": ", 1)
        out[n] = sp.sympify(f, locals={**S, "X": X, "L": L, "Z": Z})
    return out


F0, F12 = faces("0,0"), faces("0,1/2")
# the bounded-torsion faces are the q = 1/2 faces at Z = 0 (up to the factors 2 and 4)
print("C3(q=0)*2 == C3(q=1/2)|Z=0:", sp.expand(2 * F0["C3"] - F12["C3"].subs(Z, 0)) == 0)
print("H03(q=0)*4 == H03(q=1/2)|Z=0:", sp.expand(4 * F0["L4_H03"] - F12["L4_H03"].subs(Z, 0)) == 0)
# X73: hFF/hF = 6 + 3R/2 - omF - 2 a0 omG - (6R-3) Y/4
c3 = F12["C3"].subs(L, R * X).subs(Z ** 2, Y)
claim = X ** 2 * (6 + sp.Rational(3, 2) * R - omF - 2 * X * omG - (6 * R - 3) * Y / 4) - hFF
print("C3 face = 4 (X73 formula):", sp.expand(c3 - 4 * claim) == 0)
# h_FFF from H03 (coefficient of hFFF is -16, constant): h_FFF = f_R(a0)
h03 = sp.expand(F12["L4_H03"].subs(L, R * X).subs(Z ** 2, Y))
print("H03 coefficient of hFFF:", sp.Poly(h03, hFFF).coeffs()[0], "(degree", sp.degree(h03, hFFF), ")")
fR = sp.solve(h03, hFFF)[0]


def odd_coeff(expr):
    """reduce mod X^2 = hF to c0 + c1 X; return c1"""
    p = sp.Poly(sp.expand(expr), X)
    c0 = c1 = 0
    for (e,), c in p.terms():
        c0, c1 = (c0 + c * hF ** (e // 2), c1) if e % 2 == 0 else (c0, c1 + c * hF ** (e // 2))
    return sp.factor(sp.expand(c1))


for Rv, Yv, lab in ((1, 0, "R = 1, Y = 0"), (sp.Rational(4, 3), 4, "R = 4/3, Y = 4")):
    # hFF formula: real hFF/hF and imaginary a0 force omG = 0 (its odd part is -2 X omG)
    f = fR.subs({R: Rv, Y: Yv, omG: 0})
    print(f"{lab}: linear coefficient of f_R (omG = 0):", odd_coeff(sp.together(f) * 1))
# R = 2, Y from the C3 formula (6R - 3 = 9 != 0)
Ysol = sp.solve(c3.subs(R, 2), Y)[0]
f2 = sp.together(fR.subs(R, 2).subs(Y, Ysol))
num, den = sp.fraction(f2)
print("R = 2: denominator", sp.factor(den))
# den is a power of X times a constant: divide out using X^2 = hF
dX = sp.degree(den, X)
c = sp.Poly(den, X).LC()
assert sp.expand(den - c * X ** dX) == 0
odd = odd_coeff(sp.expand(num * X ** dX))  # num / (c X^d) = num X^d / (c X^(2d)) = num X^d / (c hF^d)
lin = sp.factor(odd / (c * hF ** dX))
print("R = 2: linear coefficient of f_R:", lin)
claim2 = -8 * (81 * hF * lFG + 23 * (hF * omF + hFF) * omG) / 81
print("equals -8[81 hF lFG + 23 (hF omF + hFF) omG]/81:", sp.simplify(lin - claim2) == 0)
