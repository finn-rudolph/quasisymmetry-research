"""(B) exploration: cells of the (r, q) domain r > 0, q <= 1 - 2r for the rows given, with each row's top face.

    swarm/sw run M137 swarm/M137/b_cells.py [rows...]
"""
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bspec  # noqa: E402
from cells import Row, refine, strata  # noqa: E402

t0 = time.time()
args = sys.argv[1:]
stage2 = "--stage2" in args
want = [a for a in args if not a.startswith("--")] or ["C3", "L4_W11", "P", "N", "L4_H03", "L5_H04"]
E = bspec.make(stage2=stage2)
S = E.all_rows()
print(f"rows {time.time() - t0:.1f}s", flush=True)


def hom(key):
    a, b, c = key
    return (-(b + 2 * c), -c, F(a, 2) + c)


def rq(p):
    u, v = p
    w = 1 - u - v
    if w == 0:
        return None
    r = u / w
    return r, 1 - 2 * r - v / w


syms = {n: sp.Symbol(n) for n in E.names}
X, L, Z, r, q = sp.symbols("X L Z r q")
syms.update(xi=X, la=L, ze=Z, r=r, q=q)
G = {n: E.groups(S[n]) for n in want}
rows = [Row(n, G[n].keys(), hom) for n in want]
tri = [(F(0), F(0)), (F(1), F(0)), (F(0), F(1))]
cells = refine(rows, tri)
print(f"{len(cells)} cells {time.time() - t0:.1f}s", flush=True)


def face(n, key):
    return E.to_sympy(G[n][key], drop_corr=True, syms=syms)


seen = {}
for Q, tops in cells:
    sig = tuple(tops[n] for n in want)
    seen.setdefault(sig, []).append(Q)
for sig, Qs in seen.items():
    pts = [rq(p) for Q in Qs for p in Q]
    fin = [p for p in pts if p is not None]
    rs = [p[0] for p in fin]
    print(f"== cell group: {len(Qs)} polygons; vertices (r,q) finite: {sorted(set(fin))[:8]}; "
          f"at infinity: {sum(1 for p in pts if p is None)}")
    for n, key in zip(want, sig):
        f = face(n, key)
        print(f"   {n:7s} {key}: {sp.factor(f)}  corr={E.has_corr(G[n][key])}")
print(f"total {time.time() - t0:.1f}s")
