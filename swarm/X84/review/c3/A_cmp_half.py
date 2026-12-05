"""Fork A (REVIEW_3): cross-check the lane's full physical weight-four field on the F0 = 0 half-wall m = 1/2
(critical_actual.calculate(engine, 4, False, True), used by critical_half_fast.py and critical_four_rate.py) against
the own p = 1 chart at N = 2, M = 1 (A = q X, T = q^2, tau = T/A^2 = X^-2), o = 4, K0 = 0, other profiles symbolic.
Leading degree h (2 radial, 3 nonradial): own q^h coefficient = lane_h(tau = X^-2) X^h.
Next degree: own q^(h+1) - lane_(h+1) X^(h+1) = sigma * d/dr lane_h X^h, with one sigma = 16 n1 / X for all rows
(own chart fixes d's rate, the lane's fixes c's rate r).
Usage: A_cmp_half.py order r1,r2,...
"""
import sys
import time
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from fractions import Fraction
import sympy as s
from flint import fmpq

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import A_own  # noqa: E402
from A_cmp_lower import to_sympy  # noqa: E402
from own_lib import solve_normals  # noqa: E402
from critical_actual import calculate  # noqa: E402

KEYS = ["H30", "H41", "H42", "H43", "H44", "DW30", "DW31", "DH41", "DH42", "DH43", "DH44", "DH30"]


def main():
    order = int(sys.argv[1])
    rates = [Fraction(v) for v in sys.argv[2].split(",")]
    t0 = time.time()
    with redirect_stdout(StringIO()):
        _, field = calculate("review", 4, False, True)

    def conv(y):
        loc = {k: s.Symbol(k) for k in y.n.context().names()}
        return s.sympify(str(y.n).replace("^", "**"), locals=loc) / s.sympify(str(y.d).replace("^", "**"), locals=loc)
    lane = {h: {k: conv(v) for k, v in field[h].items() if k in KEYS} for h in (2, 3, 4)}
    print("lane field", round(time.time() - t0, 1), "s", flush=True)
    rs, tau, X = s.Symbol("r"), s.Symbol("tau"), s.Symbol("X")
    for rr in rates:
        t0 = time.time()
        rq = s.Rational(rr.numerator, rr.denominator)
        U0 = fmpq(rr.numerator + rr.denominator, 16 * rr.denominator)
        V0 = fmpq(rr.numerator + rr.denominator, 16 * rr.numerator)
        r, ch, lam = A_own.build(2, 1, U0, V0, order, "o4k0")
        W30, W31 = (A_own.at_rate(r, ch.row(k), V0) for k in ("W30", "W31"))
        sol, det = solve_normals(r, [W30, W31], ["n", "z"])
        fs = {k: ch.row(k) for k in ("H30", "H41", "H42", "H43", "H44")}
        for k in ("W30", "W31", "H41", "H42", "H43", "H44", "H30"):
            fs["D" + k] = ch.E(ch.row(k))
        n1 = to_sympy(r.coeff(sol["n"], "q", 1))
        sigma = s.factor(16 * n1 / X)
        print(f"r = {rr}: det {det}; sigma = 16 n1/X = {sigma}", flush=True)
        for k in KEYS:
            h = 2 if k == "H30" else 3
            f = r.subs(A_own.at_rate(r, fs[k], V0), sol)
            low = next((j for j in range(order + 1) if r.coeff(f, "q", j) != 0), None)
            own_h = s.expand(to_sympy(r.coeff(f, "q", h)))
            own_n = s.expand(to_sympy(r.coeff(f, "q", h + 1)))
            lh = lane[h][k].subs(rs, rq).subs(tau, X**-2) * X**h
            ln = lane[h + 1][k].subs(rs, rq).subs(tau, X**-2) * X**(h + 1)
            dl = s.diff(lane[h][k], rs).subs(rs, rq).subs(tau, X**-2) * X**(h + 1)
            a = s.simplify(own_h - lh) == 0
            b = s.simplify(own_n - ln - sigma * dl) == 0
            print(f"   {k}: first q^{low}; leading degree {h} equal: {a}; next degree equal after chart change: {b}",
                  flush=True)
        print("   time", round(time.time() - t0, 1), "s", flush=True)
    print("complete", flush=True)


if __name__ == "__main__":
    main()
