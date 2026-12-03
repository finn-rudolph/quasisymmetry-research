"""Referee's independent test of X75's alternative-1 exclusions (curvature pole at bounded x, ell), Frenet frame.

Own derivation (REVIEW.md): Frenet frame K = Kb = kappa = 1/t, t = k^(-1/2), ell = Dk/k, D = -(ell/2) t d/dt,
i tau = sp, beta = k(a-b)/2 constant (w0 = -4 i beta), a = x + beta t^2, b = x - beta t^2, g = a/t, gb = b/t,
    Q^F = (a - ell/2 - sp)/2,  Qb^F = (b - ell/2 + sp)/2,  Q_{j+1} = (D + 2 sp) Q_j,  Qb_{j+1} = (D - 2 sp) Qb_j,
    D x = hF - x^2 + beta z t^2,  z = beta t^2 - 2 sp.
Every row is gauge homogeneous (checked), so its Bishop value is a unit times its value on these Frenet jets.

Modes (series in s = t^(1/d), all powers allowed, X = lim x = 1 by dilation, hence hF = 1):
  bounded:  z = z0 + z1 s + ...  (bounded torsion)
  sqrt:     t z = Z + w1 s + ... with Z != 0 (torsion of order sqrt k); --Z fixes Z.
  zero:     hF = 0 (parabolic, X73: ell -> 0, x -> 0): x = s^p (X + ...), ell = s^p (L + ...) with p = --p (in s),
            beta = 1 by dilation, z free series from s^--zval.
Equations: every coefficient through relative order N of the slope equation, C3, the level-4 and level-5 rows.

    swarm/sw run X75 swarm/X75/review/alt1_frenet.py bounded R N [--d d] [--prime p] [--msolve path]
"""
import argparse
import sys
import time
from fractions import Fraction
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx, nmod_mpoly_ctx

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bishop_series import CONSTS, Series, evaluate, load_rows  # noqa: E402
from pole_bishop import ALLROWS, eliminate, msolve_test, unit_test  # noqa: E402


def build(a):
    N, d = a.N, a.d
    unk = [f"l{i}" for i in range(0, N + 1)] + [f"x{i}" for i in range(0, N + 1)] + [f"z{i}" for i in range(N + 1)]
    names = CONSTS + ["beta", "ib", "iZ", "X", "L"] + unk
    if a.modular:
        R = nmod_mpoly_ctx.get(tuple(names), modulus=a.modular)

        def C(v):
            v = Fraction(str(v))
            return R.constant(v.numerator * pow(v.denominator, -1, a.modular) % a.modular)
    else:
        R = fmpq_mpoly_ctx.get(tuple(names))

        def C(v):
            v = Fraction(str(v))
            return R.constant(fmpq(v.numerator, v.denominator))
    G = dict(zip(names, R.gens()))
    eqs = []

    def mono(p, n=N):  # s^p known through relative order n
        return Series(p, [C(1)] + [C(0)] * n)

    t = mono(d)
    t2 = mono(2 * d)
    kappa = mono(-d)
    if a.mode in ("bounded", "sqrt"):
        Rv = Fraction(a.R)
        beta = G["beta"]
        eqs.append(("guard beta", beta * G["ib"] - 1))
        hF = C(1)
        ell = Series(0, [C(Rv)] + [G[f"l{i}"] for i in range(1, N + 1)])
        x = Series(0, [C(1)] + [G[f"x{i}"] for i in range(1, N + 1)])
        if a.mode == "bounded":
            z = Series(0, [G[f"z{i}"] for i in range(N + 1)])
        else:
            Z = C(Fraction(a.Z)) if a.Z else G["z0"]
            if not a.Z:
                eqs.append(("guard Z", G["z0"] * G["iZ"] - 1))
            z = Series(-d, [Z] + [G[f"z{i}"] for i in range(1, N + 1)])
    else:  # hF = 0, parabolic
        beta = C(1)
        hF = C(0)
        p = a.p
        ell = Series(p, [G["L"]] + [G[f"l{i}"] for i in range(1, N + 1)])
        x = Series(p, [G["X"]] + [G[f"x{i}"] for i in range(1, N + 1)])
        z = Series(a.zval, [G[f"z{i}"] for i in range(N + 1)])
        if a.XL == "X":
            eqs.append(("X != 0", G["X"] * G["iZ"] - 1))
        elif a.XL == "L":
            eqs.append(("L != 0", G["L"] * G["iZ"] - 1))
        elif a.XL == "XZ":   # corner r = 1/4: X != 0 and Z = X (X - L/4) != 0
            eqs.append(("X Z != 0", G["X"] * (G["L"] - 4 * G["X"]) * G["iZ"] - 1))
    sp = (t2 * beta - z) * C("1/2")

    def D(f):
        return ell * Series(f.val, [(f.val + i) * c for i, c in enumerate(f.c)]) * C(Fraction(-1, 2 * d))

    A = x + t2 * beta
    B = x - t2 * beta
    base = {"K0": kappa, "Kb0": kappa, "u0": t, "ub0": t, "g0": A * kappa, "gb0": B * kappa}
    half = C("1/2")
    q = (A - ell * half - sp) * half
    qb = (B - ell * half + sp) * half
    for j in range(8):
        base[f"Q{j}"], base[f"Qb{j}"] = q, qb
        q = D(q) + sp * q * C(2)
        qb = D(qb) - sp * qb * C(2)
    for c in CONSTS:
        base[c] = G[c]
    if a.randomize:   # sample check only: these constants set to fixed pseudo-random values
        import random
        rng = random.Random(a.seed)
        for c in a.randomize:
            base[c] = C(rng.randrange(1, 1000))
    if a.mode in ("bounded", "sqrt"):
        base["hF"] = C(1)
    else:
        base["hF"] = C(0)
    series = {"slope": D(x) - (x * x * C(-1) + z * t2 * beta + Series(0, [hF] + [C(0)] * N))}
    rows = load_rows()
    cache = {}
    for name in a.rows:
        t0 = time.time()
        series[name] = evaluate(rows[name], base, cache, conv=lambda f: C(f))
        print(f"row {name}: val {series[name].val} prec {series[name].prec} {time.time()-t0:.1f}s", flush=True)
    for name, s in series.items():
        for k in range(s.val, s.prec + 1):
            e = s.coeff(k)
            if e != 0:
                eqs.append((f"{name}[{k}]", e))
    return R, G, eqs


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=("bounded", "sqrt", "zero"))
    ap.add_argument("R", help="lim ell (bounded, sqrt); ignored for zero")
    ap.add_argument("N", type=int)
    ap.add_argument("--d", type=int, default=1, help="Puiseux denominator: s = t^(1/d)")
    ap.add_argument("--Z", help="sqrt mode: fix Z = lim t z")
    ap.add_argument("--p", type=int, default=1, help="zero mode: x, ell = O(s^p)")
    ap.add_argument("--zval", type=int, default=0, help="zero mode: z = O(s^zval)")
    ap.add_argument("--XL", choices=("X", "L", "XZ"), help="zero mode: guard X != 0, L != 0, or X Z != 0")
    ap.add_argument("--rows", nargs="+", default=ALLROWS)
    ap.add_argument("--prime", type=int, default=0)
    ap.add_argument("--modular", type=int, default=0)
    ap.add_argument("--timeout", type=int, default=600)
    ap.add_argument("--msolve")
    ap.add_argument("--show", action="store_true")
    ap.add_argument("--randomize", nargs="+", help="set these profile constants to random values (a sample, not a proof)")
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    t0 = time.time()
    R, G, eqs = build(a)
    print("equations", len(eqs), f"{time.time()-t0:.1f}s", flush=True)
    eqs, done = eliminate(R, G, eqs)
    print("eliminated", done, flush=True)
    print("remaining", len(eqs), sorted(len(e) for _, e in eqs), f"{time.time()-t0:.1f}s", flush=True)
    if a.show:
        for n, e in sorted(eqs, key=lambda p: len(p[1]))[:15]:
            print("  ", n, str(e)[:300])
    label = f"alt1 {a.mode} R={a.R} N={a.N} d={a.d} Z={a.Z} p={a.p} zval={a.zval}"
    if any(e.is_constant() for _, e in eqs):
        print(label, "CONSTANT nonzero equation after unit-pivot elimination:",
              [(n, str(e)) for n, e in eqs if e.is_constant()][:3])
    elif a.msolve:
        msolve_test(label, R, eqs, a.timeout, a.prime, a.msolve)
    else:
        unit_test(label, R, eqs, a.timeout, a.prime)
    print(f"total {time.time()-t0:.1f}s")
