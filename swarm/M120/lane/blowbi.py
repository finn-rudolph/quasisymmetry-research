"""M120: the blow-up of the stage-15 (ii-a) system along S = {r = i = t = 0}, bihomogeneous form, on a line.

Line (b, g) = s (B1, B0) (or "univ": b and g kept).  Every monomial of each of the 29 polynomials f_j contains a
deviation (r_k, i_k, t_k1).  Chart variable c (default r2):  dev_c = tau, dev_i = tau V_i / h  (i != c).  With
N_j = the largest deviation degree in f_j,
    F_j(k, s, b_k; tau, h, V) = h^(N_j - 1) f_j(dev) / tau = sum_n tau^(n-1) h^(N_j-n) f_j^(n)(h, V),
f_j^(n) = the part of f_j of deviation degree n with dev_c -> h, dev_i -> V_i.  F_j is homogeneous for the weights
k, s: 1; b_k: k; tau: w_c; h: w_c + mu; V_i: w_i + mu   (any integer mu >= 1 - min w_i; default mu = -1).
At h = 1 these are the chart equations: a zero of the f_j with dev_c != 0 is a zero of the F_j(h = 1) with tau != 0.
So if k^a s^c h^e lies in the ideal of the F_j, no zero of the f_j with k s != 0 has dev_c != 0.

bi_polys(which, chart, mu) -> names, weights, polys.  The variable tau keeps the name of the chart variable; h is
called "h".  Usage (mod p probe): swarm/sw run M120 swarm/M120/lane/blowbi.py B1:B0 D0 DMAX [--chart r2] [--mu -1]
"""
import argparse
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hgb  # noqa: E402


def bi_polys(which="0:1", chart="r2", mu=-1):
    names, w, polys = hgb.ring_and_polys(which, last=())
    dev = [i for i, n in enumerate(names) if n[0] in "rit"]
    ic = names.index(chart)
    out = []
    for f in polys:
        N = max(sum(m[i] for i in dev) for m in f)
        if min(sum(m[i] for i in dev) for m in f) < 1:
            raise ValueError("an equation does not vanish on S")
        h = {}
        for m, c in f.items():
            n = sum(m[i] for i in dev)
            e = list(m)
            eh = e[ic] + (N - n)              # dev_c -> h, and the homogenising power of h
            e[ic] = n - 1                     # tau^(n-1)
            key = tuple(e) + (eh,)
            h[key] = h.get(key, 0) + c
        out.append({m: c for m, c in h.items() if c})
    w2 = [(x + mu if (i in dev and i != ic) else x) for i, x in enumerate(w)] + [w[ic] + mu]
    return names + ["h"], w2, out


if __name__ == "__main__":
    from qslib import singular
    ap = argparse.ArgumentParser()
    ap.add_argument("which"); ap.add_argument("D0", type=int); ap.add_argument("DMAX", type=int)
    ap.add_argument("--chart", default="r2"); ap.add_argument("--mu", type=int, default=-1)
    ap.add_argument("--prime", type=int, default=2147483647); ap.add_argument("--extra", default="")
    ap.add_argument("--timeout", type=float, default=3300); ap.add_argument("--mem", type=float, default=2.5)
    args = ap.parse_args()
    names, w, polys = bi_polys(args.which, args.chart, args.mu)
    P = args.prime
    # ordering: the unit candidates last (h, s, k)
    second = "s" if "s" in names else "g"
    order = [n for n in names if n not in ("h", second, "k")] + ["h", second, "k"]
    perm = [names.index(n) for n in order]
    polys = [{tuple(m[i] for i in perm): c for m, c in f.items()} for f in polys]
    w = [w[i] for i in perm]
    names = order
    for f in polys:
        assert len({sum(a * b for a, b in zip(w, m)) for m in f}) == 1, "not homogeneous"
    degs = sorted(sum(a * b for a, b in zip(w, next(iter(f)))) for f in polys)
    print("variables", names, "weights", w, "degrees", degs, flush=True)
    gens = [hgb.txt(f, names, P) for f in polys] + [e for e in args.extra.split(",") if e]
    script = [f"ring r = {P}, ({','.join(names)}), wp({','.join(map(str, w))}); short = 0; option(redSB);",
              "ideal I = " + ",\n".join(gens) + ";",
              "int D, a, c, e, i, t0, nm; ideal G; string str; poly f;"]
    for D in range(args.D0, args.DMAX + 1):
        script += [f"D = {D}; degBound = D; t0 = rtimer; G = std(I); degBound = 0; nm = 0;",
                   "for (i = 1; i <= ncols(G); i++) { f = G[i]; if (deg(f) <= D) { a = 0; c = 0; e = 0;",
                   "  while ((f/k)*k == f) { f = f/k; a++; }",
                   f"  while ((f/{second})*{second} == f) {{ f = f/{second}; c++; }}",
                   "  while ((f/h)*h == f) { f = f/h; e++; }",
                   '  if (size(f) == 1) { nm++; if (nm <= 12) { print("  M deg " + string(deg(G[i])) + " k^" + string(a) + " s^" + string(c) + " h^" + string(e) + " * " + string(f)); } } } }',
                   'print("DEG " + string(D) + " size " + string(size(G)) + " monomials " + string(nm) + " time " + string(rtimer - t0));']
    run = singular.run("\n".join(script), timeout=args.timeout, max_rss_gb=args.mem)
    print(f"{args.which} chart {args.chart} mu {args.mu} p = {P}: {run.summary()}")
    for ln in run.output.splitlines():
        if ln.startswith(("DEG", "  M ")):
            print(ln[:300])
    if not run.ok:
        print("NOT OK:", run.reason); sys.exit(3)
