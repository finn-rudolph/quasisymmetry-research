"""Fork F: first normal factor 3hr - h - r - 1 = 0 in the own physical chart.

At fixed rational r (h = (r+1)/(3r-1)) with z as clock, solve W30, W31 for (n, A) and print the z^3 coefficients
of H41, H42 on the graph. Profiles: random rationals, K0 = 2 lFG + omF omG arbitrary (the claim is K0-free).
Usage: own_first.py r [seed]
"""
import sys
import random
from fractions import Fraction
import sympy as sp
from own_fin import Own, PROF, q

ORDER = 3


def tosym(r, f, keep):
    """flint poly -> sympy expression (c, d and inverses kept as symbols)"""
    names = r.names
    syms = {n: sp.Symbol(n) for n in names}
    out = 0
    for e, co in f.terms():
        t = sp.Rational(int(co.p), int(co.q))
        for n, k in zip(names, e):
            if k:
                t *= syms[n] ** k
        out += t
    return out


def main():
    rr = Fraction(sys.argv[1])
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    random.seed(seed)
    hh = (rr + 1) / (3 * rr - 1)
    prof = {k: Fraction(random.randint(-9, 9), random.randint(1, 7)) for k in PROF if k != "omF"}
    o = Fraction(random.randint(-20, 20), 7)
    print("r", rr, "h", hh, "o", o, "profiles", {k: str(v) for k, v in prof.items()},
          "K0 =", prof["lFG"] * 2 + o * prof["omG"], flush=True)
    ch = Own(ORDER, prof)
    r = ch.r
    U, V = (1 + rr) / 16, (1 + hh) / 16
    Fb = U + V - 16 * U * V
    assert Fb != 0
    keys = ["W30", "W31", "H41", "H42"]
    rows = {k: ch.row(k) for k in keys}
    print("rows built", {k: len(v) for k, v in rows.items()}, flush=True)
    sub = {"U": r.ctx.constant(q(U)), "V": r.ctx.constant(q(V)), "w": r.ctx.constant(q(4 - o)),
           "iw": r.ctx.constant(q(1 / (4 - o)))}
    n, A = r.g["n"], r.g["A"]
    # T = w A^2 / (Fb + n) as a truncated series in n
    iFb = q(1 / Fb)
    geo = r.zero
    term = r.one
    for k in range(ORDER + 1):
        geo += term
        term = r.red(-term * n * iFb)
    Tser = r.red(q(4 - o) * A ** 2 * iFb * geo)
    sym = {}
    for k, f in rows.items():
        f = r.subs(f, sub)
        f = r.subs(f, {"T": Tser})
        sym[k] = sp.expand(tosym(r, f, None))
    c, d, ic, id_, z, nn, AA = sp.symbols("c d ic id z n A")
    for k in sym:
        sym[k] = sp.expand(sym[k].subs({ic: 1 / c, id_: 1 / d}))
    lin = {k: [sp.factor(sp.diff(sym[k], v).subs({nn: 0, z: 0, AA: 0})) for v in (nn, z, AA)] for k in sym}
    print("linear (n, z, A) coefficients", lin, flush=True)
    # graph in the z clock: n = sum n_k z^k, A = sum a_k z^k
    ns = sp.symbols("n1:4")
    As = sp.symbols("a1:4")
    nser = sum(ns[i] * z ** (i + 1) for i in range(3))
    aser = sum(As[i] * z ** (i + 1) for i in range(3))
    sol = {}
    comp = {}
    for k in sym:
        e = sp.expand(sym[k].subs({nn: nser, AA: aser}))
        comp[k] = [sp.expand(e.coeff(z, j)) for j in range(4)]
    for j in range(1, 4):
        eqs = [sp.expand(comp[k][j].subs(sol)) for k in ("W30", "W31")]
        s = sp.solve(eqs, [ns[j - 1], As[j - 1]], dict=True)
        assert len(s) == 1, (j, eqs)
        sol.update({k2: sp.factor(v) for k2, v in s[0].items()})
        print("order", j, "n", sol[ns[j - 1]], "A", sol[As[j - 1]], flush=True)
    for k in ("H41", "H42"):
        vals = [sp.factor(comp[k][j].subs(sol)) for j in range(4)]
        print(k, "graph coefficients z^0..z^3", vals, flush=True)
    rr_ = sp.Rational(rr.numerator, rr.denominator)
    exp41 = 48 * (rr_ - 1) ** 2 * (2 * c + (3 * rr_ - 1) * d) / (c * d * (3 * rr_ - 1) ** 2 * (7 * rr_ ** 2 + 4 * rr_ + 1))
    exp42 = 48 * (rr_ - 1) ** 2 * (-2 * c + (3 * rr_ - 1) * d) / (c * d * (3 * rr_ - 1) ** 2 * (7 * rr_ ** 2 + 4 * rr_ + 1))
    v41 = sp.factor(comp["H41"][3].subs(sol))
    v42 = sp.factor(comp["H42"][3].subs(sol))
    print("ratio own/lane H41", sp.factor(v41 / exp41), "H42", sp.factor(v42 / exp42), flush=True)
    print("complete")


if __name__ == "__main__":
    main()
