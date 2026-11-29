"""M120: graded saturating std (Singular) of the 29 stage-15 (ii-a) equations, weighted-homogeneous.

Variables: k (kappa), g, b (unless --beta fixes b = beta*g) of weight 1; r_j, i_j, b_j, t_j1 of weight j.  For
D = 4, 5, ...: G = std(I) with degBound = D; every element divisible by k or g is divided by it (k, g are non-zero on
the jets that matter: guards), until nothing changes; stop when all targets reduce to 0.  A run that reaches the
targets shows: on every zero of the 29 polynomials with k g != 0, the targets vanish.  Over Q (char 0) Singular's std is
exact; mod p it is a CLAIM.

Usage: swarm/sw run M120 swarm/M120/lane/satstd.py CHAR DMAX [--beta B] [--log FILE] [--targets r2,t2j1]
"""
import argparse
import sys
import time
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hom  # noqa: E402
from qslib import singular  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("char", type=int)
ap.add_argument("dmax", type=int)
ap.add_argument("--beta", default=None)
ap.add_argument("--log", default=None)
ap.add_argument("--targets", default="r2,t2j1")
ap.add_argument("--timeout", type=float, default=3300)
ap.add_argument("--mem", type=float, default=2.5)
ap.add_argument("--dump", default=None, help="file for the final basis elements of degree <= dump-deg")
args = ap.parse_args()

names, w, polys = hom.homog29()
P = args.char
if args.beta is not None:
    beta = Fraction(args.beta)
    ib, ig = names.index("b"), names.index("g")
    new = []
    for d, h in polys:
        f = {}
        for m, c in h.items():
            e = list(m); eb = e[ib]; e[ig] += eb; del e[ib]
            f[tuple(e)] = f.get(tuple(e), 0) + c * beta ** eb
        new.append((d, {m: c for m, c in f.items() if c}))
    polys = new
    w = [x for n, x in zip(names, w) if n != "b"]
    names = [n for n in names if n != "b"]


def txt(f):
    out = []
    for m, c in f.items():
        c = Fraction(c)
        if P:
            cs = str(c.numerator * pow(c.denominator, -1, P) % P)
        else:
            cs = f"({c.numerator}/{c.denominator})" if c.denominator != 1 else f"({c.numerator})"
        out.append(cs + "".join(f"*{n}^{e}" for n, e in zip(names, m) if e))
    return "+".join(out)


targets = args.targets.split(",")
script = [f"ring r = {P}, ({','.join(names)}), wp({','.join(map(str, w))});", "short=0; option(redSB);",
          "ideal I = " + ",\n".join(txt(f) for _, f in polys) + ";",
          f"ideal T = {','.join(targets)};",
          r"""
int D, i, ch, rounds, done, nd; poly f; ideal G; int t0 = rtimer;
for (D = 4; D <= %d; D++) {
  rounds = 0;
  while (1) {
    degBound = D; G = std(I); degBound = 0;
    ch = 0; nd = 0;
    for (i = 1; i <= ncols(G); i++) {
      f = G[i];
      if (f != 0) {
        while ((f/k)*k == f) { f = f/k; ch = 1; nd++; }
        while ((f/g)*g == f) { f = f/g; ch = 1; nd++; }
        G[i] = f;
      }
    }
    I = simplify(G, 2);
    rounds++;
    if (!ch) { break; }
  }
  done = 1;
  for (i = 1; i <= ncols(T); i++) { if (reduce(T[i], G) != 0) { done = 0; } }
  print("DEG " + string(D) + " rounds " + string(rounds) + " size " + string(ncols(G)) + " time " + string(rtimer - t0)
        + " lowdeg " + string(deg(G[1])) + " targets " + string(done));
  if (done) { break; }
}
print("FINAL done=" + string(done) + " D=" + string(D));
""" % args.dmax]
if args.dump:
    script.append(r"""
for (i = 1; i <= ncols(G); i++) { if (deg(G[i]) <= 6) { print("GB " + string(deg(G[i])) + " : " + string(G[i])); } }
""")
t0 = time.time()
run = singular.run("\n".join(script), timeout=args.timeout, max_rss_gb=args.mem, log_path=args.log)
print(run.summary())
for line in run.output.splitlines():
    if line.startswith(("DEG", "FINAL", "GB")):
        print(line)
if not run.ok:
    print("NOT OK:", run.reason)
    sys.exit(3)
