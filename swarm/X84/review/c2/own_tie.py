"""Referee's own check of the affine forced tie (X84 balanced_affine.md). No lane code.

Actual derivation (no frozen speed). p = P/2... general fixed valuation of the forced tie:
  t = q^N, x = X q^(-M), D = q^(-K) E, with m = M/N, p = K/N, p - m = 1/2.
Units c, d, U = q^K Dc, X, w4 = omF - 4 (omega_F != 4 is the hypothesis). Normal coordinates
  n = 16 U Vd - w4 X^2 (Vd = q^K Dd, so Vd = (w4 X^2 + n)/(16 U)),  z = q^(2K) D^2 c.
Own parametrisation: omega_F is kept as a profile (4 + w4), the normal n moves Dd at fixed profile.
Usage: own_tie.py N M K order [profile]   (profile 'general': all profile symbols; 'fixed': a numeric sample)
"""
import sys
import time
from own_lib import TR, Chart, ROWNAMES, solve_linear, solve_normals, PROFILES
from flint import fmpq


def build(N, M, K, order, profile):
    assert 2 * (K - M) == N, "forced tie p - m = 1/2"
    params = [p for p in PROFILES if p != "omF"] + ["Y", "Y3"] if profile in ("general", "Kzero") else ["Y", "Y3"]
    r = TR(["c", "d", "U", "X", "w4"], {"q": 1, "n": 1, "z": 1}, params, order)
    g = r.g
    q, c, d, U, X, w4, n, z = (g[s] for s in ("q", "c", "d", "U", "X", "w4", "n", "z"))
    if profile in ("general", "Kzero"):
        prof = {p: g[p] for p in PROFILES if p != "omF"}
        if profile == "Kzero":  # impose K = 2 lFG + omF omG = 0
            prof["lFG"] = r.red(-(4 + w4) * g["omG"] / 2)
    else:  # a fixed rational sample, all profiles nonzero
        vals = dict(b=fmpq(3, 7), hF=fmpq(-2), hFF=fmpq(5, 3), hFFF=fmpq(-1, 2), hFFFF=fmpq(2, 5), omG=fmpq(1, 3),
                    lFF=fmpq(-3, 4), lFG=fmpq(7, 5), lGG=fmpq(2, 9), mFFF=fmpq(1, 6), mFFG=fmpq(-5, 7),
                    mFGG=fmpq(3, 8), mGGG=fmpq(-4, 3))
        prof = {k: r.ctx.constant(v) for k, v in vals.items()}
    prof["omF"] = 4 + w4
    ch = Chart(r, N, M, K, prof)
    Vd = r.red((w4 * X**2 + n) * g["iU"] / 16)
    lam = r.red(fmpq(2, N) * (q**K * (c + d) - q**(K - M) * X))
    b, hF = prof["b"], prof["hF"]
    EX = r.red(M * lam * X + q**(M + K) * hF - q**(K - M) * X**2 + 2 * b * q**(M + K + N) * (c - d)
               - b**2 * q**(M + K + 2 * N))
    ch.put("q", q * lam)
    ch.put("c", U)
    ch.put("d", Vd)
    ch.put("X", EX)
    ch.put("U", K * lam * U + z)
    EVd = K * lam * Vd + g["Y"]
    ch.put("n", 16 * (ch.field["U"] * Vd + U * EVd) - 2 * w4 * X * EX)
    ch.put("z", 2 * K * lam * z + g["Y3"])
    ch.build_jets(c, d, lam, kmax=3)
    Y0, a0 = solve_linear(r, ch.row("C3"), "Y")
    print("C3 pivot on q^(2K) D^2 d:", a0, flush=True)
    ch.put("n", r.subs(ch.field["n"], {"Y": Y0}))
    ch.build_jets(c, d, lam, kmax=3)
    Y3, a3 = solve_linear(r, ch.row("W11"), "Y3")
    print("W11 pivot on q^(3K) D^3 c:", a3, flush=True)
    ch.put("z", r.subs(ch.field["z"], {"Y3": Y3}))
    ch.build_jets(c, d, lam, kmax=6)
    assert ch.row("C3") == 0 and ch.row("W11") == 0
    assert ch.E(prof["omF"]) == 0
    # consistency: E Vd computed by the chain rule equals K lam Vd + q^(2K) D^2 d
    assert r.red(ch.E(Vd) - K * lam * Vd - Y0) == 0
    return r, ch


def main():
    N, M, K, order = (int(a) for a in sys.argv[1:5])
    profile = sys.argv[5] if len(sys.argv) > 5 else "general"
    t0 = time.time()
    r, ch = build(N, M, K, order, profile)
    g = r.g
    print(f"chart N={N} M={M} K={K}: m={fmpq(M, N)}, p={fmpq(K, N)}, order {order}, profile {profile}", flush=True)
    rows = {k: ch.row(k) for k in ROWNAMES if k not in ("C3", "W11")}
    print("rows built", round(time.time() - t0, 1), "s", flush=True)
    for k, f in rows.items():
        w, lo = r.low(f)
        print(" before normals:", k, "lowest weight", w, flush=True)
    sol, det = solve_normals(r, [rows["W30"], rows["W31"]], ["n", "z"])
    print("W30,W31 normal determinant in (n, z):", det, flush=True)
    for u in ("n", "z"):
        for k in range(1, order + 1):
            cf = r.coeff(sol[u], "q", k)
            if cf != 0 and k <= 2:
                print(f"  {u} [q^{k}] =", cf, flush=True)
    for k, f in rows.items():
        if k in ("W30", "W31"):
            continue
        fs = r.subs(f, sol)
        for j in range(order + 1):
            cf = r.coeff(fs, "q", j)
            if cf != 0:
                print(f"{k} after normals: first q-order {j}:", cf.factor() if len(cf) < 40 else f"{len(cf)} terms",
                      flush=True)
                break
        else:
            print(f"{k} after normals: zero through q^{order}", flush=True)
    # tangency of the normal graph: E(n - n(q, units)) and E(z - z(q, units)) on the graph
    for u in ("n", "z"):
        dfx = r.subs(r.red(ch.field[u] - ch.E(sol[u])), sol)
        for j in range(order + 1):
            cf = r.coeff(dfx, "q", j)
            if cf != 0:
                print(f"tangency {u}: first q-order {j}:", cf.factor() if len(cf) < 40 else f"{len(cf)} terms",
                      flush=True)
                break
        else:
            print(f"tangency {u}: zero through q^{order}", flush=True)
    print("complete", round(time.time() - t0, 1), "s", flush=True)


if __name__ == "__main__":
    main()
