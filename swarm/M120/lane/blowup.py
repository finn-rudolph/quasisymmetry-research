"""M120: the blow-up chart of the stage-15 (ii-a) system along the symmetric family S = {r = i = t = 0}.

Every one of the 29 selected equations f_j (a = 0) lies in the ideal of S: each monomial contains a deviation
(r_k, i_k, t_k1).  Chart "r2-hat = 1": put v = r2 * v' for every deviation v other than r2 and divide by r2:
    F_j(kappa, b, g, b_k; r2; v') = f_j(...; r2, r2 v') / r2     (a polynomial; weighted-homogeneous with weights
    kappa, b, g: 1; b_k: k; r2: 2; v': weight(v) - 2).
A zero of the f_j with r2 != 0 is the same as a zero of the F_j with r2 != 0 (v' = v / r2).  At r2 = 0 the F_j are
the linearisation of the system along S, applied to (1, v').
So: nr2 = 0 on every jet of the subsystem over (b, g)  <=>  r2 vanishes on V(F_1..F_29) over (b, g); and if 1 is in
the ideal of the F_j there is no jet with r2 != 0 and no kernel vector of the linearisation with r2-component != 0.

blow_polys(chart='r2') -> names, weights, polys ({exponents: Fraction}), in the variables k, b, g, b2..b5, r2 and
the primed deviations (same names).  Usage (msolve mod p, CLAIM level):
    swarm/sw run M120 swarm/M120/lane/blowup.py [--fix k=1,b=0] [--sub b=1/3*g] [--target r2|none] [--kummer]
"""
import argparse
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hom  # noqa: E402


def blow_polys(chart="r2"):
    names, w, polys = hom.homog29()
    dev = [i for i, n in enumerate(names) if n[0] in "rit"]
    ic = names.index(chart)
    wc = w[ic]
    out = []
    for d, f in polys:
        h = {}
        for m, c in f.items():
            tot = sum(m[i] for i in dev)
            if tot < 1:
                raise ValueError("an equation does not vanish on S")
            e = list(m)
            e[ic] = tot - 1          # chart variable: its own exponent plus those of the other deviations, minus one
            h[tuple(e)] = h.get(tuple(e), 0) + c
        out.append((d, {m: c for m, c in h.items() if c}))
    w2 = [x if (i not in dev or i == ic) else x - wc for i, x in enumerate(w)]
    return names, w2, out


if __name__ == "__main__":
    from qslib import msolve
    ap = argparse.ArgumentParser()
    ap.add_argument("--fix", default="")
    ap.add_argument("--sub", default="")
    ap.add_argument("--chart", default="r2")
    ap.add_argument("--target", default="none")
    ap.add_argument("--kummer", action="store_true")
    ap.add_argument("--guards", default="")
    ap.add_argument("--timeout", type=float, default=600)
    ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--primes", default="65521,65519")
    ap.add_argument("--mem", type=float, default=3.0)
    ap.add_argument("--mode", default="g2")
    ap.add_argument("--maxgroup", type=int, default=6)
    args = ap.parse_args()
    names0, w0, polys0 = blow_polys(args.chart)
    fix = {n: Fraction(v) for n, v in (s.split("=") for s in args.fix.split(",") if s)}
    sub = {}
    for s in args.sub.split(","):
        if s:
            n, v = s.split("=")
            c, other = v.split("*")
            sub[n] = (Fraction(c), other)
    gone = set(fix) | set(sub)
    names = [n for n in names0 if n not in gone]
    pos = {n: i for i, n in enumerate(names)}
    polys = []
    for d, f in polys0:
        if d > args.maxgroup:
            continue
        h = {}
        for m, c in f.items():
            e = [0] * len(names)
            for n, x in zip(names0, m):
                if not x:
                    continue
                if n in fix:
                    c = c * fix[n] ** x
                elif n in sub:
                    c = c * sub[n][0] ** x
                    e[pos[sub[n][1]]] += x
                else:
                    e[pos[n]] += x
            if c:
                h[tuple(e)] = h.get(tuple(e), 0) + c
        h = {m: c for m, c in h.items() if c}
        if h:
            polys.append(h)
    wmap = dict(zip(names0, w0))
    ww = [max(1, wmap[n]) for n in names] if args.kummer else [1] * len(names)
    polys = [{tuple(x * k for x, k in zip(m, ww)): c for m, c in f.items()} for f in polys]
    unit = lambda v: {tuple(ww[j] * int(j == pos[v]) for j in range(len(names))): 1}
    guards = [unit(v) for v in args.guards.split(",") if v]
    tag = "blow_" + args.chart + "_" + (args.fix + "_" + args.sub).replace("=", "").replace(",", "_").replace("*", "x").replace("/", "o") \
        + ("_K" if args.kummer else "") + ("_G" + args.guards.replace(",", "") if args.guards else "") + f"_M{args.maxgroup}"
    print(f"{len(polys)} polynomials, variables {names}, kummer {args.kummer}, guards {args.guards or 'none'}", flush=True)
    ok = True
    for t in args.target.split(","):
        for p in map(int, args.primes.split(",")):
            path = Path(__file__).resolve().parents[1] / "scratch/lane" / f"{tag}_{t}_p{p}.ms"
            info = msolve.write_input(path, polys, p, names, guards=guards, target=None if t == "none" else unit(t))
            run = msolve.run_msolve(path, timeout=args.timeout, mode=args.mode, threads=args.threads, max_rss_gb=args.mem)
            ans = run.answer
            if not ans.ok:
                verdict = f"NO ANSWER ({ans.reason})"; ok = False
            elif ans.is_unit:
                verdict = "UNIT"
            else:
                verdict = f"NOT UNIT ({len(ans.basis)} elements)"
            print(f"{tag} target {t} p {p}: {info.n_polys} polys, {len(info.variables)} vars; {verdict}; {run.summary()}",
                  flush=True)
    sys.exit(0 if ok else 3)
