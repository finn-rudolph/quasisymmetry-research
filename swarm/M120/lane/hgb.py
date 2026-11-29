"""M120: truncated reduced Groebner basis (Singular, option redSB) of a weighted-homogeneous ideal, dumped to a file.

Ideal: the 29 homogenised polynomials (hom.homog29) on a line (b, g) = s (B1, B0) ("B1:B0"; variables k, s, unknowns)
or universal ("univ"; variables k, b, g, unknowns), plus the extra generators of --extra FILE (one polynomial per
line, in the ring's variables).  Ordering wp, the variables in --last put last (default r2, k: so that elements
divisible by k or r2 show up as leading monomials divisible by them only if the whole element is).
Output file: line 1 variables, line 2 weights, then one basis element per line (degree <= D), made monic.

Usage: swarm/sw run M120 swarm/M120/lane/hgb.py CHAR {B1:B0|univ} D OUT [--extra FILE] [--timeout S]
"""
import argparse
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hom  # noqa: E402
from qslib import singular  # noqa: E402


def ring_and_polys(which, last=("r2", "k")):
    names0, w0, polys0 = hom.homog29()
    idx = {n: i for i, n in enumerate(names0)}
    if which == "univ":
        base = [n for n in names0]
        polys = [f for d, f in polys0]
    else:
        B1, B0 = map(Fraction, which.split(":"))
        base = ["k", "s"] + [n for n in names0 if n not in ("k", "b", "g")]
        polys = []
        for d, f in polys0:
            h = {}
            for m, c in f.items():
                eb, eg = m[idx["b"]], m[idx["g"]]
                c = c * B1 ** eb * B0 ** eg
                if not c:
                    continue
                e = (m[idx["k"]], eb + eg) + tuple(m[idx[n]] for n in names0 if n not in ("k", "b", "g"))
                h[e] = h.get(e, 0) + c
            h = {m: c for m, c in h.items() if c}
            if h:
                polys.append(h)
    wmap = dict(zip(names0, w0)); wmap["s"] = 1
    order = [n for n in base if n not in last] + [n for n in last if n in base]
    perm = [base.index(n) for n in order]
    polys = [{tuple(m[i] for i in perm): c for m, c in f.items()} for f in polys]
    return order, [wmap[n] for n in order], polys


def txt(f, names, P):
    out = []
    for m, c in f.items():
        c = Fraction(c)
        cs = str(c.numerator * pow(c.denominator, -1, P) % P) if P else \
            (f"({c.numerator}/{c.denominator})" if c.denominator != 1 else f"({c.numerator})")
        out.append(cs + "".join(f"*{n}^{e}" for n, e in zip(names, m) if e))
    return "+".join(out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("char", type=int)
    ap.add_argument("which")
    ap.add_argument("D", type=int)
    ap.add_argument("out")
    ap.add_argument("--extra", default=None)
    ap.add_argument("--timeout", type=float, default=3300)
    ap.add_argument("--mem", type=float, default=2.5)
    args = ap.parse_args()
    names, w, polys = ring_and_polys(args.which)
    P = args.char
    gens = [txt(f, names, P) for f in polys]
    if args.extra:
        gens += [l.strip() for l in Path(args.extra).read_text().splitlines() if l.strip()]
    script = [f"ring r = {P}, ({','.join(names)}), wp({','.join(map(str, w))}); short=0; option(redSB);",
              "ideal I = " + ",\n".join(gens) + ";",
              f"int t0 = rtimer; degBound = {args.D}; ideal G = std(I); degBound = 0;",
              'print("TIME " + string(rtimer - t0) + " size " + string(ncols(G)));',
              f'int i; for (i = 1; i <= ncols(G); i++) {{ if (deg(G[i]) <= {args.D}) {{ print("GB " + string(G[i]/leadcoef(G[i]))); }} }}']
    run = singular.run("\n".join(script), timeout=args.timeout, max_rss_gb=args.mem)
    print(run.summary())
    if not run.ok:
        print("NOT OK:", run.reason)
        sys.exit(3)
    gb = [l[3:] for l in run.output.splitlines() if l.startswith("GB ")]
    print([l for l in run.output.splitlines() if l.startswith("TIME")], len(gb), "elements of degree <=", args.D)
    Path(args.out).write_text("\n".join([",".join(names), ",".join(map(str, w))] + gb) + "\n")
