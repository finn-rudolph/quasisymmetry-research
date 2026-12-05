"""Fork F: own checks of finite.md's point exclusions (K0 = 0), z as clock.
(a) (r,h) = (-1,0), (0,-1): pivots W30, J in (n, A); Hhat30 = H30 - a W30 - b W31 (lane covectors) z^2 coefficient
    (lane: -16/3, -64/3); (b) first factor at rational r: pivots W30, H30 in (n, A); W31 z and z^2 coefficients
    (lane: 0 and -8(r-1)^2/((3r-1)(c r + c + 3 d r^2 - d r)), evaluated by the lane at 7r^2+4r+1 = 0)."""
import sys, random
from fractions import Fraction
import sympy as sp
from own_fin import Own, PROF, to_sympy

n, z, A, c, d = sp.symbols("n z A c d")


def graph(rows, piv, order=3):
    ns, As = sp.symbols("n1:4"), sp.symbols("a1:4")
    sub = {n: sum(ns[i] * z**(i + 1) for i in range(order)), A: sum(As[i] * z**(i + 1) for i in range(order))}
    comp = {k: [sp.expand(sp.expand(v.subs(sub)).coeff(z, j)) for j in range(order + 1)] for k, v in rows.items()}
    sol = {}
    for j in range(1, order + 1):
        s = sp.solve([comp[k][j].subs(sol) for k in piv], [ns[j - 1], As[j - 1]], dict=True)
        assert len(s) == 1, j
        sol.update(s[0])
    return {k: [sp.factor(x.subs(sol)) for x in v] for k, v in comp.items()}, sol


def main():
    random.seed(11)
    prof = {k: Fraction(random.randint(-9, 9), random.randint(1, 7)) for k in PROF if k != "omF"}
    prof["lFG"] = "K0zero"
    o = Fraction(-13, 5)
    ch = Own(3, prof)
    raw = {k: ch.row(k) for k in ("W30", "W31", "H30", "DH30")}
    for (rr, hh), (aH, bH), lane in (((-1, 0), (-16 * d / 3, 8 * d / 3), "-16/3"), ((0, -1), (16 * c / 3, 8 * c / 3), "-64/3")):
        U, V = Fraction(1 + rr, 16), Fraction(1 + hh, 16)
        S = {k: to_sympy(ch, raw[k], U, V, 4 - o) for k in raw}
        num = sp.expand(3 * S["DH30"] + S["W31"])
        assert sp.expand(num.subs(A, 0)) == 0
        S["J"] = sp.expand(sp.cancel(num / A))
        S["Hh30"] = sp.expand(S["H30"] - aH * S["W30"] - bH * S["W31"])
        lin = [sp.factor(sp.diff(S["Hh30"], v).subs({n: 0, z: 0, A: 0})) for v in (n, z, A)]
        res, sol = graph({k: S[k] for k in ("W30", "J", "Hh30")}, ("W30", "J"))
        print((rr, hh), "Hhat30 linear part", lin, "| graph coefficients z^0..z^3", res["Hh30"][:3], "| lane z^2:", lane, flush=True)
    for rr in (Fraction(2), Fraction(3), Fraction(-1, 2)):
        hh = (rr + 1) / (3 * rr - 1)
        U, V = (1 + rr) / 16, (1 + hh) / 16
        S = {k: to_sympy(ch, raw[k], U, V, 4 - o) for k in ("W30", "W31", "H30")}
        res, sol = graph(S, ("W30", "H30"))
        R = sp.Rational(rr.numerator, rr.denominator)
        lane = -8 * (R - 1)**2 / ((3 * R - 1) * (c * R + c + 3 * d * R**2 - d * R))
        print("first factor r =", rr, "W31 graph coefficients z^0..z^2", res["W31"][:3], "| ratio to lane z^2",
              sp.factor(res["W31"][2] / lane), flush=True)
    print("complete")


if __name__ == "__main__":
    main()
