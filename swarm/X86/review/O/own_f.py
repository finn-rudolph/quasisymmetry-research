"""Fork O (X86 referee): own fixed-valuation check of the ordinary finite-forcing angular constants.

No X86/X84-lane chart code: rows from swarm/X84/review/eng.py through the X84 referee library
review/c2/own_lib.py and the chart of review/c3/A_own.py (all raw monomials kept, actual derivation,
normal n = displacement of c's rate, V = d's rate a unit symbol).
Chart at p = 1, m = 1/2: t = q^2, x = X q^-1, so A = t x = X q, T = q^2, F = (4 - o) A^2/T = (4 - o) X^2.
We fix X = 1 at the end, o = 4 - F0 with F0 = U0 + V0 - 16 U0 V0 (so F = F0), K0 = 0 (lFG = -o omG/2).
Prints the first nonzero q-coefficient on the (W30, W31) graph of H30, c(H41+H42), d(H41-H42) with c, d and
all remaining profiles symbolic.
Usage: own_f.py r0 h0 order
"""
import sys
import time
from pathlib import Path
from flint import fmpq

HERE = Path(__file__).resolve()
X84 = HERE.parents[3] / "X84"
sys.path.insert(0, str(X84 / "review" / "c2"))
sys.path.insert(0, str(X84 / "review" / "c3"))
from own_lib import TR, PROFILES, solve_linear, solve_normals  # noqa: E402
from A_own import Chart1  # noqa: E402


def frac(s):
    if "/" in s:
        a, b = s.split("/")
        return fmpq(int(a), int(b))
    return fmpq(int(s))


def main():
    r0, h0, order = frac(sys.argv[1]), frac(sys.argv[2]), int(sys.argv[3])
    U0, V0 = (1 + r0) / 16, (1 + h0) / 16
    F0 = U0 + V0 - 16 * U0 * V0
    o = 4 - F0
    t0 = time.time()
    N, M = 2, 1
    units = ["c", "d", "X", "V"]
    params = [p for p in PROFILES if p not in ("omF", "lFG")] + ["Y", "Y3"]
    r = TR(units, {"q": 1, "n": 1, "z": 1}, params, order)
    g = r.g
    q, c, d, X, V, n, z = (g[s] for s in ("q", "c", "d", "X", "V", "n", "z"))
    prof = {p: g[p] for p in PROFILES if p not in ("omF", "lFG")}
    prof["omF"] = r.ctx.constant(o)
    prof["lFG"] = r.red(-o * g["omG"] / 2)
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
    print("r0, h0 =", r0, h0, "U0, V0 =", U0, V0, "F0 =", F0, "o =", o, "pivots", a0, a3, flush=True)
    one = r.one
    fix = {"V": r.ctx.constant(V0), "iV": r.ctx.constant(1 / V0), "X": one, "iX": one}
    rows = {k: r.subs(ch.row(k), fix) for k in ("W30", "W31", "H30", "H41", "H42")}
    zero = {"q": r.zero, "n": r.zero, "z": r.zero}
    print("face W30, W31:", r.subs(rows["W30"], zero), "|", r.subs(rows["W31"], zero), flush=True)
    print("row shifts", ch.shifts, flush=True)
    sol, det = solve_normals(r, [rows["W30"], rows["W31"]], ["n", "z"])
    print("(n,z) determinant", det, flush=True)
    print("n, z first q-coefficients", [str(r.coeff(sol[k], "q", 1)) for k in ("n", "z")], flush=True)
    on = {k: r.subs(rows[k], sol) for k in ("H30", "H41", "H42")}
    exprs = {"H": on["H30"], "c_sum": r.red(c * (on["H41"] + on["H42"])),
             "d_difference": r.red(d * (on["H41"] - on["H42"]))}
    for k, f in exprs.items():
        first = next((j for j in range(order + 1) if r.coeff(f, "q", j) != 0), None)
        cf = r.coeff(f, "q", first) if first is not None else None
        posdep = cf is not None and any(cf.derivative(v) != 0 for v in ("c", "ic", "d", "id"))
        print(k, "first q-order", first, "position dependent", posdep, flush=True)
        print(k, "coefficient", cf, flush=True)
    print("time", round(time.time() - t0, 1), "s")
    print("complete", flush=True)


if __name__ == "__main__":
    main()
