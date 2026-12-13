"""M181: degree of the six-variable determinant D6(n) = det(C_0..C_5 on the columns y,d,u,e,s,h) on references
that are NOT isodynamic (used in infinite.md).  Exact rational arithmetic, same machinery as poly_jets.py.

Run from the repository root:  swarm/sw run M181 swarm/M181/d6_general.py

 S: the Solov'ev equilibrium of poly_jets.py (A != 0).
 J: the test reference of poly_jets.py with strength of transverse order 1 at xi = 1/20 (not an equilibrium).
 L: the isodynamic field of poly_jets.py (block I) multiplied by a flux function lambda(psi) that is not constant:
    in the new flux psi' (d psi' = lambda d psi): psi'_rho = lambda f, psi'_Z^2 = lambda^2 g2, A'^2 = lambda^2 a,
    d(a, P, K)/d psi' = (a', P', K')/lambda, d lambda/d psi' = 1/3 + lambda/5, lambda = 1 at the point.
    Expected: the eight-variable D(n) identically zero, D6 of degree 16 with nonzero top coefficient.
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
    show = lambda x: "0" if x == 0 else f"{float(x):.4e}"
    print(f"[{tag}] D6(0) = {show(p6[0] if p6 else 0)}; D6(i) = {show(re6)} + {show(im6)} i (0 means exactly zero)", flush=True)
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
    # L: lambda(psi) times the isodynamic field
    a_, P_, K_, lam_ = sp.symbols("a P K lam")
    Pp = sp.Rational(3, 2) * P_**2
    Kp = (-a_ * Pp + P_ * (1 - K_**2) / K_ + 4 * K_ * P_) / (2 - a_ * P_ / K_)
    ap = 2 * (a_ * Kp + 1 - K_**2) / K_
    fI = r * (K_ - r**2 * P_ / 2)
    g2I = r**2 - a_ - fI**2
    rules = {a_: ap / lam_, P_: Pp / lam_, K_: Kp / lam_, lam_: sp.Rational(1, 3) + lam_ / 5}
    point = {r: Fr(5, 3), a_: Fr(1), P_: Fr(1), K_: Fr(841, 450), lam_: Fr(1)}
    serL, TseL, symL, exL = background(lam_ * fI, lam_**2 * g2I, r, [a_, P_, K_, lam_], rules, lam_**2 * a_, point,
                                       (Fr(16, 15), Fr(4, 3), 1))
    rulesI = {a_: ap, P_: Pp, K_: Kp}
    pointI = {r: Fr(5, 3), a_: Fr(1), P_: Fr(1), K_: Fr(841, 450)}
    serI, TseI, symI, exI = background(fI, g2I, r, [a_, P_, K_], rulesI, a_, pointI, (Fr(16, 15), Fr(4, 3), 1))
    dAp = serL("Ap").c[0] - serI("Ap").c[0]
    dXq = serL("Xq").c[0] - serI("Xq").c[0]
    print(f"[L] control that the transverse jets differ from block I: A'_L - A'_I = {dAp} (expected 8/15),"
          f" Xq_L - Xq_I = {dXq}")
    ok &= dAp == Fr(8, 15)
    polyL, mdL = polynomial(serL, TseL)
    zeroL = not any(polyL)
    print("[L] eight-variable D(n) identically zero:", zeroL)
    degL, mdL6, killL = d6("L", serL, TseL)
    print("[L] D6(0) = D6(i) = 0:", killL)
    ok &= zeroL and degL == 16 and killL
    if not ok:
        print("a control failed"); sys.exit(3)
    print("finished")


if __name__ == "__main__":
    main()
