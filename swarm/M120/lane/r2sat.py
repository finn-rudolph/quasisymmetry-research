"""M120: the r2-saturation chain of the weighted-homogeneous ideal I^h of the 29 stage-15 (ii-a) equations.

Ring: all 22 variables (k = kappa, b, g of weight 1; r_j, i_j, b_j, t_j1 of weight j), ordering wp with r2 LAST.
For a weighted-homogeneous ideal and this ordering, a Groebner basis element whose leading monomial is divisible by
r2 is itself divisible by r2 (reverse-lexicographic tie-break), so dividing such elements by r2 computes I : r2 degree
by degree.  Chain: for D = D0..DMAX: repeat { G = std(I) up to degree D; divide by r2 every element divisible by r2 }
until nothing changes.  Every element u added satisfies r2^m u in I^h for some m (exact when CHAR = 0).
Output: per degree the basis size and its low-degree elements; --dump FILE writes the final basis (degree <= D).

Usage: swarm/sw run M120 swarm/M120/lane/r2sat.py CHAR DMAX [--fix k=1,..] [--sub b=1/3*g] [--dump FILE] [--log F]
"""
import argparse
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hom  # noqa: E402
from qslib import singular  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("char", type=int)
ap.add_argument("dmax", type=int)
ap.add_argument("--fix", default="")
ap.add_argument("--sub", default="")
ap.add_argument("--log", default=None)
ap.add_argument("--dump", default=None)
ap.add_argument("--timeout", type=float, default=3300)
ap.add_argument("--mem", type=float, default=2.5)
ap.add_argument("--maxgroup", type=int, default=6)
ap.add_argument("--sat", default="r2")
ap.add_argument("--noredsb", action="store_true")
args = ap.parse_args()
names, w, polys = hom.homog29()
polys = [(d, f) for d, f in polys if d <= args.maxgroup]
P = args.char
fix = dict(s.split("=") for s in args.fix.split(",") if s)
sub = dict(s.split("=") for s in args.sub.split(",") if s)
gone = set(fix) | set(sub)
ring_names = [n for n in names if n not in gone and n != args.sat] + [args.sat]
wmap = dict(zip(names, w))
ring_w = [wmap[n] for n in ring_names]


def txt(f):
    out = []
    for m, c in f.items():
        c = Fraction(c)
        cs = str(c.numerator * pow(c.denominator, -1, P) % P) if P else \
            (f"({c.numerator}/{c.denominator})" if c.denominator != 1 else f"({c.numerator})")
        out.append(cs + "".join(f"*{n}^{e}" for n, e in zip(names, m) if e))
    return "+".join(out)


S = args.sat
script = [f"ring r = {P}, ({','.join(ring_names)}), wp({','.join(map(str, ring_w))});", "short=0;" + (" option(redSB);" if not args.noredsb else "")]
for n, v in list(fix.items()) + list(sub.items()):
    script.append(f"poly {n} = {v};")
script += ["ideal I = " + ",\n".join(txt(f) for _, f in polys) + ";", "I = simplify(I, 2);",
           r"""
int D, i, ch, rounds, nd, tot; poly f; ideal G; int t0 = rtimer; int fin = 0;
for (D = 2; D <= %d; D++) {
  rounds = 0;
  while (1) {
    degBound = D; G = std(I); degBound = 0;
    ch = 0;
    for (i = 1; i <= ncols(G); i++) {
      f = G[i];
      if (f != 0 && deg(f) <= D) {
        while ((f/%s)*%s == f && f != 0) { f = f/%s; ch = 1; tot++; print("DIV deg " + string(deg(f)) + " size " + string(size(f)) + " lead " + string(leadmonom(f))); }
        G[i] = f;
      }
    }
    I = simplify(G, 2);
    rounds++;
    if (!ch) { break; }
  }
  nd = 0; for (i = 1; i <= ncols(G); i++) { if (deg(G[i]) <= D) { nd++; } }
  print("DEG " + string(D) + " rounds " + string(rounds) + " elements<=D " + string(nd) + " divisions " + string(tot) + " time " + string(rtimer - t0) + " first " + string(leadmonom(G[1])));
  if (G[1] == 1) { fin = 1; break; }
}
print("FINAL unit=" + string(fin) + " D=" + string(D));
""" % (args.dmax, S, S, S)]
if args.dump:
    script.append('int j; for (j = 1; j <= ncols(G); j++) { if (deg(G[j]) <= %d) { print("GB " + string(G[j])); } }' % args.dmax)
run = singular.run("\n".join(script), timeout=args.timeout, max_rss_gb=args.mem, log_path=args.log)
print(run.summary())
gb = []
for line in run.output.splitlines():
    if line.startswith(("DEG", "FINAL")):
        print(line)
    elif line.startswith("GB "):
        gb.append(line[3:])
if args.dump and run.ok:
    Path(args.dump).write_text("\n".join([",".join(ring_names), ",".join(map(str, ring_w))] + gb) + "\n")
    print("basis written:", len(gb), "elements")
if not run.ok:
    print("NOT OK:", run.reason)
    sys.exit(3)
