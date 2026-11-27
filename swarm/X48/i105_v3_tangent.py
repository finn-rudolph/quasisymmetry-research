# Last updated 2026-11-27 09:55 by X48
"""Exact h-transverse tangent on the d=3/8 vertical graph."""
import pickle
from itertools import combinations

from i105_exact import SCRATCH, data, integral, unit_eliminate
from i105_vertical_exact import Quadratic, VERTICAL_FREE
from i105_vertical_transverse import determinant


class LocalRing(Quadratic):
    def unit(self, f):
        return self.inv(f) is not None

    def divide(self, f, d):
        images = list(self.ctx.gens())
        images[self.h] = -images[self.h]
        conjugate = d.compose(*images)

        def primitive(v):
            if not v:
                return v, 0
            t = min(e[self.s]-e[-1] for e in v.monoms())
            unit = self.v["is"]**t if t >= 0 else self.v["ps"]**(-t)
            return self.norm(v*unit), t

        num, n = primitive(self.norm(f*conjugate))
        den, m = primitive(self.norm(d*conjugate))
        assert not den.derivative(self.h)
        top, rem = divmod(num,den)
        diff = n-m
        unit = self.v["ps"]**diff if diff >= 0 else self.v["is"]**(-diff)
        q = self.norm(top*unit)
        if not rem:
            assert self.norm(f-d*q) == 0
        return q,rem


def setup():
    src, _, polys, _, _, _ = data()
    with (SCRATCH / "i105_v_q3_P5.pkl").open("rb") as inp:
        names, coordinates = pickle.load(inp)
    graph_ring = Quadratic(names[:-1])
    ring = LocalRing(("ph", "ps", *VERTICAL_FREE[3]))
    images = [ring.v.get(n, ring.zero) for n in names]
    point = {n: ring.norm(graph_ring.ctx.from_dict(d).compose(*images))
             for n, d in zip(names, coordinates)}
    point["pg"] = ring.zero
    source_names = tuple(src.names())
    centre = [point[n] for n in source_names]
    normal = [n for n in source_names if n not in ("ph", "ps", *VERTICAL_FREE[3])]
    cols = [source_names.index(n) for n in normal]
    h = source_names.index("ph")
    jac = [[ring.norm(f.derivative(j).compose(*centre)) for j in cols + [h]]
           for f in polys]
    assert all(not ring.norm(f.compose(*centre)) for f in polys)
    return ring, source_names, polys, centre, normal, jac


def main():
    ring, names, polys, centre, normal, jac = setup()
    mat = [row[:-1] + [-row[-1]] for row in jac]
    pivots, active, cols = unit_eliminate(mat, list(range(len(mat))), normal, ring)
    triples = sorted(combinations(active, len(cols)),
                     key=lambda ii: sum(len(mat[i][j]) for i in ii for j in cols))
    for ii in triples:
        delta = determinant([[mat[i][j] for j in cols] for i in ii], ring)
        if delta:
            break
    else:
        raise SystemExit("no full minor")
    num = {j: determinant([[mat[i][-1] if k == j else mat[i][k] for k in cols]
                           for i in ii], ring) for j in cols}
    for i, j in reversed(pivots):
        num[j] = ring.norm(delta * mat[i][-1] - sum(
            (mat[i][k] * coeff for k, coeff in num.items() if mat[i][k]), ring.zero))
    assert all(integral(f) for f in [delta, *num.values()])
    fail = [i for i, row in enumerate(jac)
            if ring.norm(delta * row[-1] + sum(
                (row[j] * c for j, c in num.items() if row[j]), ring.zero))]
    print("extra pivot rows", ii, "minor terms", len(delta), "total degree", delta.total_degree())
    print("g first numerator", num[normal.index("pg")])
    print("full Q(H) identity mismatches", fail, flush=True)
    if fail:
        raise SystemExit(3)
    normalized = [ring.divide(num[j],delta) for j in range(len(normal))]
    print("exact Delta cancellation",
          [n for n,(f,r) in zip(normal,normalized) if not r],flush=True)
    with (SCRATCH / "v3_tangent.pkl").open("wb") as out:
        pickle.dump((normal, [(i, j) for i, j in pivots], ii, delta.to_dict(),
                     [num[j].to_dict() for j in range(len(normal))]), out)
    if all(not r for f,r in normalized):
        assert all(integral(f) for f,r in normalized)
        with (SCRATCH / "v3_normalized.pkl").open("wb") as out:
            pickle.dump((normal,[f.to_dict() for f,r in normalized]),out)


if __name__ == "__main__":
    main()
