"""Fork F: the second-factor origin r = h = 0 (U = V = 1/16) in the own physical chart, K0 = 0.
Lane chain (finite.md, 'The origin of the second factor'): H30 solves n; Hhat41, Hhat42 (lane covectors at the
origin) are quadratic in (z, A) with S = 32 Z - 19; then H30/A, Hhat41/A^2 solve N, Z; the leading coefficients of
W30/A^2, J/A^2 (J = (3 E H30 + W31)/A, physical E), Hhat42/A^3 give profile equations.
Also checks the lane covector formulas at a generic rate point. Usage: own_origin.py [seed]"""
import sys, random
from fractions import Fraction
import sympy as sp
from own_fin import Own, PROF, to_sympy


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    random.seed(seed)
    prof = {k: Fraction(random.randint(-9, 9), random.randint(1, 7)) for k in PROF if k != "omF"}
    prof["lFG"] = "K0zero"
    prof["lFF"] = "lFF"
    print("profiles", {k: str(v) for k, v in prof.items()}, flush=True)
    ch = Own(3, prof)
    keys = ("W30", "W31", "H30", "H41", "H42", "DH30")
    raw = {k: ch.row(k) for k in keys}
    n, z, A, c, d, w, lFF, eta, o = sp.symbols("n z A c d w lFF eta o")
    lin = lambda f: [sp.factor(sp.diff(f, v).subs({n: 0, z: 0, A: 0})) for v in (n, z)]
    # covector check at a generic rate point (r, h) = (2, 5), numeric w
    rr, hh = 2, 5
    U, V = Fraction(1 + rr, 16), Fraction(1 + hh, 16)
    L = {k: lin(to_sympy(ch, raw[k], U, V, Fraction(7, 3))) for k in ("W30", "W31", "H41", "H42")}
    cov = {"H41": (-(3*c*hh + c + 3*d*rr + d)/(64*c*d), -(-5*c*hh - 3*c + 5*d*rr + 3*d)/(128*c*d)),
           "H42": (-(-3*c*hh - c + 3*d*rr + d)/(64*c*d), -(5*c*hh + 3*c + 5*d*rr + 3*d)/(128*c*d))}
    for k, (a, b) in cov.items():
        diff = [sp.factor(L[k][i] - a * L["W30"][i] - b * L["W31"][i]) for i in range(2)]
        print("covector check", k, "at (r,h)=(2,5):", diff, flush=True)
    # the origin
    U = V = Fraction(1, 16)
    S = {k: to_sympy(ch, raw[k], U, V) for k in keys}
    S["J"] = sp.expand(sp.cancel(sp.expand(3 * S["DH30"] + S["W31"]) / A))
    a41, b41 = -(c + d) / (64 * c * d), 3 * (c - d) / (128 * c * d)
    a42, b42 = (c - d) / (64 * c * d), -3 * (c + d) / (128 * c * d)
    S["Hh41"] = sp.expand(S["H41"] - a41 * S["W30"] - b41 * S["W31"])
    S["Hh42"] = sp.expand(S["H42"] - a42 * S["W30"] - b42 * S["W31"])
    for k in ("W30", "W31", "H30", "J", "Hh41", "Hh42"):
        print("linear (n, z, A) of", k, [sp.factor(sp.diff(S[k], v).subs({n: 0, z: 0, A: 0})) for v in (n, z, A)], flush=True)
    # graph: n = A (N0 + N1 A + N2 A^2), z = A (Z0 + Z1 A + Z2 A^2)
    N = sp.symbols("N0:3"); Zs = sp.symbols("Z0:3"); Zv = sp.Symbol("Z")
    # quadratic forms of Hhat41, Hhat42 on the H30 graph (n solved at first order from H30)
    eps = sp.Symbol("eps")
    def homog(f, deg):
        g = sp.expand(f.subs({n: eps * n, z: eps * z, A: eps * A}))
        return sp.expand(g.coeff(eps, deg))
    LH = [sp.diff(S["H30"], v).subs({n: 0, z: 0, A: 0}) for v in (n, z, A)]
    n1 = sp.expand(-(LH[1] * z + LH[2] * A) / LH[0])
    for k in ("Hh41", "Hh42"):
        qd = homog(S[k], 2)
        ql = homog(S[k], 1)
        val = sp.factor(sp.expand(qd.subs(n, n1)).subs(z, Zv * A) / A**2)
        print("quadratic of", k, "on the radial graph, /A^2:", val, " lane form with S = 32 Z - 19:",
              sp.factor(sp.expand(val).subs(Zv, (sp.Symbol("S") + 19) / 32)), "| linear part", sp.factor(ql), flush=True)
    nser = A * sum(N[i] * A**i for i in range(3))
    zser = A * sum(Zs[i] * A**i for i in range(3))
    comp = {}
    for k in ("H30", "Hh41", "W30", "J", "Hh42"):
        e = sp.expand(S[k].subs({n: nser, z: zser}))
        comp[k] = [sp.expand(e.coeff(A, j)) for j in range(4)]
    sol = {}
    s = sp.solve([comp["H30"][1]], [N[0]], dict=True)[0]; sol.update(s)
    q2 = sp.factor(comp["Hh41"][2].subs(sol))
    print("Hhat41 A^2 coefficient on the radial graph:", q2, flush=True)
    z0 = sp.solve(q2, Zs[0]); print("Z0 roots", z0, flush=True)
    assert z0 == [sp.Rational(19, 32)]
    sol[Zs[0]] = z0[0]
    s = sp.solve([comp["H30"][2].subs(sol), comp["Hh41"][3].subs(sol)], [N[1], Zs[1]], dict=True)
    assert len(s) == 1
    sol.update(s[0])
    print("N0", sp.factor(sol[N[0]]), "N1", sp.factor(sol[N[1]]), "Z1", sp.factor(sol[Zs[1]]), flush=True)
    etaval = eta - prof["hF"] * (prof["omG"]**2 + prof["lGG"])
    rep = {lFF: sp.Rational(etaval.subs(eta, 0).p, 1) if False else None}
    out = {"W30": comp["W30"][2], "J": comp["J"][2], "Hh42": comp["Hh42"][3]}
    for k, v in out.items():
        v = sp.factor(v.subs(sol))
        v = sp.factor(v.subs({lFF: eta - sp.Rational(prof["hF"].numerator, prof["hF"].denominator) *
                                   (sp.Rational(prof["omG"].numerator, prof["omG"].denominator)**2 +
                                    sp.Rational(prof["lGG"].numerator, prof["lGG"].denominator)), w: 4 - o}))
        num, den = sp.fraction(v)
        coeffs = [sp.factor(x) for x in sp.Poly(sp.expand(num), c, d).coeffs()]
        print(k, "leading coefficient", v, flush=True)
        print(k, "position coefficients", coeffs, flush=True)
    print("complete")


if __name__ == "__main__":
    main()
