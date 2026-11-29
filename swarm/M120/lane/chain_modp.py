"""M120: the saturation chain of lane/exact_chain.py run mod one prime only (no lift, no verification): a CLAIM-level
preview of how many rounds the exact chain needs at degree bound D, and whether it reaches 1.

Rounds: G = reduced Groebner basis up to degree D (Singular, mod p); every element is divided by the powers of the
--sat variables dividing it; repeat until 1 appears or nothing is divisible.

Usage: swarm/sw run M120 swarm/M120/lane/chain_modp.py {B1:B0|univ} D [--sat k,r2] [--prime P] [--log FILE]
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hgb  # noqa: E402
from qslib import singular  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("which"); ap.add_argument("D", type=int)
ap.add_argument("--sat", default="k,r2"); ap.add_argument("--prime", type=int, default=2147483647)
ap.add_argument("--log", default=None); ap.add_argument("--timeout", type=float, default=3300)
ap.add_argument("--mem", type=float, default=2.5); ap.add_argument("--rounds", type=int, default=200)
args = ap.parse_args()
sat = args.sat.split(",")
names, w, polys = hgb.ring_and_polys(args.which, last=tuple(reversed(sat)))
P = args.prime
div = "\n".join(f"      while ((f/{v})*{v} == f) {{ f = f/{v}; nd++; }}" for v in sat)
script = [f"ring r = {P}, ({','.join(names)}), wp({','.join(map(str, w))}); short = 0; option(redSB);",
          "ideal I = " + ",\n".join(hgb.txt(f, names, P) for f in polys) + ";",
          r"""
int rd, i, nd, unit, lowd; poly f; ideal G; int t0 = rtimer;
for (rd = 0; rd < %d; rd++) {
  degBound = %d; G = std(I); degBound = 0; G = simplify(G, 1);
  nd = 0; unit = 0; lowd = 1000;
  for (i = 1; i <= ncols(G); i++) {
    f = G[i];
    if (f != 0) {
%s
      if (deg(f) == 0) { unit = 1; }
      if (deg(f) < lowd) { lowd = deg(f); }
      G[i] = f;
    }
  }
  print("ROUND " + string(rd) + " basis " + string(ncols(G)) + " divisions " + string(nd) + " lowest degree " + string(lowd) + " unit " + string(unit) + " time " + string(rtimer - t0));
  I = G;
  if (unit || nd == 0) { break; }
}
print("FINAL unit=" + string(unit) + " rounds=" + string(rd + 1));
""" % (args.rounds, args.D, div)]
run = singular.run("\n".join(script), timeout=args.timeout, max_rss_gb=args.mem, log_path=args.log)
print(f"{args.which} D = {args.D} sat {sat} p = {P}: {run.summary()}")
for line in run.output.splitlines():
    if line.startswith(("ROUND", "FINAL")):
        print(line)
if not run.ok:
    print("NOT OK:", run.reason); sys.exit(3)
