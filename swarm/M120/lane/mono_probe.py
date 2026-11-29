"""M120: which monomials lie in (I^h + extra)_{<= D} on a line (mod p; CLAIM-level probe)?

Reduced truncated Groebner basis (Singular, degree bound D) of the homogeneous line ideal plus --extra generators;
prints its monomial elements (after removing the powers of k and s) and, with --all, the smallest other elements.

Usage: swarm/sw run M120 swarm/M120/lane/mono_probe.py B1:B0 D --extra "t2j1,t3j1" [--prime P]
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hgb  # noqa: E402
from qslib import singular  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("which"); ap.add_argument("D", type=int)
ap.add_argument("--extra", default=""); ap.add_argument("--prime", type=int, default=2147483647)
ap.add_argument("--timeout", type=float, default=3300); ap.add_argument("--mem", type=float, default=2.5)
ap.add_argument("--maxsize", type=int, default=1)
args = ap.parse_args()
names, w, polys = hgb.ring_and_polys(args.which, last=("r2", "s", "k"))
P = args.prime
gens = [hgb.txt(f, names, P) for f in polys] + [e for e in args.extra.split(",") if e]
script = [f"ring r = {P}, ({','.join(names)}), wp({','.join(map(str, w))}); short = 0; option(redSB);",
          "ideal I = " + ",\n".join(gens) + ";",
          f"int t0 = rtimer; degBound = {args.D}; ideal G = std(I); degBound = 0; int i; poly f; int a; int c;",
          'print("SIZE " + string(size(G)) + " time " + string(rtimer - t0));',
          "for (i = 1; i <= ncols(G); i++) { f = G[i]; a = 0; c = 0;",
          "  while ((f/k)*k == f) { f = f/k; a++; }",
          "  while ((f/s)*s == f) { f = f/s; c++; }",
          f"  if (size(f) <= {args.maxsize}) {{ print(\"M deg \" + string(deg(G[i])) + \" k^\" + string(a) + \" s^\" + string(c) + \" * \" + string(f)); }} }}"]
run = singular.run("\n".join(script), timeout=args.timeout, max_rss_gb=args.mem)
print(f"{args.which} D = {args.D} extra [{args.extra}] p = {P}: {run.summary()}")
for ln in run.output.splitlines():
    if ln.startswith(("SIZE", "M ")):
        print(ln[:400])
if not run.ok:
    print("NOT OK:", run.reason); sys.exit(3)
