"""Late check of X84 REVIEW_3 V7 (referee, 5 Dec): the bounded equal-rate chart in an own engine.

Lane statement (intermediate.md, "The equal-rate singularity"): p = 1, r = 1 (U = V = 1/8), F_0 = 0, o = 4, K_0 = 0,
t/A^2, (r - 1)/A, z/A bounded. W30 eliminates the first normal; at order A^2, W31 and H30 have a unit minor in
((r - 1)/A, t/A^2) with leading values R0 = 128cZ - 136c/5 - 24d/5 + ..., tau0 = -24 eta - 403/4; with Z = z/A, c, d
free and both normals lifted, the order-A^3 numerators of H41, H42 are, up to units, c(M - 3585) +- d(M - 3525),
M = 3072 Z eta + 12640 Z + 256 chi - 864 eta.

Own engine: rows of swarm/X84/review/eng.py, the fixed-valuation chart of review/c3/A_own.py (copied build with extra
parameters), at m = 1/2 (t = q^2, x = X q^-1, so A = X q, T = q^2, tau = T/A^2 = 1/X^2). Different normal choices
from the lane:
  - W30 solves the displacement n of c's rate (lane: a displacement of V);
  - W31 solves the displacement of d's rate V = 1/8 + w1 q + w2 q^2 + w3 q^3 (lane: R = (r - 1)/A, r = 16U - 1);
  - H30 at order 2 is solved for the profile lFF (eta) at a free unit X (tau = 1/X^2), at order 3 for the correction
    x1 of X = X0 + x1 q + x2 q^2 (lane: tau);
  - z = Z X q with Z free.
Prints the order-q^3 coefficients of H41..H44 on this graph, their form in eta, chi, and the elimination of chi.
Usage: V7_bounded.py order
"""
import sys
import time
from pathlib import Path
from flint import fmpq
import sympy as sp

HERE = Path(__file__).resolve()
X84 = HERE.parents[2]
sys.path.insert(0, str(X84 / "review" / "c2"))
sys.path.insert(0, str(X84 / "review" / "c3"))
from own_lib import TR, PROFILES, solve_linear  # noqa: E402
from A_own import Chart1  # noqa: E402

EXTRA = ["Z", "n1", "n2", "n3", "w1", "w2", "w3", "x1", "x2"]


def build(order):
    N, M, U0 = 2, 1, fmpq(1, 8)
    units = ["c", "d", "X", "V"]
    params = [p for p in PROFILES if p != "omF"] + ["Y", "Y3"] + EXTRA
    r = TR(units, {"q": 1, "n": 1, "z": 1}, params, order)
    g = r.g
    q, c, d, X, V, n, z = (g[s] for s in ("q", "c", "d", "X", "V", "n", "z"))
    prof = {p: g[p] for p in PROFILES if p != "omF"}
    prof["omF"] = r.ctx.constant(4)
    prof["lFG"] = r.red(-2 * g["omG"])  # K_0 = 2 lFG + 4 omG = 0
    ch = Chart1(r, N, M, N, prof)
    ch.extra = 0
    ch.shifts = {}
    lam = r.red(fmpq(2, N) * (q**N * (c + d) - q**(N - M) * X))
    b, hF = prof["b"], prof["hF"]
    ch.put("q", q * lam)
    ch.put("c", U0 + n)
    ch.put("d", V)
    ch.put("n", z + N * lam * (U0 + n))
    ch.put("V", g["Y"] + N * lam * V)
    ch.put("z", g["Y3"] + 2 * N * lam * z)
    ch.put("X", M * lam * X + q**(M + N) * hF - q**(N - M) * X**2 + 2 * b * q**(M + 2 * N) * (c - d)
           - b**2 * q**(M + 3 * N))
    ch.build_jets(c, d, lam, kmax=3)
    Y, a0 = solve_linear(r, ch.row("C3"), "Y")
    ch.put("V", r.subs(ch.field["V"], {"Y": Y}))
    ch.build_jets(c, d, lam, kmax=3)
    Y3, a3 = solve_linear(r, ch.row("W11"), "Y3")
    ch.put("z", r.subs(ch.field["z"], {"Y3": Y3}))
    ch.build_jets(c, d, lam, kmax=6)
    assert ch.row("C3") == 0 and ch.row("W11") == 0
    print("pivots C3", a0, "W11", a3, flush=True)
    return r, ch


def geometric(r, a0inv, delta):
    """a0inv * sum_k (-a0inv delta)^k, truncated"""
    out, term = r.one, r.one
    for _ in range(r.order + 1):
        term = r.red(-term * a0inv * delta)
        if term == 0:
            break
        out += term
    return r.red(a0inv * out)


def main(order, names=("W30", "W31", "H30", "H41", "H42", "H43", "H44")):
    t0 = time.time()
    r, ch = build(order)
    g = r.g
    q = g["q"]
    dV = r.red(g["w1"] * q + g["w2"] * q**2 + g["w3"] * q**3)
    dX = r.red(g["x1"] * q + g["x2"] * q**2)
    sub = {"n": r.red(g["n1"] * q + g["n2"] * q**2 + g["n3"] * q**3),
           "z": r.red(g["Z"] * g["X"] * q),
           "V": r.red(fmpq(1, 8) + dV), "iV": geometric(r, r.ctx.constant(8), dV),
           "X": r.red(g["X"] + dX), "iX": geometric(r, g["iX"], dX)}
    syms = {nm: sp.Symbol(nm) for nm in r.names}
    inv = {syms["i" + u]: 1 / syms[u] for u in ("c", "d", "X", "V")}
    coef = {}
    for k in names:
        f = r.subs(ch.row(k), sub)
        for j in range(4):
            cf = r.coeff(f, "q", j)
            coef[k, j] = sp.sympify(str(cf), locals=syms).xreplace(inv) if cf != 0 else sp.Integer(0)
    print("shifts", ch.shifts, "build+subs", round(time.time() - t0, 1), "s", flush=True)
    S = syms
    sol = {}

    def at(e):
        return sp.together(sp.expand(e.xreplace(sol))) if sol else e

    def solve1(expr, u):
        e = sp.expand(sp.numer(sp.together(at(expr))))
        p = sp.Poly(e, u)
        assert p.degree() == 1, (u, p.degree())
        a, b0 = p.coeff_monomial(u), p.coeff_monomial(1)
        return sp.factor(-b0 / a), sp.factor(a)

    for k in names:
        assert at(coef[k, 0]) == 0, ("order 0", k)
    # order 1
    v, piv = solve1(coef["W30", 1], S["n1"])
    sol[S["n1"]] = v
    print("order 1: n1 =", v, "| W30 n-pivot", piv, flush=True)
    for k in names:
        print("  order 1", k, sp.factor(at(coef[k, 1])), flush=True)
    # order 2
    v, piv = solve1(coef["W30", 2], S["n2"])
    sol[S["n2"]] = v
    w31, h30 = (sp.factor(at(coef[k, 2])) for k in ("W31", "H30"))
    print("order 2: W31 =", w31, flush=True)
    print("order 2: H30 =", h30, flush=True)
    A = sp.Matrix([[sp.diff(e, u) for u in (S["w1"], S["lFF"])] for e in (w31, h30)]).applyfunc(sp.factor)
    print("order 2 Jacobian in (w1, lFF):", A, "det", sp.factor(A.det()), flush=True)
    s2 = sp.solve([sp.numer(sp.together(w31)), sp.numer(sp.together(h30))], [S["w1"], S["lFF"]], dict=True)
    assert len(s2) == 1
    s2 = {k: sp.factor(v) for k, v in s2[0].items()}
    print("order 2 solution:", s2, flush=True)
    sol = {k: sp.factor(v.xreplace(s2)) for k, v in sol.items()}
    sol.update(s2)
    for k in names:
        print("  order 2", k, sp.factor(at(coef[k, 2])), flush=True)
    # order 3
    v, piv = solve1(coef["W30", 3], S["n3"])
    sol[S["n3"]] = v
    w31, h30 = (sp.together(at(coef[k, 3])) for k in ("W31", "H30"))
    s3 = sp.solve([sp.numer(w31), sp.numer(h30)], [S["w2"], S["x1"]], dict=True)
    assert len(s3) == 1
    s3 = {k: sp.factor(v) for k, v in s3[0].items()}
    print("order 3 lift:", s3, flush=True)
    sol = {k: sp.factor(v.xreplace(s3)) for k, v in sol.items()}  # n3 was solved in terms of w2, x1
    sol.update(s3)
    assert not (set(S[u] for u in ("w2", "x1", "n1", "n2", "n3", "w1", "lFF")) & set().union(
        *(v.free_symbols for v in sol.values()))), "unsubstituted unknowns"
    out = {}
    for k in names:
        e = sp.factor(at(coef[k, 3]))
        out[k] = e
        print("  order 3", k, e, flush=True)
    assert all(out[k] == 0 for k in ("W30", "W31", "H30")), "solved rows do not vanish at order 3"
    # express in eta (through X: lFF was solved) and chi
    tau0 = 1 / S["X"]**2
    eta0 = -(tau0 + sp.Rational(403, 4)) / 24  # lane's tau0 = -24 eta - 403/4
    etaval = sp.simplify(S["lFF"].xreplace(s2) + S["hF"] * (S["omG"]**2 + S["lGG"]))
    print("eta on the order-2 solution:", sp.factor(etaval), "| lane's eta(tau0):", sp.factor(eta0),
          "| equal:", sp.simplify(etaval - eta0) == 0, flush=True)
    chiexpr = S["b"] * (S["omG"]**3 + 3 * S["omG"] * S["lGG"] + S["mGGG"])
    Mlane = 3072 * S["Z"] * eta0 + 12640 * S["Z"] + 256 * chiexpr - 864 * eta0
    for k, sgn in (("H41", 1), ("H42", -1), ("H43", 1), ("H44", -1)):
        if k not in out:
            continue
        lane = S["c"] * (Mlane - 3585) + sgn * S["d"] * (Mlane - 3525)
        ratio = sp.factor(sp.simplify(out[k] / lane))
        print(k, "own / lane form c(M - 3585) %s d(M - 3525):" % ("+" if sgn > 0 else "-"), ratio, flush=True)
    # direct elimination, without the lane's form: P = (H41 - H42)/2 and Q = (H41 + H42)/2 (up to the common unit);
    # if P = c u and Q = d v with u - v a nonzero constant, then P = Q = 0 is impossible since c, d are units
    unit = 1024 * S["c"] * S["d"] / S["X"]**3
    P = sp.factor(sp.expand(unit * (out["H41"] - out["H42"]) / 2))
    Qd = sp.factor(sp.expand(unit * (out["H41"] + out["H42"]) / 2))
    print("P = (H41 - H42)/2 * 1024cd/X^3 =", P, flush=True)
    print("Q = (H41 + H42)/2 * 1024cd/X^3 =", Qd, flush=True)
    print("P/c - Q/d =", sp.simplify(P / S["c"] - Qd / S["d"]), flush=True)
    # elimination of chi (mGGG) between H41 and H42: an obstruction independent of the lane's form
    n41, n42 = (sp.expand(sp.numer(sp.together(out[k]))) for k in ("H41", "H42"))
    m = S["mGGG"]
    a41, a42 = sp.Poly(n41, m), sp.Poly(n42, m)
    assert a41.degree() == 1 and a42.degree() == 1
    res = sp.factor(a41.coeff_monomial(m) * n42 - a42.coeff_monomial(m) * n41)
    print("mGGG-resultant of the H41, H42 numerators:", res, flush=True)
    print("time", round(time.time() - t0, 1), "s")
    print("complete", flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]))
