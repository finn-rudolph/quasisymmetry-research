"""Referee's independent test of finite-arclength poles of k = K Kb (X75 alternatives 2 and 3), twisted Bishop gauge.

Ansatz at sigma = s - s0 = 0 (Laurent in sigma, which the lane proves for these places):
    K = s^(z0) s^-1 (1 + K1 s + ...),   Kb = s^(-z0) s^-1 (T + Kb1 s + ...),
    Q = s^(2 z0) s^-1 (q0 + Q1 s + ...), Qb = s^(-2 z0) s^-1 (qb0 + Qb1 s + ...),
so k ~ T/s^2 and i tau ~ z0/s (z0 = 0: bounded torsion). g = DK + 2 Kb Q, gb = DKb + 2 K Qb (level 2), with the
twisted derivative D(s^(a z0) f) = s^(a z0) (f' + a z0 f/s). All rows are gauge covariant, so the power of s^(z0)
factors out of each row. Equations: every coefficient through relative order N of the level-2 g equations, C3, the
five level-4 rows and the seven level-5 rows; all 13 profile constants unknown.

  alt 2:  x = (g/K + gb/Kb)/2 bounded: [s^-1] x = 0, T = -4, z0 = 0, x0 = [s^0] x in {0, 1} (dilation).
  alt 3:  [s^-1] x = 1 (Dx/x^2 -> -1), T, z0, q0, qb0 unknown (guards T, w0 != 0).

Singular decides the unit ideal (char 0, or char p with --prime).

    swarm/sw run X75 swarm/X75/review/pole_bishop.py alt3 N [--prime p] [--fix ...]
"""
import argparse
import sys
import time
from pathlib import Path

from fractions import Fraction

from flint import fmpq, fmpq_mpoly_ctx, nmod_mpoly_ctx

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bishop_series import CONSTS, Series, evaluate, load_rows  # noqa: E402
from qslib import singular  # noqa: E402

ALLROWS = ["C3", "L4_W11", "L4_H03", "L4_H12", "L4_H21", "L4_H30",
           "L5_W12", "L5_W21", "L5_H04", "L5_H13", "L5_H22", "L5_H31", "L5_H40"]


def inv_series(s, lead_inv):
    """1/s given a ring element lead_inv with lead_inv * s.c[0] = 1 on the ideal."""
    n = len(s.c)
    out = [lead_inv]
    for k in range(1, n):
        acc = 0
        for i in range(1, k + 1):
            acc = acc + s.c[i] * out[k - i]
        out.append(-acc * lead_inv)
    return Series(-s.val, out)


def twist_d(f, a, z0):
    """Twisted derivative of the untwisted part f of s^(a z0) f."""
    d = f.deriv()
    if a == 0:
        return d
    return d + Series(f.val - 1, [c * (a * z0) for c in f.c])


def build(N, case, rownames, x0chart=None, Tval=None, spin=False, modular=0, z0root=None):
    unk = [f"{b}{n}" for b in ("K", "Kb", "Q", "Qb") for n in range(1, N + 1)]
    lead = ["T", "iT", "z0", "q0", "qb0"]
    names = CONSTS + lead + unk + ["iw"]
    if modular:
        R = nmod_mpoly_ctx.get(tuple(names), modulus=modular)

        def C(x):
            x = Fraction(str(x))
            return R.constant(x.numerator * pow(x.denominator, -1, modular) % modular)
    else:
        R = fmpq_mpoly_ctx.get(tuple(names))

        def C(x):
            x = Fraction(str(x))
            return R.constant(fmpq(x.numerator, x.denominator))
    G = dict(zip(names, R.gens()))

    def ser(b, l0):
        return Series(-1, [l0] + [G[f"{b}{n}"] for n in range(1, N + 1)])

    eqs = []
    if case == "alt2":
        T, iT, z0 = C(-4), C("-1/4"), C(0)
        q0, qb0 = C("-1/8"), C(-2)   # forced by g, gb = O(1/s) (arclength.md)
    elif Tval is not None:
        # alt 3 at one of X73's residues: T fixed; z0 = 0, or z0^2 = S = (64 - 29 T)/16 (spinning residue)
        T, iT = C(Tval), C(1 / Tval)
        if spin and z0root is not None:      # modular run: z0 is a square root of S in F_p
            assert modular and C(z0root) ** 2 == C((64 - 29 * Tval) / 16), "z0root is not a square root of S"
            z0 = C(z0root)
        else:
            z0 = G["z0"] if spin else C(0)
            if spin:
                eqs.append(("spin", G["z0"] ** 2 - C((64 - 29 * Tval) / 16)))
        # a = g/K and b = gb/Kb both ~ 1/s (x ~ 1/s, a - b = 2 beta/k = O(s^2)): fixes q0, qb0
        q0 = (C(2) - z0) * C(1 / (2 * Tval))
        qb0 = (C(2) + z0) * C(Tval / 2)
    else:
        # alt 3 with T free (and z0 free with --spin, else z0 = 0); a, b ~ 1/s fix q0, qb0 as above
        T, iT = G["T"], G["iT"]
        z0 = G["z0"] if spin else C(0)
        q0, qb0 = (C(2) - z0) * iT * C("1/2"), (C(2) + z0) * T * C("1/2")
        eqs.append(("guard T", T * iT - 1))
    K, Kb = ser("K", C(1)), ser("Kb", T)
    Q, Qb = ser("Q", q0), ser("Qb", qb0)
    g = twist_d(K, 1, z0) + Kb * Q * C(2)
    gb = twist_d(Kb, -1, z0) + K * Qb * C(2)
    while g.c[0] == 0 and gb.c[0] == 0:   # alt 2: g, gb = O(1/s); keep the true valuation (precision bookkeeping)
        g, gb = Series(g.val + 1, g.c[1:]), Series(gb.val + 1, gb.c[1:])
    u, ub = inv_series(K, C(1)), inv_series(Kb, iT)
    base = {"K0": K, "Kb0": Kb, "g0": g, "gb0": gb, "u0": u, "ub0": ub}
    q, qb = Q, Qb
    for j in range(8):
        base[f"Q{j}"], base[f"Qb{j}"] = q, qb
        q, qb = twist_d(q, 2, z0), twist_d(qb, -2, z0)
    for c in CONSTS:
        base[c] = G[c]
    hF = G["hF"]
    series = {"E1": twist_d(g, 1, z0) - K * hF + gb * Q * C(2),
              "E2": twist_d(gb, -1, z0) - Kb * hF + g * Qb * C(2)}
    rows = load_rows()
    cache = {}
    for name in rownames:
        t0 = time.time()
        series[name] = evaluate(rows[name], base, cache, conv=lambda f: C(f))
        print(f"row {name}: val {series[name].val} prec {series[name].prec} {time.time()-t0:.1f}s", flush=True)
    for name, s in series.items():
        for k in range(s.val, s.prec + 1):
            e = s.coeff(k)
            if e != 0:
                eqs.append((f"{name}[{k}]", e))
    x = (g * u + gb * ub) * C("1/2")
    w = K * gb - Kb * g
    w0 = w.coeff(0) if w.prec >= 0 else None   # too short: no guard (fewer necessary conditions)
    if case == "alt2":
        if x.val == -1:
            eqs.append(("x[-1]", x.coeff(-1)))
        x0 = x.coeff(0)
        eqs.append(("chart", x0 - 1 if x0chart == 1 else x0))
        if w0 is not None:
            eqs.append(("guard w", G["iw"] * w0 - 1) if x0chart == 1 else ("w normalized", w0 - 1))
    else:
        assert x.val == -1
        eqs.append(("x[-1]", x.coeff(-1) - 1))
        if w0 is not None:
            eqs.append(("guard w", G["iw"] * w0 - 1))
    return R, G, eqs


def eliminate(R, G, eqs, protect=()):
    """Repeatedly substitute v = -rest/c for an equation c*v + rest, c a nonzero rational, rest free of v."""
    eqs = [(n, e) for n, e in eqs if e != 0]
    names = list(R.names())
    done = []
    while True:
        best = None
        for idx, (n, e) in enumerate(eqs):
            degs = e.degrees()
            for i, v in enumerate(names):
                if v in protect or degs[i] != 1:
                    continue
                rest = e.subs({v: 0})
                q, r = divmod(e - rest, G[v])
                if r != 0 or not q.is_constant():
                    continue
                if best is None or len(rest) < best[0]:
                    best = (len(rest), idx, v, q, rest)
        if best is None:
            break
        _, idx, v, c, rest = best
        n = eqs[idx][0]
        val = -rest / c.leading_coefficient()
        done.append((v, n))
        vi = names.index(v)
        new = []
        for m, e in eqs:
            if m == n:
                continue
            if e.degrees()[vi]:
                e = e.compose(*[val if x == v else G[x] for x in names])
            if e != 0:
                new.append((m, e))
        eqs = new
    return eqs, done


def unit_test(label, R, eqs, timeout, prime=0):
    used = sorted({R.names()[i] for _, e in eqs for i, d in enumerate(e.degrees()) if d})
    polys = [singular.poly(e, list(R.names())) for _, e in eqs]
    script = singular.ring(prime, used) + "\nideal I = " + ",\n".join(polys) + ";\n"
    script += "option(redSB); ideal G = std(I); int isunit = (size(G)==1 && G[1]==1);\n"
    script += singular.emit("unit", "isunit")
    script += singular.emit("gbsize", "size(G)")
    script += singular.emit("dim", "dim(G)")
    if prime == 0:
        script += "if (isunit) { ideal target=1; matrix A=lift(I,target); matrix product=matrix(I)*A; " \
                  "int verified = (product[1,1]==1); } else { int verified = 0; }\n"
        script += singular.emit("verified", "verified")
    res = singular.run(script, timeout=timeout)
    print(label, "char", prime, "variables", len(used), used, "equations", len(eqs), res.summary(),
          res.values if res.ok else res.error_lines, flush=True)
    return res


def msolve_test(label, R, eqs, timeout, prime, path, threads=3):
    from qslib import msolve
    used = sorted({R.names()[i] for _, e in eqs for i, d in enumerate(e.degrees()) if d})
    info = msolve.write_input(path, [e for _, e in eqs], prime, variables=list(R.names()))
    run = msolve.run_msolve(info.path, timeout=timeout, mode="g2", threads=threads)
    ans = run.answer
    verdict = ("NO ANSWER: " + str(ans.reason)) if not ans.ok else ("UNIT" if ans.is_unit else
                                                                    f"not unit, vdim {ans.vdim()}")
    print(label, "msolve char", prime, "variables", len(used), "equations", len(eqs), verdict, run.summary(), flush=True)
    return run


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("case", choices=("alt2", "alt3"))
    ap.add_argument("N", type=int)
    ap.add_argument("--chart", type=int, choices=(0, 1), default=1)
    ap.add_argument("--rows", nargs="+", default=ALLROWS)
    ap.add_argument("--prime", type=int, default=0)
    ap.add_argument("--timeout", type=int, default=600)
    ap.add_argument("--msolve", help="write the reduced system to this .ms path and run msolve mod --prime")
    ap.add_argument("--show", action="store_true", help="print the remaining equations")
    ap.add_argument("--T", help="alt 3: fix k/x^2 -> T (a rational)")
    ap.add_argument("--spin", action="store_true", help="alt 3: z0^2 = (64 - 29 T)/16 instead of z0 = 0")
    ap.add_argument("--modular", type=int, default=0, help="build the series over F_p (then --prime must agree)")
    ap.add_argument("--z0root", type=int, help="with --modular: this square root of S in F_p for z0")
    a = ap.parse_args()
    t0 = time.time()
    Tval = fmpq(*map(int, a.T.split("/"))) if a.T and "/" in a.T else (fmpq(int(a.T)) if a.T else None)
    R, G, eqs = build(a.N, a.case, a.rows, a.chart, Tval, a.spin, a.modular, a.z0root)
    print("equations", len(eqs), f"{time.time()-t0:.1f}s", flush=True)
    eqs, done = eliminate(R, G, eqs)
    print("eliminated", done, flush=True)
    print("remaining", len(eqs), sorted(len(e) for _, e in eqs), f"{time.time()-t0:.1f}s", flush=True)
    if a.show:
        for n, e in sorted(eqs, key=lambda p: len(p[1]))[:12]:
            print("  ", n, str(e)[:400])
    label = f"{a.case} N={a.N} chart={a.chart} T={a.T} spin={a.spin}"
    if a.msolve:
        msolve_test(label, R, eqs, a.timeout, a.prime, a.msolve)
    else:
        unit_test(label, R, eqs, a.timeout, a.prime)
    print(f"total {time.time()-t0:.1f}s")
