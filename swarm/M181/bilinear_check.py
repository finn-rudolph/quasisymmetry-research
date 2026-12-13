"""M181: every coefficient of X155's polynomial D(n) is quadratic in the strength variation H (infinite.md, section 4).

Run from the repository root:  swarm/sw run M181 swarm/M181/bilinear_check.py

By wr_columns.py the columns of w and r in the rows C_i are linear in the tangential jets of H, so D(n) is bilinear in
them.  Test on the reference J of poly_jets.py with j = 1 (H = O(xi), a regular profile, not an equilibrium):
all coefficients a_i(xi), i = 3..21, must be O(xi^2), i.e. a_i(xi)/a_i(xi/2) -> 4, and the ratios a_i/a_21 must stay
bounded as xi -> 0.  Exact rational arithmetic; printed as floats.
Exit 3 if some ratio a_i(1/80)/a_i(1/160) is outside [3, 5] or if D(n) fails to vanish at xi = 0.
"""
import sys
from fractions import Fraction as Fr
import sympy as sp
from poly_jets import background, polynomial


def main():
    r_, ps = sp.symbols("r psi")
    Aex = 1 + ps / 10
    Kex = sp.Rational(12, 25) + sp.Rational(25, 18) * Aex**2
    fJ = r_ * (Kex - r_**2 / 2)
    lam = sp.Rational(3, 10) * (r_ - sp.Rational(5, 3) * Aex)
    g2J = r_**2 - Aex**2 - fJ**2 + ps * r_**2 * lam
    polys = []
    xis = (Fr(0), Fr(1, 20), Fr(1, 40), Fr(1, 80), Fr(1, 160))
    for xi in xis:
        A0 = 1 + xi / 10
        ser, Tse, symJ, exJ = background(fJ, g2J, r_, [ps], {ps: 1}, Aex**2, {r_: Fr(5, 3) * A0, ps: xi},
                                         (Fr(16, 15) * A0, Fr(4, 3) * A0, A0), k_commutator=True)
        poly, _ = polynomial(ser, Tse)
        poly = poly + [Fr(0)] * (22 - len(poly))
        polys.append(poly)
    ok = True
    zero0 = not any(polys[0])
    print("D(n) identically zero at xi = 0 (strength constant on the meridian to first order):", zero0)
    ok &= zero0
    print(" i   a_i(1/20)/a_i(1/40)  a_i(1/40)/a_i(1/80)  a_i(1/80)/a_i(1/160)   a_i/a_21 at 1/160")
    for i in range(21, 2, -1):
        vals = [polys[k][i] for k in range(1, 5)]
        if any(v == 0 for v in vals):
            print(f"{i:2d}   zero coefficient at some xi: {[float(v) for v in vals]}")
            continue
        rs = [float(vals[k] / vals[k + 1]) for k in range(3)]
        print(f"{i:2d}   {rs[0]:10.3f}           {rs[1]:10.3f}           {rs[2]:10.3f}            {float(vals[3] / polys[4][21]):12.4e}")
        ok &= 3 <= rs[2] <= 5
    if not ok:
        print("a check failed"); sys.exit(3)
    print("all checks passed")


if __name__ == "__main__":
    main()
