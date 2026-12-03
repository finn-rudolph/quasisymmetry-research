"""Necessary universal equations for a zero-axis-value, real angular strain mode.

The six scalar parameters are ell, h2, v0, s1, beta, g.  beta!=0,
g>0, ell>beta**2.  Formulas are in tilted_shear.md.
"""

import argparse
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

LANE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LANE.parents[1]))
sys.path.insert(0, str(LANE / "axis"))
from design import Poly, compose, inverse_radius, mon
from higher import setup
from universal import Laurent, ell_power


NAMES = ["ell", "h2", "v0", "s1", "beta", "g"]


def homogeneous_data(m, W, A, Z, S, V, ell, beta, g, h2, v0, s1):
    """Propagate to W_m and mode degree m-1, returning unused GS slots."""
    cast = Poly.scalar
    zero = cast(0)
    one = cast(1)
    R = mon(1) + mon(1, 1)
    Ri = inverse_radius()
    lam = -2 * beta
    t2 = g * lam * lam
    q, r = W.dx(), W.dy()

    def strains(A, Z):
        ax, az, zx, zz = A.dx(), A.dy(), Z.dx(), Z.dy()
        return (q * (az + zx) - r * ax * 2,
                q * zz * 2 - r * (az + zx),
                r * r * ax - q * r * (az + zx) + q * q * zz)

    T, U, N = strains(A, Z)
    ax = (A * Ri * (1 + t2) - T * (g * lam) + R * N.dx() * g).hom(m - 2)
    ay = (Z * Ri * t2 - U * (g * lam) + R * N.dy() * g).hom(m - 2)
    A += ay.int_y() + mon(ax.get((m - 2, 0), zero) / (m - 1), m - 1)
    Z += (-A.dx() - N * g).hom(m - 2).int_y()
    T, U, N = strains(A, Z)
    closure = (T.dy() - U.dx() + Ri * U * (1 + t2) - N.dy() * (g * lam)
               + Ri * Z.dx() * lam - Ri * Ri * Z * (lam * (2 + t2))).hom(m - 2)
    top = Poly()
    for (i, j), v in closure.items():
        top += mon(-v / (2 * (i + 1) * (j + 1)), i + 1, j + 1)

    # This is the fresh h = [x^(m-1)] Z column after integrating twist closure.
    wh = (mon(-beta * (m - 2) / 2, m - 1, 1)
          + mon(-one * (m - 1) / 4, m - 2, 2))
    hcol = wh.dx().dx() + wh.dy().dy()
    k = (m - 2) // 2
    w2 = W.hom(2)
    pcol = mon(1) if m % 2 == 0 else mon(2, 1)
    for _ in range(k):
        pcol *= w2
    grad2 = (q * q + r * r) * g
    gs = (top.dx().dx() + top.dy().dy() - Ri * q
          + compose(S, W) * (1 + grad2) + compose(V, W) * (R * R - 1 - grad2)).hom(m - 2)

    def coeff(poly, j):
        return poly.get((m - 2 - j, j), zero)

    if m == 3:
        h, profile = h2, v0
        pivots = []
    elif m == 4:
        profile = s1
        h = -(coeff(gs, 1) + profile * coeff(pcol, 1)) / coeff(hcol, 1)
        pivots = [1]
    elif m == 5:
        a, b = coeff(hcol, 1), coeff(pcol, 1)
        c, d = coeff(hcol, 2), coeff(pcol, 2)
        det = a * d - b * c
        h = (b * coeff(gs, 2) - d * coeff(gs, 1)) / det
        profile = (c * coeff(gs, 1) - a * coeff(gs, 2)) / det
        pivots = [1, 2]
    else:
        j = m - 3
        assert not coeff(hcol, j)
        profile = -coeff(gs, j) / coeff(pcol, j)
        h = -(coeff(gs, 2) + profile * coeff(pcol, 2)) / coeff(hcol, 2)
        pivots = [j, 2]

    gs += hcol * h + pcol * profile
    top += wh * h
    Z += mon(h, m - 1)
    denom = m * (m - 1)
    top += mon(-coeff(gs, 0) / denom, m) + mon(-coeff(gs, m - 2) / denom, 0, m)
    (S if m % 2 == 0 else V)[k] = profile
    assert all(not coeff(gs, j) for j in pivots)
    residuals = [(m, j, coeff(gs, j)) for j in range(1, m - 2) if j not in pivots]
    return W + top, A, Z, residuals


def run(n, cast, values, report):
    ell, h2, v0, s1, beta, g = values
    Poly.scalar = staticmethod(cast)
    Poly.degree = n
    W = mon(ell / 2, 2) + mon(beta, 1, 1) + mon(cast(1) / 2, 0, 2)
    A, Z = Poly(), mon(1, 1)
    S, V = [[cast(0)] * (n + 1) for _ in range(2)]
    S[0] = -ell - 1
    defects = []
    for m in range(3, n + 1):
        start = time.monotonic()
        Poly.degree = m
        W, A, Z, residuals = homogeneous_data(m, W, A, Z, S, V, ell, beta, g, h2, v0, s1)
        defects.extend(residuals)
        report(m, residuals, time.monotonic() - start)
    return W, A, Z, S, V, defects


def direct_check(W, A, Z, S, V, beta, g, n, residuals):
    """Original strain and GS of a complete rational test, including all defects."""
    Poly.degree = n
    R, Ri = mon(1) + mon(1, 1), inverse_radius()
    lam = -2 * beta
    q, r = W.dx(), W.dy()
    e = (q * q + r * r) * g
    N = r * r * A.dx() - q * r * (A.dy() + Z.dx()) + q * q * Z.dy()
    # Bscaled = lambda_physical*Bv. Its derivatives below are lambda times
    # the two original twist equations and do not use the closure formula.
    Bs = R * N * g - A
    eqs = [A.dx() + Z.dy() + Ri * (A + Bs),
           Bs.dx() - Ri * Bs + Ri * A * (g * lam**2)
           - (q * (A.dy() + Z.dx()) - r * A.dx() * 2) * (g * lam),
           Bs.dy() + Ri * Z * (g * lam**2)
           - (q * Z.dy() * 2 - r * (A.dy() + Z.dx())) * (g * lam),
           q.dx() + r.dy() - Ri * q + compose(S, W) * (1 + e)
           + compose(V, W) * (R * R - 1 - e)]
    for eq in eqs[:3]:
        assert not eq.tr(n - 2), (n, eq.tr(n - 2))
    expected = Poly({(m - 2 - j, j): value for m, j, value in residuals if value})
    assert not eqs[3].tr(n - 2) - expected


def universal(n, p, report):
    """Universal rows over beta, with beta-unit prefactors removed on this chart."""
    cast, gen = setup(NAMES, p)
    Laurent.cast_poly = staticmethod(cast)
    Laurent.gen = gen[-2]
    ell_power.cache_clear()
    *_, rows = run(n, Laurent.cast, list(map(Laurent.cast, gen)), lambda *args: None)
    output = []
    for m, j, value in rows:
        output.append((m, j, value.f))
        report(m, j, value.f, value.shift)
    return cast(0).context(), output


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=9)
    ap.add_argument("--prime", type=int, default=40009)
    ap.add_argument("--msolve-input")
    ap.add_argument("--guard-weight", type=int, default=4)
    ap.add_argument("--solve", action="store_true")
    ap.add_argument("--exact", action="store_true", help="exact msolve linear algebra for a nonunit")
    ap.add_argument("--threads", type=int, default=32)
    ap.add_argument("--seconds", type=int, default=43200)
    ap.add_argument("--rss", type=float, default=350)
    ap.add_argument("--point-only", action="store_true")
    args = ap.parse_args()
    if args.solve and not args.msolve_input:
        scratch = LANE / "scratch"
        scratch.mkdir(exist_ok=True)
        args.msolve_input = str(scratch / f"centered_tilt_{args.prime}_{args.n}_g{args.guard_weight}.in")
    vals = list(map(Fraction, [3, 2, -1, 1, 1, 4]))
    quiet = lambda *args: None
    test = run(args.n, Fraction, vals, quiet)
    direct_check(*test[:5], vals[-2], vals[-1], args.n, test[-1])
    print(f"original rational strain and GS defect through degree {args.n-2}: PASS", flush=True)
    expected = {(m, j): v for m, j, v in test[-1]}
    if args.point_only:
        print(json.dumps({str(k): str(v) for k, v in expected.items()}))
        return
    cast_base, gen = setup(NAMES, args.prime)
    Laurent.cast_poly = staticmethod(cast_base)
    Laurent.gen = gen[-2]
    ell_power.cache_clear()
    point = dict(zip(NAMES, [int(v) for v in vals]))
    def report(m, eq, elapsed):
        terms = []
        for _, j, r in eq:
            assert r.f.subs(point) == cast_base(expected[m, j] / (vals[-2]**r.shift))
            terms.append([j, len(r.f), int(r.f.total_degree()), r.shift])
        print(json.dumps(dict(flux_degree=m, residuals=terms, seconds=round(elapsed, 3))), flush=True)
    result = run(args.n, Laurent.cast, list(map(Laurent.cast, gen)), report)
    if args.msolve_input:
        from qslib.msolve import write_input
        # Reflecting the orientation of z and phi reverses beta. After taking
        # out a beta monomial each row has even beta exponents. Check this
        # entry by entry to work with t=beta**2 without any extra equation.
        names = NAMES.copy()
        names[-2] = "t"
        bare, roots = setup(names, args.prime)
        ctx = bare(0).context()
        polynomials = []
        for _, _, v in result[-1]:
            row = {}
            for exp, coefficient in v.f.to_dict().items():
                exp = list(exp)
                assert exp[-2] % 2 == 0
                exp[-2] //= 2
                row[tuple(exp)] = coefficient
            if row:
                poly = ctx.from_dict(row)
                polynomials.append(poly)
                print("degrees", list(map(int, poly.degrees())), "total", int(poly.total_degree()), flush=True)
        ell, _, v0, _, t, g = roots
        guard = ell * v0 * t * g * (ell - t)
        info = write_input(Path(args.msolve_input), polynomials,
                           args.prime, variables=names, guards=[guard], guard_weight=args.guard_weight)
        print("input SHA256", info.sha256, flush=True)
        if args.solve:
            from qslib.msolve import run_msolve
            path = Path(args.msolve_input)
            mode = "exact" if args.exact else "unit"
            linear = 2 if args.exact else 44
            print(f"msolve -g 1 -l {linear} -t {args.threads}", flush=True)
            solver = run_msolve(path, path.with_suffix(f".{mode}.out"), threads=args.threads,
                             timeout=args.seconds, max_rss_gb=args.rss, linalg=linear,
                             mode="g1", verbose=2, log_path=path.with_suffix(f".{mode}.log"))
            print(solver.summary(), flush=True)
            if not solver.answer.ok or (not args.exact and not solver.answer.is_unit):
                print("UNFINISHED: a limited run gives no answer; nonunit needs --exact.", flush=True)
                raise SystemExit(3)
            print("UNIT" if solver.answer.is_unit else "NONUNIT", flush=True)
    print("PASS", flush=True)


if __name__ == "__main__":
    main()
