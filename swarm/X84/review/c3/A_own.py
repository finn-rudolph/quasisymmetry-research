"""Fork A of REVIEW_3 (X84): own fixed-valuation chart at p = 1 for the intermediate affine pair.

Rows: review/eng.py (referee rows). Ring and row evaluation: review/c2/own_lib.py (REVIEW_2 referee library).
The chart and the solve sequence are written here and differ from the lane's:
  - the normal on the rates is the displacement n of c's rate (J1 c = U0 + n, U0 a fixed rational);
    the lane displaces V (or uses n = F - (U+V) + 16UV);
  - d's rate V is a unit symbol with its own field, set to the face value V0 only after the rows are built;
  - every raw monomial is kept (no frozen speed, no separation of F or of Laurent terms).
Fixed valuation: t = q^N, x = X q^-M, D = q^-N E (p = 1, m = M/N).
Usage: A_own.py N M U0 V0 order profile [rows]
  profile: general (omF = 4 + w4, w4 a unit), o4 (omF = 4), o4k0 (omF = 4 and lFG = -2 omG)
Prints the face (rows at q^0), the (n, z) determinant, and the first nonzero q-coefficient of each row on the
two-normal graph with c, d, X and all profiles symbolic.
"""
import sys
import time
from pathlib import Path
from flint import fmpq

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "c2"))
from own_lib import TR, Chart, PROFILES, solve_linear, solve_normals  # noqa: E402


def frac(s):
    if "/" in s:
        a, b = s.split("/")
        return fmpq(int(a), int(b))
    return fmpq(int(s))


class Chart1(Chart):
    """rows divided by their actual least q power (the raw normalization may count terms that vanish at omF = 4)"""

    def row(self, name, order=None):
        f = super().row(name, (order if order is not None else self.r.order) + self.extra)
        qi = self.r.names.index("q")
        if f == 0:
            return f
        k = min(e[qi] for e, c in f.terms())
        if k and name not in self.shifts:
            self.shifts[name] = k
            print("row", name, "shifted by q^%d (accurate through q^%d)" % (k, self.r.order - k), flush=True)
        if k == 0:
            return self.r.red(f)
        data = {}
        for e, c in f.terms():
            ee = list(e)
            ee[qi] -= k
            data[tuple(ee)] = c
        return self.r.red(self.r.ctx.from_dict(data))


def build(N, M, U0, V0, order, profile, extra=0):
    units = ["c", "d", "X", "V"] + (["w4"] if profile == "general" else [])
    params = [p for p in PROFILES if p != "omF"] + ["Y", "Y3"]
    r = TR(units, {"q": 1, "n": 1, "z": 1}, params, order)
    g = r.g
    q, c, d, X, V, n, z = (g[s] for s in ("q", "c", "d", "X", "V", "n", "z"))
    prof = {p: g[p] for p in PROFILES if p != "omF"}
    prof["omF"] = r.red(4 + g["w4"]) if profile == "general" else r.ctx.constant(4)
    if profile == "o4k0":
        prof["lFG"] = r.red(-2 * g["omG"])
    ch = Chart1(r, N, M, N, prof)
    ch.extra = extra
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
    return r, ch, lam


def at_rate(r, f, V0):
    return r.subs(f, {"V": r.ctx.constant(V0), "iV": r.ctx.constant(1 / V0)})


def main():
    N, M = int(sys.argv[1]), int(sys.argv[2])
    U0, V0 = frac(sys.argv[3]), frac(sys.argv[4])
    order = int(sys.argv[5])
    profile = sys.argv[6]
    names = sys.argv[7].split(",") if len(sys.argv) > 7 else ["H30", "H41", "H42", "H43", "H44"]
    t0 = time.time()
    r, ch, lam = build(N, M, U0, V0, order, profile)
    print(f"p = 1, m = {M}/{N}, U0 = {U0}, V0 = {V0}, 16 U0 V0 - U0 - V0 = {16 * U0 * V0 - U0 - V0}, profile {profile}",
          flush=True)
    W30, W31 = (at_rate(r, ch.row(k), V0) for k in ("W30", "W31"))
    zero = {"q": r.zero, "n": r.zero, "z": r.zero}
    print("face W30, W31 at q = n = z = 0:", r.subs(W30, zero), "|", r.subs(W31, zero), flush=True)
    sol, det = solve_normals(r, [W30, W31], ["n", "z"])
    print("(n, z) determinant:", det, flush=True)
    print("n on graph, first terms:", [str(r.coeff(sol["n"], "q", k)) for k in range(3)], flush=True)
    out = {}
    for k in names:
        f = r.subs(at_rate(r, ch.row(k), V0), sol)
        first = next((j for j in range(order + 1) if r.coeff(f, "q", j) != 0), None)
        cf = r.coeff(f, "q", first) if first is not None else None
        out[k] = (first, cf)
        print(k, "first q-order", first, ":", cf.factor() if cf is not None and len(cf) < 60
              else (f"{len(cf)} terms" if cf is not None else "zero"), flush=True)
    print("time", round(time.time() - t0, 1), "s")
    print("complete", flush=True)
    return r, ch, sol, out


if __name__ == "__main__":
    main()
