"""M120: the r2-slice family, bigraded, mod p (a CLAIM-level probe).

Ring R[C, e] (R = the homogeneous line or universal ring), ideal I^h + (e r2 - C k^2): the family of slices
r2 = c k^2, c = C/e.  Bigrading: (weighted degree d; degree n in C, e).  Singular weights: SCALE * w for the
variables of R, 1 for C and e, so the total degree is SCALE * d + n.
For d = D and n = 0..N: is  C^a e^(n-a) k^i s^(D-i)  in the ideal?  Printed: for each (n, a) the list of i.
If C^a e^b k^i s^j lies in the ideal then, at e = 1, C = c:  c^a k^i s^j is in I^h + (r2 - c k^2) identically in c,
with cofactors of c-degree <= n.

Usage: swarm/sw run M120 swarm/M120/lane/slice_probe.py B1:B0 D N [--scale 6] [--prime P]
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hgb  # noqa: E402
from qslib import singular  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("which"); ap.add_argument("D", type=int); ap.add_argument("N", type=int)
ap.add_argument("--scale", type=int, default=6); ap.add_argument("--prime", type=int, default=2147483647)
ap.add_argument("--timeout", type=float, default=3300); ap.add_argument("--mem", type=float, default=2.5)
ap.add_argument("--extra", default="")
args = ap.parse_args()
names, w, polys = hgb.ring_and_polys(args.which, last=("r2", "s", "k"))
P, S = args.prime, args.scale
assert args.N < S
gens = [hgb.txt(f, names, P) for f in polys] + ["e*r2-C*k^2"] + [x for x in args.extra.split(",") if x]
names2 = names[:-2] + ["C", "e"] + names[-2:]
w2 = [S * x for x in w[:-2]] + [1, 1] + [S * x for x in w[-2:]]
second = "s" if "s" in names else "g"
script = [f"ring r = {P}, ({','.join(names2)}), wp({','.join(map(str, w2))}); short = 0;",
          "ideal I = " + ",\n".join(gens) + ";",
          "int n, a, i, t0; ideal G; string str; poly m;"]
for n in range(args.N + 1):
    Dp = S * args.D + n
    script += [f"n = {n}; degBound = {Dp}; t0 = rtimer; G = std(I); degBound = 0;",
               f'print("N " + string(n) + " total degree {Dp} size " + string(size(G)) + " time " + string(rtimer - t0));',
               f"for (a = 0; a <= n; a++) {{ str = \"\"; for (i = 0; i <= {args.D}; i++) {{ m = C^a * e^(n-a) * k^i * {second}^({args.D}-i);"
               " if (reduce(m, G) == 0) { str = str + \" \" + string(i); } }"
               ' if (str != "") { print("  IN C^" + string(a) + " e^" + string(n-a) + " k^i s^(D-i), i =" + str); } }']
run = singular.run("\n".join(script), timeout=args.timeout, max_rss_gb=args.mem)
print(f"{args.which} D = {args.D} N <= {args.N} scale {S} p = {P}: {run.summary()}")
for ln in run.output.splitlines():
    if ln.startswith(("N ", "  IN")):
        print(ln[:300])
if not run.ok:
    print("NOT OK:", run.reason); sys.exit(3)
