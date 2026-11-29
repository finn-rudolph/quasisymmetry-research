"""M120: pure degrees of the monomial memberships on a line (mod p; a CLAIM-level probe).

Homogeneous line ideal I^h (variables k, s, unknowns; hgb.ring_and_polys), optional extra generators (--extra a,b,..:
monomials or polynomials in the ring's variables).  For D = D0..DMAX: G = truncated std up to degree D; for every
target monomial M (--targets) list the pairs (a, c) with a + c = D - deg M and k^a s^c M in <G>_D = (I^h + extra)_D.

Usage: swarm/sw run M120 swarm/M120/lane/pure_deg.py B1:B0 D0 DMAX --targets "r2*s*t2j1,r2^2" [--extra "t2j1,t3j1"]
       [--newvars z:1 --extra "z*r2-k^3"]   (a homogeneous Rabinowitsch variable)
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hgb  # noqa: E402
from qslib import singular  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("which"); ap.add_argument("D0", type=int); ap.add_argument("DMAX", type=int)
ap.add_argument("--targets", required=True); ap.add_argument("--extra", default="")
ap.add_argument("--prime", type=int, default=2147483647)
ap.add_argument("--newvars", default="", help="extra variables name:weight,.. (put first in the ordering)")
ap.add_argument("--timeout", type=float, default=3300); ap.add_argument("--mem", type=float, default=2.5)
args = ap.parse_args()
names, w, polys = hgb.ring_and_polys(args.which)
P = args.prime
gens = [hgb.txt(f, names, P) for f in polys] + [e for e in args.extra.split(",") if e]
for nv in [x for x in args.newvars.split(",") if x]:
    names = [nv.split(":")[0]] + names
    w = [int(nv.split(":")[1])] + w
targets = args.targets.split(",")
line = "s" in names
script = [f"ring r = {P}, ({','.join(names)}), wp({','.join(map(str, w))}); short = 0;",
          "ideal I = " + ",\n".join(gens) + ";",
          "ideal T = " + ",".join(targets) + ";",
          "int D, a, c, j, t0; ideal G; string str; poly m;"]
second = "s" if line else "g"
for D in range(args.D0, args.DMAX + 1):
    script += [f"D = {D}; degBound = D; t0 = rtimer; G = std(I); degBound = 0;",
               'print("DEG " + string(D) + " size " + string(size(G)) + " time " + string(rtimer - t0));',
               "for (j = 1; j <= ncols(T); j++) { str = \"\"; for (a = 0; a <= D - deg(T[j]); a++) { c = D - deg(T[j]) - a;"
               f" m = k^a * {second}^c * T[j]; if (reduce(m, G) == 0) {{ str = str + \" (\" + string(a) + \",\" + string(c) + \")\"; }} }}"
               ' print("  TARGET " + string(T[j]) + " deg " + string(D) + " in:" + str); }']
run = singular.run("\n".join(script), timeout=args.timeout, max_rss_gb=args.mem)
print(f"{args.which} extra [{args.extra}] p = {P}: {run.summary()}")
for ln in run.output.splitlines():
    if ln.startswith(("DEG", "  TARGET")):
        print(ln)
if not run.ok:
    print("NOT OK:", run.reason); sys.exit(3)
