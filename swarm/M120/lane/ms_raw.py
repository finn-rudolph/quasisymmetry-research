"""M120: msolve mod p on the homogenised 29 equations (hom.homog29) with any of k, b, g fixed, substituted or free.

`[1]` with the Rabinowitsch target r2 means (mod p, a CLAIM): r2 vanishes at every zero of the 29 polynomials over
every point of the parameter set left free (no guard at all unless --guards names variables).
--kummer: every unknown of weight w is written v^w (weighted order; the answer `[1]` is unchanged, qslib/README.md).

Usage: swarm/sw run M120 swarm/M120/lane/ms_raw.py [--fix k=1,b=0] [--sub b=2*g] [--kummer] [--guards g,k]
                                                   [--target r2] [--timeout S] [--threads N] [--primes 65521,65519]
"""
import argparse
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hom  # noqa: E402
from qslib import msolve  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--fix", default="")
ap.add_argument("--sub", default="", help="b=C*g: b is replaced by C times g")
ap.add_argument("--kummer", action="store_true")
ap.add_argument("--guards", default="")
ap.add_argument("--gw", type=int, default=1)
ap.add_argument("--target", default="r2")
ap.add_argument("--timeout", type=float, default=600)
ap.add_argument("--threads", type=int, default=8)
ap.add_argument("--primes", default="65521,65519")
ap.add_argument("--mem", type=float, default=5.0)
ap.add_argument("--tag", default=None)
ap.add_argument("--maxgroup", type=int, default=6)
args = ap.parse_args()

names0, w0, polys0 = hom.homog29()
fix = {n: Fraction(v) for n, v in (s.split("=") for s in args.fix.split(",") if s)}
sub = {}
for s in args.sub.split(","):
    if s:
        n, v = s.split("=")
        c, other = v.split("*")
        sub[n] = (Fraction(c), other)
gone = set(fix) | set(sub)
names = [n for n in names0 if n not in gone]
wmap = dict(zip(names0, w0))
pos = {n: i for i, n in enumerate(names)}
polys = []
for d, f in [x for x in polys0 if x[0] <= args.maxgroup]:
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
if args.kummer:
    ww = [wmap[n] for n in names]
    polys = [{tuple(x * k for x, k in zip(m, ww)): c for m, c in f.items()} for f in polys]
else:
    ww = [1] * len(names)


def unit(v, power=1):
    return {tuple(power * ww[j] * int(j == pos[v]) for j in range(len(names))): 1}


guards = [unit(v) for v in args.guards.split(",") if v]
tag = args.tag or (f"rawM{args.maxgroup}_" + (args.fix + "_" + args.sub).replace("=", "").replace(",", "_").replace("*", "x").replace("/", "o")
                   + ("_K" if args.kummer else "") + ("_G" + args.guards.replace(",", "") if args.guards else ""))
print(f"{len(polys)} polynomials, variables {names}, kummer {args.kummer}, guards {args.guards or 'none'}", flush=True)
ok = True
for t in args.target.split(","):
    for p in map(int, args.primes.split(",")):
        path = Path(__file__).resolve().parents[1] / "scratch/lane" / f"{tag}_{t}_p{p}.ms"
        info = msolve.write_input(path, polys, p, names, guards=guards, target=unit(t), guard_weight=args.gw) \
            if args.gw != 1 else msolve.write_input(path, polys, p, names, guards=guards, target=unit(t))
        run = msolve.run_msolve(path, timeout=args.timeout, mode="g2", threads=args.threads, max_rss_gb=args.mem)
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
