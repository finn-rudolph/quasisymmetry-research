"""Fork A (REVIEW_3): cross-check the entries of the lane's transverse matrix at 1/2 < m < 1 (critical_refine.py:
critical_actual.calculate, F = 0, o = 4, K0 = 0) against the own p = 1 chart at m = 3/4 (N = 4, M = 3), where
A = q X and T = q^4, so A^a T^h sits at q^(a + 4h) with X-degree a.
Compared, with all remaining profiles symbolic and at rational rates r:
  H30: A^2, A^3 and T coefficients; nonradial rows: A^3, A^4 and A T coefficients.
Usage: A_cmp_cols.py order r1,r2,...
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

SIG, SIG0 = {}, []
KEYS = ["H30", "H41", "H42", "H43", "H44", "DW30", "DW31", "DH41", "DH42", "DH43", "DH44", "DH30"]


def lane_tables():
    with redirect_stdout(StringIO()):
        _, mixed = calculate("review", 3, False, True)
        _, pure = calculate("review", 4, True, True)

    def conv(y):
        loc = {k: s.Symbol(k) for k in y.n.context().names()}
        return s.sympify(str(y.n).replace("^", "**"), locals=loc) / s.sympify(str(y.d).replace("^", "**"), locals=loc)
    return {h: {k: conv(v) for k, v in mixed[h].items()} for h in mixed}, \
        {h: {k: conv(v) for k, v in pure[h].items()} for h in pure}


def xpart(expr, a):
    X = s.Symbol("X")
    return s.factor(s.expand(expr).coeff(X, a)) if a else s.factor(s.expand(expr).subs(X, 0))


def main():
    order = int(sys.argv[1])
    rates = [Fraction(v) for v in sys.argv[2].split(",")]
    t0 = time.time()
    mixed, pure = lane_tables()
    print("lane tables", round(time.time() - t0, 1), "s", flush=True)
    rs, tau = s.Symbol("r"), s.Symbol("tau")
    for rr in rates:
        t0 = time.time()
        rq = s.Rational(rr.numerator, rr.denominator)
        U0 = fmpq(rr.numerator + rr.denominator, 16 * rr.denominator)
        V0 = fmpq(rr.numerator + rr.denominator, 16 * rr.numerator)
        r, ch, lam = A_own.build(4, 3, U0, V0, order, "o4k0")
        W30, W31 = (A_own.at_rate(r, ch.row(k), V0) for k in ("W30", "W31"))
        sol, det = solve_normals(r, [W30, W31], ["n", "z"])
        fs = {k: ch.row(k) for k in ("H30", "H41", "H42", "H43", "H44")}
        for k in ("W30", "W31", "H41", "H42", "H43", "H44", "H30"):
            fs["D" + k] = ch.E(ch.row(k))
        print(f"r = {rr}: det {det}", flush=True)
        for k in KEYS:
            f = r.subs(A_own.at_rate(r, fs[k], V0), sol)
            co = {j: to_sympy(r.coeff(f, "q", j)) for j in range(order + 1)}
            low = [j for j in range(order + 1) if co[j] != 0]
            if k == "H30":
                checks = [("A^2", xpart(co[2], 2), mixed[2][k].subs(tau, 0)),
                          ("A^3", xpart(co[3], 3), pure[3][k]),
                          ("T", xpart(co[4], 0), s.diff(mixed[2][k], tau))]
            else:
                checks = [("A^3", xpart(co[3], 3), mixed[3][k].subs(tau, 0)),
                          ("A^4", xpart(co[4], 4), pure[4][k]),
                          ("AT", xpart(co[5], 1) if order >= 5 else None, s.diff(mixed[3][k], tau))]
            out = []
            # Euler terms: E of a differently normalized row differs by (lambda-type factor) * row; on the graph
            # this shifts D H-rows one degree above the H-row's own leading coefficient.
            base = None
            if k in ("DH41", "DH42", "DH43", "DH44"):
                base = ("A^4", mixed[3][k[1:]].subs(tau, 0))
            if k == "DH30":
                base = ("A^3", mixed[2]["H30"].subs(tau, 0))
            for name, mine, ln in checks:
                if mine is None:
                    continue
                lnv = s.factor(ln.subs(rs, rq))
                if lnv == 0:
                    out.append(f"{name}: lane 0, own {'0' if mine == 0 else 'NONZERO'}")
                else:
                    rat = s.factor(mine / lnv)
                    if rat != 1 and base is not None and base[0] == name:
                        bv = s.factor(base[1].subs(rs, rq))
                        rat = f"{rat}; (own - lane)/(row's lower coefficient) = {s.factor((mine - lnv) / bv) if bv != 0 else 'lower coefficient 0'}"
                    out.append(f"{name}: ratio {rat}")
            print(f"   {k} first q^{low[0] if low else None}; " + "; ".join(out), flush=True)
            # chart change: own chart fixes d's rate, the lane's fixes r (c's rate). On the graph
            # own(A) = lane(r0 + 16 n1 A, A): one degree above the leading coefficient the difference must be
            # sigma * d/dr(lane leading coefficient), with one sigma for all rows (plus an Euler multiple of the
            # underived row for D H-rows).
            if k == "H30":
                lead, nxt, mine_n = mixed[2][k].subs(tau, 0), pure[3][k], xpart(co[3], 3)
            else:
                lead, nxt, mine_n = mixed[3][k].subs(tau, 0), pure[4][k], xpart(co[4], 4)
            dl = s.factor(s.diff(lead, rs).subs(rs, rq))
            diff = s.factor(mine_n - nxt.subs(rs, rq))
            SIG[k] = s.factor(diff / dl) if dl != 0 else None
            if k.startswith("DH"):
                und = (mixed[2]["H30"] if k == "DH30" else mixed[3][k[1:]]).subs(tau, 0).subs(rs, rq)
                SIG[k] = ("with Euler", s.factor((diff - SIG0[0] * dl) / und) if SIG0 else None)
            if k == "H41":
                SIG0[:] = [SIG[k]]
            print(f"      chart-change ratio {k}: {SIG[k]}", flush=True)
        n1 = to_sympy(r.coeff(sol["n"], "q", 1))
        print("   own n, q^1 coefficient:", n1, "| 16 n1 / X:", s.factor(16 * n1 / s.Symbol("X")), flush=True)
        print("   time", round(time.time() - t0, 1), "s", flush=True)
    print("complete", flush=True)


if __name__ == "__main__":
    main()
