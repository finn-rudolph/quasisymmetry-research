"""Late check of X84 REVIEW_3 V6 (referee, 5 Dec): the three angular coefficients in an own engine, o free.

Extends X86 fork O's swarm/X86/review/O/own_f.py (which fixed X = 1, hence o = 4 - F0). Here X is fixed to X0 after
the build and o = 4 - F0/X0^2 (a constant profile value), so that F = (4 - o) X^2 = F0 on the face; several X0 per
rate pair give several values of o. (Writing o = 4 - F0 iX^2 with X symbolic is wrong: the derivation would act on
the profile through iX.)
Rows: swarm/X84/review/eng.py through review/c2/own_lib.py and the chart of review/c3/A_own.py (no lane chart code):
p = 1, m = 1/2, t = q^2, x = X q^-1, actual derivation, c's rate U0 + n, d's rate V (fixed to V0 after the build),
K_0 = 0 (lFG = -o omG/2), every other profile symbolic.
The own q^2 coefficient of H30 and q^3 coefficients of c(H41 + H42), d(H41 - H42) on the (W30, W31) graph are
compared with the lane's f_H, f_c_sum, f_d_difference (X86 ordinary_transport.calc, raw table 'review'), with
o -> 4 - F0/X0^2, eta -> lFF + hF(omG^2 + lGG), chi -> b(omG^3 + 3 omG lGG + mGGG): equal up to a constant times a
nonzero constant?
Usage: V6_own.py r0 h0 X0 order
"""
import sys
import time
from pathlib import Path
from flint import fmpq

HERE = Path(__file__).resolve()
X84 = HERE.parents[2]
sys.path.insert(0, str(X84 / "review" / "c2"))
sys.path.insert(0, str(X84 / "review" / "c3"))
sys.path.insert(0, str(X84.parent / "X86"))
from own_lib import TR, PROFILES, solve_linear, solve_normals  # noqa: E402
from A_own import Chart1  # noqa: E402


def frac(s):
    if "/" in s:
        a, b = s.split("/")
        return fmpq(int(a), int(b))
    return fmpq(int(s))


def own(r0, h0, X0, order):
    U0, V0 = (1 + r0) / 16, (1 + h0) / 16
    F0 = U0 + V0 - 16 * U0 * V0
    assert F0 != 0
    N, M = 2, 1
    units = ["c", "d", "X", "V"]
    params = [p for p in PROFILES if p not in ("omF", "lFG")] + ["Y", "Y3"]
    r = TR(units, {"q": 1, "n": 1, "z": 1}, params, order)
    g = r.g
    q, c, d, X, V, n, z = (g[s] for s in ("q", "c", "d", "X", "V", "n", "z"))
    prof = {p: g[p] for p in PROFILES if p not in ("omF", "lFG")}
    o = 4 - F0 / X0**2
    prof["omF"] = r.ctx.constant(o)
    prof["lFG"] = r.red(-prof["omF"] * g["omG"] / 2)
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
    print("r0, h0 =", r0, h0, "X0 =", X0, "F0 =", F0, "o =", o, "pivots", a0, a3, flush=True)
    fix = {"V": r.ctx.constant(V0), "iV": r.ctx.constant(1 / V0), "X": r.ctx.constant(X0), "iX": r.ctx.constant(1 / X0)}
    rows = {k: r.subs(ch.row(k), fix) for k in ("W30", "W31", "H30", "H41", "H42")}
    zero = {"q": r.zero, "n": r.zero, "z": r.zero}
    print("face W30, W31:", r.subs(rows["W30"], zero), "|", r.subs(rows["W31"], zero), flush=True)
    sol, det = solve_normals(r, [rows["W30"], rows["W31"]], ["n", "z"])
    print("(n,z) determinant", det, flush=True)
    on = {k: r.subs(rows[k], sol) for k in ("H30", "H41", "H42")}
    exprs = {"H": on["H30"], "c_sum": r.red(c * (on["H41"] + on["H42"])),
             "d_difference": r.red(d * (on["H41"] - on["H42"]))}
    out = {}
    for k, f in exprs.items():
        first = next((j for j in range(order + 1) if r.coeff(f, "q", j) != 0), None)
        cf = r.coeff(f, "q", first) if first is not None else None
        posdep = cf is not None and any(cf.derivative(v) != 0 for v in ("c", "ic", "d", "id"))
        print(k, "first q-order", first, "position dependent", posdep, "terms", len(cf) if cf is not None else 0,
              flush=True)
        out[k] = (first, cf, posdep)
    return r, o, out


def lane_values(r0, h0):
    from ordinary_transport import calc
    p, ans = calc("review", (2, 3), angular_only=True)
    K = p.K
    res = {}
    for k in ("H", "c_sum", "d_difference"):
        nn, dd = ans[k].n, ans[k].d
        ns = K.names()
        vals = {"r": r0, "h": h0}

        def ev(pol):
            out = {}
            for e, v in pol.terms():
                co = v
                for nm, val in vals.items():
                    co *= val ** int(e[ns.index(nm)])
                key = tuple(int(e[ns.index(x)]) for x in ("o", "chi", "eta"))
                out[key] = out.get(key, fmpq(0)) + co
            return {kk: vv for kk, vv in out.items() if vv != 0}
        num, den = ev(nn), ev(dd)
        assert set(den) == {(0, 0, 0)}, den
        res[k] = {kk: vv / den[(0, 0, 0)] for kk, vv in num.items()}
    return res


def main():
    r0, h0, X0, order = frac(sys.argv[1]), frac(sys.argv[2]), frac(sys.argv[3]), int(sys.argv[4])
    t0 = time.time()
    r, o, out = own(r0, h0, X0, order)
    lane = lane_values(r0, h0)
    g = r.g
    eta = r.red(g["lFF"] + g["hF"] * (g["omG"] ** 2 + g["lGG"]))
    chi = r.red(g["b"] * (g["omG"] ** 3 + 3 * g["omG"] * g["lGG"] + g["mGGG"]))
    ok = True
    for k in ("H", "c_sum", "d_difference"):
        first, cf, posdep = out[k]
        L = r.zero
        for (i, j, l), v in lane[k].items():
            L += r.red(v * o ** i * chi ** j * eta ** l)
        L = r.red(L)
        print(k, "lane f at (r0, h0):", {kk: str(vv) for kk, vv in lane[k].items()}, flush=True)
        # find a constant lambda with cf = lambda L
        found = None
        t_c = list(cf.terms())[0]
        match = [v for ee, v in L.terms() if ee == t_c[0]]
        if match:
            lam = t_c[1] / match[0]
            if r.red(cf - lam * L) == 0:
                found = lam
        print(k, "own coefficient:", cf, flush=True)
        print(k, "lane, substituted:", L, flush=True)
        print(k, "own = lambda * lane, lambda:", found, "position dependent", posdep, flush=True)
        ok = ok and found is not None and not posdep
    print("all three agree" if ok else "DISAGREEMENT", flush=True)
    print("time", round(time.time() - t0, 1), "s")
    print("complete", flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
