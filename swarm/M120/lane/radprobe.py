"""M120: for which m is r2^m in the weighted-homogeneous ideal I^h of the 29 equations (or a specialisation)?

Singular, truncated std (degBound) in the weighted ring.  Specialisation: --fix k=0,b=0,g=0 (values), or
--line b=BETA*g style substitutions via --sub b=1/3*g.
Usage: swarm/sw run M120 swarm/M120/lane/radprobe.py CHAR DMAX [--fix k=0,b=0] [--sub b=2*g] [--target r2] [--log F]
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
ap.add_argument("--target", default="r2")
ap.add_argument("--log", default=None)
ap.add_argument("--timeout", type=float, default=3300)
ap.add_argument("--dmin", type=int, default=4)
args = ap.parse_args()
names, w, polys = hom.homog29()
P = args.char
fix = dict(s.split("=") for s in args.fix.split(",") if s)
sub = dict(s.split("=") for s in args.sub.split(",") if s)
gone = set(fix) | set(sub)
ring_names = [n for n in names if n not in gone]
ring_w = [x for n, x in zip(names, w) if n not in gone]


def txt(f):
    out = []
    for m, c in f.items():
        c = Fraction(c)
        cs = str(c.numerator * pow(c.denominator, -1, P) % P) if P else \
            (f"({c.numerator}/{c.denominator})" if c.denominator != 1 else f"({c.numerator})")
        out.append(cs + "".join(f"*{n}^{e}" for n, e in zip(names, m) if e))
    return "+".join(out)


tw = int(args.target[1]) if args.target[0] in "ribt" else 1
script = [f"ring r = {P}, ({','.join(ring_names)}), wp({','.join(map(str, ring_w))});", "short=0;"]
for n, v in list(fix.items()) + list(sub.items()):
    script.append(f"poly {n} = {v};")
script += ["ideal I = " + ",\n".join(txt(f) for _, f in polys) + ";", "I = simplify(I, 2);",
           'print("GENS " + string(ncols(I)));',
           "int D, m; ideal G; int t0 = rtimer; string s;",
           f"for (D = {args.dmin}; D <= {args.dmax}; D++) {{",
           "  degBound = D; G = std(I); degBound = 0; s = \"\";",
           f"  for (m = 1; m * {tw} <= D; m++) {{ if (reduce({args.target}^m, G) == 0) {{ s = s + \" \" + string(m); }} }}",
           '  print("DEG " + string(D) + " size " + string(ncols(G)) + " time " + string(rtimer - t0) + " powers in:" + s);',
           "  if (s != \"\") { break; }",
           "}"]
run = singular.run("\n".join(script), timeout=args.timeout, max_rss_gb=2.5, log_path=args.log)
print(run.summary())
for line in run.output.splitlines():
    if line.startswith(("DEG", "GENS")):
        print(line)
if not run.ok:
    print("NOT OK:", run.reason)
    sys.exit(3)
