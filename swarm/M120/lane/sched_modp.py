"""M120: saturation with a degree schedule, mod p (a CLAIM-level preview).

Phase 1: at degree bound D0 repeat [reduced truncated Groebner basis; divide every element by the powers of the --sat
variables dividing it] until nothing is divisible (the chain of exact_chain.py, at a LOW bound where the basis is
small and its coefficients are short).  The ideal J' = the 29 generators + everything found.
Phase 2: for D = D1..D2 the truncated basis of J' WITHOUT divisions; prints the monomials (after removing powers of
k, s) among its elements, and for each --targets monomial T the pairs (a, c) with k^a s^c T in J'_D.

Usage: swarm/sw run M120 swarm/M120/lane/sched_modp.py B1:B0 D0 D1 D2 [--sat k,s] [--targets "r2,r2*t2j1"] [--extra ..]
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hgb  # noqa: E402
from qslib import singular  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("which"); ap.add_argument("D0", type=int); ap.add_argument("D1", type=int); ap.add_argument("D2", type=int)
ap.add_argument("--sat", default="k,s"); ap.add_argument("--targets", default="r2")
ap.add_argument("--extra", default=""); ap.add_argument("--prime", type=int, default=2147483647)
ap.add_argument("--timeout", type=float, default=3300); ap.add_argument("--mem", type=float, default=2.5)
ap.add_argument("--maxrounds", type=int, default=50)
args = ap.parse_args()
sat = [v for v in args.sat.split(",") if v]
names, w, polys = hgb.ring_and_polys(args.which, last=tuple(reversed(sat)) if sat else ("r2", "k"))
P = args.prime
gens = [hgb.txt(f, names, P) for f in polys] + [e for e in args.extra.split(",") if e]
second = "s" if "s" in names else "g"
div = "\n".join(f"      while ((f/{v})*{v} == f) {{ f = f/{v}; nd++; }}" for v in sat)
script = [f"ring r = {P}, ({','.join(names)}), wp({','.join(map(str, w))}); short = 0; option(redSB);",
          "ideal I0 = " + ",\n".join(gens) + ";", "ideal I = I0; ideal T = " + args.targets + ";",
          r"""
int rd, i, j, a, c, nd, unit, D; poly f; poly m; ideal G; int t0 = rtimer; string str;
for (rd = 0; rd < %d; rd++) {
  degBound = %d; G = std(I); degBound = 0; G = simplify(G, 2);
  nd = 0; unit = 0;
  for (i = 1; i <= ncols(G); i++) { f = G[i];
    if (deg(f) <= %d) {
%s
      if (deg(f) == 0) { unit = 1; }
      G[i] = f; } }
  print("P1 round " + string(rd) + " basis " + string(ncols(G)) + " divisions " + string(nd) + " unit " + string(unit) + " time " + string(rtimer - t0));
  I = G;
  if (unit || nd == 0) { break; }
}
I = I + I0; I = simplify(I, 2);
for (i = 1; i <= ncols(I); i++) { if (deg(I[i]) <= %d) { print("GEN deg " + string(deg(I[i])) + " size " + string(size(I[i])) + " lead " + string(leadmonom(I[i]))); } }
for (D = %d; D <= %d; D++) {
  degBound = D; G = std(I); degBound = 0;
  print("P2 DEG " + string(D) + " size " + string(size(G)) + " time " + string(rtimer - t0));
  for (i = 1; i <= ncols(G); i++) { f = G[i]; a = 0; c = 0;
    if (deg(f) <= D) {
    while ((f/k)*k == f) { f = f/k; a++; }
    while ((f/%s)*%s == f) { f = f/%s; c++; }
    if (size(f) == 1) { print("  M deg " + string(deg(G[i])) + " k^" + string(a) + " s^" + string(c) + " * " + string(f)); } } }
  for (j = 1; j <= ncols(T); j++) { str = ""; for (a = 0; a <= D - deg(T[j]); a++) { c = D - deg(T[j]) - a;
    m = k^a * %s^c * T[j]; if (reduce(m, G) == 0) { str = str + " (" + string(a) + "," + string(c) + ")"; } }
    print("  TARGET " + string(T[j]) + " deg " + string(D) + " in:" + str); }
}
""" % (args.maxrounds, args.D0, args.D0, div, args.D0, args.D1, args.D2, second, second, second, second)]
run = singular.run("\n".join(script), timeout=args.timeout, max_rss_gb=args.mem)
print(f"{args.which} D0 = {args.D0} sat {sat} extra [{args.extra}] p = {P}: {run.summary()}")
nm = 0
for ln in run.output.splitlines():
    if ln.startswith(("P1", "P2", "  TARGET", "GEN")):
        print(ln[:300])
    elif ln.startswith("  M "):
        nm += 1
        if nm <= 40:
            print(ln[:200])
if not run.ok:
    print("NOT OK:", run.reason); sys.exit(3)
