"""Fork A (REVIEW_3): compare the lane's AT / T^2 / A^3 coefficients with the own p = 1 chart (A_own.py).

Usage: A_cmp_lower.py N M profile order r1,r2,...
For each rate r (U = (1+r)/16, V = (1+r)/(16 r), F_0 = 0) the own chart solves W30, W31 for (n, z) (n = displacement
of c's rate), restricts H41, H42 and E W30, E W31, E H41, E H42 (actual derivation) to that graph, and prints the first
nonzero q-order and its ratio to the lane's coefficient, read from critical_graph_review.txt (second-order forms,
A = T c V x) or critical_jets_review.txt (cubic forms) with all profiles symbolic.
"""
import sys
import time
from pathlib import Path
from fractions import Fraction
import sympy as s
from flint import fmpq

sys.path.insert(0, str(Path(__file__).resolve().parent))
import A_own  # noqa: E402
from own_lib import solve_normals  # noqa: E402

HERE = Path(__file__).resolve().parents[2]
ROWS = ["H41", "H42", "DW30", "DW31", "DH41", "DH42"]
TT = "tt" in sys.argv


def lane_second():
    r, c, d, x = s.symbols("r c d x")
    out = {}
    for line in (HERE / "critical_graph_review.txt").read_text().splitlines():
        key, sep, t = line.partition(" second ")
        if sep and key in ROWS:
            out[key] = s.sympify(t, locals={"r": r, "c": c, "d": d, "x": x})
    return out


def to_sympy(p):
    names = {n: s.Symbol(n) for n in p.context().names()}
    ex = s.sympify(str(p).replace("^", "**"), locals=names)
    for u in ("c", "d", "X", "V", "w4"):
        if "i" + u in names:
            ex = ex.subs(names["i" + u], 1 / s.Symbol(u))
    return s.factor(ex)


def main():
    N, M = int(sys.argv[1]), int(sys.argv[2])
    profile, order = sys.argv[3], int(sys.argv[4])
    rates = [Fraction(v) for v in sys.argv[5].split(",")]
    lane = lane_second() if 2 * M < N else None
    rs, cs, ds, xs, Xs = s.symbols("r c d x X")
    for rr in rates:
        t0 = time.time()
        rq = s.Rational(rr.numerator, rr.denominator)
        U0, V0 = fmpq(rr.numerator + rr.denominator, 16 * rr.denominator), \
            fmpq((rr.numerator + rr.denominator), 16 * rr.numerator)
        r, ch, lam = A_own.build(N, M, U0, V0, order, profile)
        W30, W31 = (A_own.at_rate(r, ch.row(k), V0) for k in ("W30", "W31"))
        sol, det = solve_normals(r, [W30, W31], ["n", "z"])
        fs = {"H41": ch.row("H41"), "H42": ch.row("H42")}
        for k in ("W30", "W31", "H41", "H42"):
            fs["D" + k] = ch.E(ch.row(k))
        print(f"r = {rr}: det {det}", flush=True)
        if TT:
            h = r.subs(A_own.at_rate(r, ch.row("H30"), V0), sol)
            hf = next((j for j in range(order + 1) if r.coeff(h, "q", j) != 0), None)
            hv = s.expand(to_sympy(r.coeff(h, "q", hf)))
            Ht = -(rq + 1)**4 / (16 * rq * (rq**2 + 4 * rq + 1))
            print(f"   H30 first q^{hf}: X^0 part / lane H_T = {s.factor(hv.subs(Xs, 0) / Ht)}; X^3 part: "
                  f"{s.factor(hv.coeff(Xs, 3))}; other X-degrees: {s.factor(hv - hv.subs(Xs, 0) - hv.coeff(Xs, 3) * Xs**3)}",
                  flush=True)
        for k in ROWS:
            f = r.subs(A_own.at_rate(r, fs[k], V0), sol)
            first = next((j for j in range(order + 1) if r.coeff(f, "q", j) != 0), None)
            if first is None:
                print("  ", k, "zero through", order, flush=True)
                continue
            mine = to_sympy(r.coeff(f, "q", first))
            msg = f"   {k} first q^{first}: {mine}"
            if lane is not None:
                Vr = (1 + rs) / (16 * rs)
                at = (s.diff(lane[k], xs) * Xs / (cs * Vr)).subs(rs, s.Rational(rr.numerator, rr.denominator))
                ratio = s.factor(mine / at)
                msg += f" | ratio to lane AT coefficient: {ratio}"
                if TT and order >= 2 * N:
                    # T^2 = q^(2N) with X-degree 0
                    tt = s.expand(to_sympy(r.coeff(f, "q", 2 * N))).subs(Xs, 0)
                    lt = lane[k].subs(xs, 0).subs(rs, s.Rational(rr.numerator, rr.denominator))
                    msg += f" | T^2 ratio: {s.factor(tt / lt) if lt != 0 else ('both 0' if tt == 0 else 'lane 0')}"
            print(msg, flush=True)
        print("   time", round(time.time() - t0, 1), "s", flush=True)
    print("complete", flush=True)


if __name__ == "__main__":
    main()
