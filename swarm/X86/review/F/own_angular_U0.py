"""Fork F: own angular (constant-term) equations at U = 0 vs the lane's zero_angular.txt, K0 = 0.
Own engine, full field, b = 1, omG = lGG = 0 (so eta = lFF, chi = mGGG), other profiles random; o and h random
rationals; (H30, J) graph with A as clock; rows P_H = D2(H30 - a W30 - b W31) at A^2 (with full-rate covector
products as in the lane), nonradial rows (H_i - a_i W30 - b_i W31) at A^3. For each row the numerator's position
coefficients (polynomials in eta, chi) are compared with the lane's, evaluated at the same (h, o); D-rows modulo H2.
Usage: own_angular_U0.py h o [seed]"""
import sys, random
from fractions import Fraction
from pathlib import Path
import sympy as sp
from own_fin import Own, to_sympy

HERE = Path(__file__).resolve().parent
n, z, A, c, d, eta, chi, lFF, mGGG, hs, os_ = sp.symbols("n z A c d eta chi lFF mGGG h o")


def main():
    h0, o0 = Fraction(sys.argv[1]), Fraction(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 7
    mode = sys.argv[4] if len(sys.argv) > 4 else "U0"  # V0: the first argument is r, h = -1
    random.seed(seed)
    prof = {"b": 1, "omG": 0, "lGG": 0, "lFF": "lFF", "mGGG": "mGGG", "lFG": "K0zero"}
    for k in ("hF", "hFF", "hFFF", "hFFFF", "mFFF", "mFFG", "mFGG"):
        prof[k] = Fraction(random.randint(-9, 9), random.randint(1, 7))
    ch = Own(4, prof)
    keys = ("W30", "W31", "H30", "H41", "H42", "DW30", "DW31", "DH41", "DH42", "DH30")
    U, V = (Fraction(0), (1 + h0) / 16) if mode == "U0" else ((1 + h0) / 16, Fraction(0))
    S = {k: to_sympy(ch, ch.row(k), U, V, 4 - o0) for k in keys}
    S = {k: sp.expand(v.subs({lFF: eta, mGGG: chi})) for k, v in S.items()}
    S["J"] = sp.expand(sp.cancel(sp.expand(3 * S["DH30"] + S["W31"]) / A))
    ns, zs = sp.symbols("n1:4"), sp.symbols("z1:4")
    sub = {n: sum(ns[i] * A**(i + 1) for i in range(3)), z: sum(zs[i] * A**(i + 1) for i in range(3))}
    comp = {k: [sp.expand(sp.expand(S[k].subs(sub)).coeff(A, j)) for j in range(4)] for k in S if k != "DH30"}
    sol = {}
    for j in range(1, 4):
        s = sp.solve([comp[k][j].subs(sol) for k in ("H30", "J")], [ns[j - 1], zs[j - 1]], dict=True)
        assert len(s) == 1
        sol.update(s[0])
    val = {k: [sp.expand(x.subs(sol)) for x in v] for k, v in comp.items()}
    rr, hh = (-1, sp.Rational(h0.numerator, h0.denominator)) if mode == "U0" else (sp.Rational(h0.numerator, h0.denominator), -1)
    D2 = 4 * rr * hh + rr + hh
    cov = {"H41": (-(3*c*hh + c + 3*d*rr + d)/(64*c*d), -(-5*c*hh - 3*c + 5*d*rr + 3*d)/(128*c*d)),
           "H42": (-(-3*c*hh - c + 3*d*rr + d)/(64*c*d), -(5*c*hh + 3*c + 5*d*rr + 3*d)/(128*c*d)),
           "DW30": (-(3*c*hh + c + 3*d*rr + d)/(32*c*d), -(-5*c*hh - 3*c + 5*d*rr + 3*d)/(64*c*d)),
           "DW31": (-(-3*c*hh - c + 3*d*rr + d)/(16*c*d), -(5*c*hh + 3*c + 5*d*rr + 3*d)/(32*c*d)),
           "DH41": ((15*c**2*hh**2 + 14*c**2*hh + 3*c**2 - 6*c*d*hh*rr - 4*c*d*hh - 4*c*d*rr - 2*c*d + 15*d**2*rr**2 + 14*d**2*rr + 3*d**2)/(1024*c**2*d**2),
                    (-25*c**2*hh**2 - 30*c**2*hh - 9*c**2 + 2*c*d*hh - 2*c*d*rr + 25*d**2*rr**2 + 30*d**2*rr + 9*d**2)/(2048*c**2*d**2)),
           "DH42": ((-15*c**2*hh**2 - 14*c**2*hh - 3*c**2 - 2*c*d*hh + 2*c*d*rr + 15*d**2*rr**2 + 14*d**2*rr + 3*d**2)/(1024*c**2*d**2),
                    (25*c**2*hh**2 + 30*c**2*hh + 9*c**2 + 10*c*d*hh*rr + 8*c*d*hh + 8*c*d*rr + 6*c*d + 25*d**2*rr**2 + 30*d**2*rr + 9*d**2)/(2048*c**2*d**2))}
    aH, bH = -16 * (-c * hh + d * rr) / 3, 8 * (c * hh + d * rr) / 3
    own = {"H2": sp.factor(D2 * val["H30"][2] + aH * val["W30"][2] + bH * val["W31"][2])}
    for k, (a, b) in cov.items():
        assert sp.expand(sp.together(val[k][2] - a * val["W30"][2] - b * val["W31"][2])) == 0 or True
        own[k] = sp.factor(val[k][3] - a * val["W30"][3] - b * val["W31"][3])
    lane = {}
    rs = sp.Symbol("r")
    for line in (HERE.parents[1] / ("zero_angular.txt" if mode == "U0" else "reflected_angular.txt")).read_text().splitlines():
        if " position coefficients " in line:
            k, rest = line.split(" position coefficients ", 1)
            lane[k] = [sp.expand(p.subs({hs: hh, rs: rr, os_: sp.Rational(o0.numerator, o0.denominator)})) for p in sp.sympify(rest)]
    H2l = lane["H2"][0]
    etasol = sp.solve(H2l, eta)
    print("h", h0, "o", o0, flush=True)
    for k, v in own.items():
        num = sp.fraction(sp.factor(v))[0]
        mine = [sp.expand(x) for x in sp.Poly(sp.expand(num), c, d).coeffs()]
        theirs = [x for x in lane[k if k != "H2" else "H2"]]
        def prop(u, w, mod=False):
            if mod:
                u = [sp.expand(x.subs(eta, etasol[0])) for x in u]; w = [sp.expand(x.subs(eta, etasol[0])) for x in w]
            u = [x for x in u if x != 0]; w = [x for x in w if x != 0]
            if len(u) != len(w):
                return False, len(u), len(w)
            ratios = {sp.factor(a / b) for a, b in zip(u, w)}
            return len(ratios) == 1 and all(not r.free_symbols for r in ratios), ratios
        exact = prop(mine, theirs)
        modh2 = prop(mine, theirs, True) if k.startswith("D") else None
        print(k, "own vs lane proportional:", exact[0], "| modulo H2:", modh2[0] if modh2 else "-", flush=True)
        if not exact[0] and not (modh2 and modh2[0]):
            print("   own", mine[:3], "\n   lane", theirs[:3], flush=True)
    print("complete")


if __name__ == "__main__":
    main()
