# Last updated 2026-11-27 09:08 by X48
"""Exact Laurent graph and normal system for the bounded g-edge."""
import argparse
import hashlib
import pickle
import sys
from itertools import combinations
from pathlib import Path

from flint import Ordering, fmpq_mpoly_ctx, nmod_mpoly_ctx

LANE = Path(__file__).resolve().parent
sys.path[:0] = [str(LANE.parent / n) for n in ("X45", "M40")]
from audit import P, PIVOTS, load, parts
from m40_red import reduce_ff
from wzero import coefficients

FREE = ("e3_1", "e5_1", "e6_4")
BASE = ("ph", "ps")
SCRATCH = LANE / "scratch"


def data():
    native_names, native_ctx, rows, omega = load()
    _, _, kap, _, p5, _, _, gco = parts(native_names, native_ctx, rows, omega)
    lows = [n for n in native_names if n.startswith("e") and int(n[1]) <= 5]
    names = ["ph", "pg", "ps"] + lows + [n for _, n in PIVOTS] + ["V", "U", "T"]
    ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
    v = dict(zip(names, ctx.gens()))
    path = SCRATCH / "i105_S.pkl"
    print("S cache sha256", hashlib.sha256(path.read_bytes()).hexdigest(), flush=True)
    with path.open("rb") as inp:
        rows = [ctx.from_dict(d) for d in pickle.load(inp)]
    assert len(rows) == 34

    def low(f):
        assert all(n in names or not d for n, d in zip(native_names, f.degrees()))
        return ctx.from_dict({
            tuple(e[native_names.index(n)] if n in native_names else 0 for n in names): c
            for e, c in f.to_dict().items()
        })

    return ctx, v, rows, low(kap), low(p5), low(gco(coefficients()[2]))


def g_coefficient(f, k, ctx):
    i = ctx.names().index("pg")
    return ctx.from_dict({e[:i] + (0,) + e[i+1:]: c
                          for e, c in f.to_dict().items() if e[i] == k})


class Laurent:
    """Represent Laurent powers of h and s by separate inverse variables."""
    def __init__(self, free, prime=None):
        self.names = (*BASE, "ih", "is", *free)
        if prime is None:
            self.ctx = fmpq_mpoly_ctx.get(self.names, Ordering.degrevlex)
        else:
            self.ctx = nmod_mpoly_ctx.get(self.names, prime, Ordering.degrevlex)
        self.v = dict(zip(self.names, self.ctx.gens()))
        self.zero = self.ctx.constant(0)
        self.one = self.ctx.constant(1)
        self.prime = prime

    def norm(self, f):
        if not f or not any(f.degrees()[2:4]):
            return f
        out = {}
        for e, c in f.to_dict().items():
            h, s = e[0] - e[2], e[1] - e[3]
            m = (max(h, 0), max(s, 0), max(-h, 0), max(-s, 0), *e[4:])
            value = out.get(m, 0) + c
            out[m] = value if self.prime is None else value % self.prime
        return self.ctx.from_dict({e: c for e, c in out.items() if c})

    def unit(self, f):
        if len(f) != 1 or any(f.degrees()[4:]):
            return False
        return self.prime is not None or all(int(c.p) % P and int(c.q) % P for c in f.coeffs())

    def inv(self, f):
        assert self.unit(f), f
        (e, c), = f.to_dict().items()
        coefficient = 1 / c if self.prime is None else pow(int(c), -1, self.prime)
        return self.norm(self.ctx.from_dict({e[2:4] + e[:2] + e[4:]: coefficient}))

    def evaluate(self, f, values):
        return self.norm(f.compose(*values))

    def reduce(self, f):
        assert self.prime is not None
        return self.ctx.from_dict({
            e: int(c.p) * pow(int(c.q), -1, self.prime) % self.prime
            for e, c in f.to_dict().items()
        })

    def clear(self, f):
        """Return a polynomial and its unit multiplier."""
        if not f:
            return f, self.one
        ih, iss = f.degrees()[2:4]
        unit = self.v["ph"]**ih * self.v["ps"]**iss
        return self.norm(unit * f), unit

    def divide(self, f, d):
        if not f:
            return self.zero, self.zero

        def primitive(x):
            top, unit = self.clear(x)
            ah = min(e[0] for e in top.monoms())
            ass = min(e[1] for e in top.monoms())
            return (top / (self.v["ph"]**ah * self.v["ps"]**ass),
                    self.norm(unit * self.v["ih"]**ah * self.v["is"]**ass))

        f0, uf = primitive(f)
        d0, ud = primitive(d)
        q, r = divmod(f0, d0)
        return self.norm(q * ud * self.inv(uf)), r


def integral(f):
    return all(int(c.q) % P for c in f.coeffs())


def make_graph(ctx, v, s0, kap, p5, w2, ring):
    cuts = [v["e3_3"], v["e4_4"] - v["ph"]**3 * v["ps"], kap, w2, v["U"]]
    reduction = reduce_ff(s0 + cuts, ctx, units=BASE, protect=FREE,
                          param_pivots=False, verbose=False)
    assert not reduction["polys"]
    print("graph elimination", len(reduction["elim"]), [n for n, _, _ in reduction["elim"]], flush=True)
    solved = {n: ring.v[n] for n in (*BASE, *FREE)}
    solved["pg"] = ring.zero
    for n, num, den in reversed(reduction["elim"]):
        args = [solved.get(name, ring.zero) for name in ctx.names()]
        assert not num or all(name in solved or d <= 0 for name, d in zip(ctx.names(), num.degrees())), (n, str(num))
        assert integral(num)
        solved[n] = ring.norm(ring.evaluate(num, args) * ring.inv(ring.evaluate(den, args)))
    assert len(solved) == len(ctx.names())
    args = [solved[n] for n in ctx.names()]
    assert all(not ring.evaluate(f, args) for f in s0 + cuts + [p5, v["V"], v["T"]])
    for n in ctx.names():
        print("graph", n, "=", solved[n], flush=True)
    return args


def unit_eliminate(matrix, ln, rn, ring):
    """Left eliminate with unit pivots and retain original pivot row labels."""
    active = list(range(len(matrix)))
    cols = list(range(len(rn)))
    pivots = []
    while active and cols:
        candidates = [(sum(bool(x) for x in matrix[i]), i, j)
                      for i in active for j in cols if ring.unit(matrix[i][j])]
        if not candidates:
            break
        _, i, j = min(candidates)
        q = ring.inv(matrix[i][j])
        upper = [ring.norm(q * f) for f in matrix[i]]
        matrix[i] = upper
        for k in active:
            multiplier = matrix[k][j]
            if k != i and multiplier:
                matrix[k] = [ring.norm(f - multiplier * a) if a else f
                             for f, a in zip(matrix[k], upper)]
        pivots.append((i, j))
        active.remove(i)
        cols.remove(j)
    print("unit pivots", [(ln[i], rn[j]) for i, j in pivots], flush=True)
    print("survivors", [ln[i] for i in active], [rn[j] for j in cols], flush=True)
    return pivots, active, cols


def det3(rows, ring):
    (a, b, c), (d, e, f), (g, h, i) = rows
    return ring.norm(a * (e*i - f*h) - b * (d*i - f*g) + c * (d*h - e*g))


def deformation(matrix, pivots, active, cols, ring):
    assert len(cols) == 3
    triples = sorted(combinations(active, 3),
                     key=lambda ii: sum(len(matrix[i][j]) for i in ii for j in cols))
    for ii in triples:
        sub = [[matrix[i][j] for j in cols] for i in ii]
        delta = det3(sub, ring)
        if delta:
            break
    else:
        raise RuntimeError("Normal rank below 26 identically")
    print("three final pivot rows", ii, "minor terms", len(delta), "degree", delta.total_degree(),
          flush=True)
    small = [det3([[matrix[i][-1] if k == j else matrix[i][k] for k in cols]
                   for i in ii], ring) for j in cols]
    y = {j: f for j, f in zip(cols, small)}
    for i, j in reversed(pivots):
        y[j] = ring.norm(delta * matrix[i][-1] - sum(
            (matrix[i][k] * value for k, value in y.items() if matrix[i][k]), ring.zero))
    return delta, [y[j] for j in range(len(y))], ii


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cover", action="store_true")
    args = ap.parse_args()
    ctx, v, rows, kap, p5, w2 = data()
    assert all(integral(f) for f in rows)
    s0 = [g_coefficient(f, 0, ctx) for f in rows]
    s1 = [g_coefficient(f, 1, ctx) for f in rows]
    ring = Laurent(FREE)
    graph = make_graph(ctx, v, s0, kap, p5, w2, ring)
    normal = [n for n in ctx.names() if n not in (*BASE, *FREE, "pg")]
    idx = [ctx.names().index(n) for n in normal]
    jac = [[ring.evaluate(f.derivative(j), graph) for j in idx] for f in s0]
    rhs = [-ring.evaluate(f, graph) for f in s1]
    assert all(integral(f) for row in jac for f in row) and all(integral(f) for f in rhs)
    matrix = [row + [b] for row, b in zip(jac, rhs)]
    pivots, active, cols = unit_eliminate(matrix, list(range(len(s0))), normal, ring)
    for i in active:
        print("remaining row", i, [(normal[j], len(matrix[i][j])) for j in cols
                                   if matrix[i][j]], "rhs terms", len(matrix[i][-1]), flush=True)
    delta, ynum, final = deformation(matrix, pivots, active, cols, ring)
    mismatch = [ring.norm(sum((a * b for a, b in zip(r, ynum) if a and b), ring.zero)
                          - delta * c) for r, c in zip(jac, rhs)]
    assert all(integral(f) for f in ynum + [delta])
    print("exact deformation verification, nonzero residual sizes",
          [(i, len(f)) for i, f in enumerate(mismatch) if f], flush=True)
    assert not any(mismatch)
    assert any(int(c.p) % P for c in delta.coeffs())
    with (SCRATCH / "i105_normal.pkl").open("wb") as out:
        pickle.dump((list(ctx.names()), [f.to_dict() for f in graph], normal,
                     [[f.to_dict() for f in r] for r in matrix], pivots, active, cols,
                     delta.to_dict(), [f.to_dict() for f in ynum], final), out)
    if args.cover:
        result = reduce_ff(s0 + [kap, w2], ctx, units=BASE, protect=FREE,
                           param_pivots=False, verbose=True)
        for n, num, den in result["elim"]:
            assert integral(num) and integral(den) and int(den.leading_coefficient().p) % P
        with (SCRATCH / "i105_cover.pkl").open("wb") as out:
            pickle.dump((list(ctx.names()), [f.to_dict() for f in result["polys"]],
                         [(n, a.to_dict(), b.to_dict()) for n, a, b in result["elim"]]), out)


if __name__ == "__main__":
    main()
