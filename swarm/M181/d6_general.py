"""M181: degree of the six-variable determinant D6(n) = det(C_0..C_5 on the columns y,d,u,e,s,h) on references
that are NOT isodynamic (used in infinite.md).  Exact rational arithmetic, same machinery as poly_jets.py.

Run from the repository root:  swarm/sw run M181 swarm/M181/d6_general.py

 S: the Solov'ev equilibrium of poly_jets.py (A != 0).
 J: the test reference of poly_jets.py with strength of transverse order 1 at xi = 1/20 (not an equilibrium).
Printed: degree of D6, the formal bound, the top coefficients, D6(0) and D6(i).
Exit 3 if the degree exceeds the formal bound (cannot happen) or a Killing control fails on S.
"""
import sys
from fractions import Fraction as Fr
import sympy as sp
from poly_jets import background, polynomial, det_poly

six = [0, 1, 2, 3, 4, 6]


def d6(tag, series, Tser):
    poly, maxdeg, full = polynomial(series, Tser, extra_rows=0, want_matrix=True)
    sub = [[rw[j_] for j_ in six] for rw in full]
    p6, md6 = det_poly(sub[:6])
    while p6 and p6[-1] == 0:
        p6 = p6[:-1]
    deg = len(p6) - 1
    print(f"[{tag}] D6: degree {deg} (formal bound {md6}); top coefficients:",
          [f"a_{d_} = {float(p6[d_]):.4e}" for d_ in range(deg, max(deg - 4, -1), -1)])
    re6 = sum(p6[j_] * (-1) ** (j_ // 2) for j_ in range(0, len(p6), 2))
    im6 = sum(p6[j_] * (-1) ** (j_ // 2) for j_ in range(1, len(p6), 2))
    print(f"[{tag}] D6(0) = {p6[0] if p6 else 0}; D6(i) = {re6} + {im6} i", flush=True)
    return deg, md6, (p6[0] == 0 if p6 else True) and re6 == 0 and im6 == 0


def main():
    ok = True
    r, ps = sp.symbols("r psi")
    W = (ps - r**4 / 8) / (1 + r**2) * 2
    fS = r**3 / 2 + r * W
    g2S = 2 * (ps - r**4 / 8) * (1 + r**2)
    A2S = sp.Rational(7, 4) - 2 * ps
    series, Tser, sym, extra = background(fS, g2S, r, [ps], {ps: 1}, A2S, {r: Fr(1), ps: Fr(3, 8)}, (1, Fr(5, 4), 1))
    deg, md, kill = d6("S", series, Tser)
    ok &= deg <= md and kill
    print("[S] Killing controls D6(0) = D6(i) = 0:", kill)
    Aex = 1 + ps / 10
    Kex = sp.Rational(12, 25) + sp.Rational(25, 18) * Aex**2
    fJ = r * (Kex - r**2 / 2)
    lam = sp.Rational(3, 10) * (r - sp.Rational(5, 3) * Aex)
    g2J = r**2 - Aex**2 - fJ**2 + ps * r**2 * lam
    xi = Fr(1, 20); A0 = 1 + xi / 10
    ser, Tse, symJ, exJ = background(fJ, g2J, r, [ps], {ps: 1}, Aex**2, {r: Fr(5, 3) * A0, ps: xi},
                                     (Fr(16, 15) * A0, Fr(4, 3) * A0, A0), k_commutator=True)
    degJ, mdJ, _ = d6("J, j = 1, xi = 1/20", ser, Tse)
    ok &= degJ <= mdJ
    if not ok:
        print("a control failed"); sys.exit(3)
    print("finished")


if __name__ == "__main__":
    main()
