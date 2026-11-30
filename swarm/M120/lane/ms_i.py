"""M120, part (i): msolve mod p on a line (a, b, g) = s (A, B1, B0) of a system with a = -2 s0 kept, at kappa = 1,
with the Kummer substitution v -> v^weight (the trick that made the (ii-a) lines trivial for F4) and the
Rabinowitsch target s: `[1]` means (mod p, CLAIM) that the equations have no zero with s != 0 on that line.

Usage: swarm/sw run M120 swarm/M120/lane/ms_i.py RAW A:B1:B0 [--primes 65521,65519] [--timeout S] [--threads N] [--mem GB]
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import maccert  # noqa: E402
from qslib import msolve  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("raw"); ap.add_argument("which")
ap.add_argument("--primes", default="65521,65519"); ap.add_argument("--timeout", type=float, default=600)
ap.add_argument("--threads", type=int, default=4); ap.add_argument("--mem", type=float, default=3.0)
ap.add_argument("--target", default="s")
args = ap.parse_args()
maccert.RAW = Path(args.raw)
names0, w0, odd, gens = maccert.line_generators(args.which)
keep = [i for i, n in enumerate(names0) if n != "k"]
names = [names0[i] for i in keep]
ww = [w0[i] for i in keep]
polys = []
for g in gens:
    h = {}
    for m, c in g.items():
        e = tuple(m[i] * ww[j] for j, i in enumerate(keep))
        h[e] = h.get(e, 0) + c
    polys.append({m: c for m, c in h.items() if c})
target = {tuple(ww[j] * int(n == args.target) for j, n in enumerate(names)): 1}
tag = Path(args.raw).stem + "_" + args.which.replace(":", "_").replace("-", "m")
for p in map(int, args.primes.split(",")):
    path = Path(__file__).resolve().parents[1] / "scratch/lane/i" / f"ms_{tag}_{args.target}_p{p}.ms"
    msolve.write_input(path, polys, p, names, guards=[], target=target)
    run = msolve.run_msolve(path, timeout=args.timeout, mode="g2", threads=args.threads, max_rss_gb=args.mem)
    ans = run.answer
    print(f"line {args.which}, system {Path(args.raw).name}, target {args.target}, p = {p}: "
          + (("UNIT" if ans.is_unit else f"NOT UNIT ({len(ans.basis)} elements)") if ans.ok else f"NO ANSWER ({ans.reason})")
          + f"; {run.summary()}", flush=True)
