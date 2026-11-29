"""M120: Singular Groebner basis of (I_line, z*r2^e - 1) on a line through the origin of the (b, g)-plane.

Line: kappa = 1, (b, g) = s*(B1, B0) with B1, B0 rational (given as "B1:B0"); unknowns: s, the 19 jet unknowns, z.
Weighted ring wp (s, z: 1; r_k, i_k, b_k, t_k1: k).  Output: whether the basis is {1}.  Over Q (CHAR = 0) Singular's
std / slimgb are exact: `1` proves that r2 vanishes at every complex zero of the 29 selected stage-15 equations
(a = 0) over every point of the line, s = 0 included.  Mod p it is a CLAIM.

Usage: swarm/sw run M120 swarm/M120/lane/line_std.py CHAR B1:B0 [--method std|slimgb] [--timeout S] [--log F]
"""
import argparse
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hom  # noqa: E402
from qslib import singular  # noqa: E402


def line_polys(B1, B0, zname="z", target="r2", power=1):
    """names, weights, polys (dicts) of the line system with the Rabinowitsch row appended."""
    names0, w0, polys0 = hom.homog29()
    drop = ("k", "b", "g")
    unk = [n for n in names0 if n not in drop]
    names = ["s", zname] + unk
    w = [1, 1] + [x for n, x in zip(names0, w0) if n not in drop]
    idx = {n: i for i, n in enumerate(names0)}
    polys = []
    for d, f in polys0:
        h = {}
        for m, c in f.items():
            eb, eg = m[idx["b"]], m[idx["g"]]
            c = c * Fraction(B1) ** eb * Fraction(B0) ** eg
            if not c:
                continue
            e = (eb + eg, 0) + tuple(m[idx[n]] for n in unk)
            h[e] = h.get(e, 0) + c
        h = {m: c for m, c in h.items() if c}
        if h:
            polys.append(h)
    if target:
        it = names.index(target)
        rab = {tuple(int(j == 1) + power * int(j == it) for j in range(len(names))): Fraction(1),
               tuple(0 for _ in names): Fraction(-1)}
        polys.append(rab)
    return names, w, polys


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
    ap.add_argument("line")
    ap.add_argument("--method", default="std")
    ap.add_argument("--timeout", type=float, default=3300)
    ap.add_argument("--log", default=None)
    ap.add_argument("--mem", type=float, default=2.5)
    ap.add_argument("--target", default="r2")
    args = ap.parse_args()
    B1, B0 = args.line.split(":")
    names, w, polys = line_polys(B1, B0, target=args.target)
    P = args.char
    script = [f"ring r = {P}, ({','.join(names)}), wp({','.join(map(str, w))}); short=0;",
              "ideal I = " + ",\n".join(txt(f, names, P) for f in polys) + ";",
              f"int t0 = rtimer; ideal G = {args.method}(I);",
              'print("RESULT size " + string(size(G)) + " first " + string(G[1]) + " time " + string(rtimer - t0));']
    run = singular.run("\n".join(script), timeout=args.timeout, max_rss_gb=args.mem, log_path=args.log)
    print(f"line (b : g) = ({B1} : {B0}), char {P}, {args.method}, target {args.target}: {run.summary()}")
    for line in run.output.splitlines():
        if line.startswith("RESULT"):
            print(line)
    if not run.ok:
        print("NOT OK:", run.reason)
        sys.exit(3)
