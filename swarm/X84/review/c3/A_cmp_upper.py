"""Fork A (REVIEW_3): compare the lane's pure-A cubic coefficients (critical_jets.check, F = 0, K0 = 0) with the own
p = 1 chart at a fixed valuation 1/2 < m < 1 (omF = 4, lFG = -2 omG, all other profiles symbolic).

Usage: A_cmp_upper.py N M order r1,r2,...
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
from A_cmp_lower import to_sympy, ROWS  # noqa: E402
from own_lib import solve_normals  # noqa: E402


def lane_cubic():
    from critical_jets import check
    with redirect_stdout(StringIO()):
        cur = check("review")
    syms = {n: s.Symbol(n) for n in ("c", "d", "r", "b", "omG", "lGG", "mGGG", "hF", "hFF", "lFF", "hFFF", "lFG",
                                    "mFFF", "mFFG", "mFGG", "hFFFF")}
    out = {}
    for k, y in cur.items():
        if k in ROWS:
            num = s.sympify(str(y.n).replace("^", "**"), locals=syms)
            den = s.sympify(str(y.d).replace("^", "**"), locals=syms)
            out[k] = num / den
    return out


def main():
    N, M, order = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rates = [Fraction(v) for v in sys.argv[4].split(",")]
    t0 = time.time()
    lane = lane_cubic()
    print("lane cubic forms loaded", round(time.time() - t0, 1), "s", flush=True)
    rs, Xs = s.symbols("r X")
    for rr in rates:
        t0 = time.time()
        U0 = fmpq(rr.numerator + rr.denominator, 16 * rr.denominator)
        V0 = fmpq(rr.numerator + rr.denominator, 16 * rr.numerator)
        r, ch, lam = A_own.build(N, M, U0, V0, order, "o4k0")
        W30, W31 = (A_own.at_rate(r, ch.row(k), V0) for k in ("W30", "W31"))
        sol, det = solve_normals(r, [W30, W31], ["n", "z"])
        fs = {"H41": ch.row("H41"), "H42": ch.row("H42")}
        for k in ("W30", "W31", "H41", "H42"):
            fs["D" + k] = ch.E(ch.row(k))
        print(f"r = {rr}: det {det}", flush=True)
        for k in ROWS:
            f = r.subs(A_own.at_rate(r, fs[k], V0), sol)
            first = next((j for j in range(order + 1) if r.coeff(f, "q", j) != 0), None)
            if first is None:
                print("  ", k, "zero through", order, flush=True)
                continue
            mine = to_sympy(r.coeff(f, "q", first))
            at = lane[k].subs(rs, s.Rational(rr.numerator, rr.denominator)) * Xs**3
            print(f"   {k} first q^{first}: terms {len(s.Add.make_args(s.expand(mine)))} | ratio to lane A^3 "
                  f"coefficient: {s.factor(mine / at)}", flush=True)
        print("   time", round(time.time() - t0, 1), "s", flush=True)
    print("complete", flush=True)


if __name__ == "__main__":
    main()
