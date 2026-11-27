# Last updated 2026-11-27 09:17 by X48
"""Third-link first-order equations on the unit-hs EC9 chart."""
import argparse
import hashlib
import pickle
from functools import lru_cache

from flint import fmpq_mpoly_ctx, fmpq, Ordering

from i105_exact import BASE, Laurent, P, PIVOTS, SCRATCH, data
from i105_order2 import evaluate_series
from audit import LANE as X45, LAST, load

CORE = ("e3_1", "e3_2", "e3_3", "e4_2", "e4_4")


def series_chart(ring, at):
    """Read Laurent-integral low coordinates with e5_1 left uneliminated."""
    path = X45.parent / "M79/scratch/tmp/evencore_q.pkl"
    print("EC9 sha256", hashlib.sha256(path.read_bytes()).hexdigest(), flush=True)
    with path.open("rb") as f:
        ec9 = pickle.load(f)
    sources = fmpq_mpoly_ctx.get(ec9["names"], Ordering.degrevlex)
    assert tuple(ec9["core_vars"]) == CORE
    elims = {n: (num, pivot) for n, num, pivot in ec9["elim"]}
    base = {n: (a, ring.zero) for n, a in ring.v.items()}
    if at:
        for n, a in zip(BASE, at):
            base[n] = ring.ctx.constant(a), ring.zero
    base["pg"] = ring.zero, ring.one

    def from_dict(raw):
        return sources.from_dict({e: fmpq(c.numerator, c.denominator) for e, c in raw.items()})

    def eval_chart(raw, order=1):
        f = from_dict(raw)
        values = [coord(n) if f and d > 0 else (ring.zero, ring.zero)
                  for n, d in zip(sources.names(), f.degrees())]
        x0, x1 = zip(*values)
        return evaluate_series(f, ring, x0, x1, order)

    @lru_cache(maxsize=None)
    def coord(n):
        if n in base:
            return base[n]
        assert n != "e5_1", "e5_1 in another coordinate's substitution"
        top, pivot = elims[n]
        a, b = eval_chart(top)
        d, e = eval_chart(pivot)
        inv = ring.inv(d)
        value = ring.norm(a * inv)
        return value, ring.norm((b - value * e) * inv)

    # The e5_1 triangular row has pivot -768 h^2 s^2 g.
    top, pivot = elims["e5_1"]
    d, e = eval_chart(pivot)
    h, s = [base[n][0] for n in BASE]
    assert not d and e == -768*h**2*s**2
    zbar = ring.norm(ring.inv(e) * eval_chart(top, 0)[0])
    core = [eval_chart(f, 0)[0] for f in ec9["core"]]
    return coord, zbar, core


def solve_unit(rows, payload, ring):
    """Solve over a Laurent ring by unit pivots, or use Bareiss if necessary."""
    k = len(rows)
    matrix = [a + b for a, b in zip(rows, payload)]
    origin = matrix.copy()
    steps = []
    remain = list(range(k))
    cols = list(range(k))
    while cols:
        candidates = [(sum(bool(f) for f in matrix[i][:k]), i, j)
                      for i in remain for j in cols if ring.unit(matrix[i][j])]
        if not candidates:
            return solve_bareiss(origin, k, ring)
        _, i, j = min(candidates)
        inv = ring.inv(matrix[i][j])
        row = [ring.norm(inv*f) for f in matrix[i]]
        matrix[i] = row
        remain.remove(i)
        cols.remove(j)
        for l in remain:
            m = matrix[l][j]
            if m:
                matrix[l] = [ring.norm(f - m*c) if c else f for f, c in zip(matrix[l], row)]
        steps.append((i, j))

    def back_substitute(col):
        v = {}
        for i, j in reversed(steps):
            row = matrix[i]
            v[j] = ring.norm(row[col] - sum((row[l]*x for l, x in v.items() if row[l]), ring.zero))
        return [v[j] for j in range(k)]

    return [back_substitute(col) for col in range(k, len(matrix[0]))]


def solve_bareiss(matrix, k, ring):
    den = ring.one
    for j in range(k-1):
        if not matrix[j][j]:
            other = next(i for i in range(j+1, k) if matrix[i][j])
            matrix[j], matrix[other] = matrix[other], matrix[j]
        a = matrix[j][j]
        for i in range(j+1, k):
            for l in range(j+1, len(matrix[i])):
                top = ring.norm(a*matrix[i][l] - matrix[i][j]*matrix[j][l])
                matrix[i][l], rem = ring.divide(top, den)
                assert not rem
            matrix[i][j] = ring.zero
        den = a
    assert ring.unit(matrix[-1][k-1])

    def solve(col):
        v = {}
        for i in reversed(range(k)):
            row = matrix[i]
            rhs = ring.norm(row[col] - sum((row[j]*x for j, x in v.items() if row[j]), ring.zero))
            v[i], rem = ring.divide(rhs, row[i])
            assert not rem
        return [v[j] for j in range(k)]

    return [solve(col) for col in range(k, len(matrix[0]))]


def dot(a, b, ring):
    return ring.norm(sum((x*y for x, y in zip(a, b) if x and y), ring.zero))


def build(ring, at):
    source, _, rows, kappa, p5, _ = data()
    ns = list(source.names())
    lower, zbar, ec9 = series_chart(ring, at)
    labs = [lab for lab in load()[2] if lab[0] <= 9]
    labels = labs + ["F1", "F2", "F3", "F4", "H"]
    normal = [n for _, n in PIVOTS] + ["V", "U"]
    pivot = [labs.index(lab) for lab, _ in PIVOTS] + [labs.index(LAST), labs.index((8, (1, 2, 1)))]
    col = [ns.index(n) for n in normal]
    iz = ns.index("e5_1")
    chart = [lower(n) if n not in (*normal, "e5_1", "T") else (ring.zero, ring.zero) for n in ns]
    x0, x1 = zip(*chart)
    mar0, mar1, f0, f10, f11 = [], [], [], [], []
    for i, f in enumerate(rows[:33]):
        assert f.degrees()[iz] <= 1 and all(not f.derivative(j).derivative(iz) for j in col)
        a, b = zip(*(evaluate_series(f.derivative(j), ring, x0, x1, 1) for j in col))
        c0 = evaluate_series(f, ring, x0, x1, 0)[0]
        t0, t1 = evaluate_series(f.derivative(iz), ring, x0, x1, 1)
        mar0.append(list(a))
        mar1.append(list(b))
        f0.append(c0)
        f10.append(t0)
        f11.append(t1)
        print("row", labels[i], "unpolarized, slope sizes", len(c0), len(t0), len(t1), flush=True)

    minor = [mar0[i] for i in pivot]
    b0, b10 = solve_unit(minor, [[-f0[i], -f10[i]] for i in pivot], ring)
    kap = evaluate_series(kappa, ring, x0, x1, 0)[0]
    assert not ring.norm(b10[-1] + kap*ring.inv(ring.ctx.constant(30)))
    p0, p1 = evaluate_series(p5, ring, x0, x1, 1)
    t = [ring.norm(-f11[i] - dot(mar1[i], b10, ring)) for i in pivot]
    b11, = solve_unit(minor, [[f] for f in t], ring)
    point = []
    for i, lab in enumerate(labels):
        if i in pivot:
            continue
        c0 = ring.norm(f0[i] + dot(mar0[i], b0, ring))
        c10 = ring.norm(f10[i] + dot(mar0[i], b10, ring))
        c11 = ring.norm(f11[i] + dot(mar0[i], b11, ring) + dot(mar1[i], b10, ring))
        if lab == "H":
            print("H slope at order zero", len(c10), flush=True)
            point.append((lab, c0, c10, c11, ring.zero, ring.zero))
            continue
        quot, rem = ring.divide(c10, p0)
        if rem:
            print("slope identity", lab, "has remainder", len(rem), rem.total_degree(), flush=True)
        print("bordered row", lab, "c0/c10/c11", len(c0), len(c10), len(c11),
              "P5 multiplier", len(quot), "remainder", len(rem), flush=True)
        point.append((lab, c0, c10, c11, quot, rem))
    return point, p0, p1, zbar, kap, ec9


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--at", type=int, nargs=2)
    ap.add_argument("--prime", type=int)
    args = ap.parse_args()
    ring = Laurent(CORE, args.prime)
    point, p0, p1, zbar, kap, ec9 = build(ring, args.at)
    path = SCRATCH / ("i104_footprints_" + str(args.prime) + "_" + str(args.at) + ".pkl")
    with path.open("wb") as fd:
        pickle.dump((ring.names, [(lab, *(f.to_dict() for f in fs)) for lab, *fs in point],
                     [f.to_dict() for f in [p0, p1, zbar, kap, *ec9]]), fd)
    print("footprints cache", path.name, "sha256", hashlib.sha256(path.read_bytes()).hexdigest(), flush=True)


if __name__ == "__main__":
    main()
