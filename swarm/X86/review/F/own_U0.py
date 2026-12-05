"""Fork F: zero velocity U = 0 (r = -1) in the own physical chart, K0 = 0.
(H30, J) determinant in (n, z) and the first displacement z_1, J = (3 E H30 + W31)/A with the physical E = tD.
Lane: det h(h+1)/(192 c^2 d), z_1 = 3(h+1)/(16h).  Usage: own_U0.py h [seed]"""
import sys, random
from fractions import Fraction
import sympy as sp
from own_fin import Own, PROF, to_sympy


def main():
    hh = Fraction(sys.argv[1]); seed = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    random.seed(seed)
    prof = {k: Fraction(random.randint(-9, 9), random.randint(1, 7)) for k in PROF if k != "omF"}
    prof["lFG"] = "K0zero"
    o = Fraction(random.randint(-20, 20), 7)
    ch = Own(3, prof)
    U, V = Fraction(0), (1 + hh) / 16
    n, z, A, c, d = sp.symbols("n z A c d")
    H30 = to_sympy(ch, ch.row("H30"), U, V, 4 - o)
    W31 = to_sympy(ch, ch.row("W31"), U, V, 4 - o)
    W30 = to_sympy(ch, ch.row("W30"), U, V, 4 - o)
    DH30 = to_sympy(ch, ch.row("DH30"), U, V, 4 - o)
    num = sp.expand(3 * DH30 + W31)
    static = sp.expand(num.subs(A, 0))
    print("J numerator at A = 0 (must vanish):", static, flush=True)
    J = sp.expand(sp.cancel(num / A))
    lin = lambda f: [sp.factor(sp.diff(f, v).subs({n: 0, z: 0, A: 0})) for v in (n, z, A)]
    LH, LJ, LW = lin(H30), lin(J), lin(W30)
    print("H30 linear (n,z,A)", LH, flush=True)
    print("J linear (n,z,A)", LJ, flush=True)
    det = sp.factor(LH[0] * LJ[1] - LH[1] * LJ[0])
    hs = sp.Rational(hh.numerator, hh.denominator)
    print("det(H30,J; n,z)", det, "| lane", sp.factor(hs * (hs + 1) / (192 * c**2 * d)),
          "| ratio", sp.factor(det / (hs * (hs + 1) / (192 * c**2 * d))), flush=True)
    s = sp.solve([LH[0] * sp.Symbol("n1") + LH[1] * sp.Symbol("z1") + LH[2], LJ[0] * sp.Symbol("n1") + LJ[1] * sp.Symbol("z1") + LJ[2]],
                 sp.symbols("n1 z1"), dict=True)[0]
    print("first increments n1", sp.factor(s[sp.Symbol("n1")]), "z1", sp.factor(s[sp.Symbol("z1")]),
          "| lane z1", sp.factor(3 * (hs + 1) / (16 * hs)), flush=True)
    print("W30 first-order residual", sp.factor(LW[0] * s[sp.Symbol("n1")] + LW[1] * s[sp.Symbol("z1")] + LW[2]), flush=True)
    print("complete")


if __name__ == "__main__":
    main()
