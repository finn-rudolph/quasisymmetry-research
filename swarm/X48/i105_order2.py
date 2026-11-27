# Last updated 2026-11-27 13:12 by X48
"""Symbolic second-order obstruction and rank tests for I105."""
import argparse
import hashlib
import pickle
from functools import lru_cache
from itertools import combinations
from i105_exact import BASE, FREE, P, SCRATCH, Laurent, data, det3, g_coefficient


def load_normal(ring):
    with (SCRATCH / "i105_normal.pkl").open("rb") as inp:
        ns, graph, normal, matrix, pivots, active, cols, delta, ynum, final = pickle.load(inp)
    exact = Laurent(FREE)
    def convert(d):
        f = exact.ctx.from_dict(d)
        return f if ring.prime is None else ring.reduce(f)
    return (ns, list(map(convert, graph)), normal, [list(map(convert, row)) for row in matrix],
            pivots, active, cols, convert(delta), list(map(convert, ynum)), final)


def compact(f, ring):
    poly, _ = ring.clear(f)
    return poly


def describe(f, ring):
    if not f:
        return "0"
    p = compact(f, ring)
    return (len(p), p.total_degree(),
            tuple(p.degrees()[ring.names.index(n)] for n in FREE))


def convert_terms(f, ring):
    def coeff(c):
        if ring.prime is None:
            return c
        if isinstance(c,int):
            return c%ring.prime
        return int(c.p) * pow(int(c.q), -1, ring.prime) % ring.prime
    return {e: a for e, c in f.to_dict().items() if (a := coeff(c))}


def evaluate_series(f, ring, x0, x1, order, x2=None, x3=None):
    """Coefficient extraction by sparse Horner evaluation in a truncated ring."""
    zero = (ring.zero,) * (order + 1)
    def mul(a, b):
        return tuple(ring.norm(sum((a[j] * b[i-j] for j in range(i+1)
                                    if a[j] and b[i-j]), ring.zero))
                     for i in range(order + 1))

    terms = convert_terms(f, ring)
    used = [i for i in range(len(x0)) if any(e[i] for e in terms)]
    used.sort(key=lambda i: (bool(x1[i]), i))
    @lru_cache(maxsize=None)
    def power(i, d):
        if not d:
            return (ring.one, *zero[1:])
        a = [x0[i], x1[i], x2[i] if x2 is not None else ring.zero,
             x3[i] if x3 is not None else ring.zero]
        x = tuple((a + list(zero))[:order + 1])
        if d == 1:
            return x
        if not any(x[1:]):
            return (ring.norm(x[0]**d), *zero[1:])
        return mul(power(i, d-1), x)

    def horner(depth, items):
        if depth == len(used):
            (e, c), = items
            return (ring.ctx.constant(c), *zero[1:])
        i = used[depth]
        groups = {}
        for exp, c in items:
            groups.setdefault(exp[i], []).append((exp, c))
        values = [ring.zero] * (order + 1)
        for d, group in groups.items():
            term = horner(depth + 1, group)
            if d:
                term = mul(term, power(i, d))
            for k, c in enumerate(term):
                values[k] += c
        return tuple(map(ring.norm, values))

    return horner(0, list(terms.items())) if terms else zero


def row_operations(rhs, jac, pivots, ring):
    """Apply the 23 normal eliminations to a second right-hand side."""
    matrix = [row.copy() for row in jac]
    vals = rhs.copy()
    remaining = list(range(len(matrix)))
    eliminated_cols = set()
    for i, j in pivots:
        assert j not in eliminated_cols
        q = ring.inv(matrix[i][j])
        row = [ring.norm(q * a) for a in matrix[i]]
        vals[i] = ring.norm(q * vals[i])
        remaining.remove(i)
        for k in remaining:
            z = matrix[k][j]
            if z:
                matrix[k] = [ring.norm(b - z*a) if a else b
                             for a, b in zip(row, matrix[k])]
                vals[k] = ring.norm(vals[k] - z * vals[i])
        eliminated_cols.add(j)
    return vals


def rank_minors(matrix, active, cols, ring):
    """Return all nonzero three-column minors of the remaining normal matrix."""
    return {ii: m for ii in combinations(active, 3)
            if (m := det3([[matrix[i][j] for j in cols] for i in ii], ring))}


def save(name, rows, ring):
    path = SCRATCH / name
    with path.open("wb") as out:
        pickle.dump([(label, f.to_dict()) for label, f in rows.items()], out)
    print("output", name, "sha256", hashlib.sha256(path.read_bytes()).hexdigest(), flush=True)


def normalized_direction():
    ring = Laurent(FREE)
    _, _, _, _, _, _, _, delta, nums, _ = load_normal(ring)
    factorization = ring.clear(delta)[0].factor()[1]
    den = ring.one
    for factor, multiplicity in factorization:
        if not any(factor.derivative(j) for j in range(2, len(ring.names))):
            if len(factor) == 1:
                continue
        test = [ring.divide(n, factor**multiplicity)[1] for n in nums]
        if any(test):
            den *= factor**multiplicity
    common, rem = ring.divide(delta, den)
    assert not rem
    divided = [ring.divide(n, common) for n in nums]
    assert all(not r for _, r in divided)
    assert len(den) == 25
    return den, [n for n, _ in divided]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--rank", action="store_true")
    ap.add_argument("--order2", action="store_true")
    ap.add_argument("--normalized", action="store_true",
                    help="cancel the chart factors from the tangent direction")
    ap.add_argument("--prime", type=int, default=P)
    args = ap.parse_args()

    exact = Laurent(FREE)
    _, _, normals, _, _, _, _, d, n, _ = load_normal(exact)
    quotients = [exact.divide(f, d) for f in n]
    print("first-order Laurent quotients", [names for names, (_, r) in zip(normals, quotients)
                                           if not r], flush=True)
    ring = Laurent(FREE, args.prime)
    ns, graph, normal, matrix, pivots, active, cols, delta, ynum, final = load_normal(ring)
    assert delta
    if args.rank:
        rank = rank_minors(matrix, active, cols, ring)
        save("i105_rank.pkl", rank, ring)
        print("rank minor sizes", sorted((len(f), i) for i, f in rank.items())[:14], flush=True)
        d0 = compact(delta, ring)
        factors = [(str(f) if len(f) <= 10 else (len(f), f.total_degree()), m)
                   for f, m in d0.factor()[1]]
        print("delta factors", factors, flush=True)
    if not args.order2:
        return
    source, _, rows, _, _, _ = data()
    assert ns == list(source.names())
    s0 = [g_coefficient(f, 0, source) for f in rows]
    jac = [[ring.evaluate(f.derivative(ns.index(j)), graph) for j in normal]
           for f in [source_to_mod(a, source, ring) for a in s0]]

    # Evaluate along the exact tangent direction with a polynomial scale.
    d1, n1 = delta, ynum
    if args.normalized:
        den, num = normalized_direction()
        d1, n1 = ring.reduce(den), [ring.reduce(x) for x in num]
    x1 = dict(zip(normal, n1))
    x1["pg"] = d1
    direction = [x1.get(name, ring.zero) for name in ns]
    rhs = []
    assert all(bool(r[normal.index("T")]) == (i == 32) for i, r in enumerate(jac))
    assert pivots[-1] == (32, normal.index("T"))
    for i, row in enumerate(rows):
        if i == 32 and args.normalized:
            # T is a late unit pivot and its column is zero on all residual rows.
            rhs.append(ring.zero)
            continue
        const, linear, square = evaluate_series(row, ring, graph, direction, 2)
        assert not const and not linear, i
        rhs.append(square)
        print("Taylor row", i, "order 2", describe(square, ring), flush=True)
    reduced_rhs = row_operations(rhs, jac, pivots, ring)
    if args.normalized:
        save("i105_order2_wide.pkl", {i: reduced_rhs[i] for i in active}, ring)
    n2 = [det3([[reduced_rhs[i] if k == j else matrix[i][k] for k in cols]
                 for i in final], ring) for j in cols]
    obstruction = {i: ring.norm(delta * reduced_rhs[i] - sum(
        (matrix[i][j] * f for j, f in zip(cols, n2)), ring.zero))
        for i in active if i not in final}
    print("order 2, projected numerators", [(i, describe(f, ring))
                                             for i, f in obstruction.items()], flush=True)
    print("reduce order 2 by common factors along selected minor", flush=True)
    clean = {}
    for i, f in obstruction.items():
        k = 0
        if f:
            while True:
                q, r = ring.divide(f, delta)
                if r:
                    break
                k += 1
                f = q
        print("obstruction", i, "removed delta power", k, describe(f, ring), flush=True)
        clean[i] = f
    save("i105_order2_norm.pkl" if args.normalized else "i105_order2.pkl", clean, ring)


@lru_cache(maxsize=None)
def modular_source(names, p, ordering):
    from flint import nmod_mpoly_ctx
    return nmod_mpoly_ctx.get(names, p, ordering)


def source_to_mod(f, ctx, ring):
    return modular_source(tuple(ctx.names()), ring.prime, ctx.ordering()).from_dict(
        convert_terms(f, ring))


if __name__ == "__main__":
    main()
