"""Late check of X84 REVIEW_3 V7 (referee, 5 Dec): the dense-chart identity used for the simple unbounded roots.

Lane (intermediate.md): "On the dense ordinary locus s != 0 the physical W graph gives zero coefficients in J through
A^2, identically in the rate, profile and tau", J = E H30 + W31/3. On the W graph W31 = 0, so J = E H30 there.
Own engine: rows review/eng.py, chart review/c3/A_own.py (copied build): p = 1, m = 1/2 (A = X q, T = q^2,
tau = 1/X^2 free), F_0 = 0 at the rate pair U0 = (1 + r)/16, V0 = (1 + 1/r)/16, o = 4, K_0 = 0, every profile and
c, d, X symbolic. E H30 is formed in the full chart (actual derivation), then restricted to the (n, z) graph of
W30, W31. Prints its q^0..q^3 coefficients.
Usage: V7_dense.py r order
"""
import sys
import time
from pathlib import Path
from flint import fmpq

HERE = Path(__file__).resolve()
X84 = HERE.parents[2]
sys.path.insert(0, str(X84 / "review" / "c2"))
sys.path.insert(0, str(X84 / "review" / "c3"))
from own_lib import solve_normals  # noqa: E402
from A_own import build, at_rate, frac  # noqa: E402


def main():
    rr, order = frac(sys.argv[1]), int(sys.argv[2])
    U0, V0 = (1 + rr) / 16, (1 + 1 / rr) / 16
    t0 = time.time()
    r, ch, lam = build(2, 1, U0, V0, order, "o4k0")
    print(f"r = {rr}, U0 = {U0}, V0 = {V0}, 16 U0 V0 - U0 - V0 = {16 * U0 * V0 - U0 - V0}", flush=True)
    W30, W31 = (at_rate(r, ch.row(k), V0) for k in ("W30", "W31"))
    sol, det = solve_normals(r, [W30, W31], ["n", "z"])
    print("(n, z) determinant:", det, flush=True)
    H30 = ch.row("H30")
    EH = at_rate(r, ch.E(H30), V0)
    for name, f in (("H30", at_rate(r, H30, V0)), ("E H30", EH)):
        g = r.subs(f, sol)
        for j in range(4):
            cf = r.coeff(g, "q", j)
            print(name, "q^%d:" % j, cf.factor() if cf != 0 and len(cf) < 40 else (f"{len(cf)} terms" if cf != 0 else 0),
                  flush=True)
    print("shifts", ch.shifts, "time", round(time.time() - t0, 1), "s")
    print("complete", flush=True)


if __name__ == "__main__":
    main()
