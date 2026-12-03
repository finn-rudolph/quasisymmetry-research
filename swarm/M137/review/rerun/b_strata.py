"""(B) every stratum of the (r, q) domain r > 0, q <= 1 - 2r, with each row's face under the slope constraint.

Interior (q < 1 - 2r): V = X(X - rL) = 0 with L != 0, Z != 0: branches X = 0 and X = rL.
Line q = 1 - 2r: Z = V = X(X - rL) != 0.
    swarm/sw run M137 swarm/M137/b_strata.py [--stage2] [rows...]
"""
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bspec  # noqa: E402
from strata import analyse  # noqa: E402

t0 = time.time()
args = sys.argv[1:]
stage2 = "--stage2" in args
if "--keep-mFFG" in args:
    bspec.KEEP.add("mFFG")
rmin = F(1, 4) if stage2 else F(0)
want = [a for a in args if not a.startswith("--")] or ["C3", "L4_W11", "P", "N", "L4_H03", "L5_H04"]
E = bspec.make(stage2=stage2)
S = E.all_rows()
X, L, Z, r, q = sp.symbols("X L Z r q")
syms = {n: sp.Symbol(n) for n in E.names}
syms.update(xi=X, la=L, ze=Z, r=r, q=q)


def hom(key):
    a, b, c = key
    return (-(b + 2 * c), -c, F(a, 2) + c)


def to_rq(p):
    u, v = p
    w = 1 - u - v
    if w == 0:
        return None
    rr = u / w
    return rr, 1 - 2 * rr - v / w


tri = [(F(0), F(0)), (F(1), F(0)), (F(0), F(1))]
out, G = analyse(E, S, want, hom, tri, to_rq, syms)


def strip(f, nonzero):
    """remove factors known to be nonzero; return (const, rest)"""
    if f == 0:
        return 0
    c, fs = sp.factor_list(f)
    rest = sp.Integer(1)
    for b, e in fs:
        if any(sp.simplify(b - n) == 0 or sp.simplify(b + n) == 0 for n in nonzero):
            continue
        rest *= b ** e
    return c * rest


def param(kind, geom):
    """substitution for r, q on the stratum and a description"""
    if kind == "cell":
        return {}, "cell"
    if kind == "vertex":
        rr, qq = to_rq(geom)
        return {r: sp.Rational(rr.numerator, rr.denominator), q: sp.Rational(qq.numerator, qq.denominator)}, \
            f"vertex r={rr} q={qq}"
    a, b = geom
    pa, pb = to_rq(a), to_rq(b)
    pts = [p for p in (pa, pb) if p is not None]
    # line through the two homogeneous points: use a and b in (u,v) to get the line in (r,q)
    # points of the edge: (u,v) = a + t (b - a); r = u/w, q = 1 - 2r - v/w
    t = sp.Symbol("t")
    u = sp.Rational(a[0]) + t * sp.Rational(b[0] - a[0])
    v = sp.Rational(a[1]) + t * sp.Rational(b[1] - a[1])
    w = 1 - u - v
    rr = sp.simplify(u / w)
    qq = sp.simplify(1 - 2 * rr - v / w)
    # express q in terms of r when possible (edge not vertical)
    if sp.diff(rr, t) != 0:
        tt = sp.solve(sp.Eq(r, rr), t)[0]
        return {q: sp.simplify(qq.subs(t, tt))}, f"edge {pa} -> {pb}: q = {sp.simplify(qq.subs(t, tt))}"
    return {r: rr}, f"edge {pa} -> {pb}: r = {rr}"


for kind, geom, faces in out:
    if kind == "cell":
        c = (sum(p[0] for p in geom) / len(geom), sum(p[1] for p in geom) / len(geom))
    elif kind == "edge":
        c = ((geom[0][0] + geom[1][0]) / 2, (geom[0][1] + geom[1][1]) / 2)
    else:
        c = geom
    u, v = c
    w = 1 - u - v
    if w <= 0 or u <= 0 or u / w <= rmin:
        continue
    sub, desc = param(kind, geom)
    if kind == "cell":
        desc = "cell " + str(sorted(set(p for p in (to_rq(x) for x in geom) if p is not None))) + \
               f" +{sum(1 for x in geom if to_rq(x) is None)} at infinity"
    line = (v == 0)
    print(f"== {desc} {'LINE q=1-2r' if line else 'interior'}", flush=True)
    if line:
        branches = [("Z=V", {Z: X * (X - r * L)}, [X, X - r * L])]
    else:
        branches = [("X=0", {X: 0}, [L, Z]), ("X=rL", {X: r * L}, [L, Z])]
    for bname, bsub, nz in branches:
        msg = []
        for n in want:
            ts, f, corr = faces[n]
            g = sp.expand(f.subs(bsub).subs(sub))
            nzs = [sp.expand(x.subs(sub)) for x in nz]
            g = strip(g, nzs)
            msg.append(f"{n}[{len(ts)}{'c' if corr else ''}]: {sp.factor(g)}")
        print(f"   {bname}: " + " | ".join(msg), flush=True)
print(f"total {time.time() - t0:.1f}s")
