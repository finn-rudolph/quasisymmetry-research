"""M120: the (sigma, beta) chart system on a line beta = const (lane/chart.py), homogenised with k = kappa.

Weights: k: 1; p = sigma = g^2: 2; r_j: j; t_j1 and b_j (both divided by g in the chart): j - 1.  The 24 polynomials
(i2..i6 eliminated with pivots c * p^m) are weighted-homogeneous after homogenisation (checked here: every monomial
has weight <= the top weight and the same parity class is not required).
hom_chart(beta) -> names (k last), weights, polys as Singular text for characteristic P.

Usage (mod p preview of the chain): swarm/sw run M120 swarm/M120/lane/chart_hom.py BETA D [--sat k,p,r2] [--log F]
"""
import argparse
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import chart  # noqa: E402


def wt(n):
    if n == "k":
        return 1
    if n == "p":
        return 2
    return int(n[1]) - (1 if n[0] in "tb" else 0)


def hom_chart(beta, last=("r2", "p", "k")):
    names0, polys0 = chart.line_system(beta)
    w0 = [wt(n) for n in names0]
    order = [n for n in names0 if n not in last] + [n for n in last if n in names0 or n == "k"]
    out = []
    for f in polys0:
        top = max(sum(a * b for a, b in zip(w0, m)) for m in f)
        h = {}
        for m, c in f.items():
            d = dict(zip(names0, m))
            d["k"] = top - sum(a * b for a, b in zip(w0, m))
            h[tuple(d.get(n, 0) for n in order)] = c
        out.append(h)
    return order, [wt(n) for n in order], out


def txt(f, names, P):
    out = []
    for m, c in f.items():
        c = Fraction(c)
        cs = str(c.numerator * pow(c.denominator, -1, P) % P) if P else \
            (f"({c.numerator}/{c.denominator})" if c.denominator != 1 else f"({c.numerator})")
        out.append(cs + "".join(f"*{n}^{e}" for n, e in zip(names, m) if e))
    return "+".join(out)


if __name__ == "__main__":
    from qslib import singular
    ap = argparse.ArgumentParser()
    ap.add_argument("beta"); ap.add_argument("D", type=int)
    ap.add_argument("--sat", default="k,p,r2"); ap.add_argument("--prime", type=int, default=2147483647)
    ap.add_argument("--log", default=None); ap.add_argument("--timeout", type=float, default=3300)
    ap.add_argument("--rounds", type=int, default=200)
    args = ap.parse_args()
    sat = args.sat.split(",")
    names, w, polys = hom_chart(args.beta, last=tuple(reversed(sat)))
    print("variables", names, "weights", w, "degrees", sorted(max(sum(a * b for a, b in zip(w, m)) for m in f) for f in polys))
    P = args.prime
    div = "\n".join(f"      while ((f/{v})*{v} == f) {{ f = f/{v}; nd++; }}" for v in sat)
    script = [f"ring r = {P}, ({','.join(names)}), wp({','.join(map(str, w))}); short = 0; option(redSB);",
              "ideal I = " + ",\n".join(txt(f, names, P) for f in polys) + ";",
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
    run = singular.run("\n".join(script), timeout=args.timeout, max_rss_gb=2.5, log_path=args.log)
    print(f"chart beta = {args.beta} D = {args.D} sat {sat}: {run.summary()}")
    for line in run.output.splitlines():
        if line.startswith(("ROUND", "FINAL")):
            print(line)
