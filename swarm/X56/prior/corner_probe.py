# Last updated 2026-11-27 15:51 by the prior-art check of X56 (Codex)
"""Verify the raw solution graph and probe ideal membership at the (h,s) corner."""
import argparse
from fractions import Fraction
import hashlib
from itertools import combinations
import sys

from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx
from qslib import singular

sys.path.insert(0, "swarm/M48")
import j48


def raw_quotient():
    _, names, rows, _, _ = j48.build_raw(10, "sym", "sym", 0, quiet=True)
    active = j48.active(rows, names)
    names_at = [names.index(name) for name in active]
    context = fmpq_mpoly_ctx.get(tuple(active), ordering="degrevlex")
    raw = [context.from_dict({tuple(m[i] for i in names_at): c for m, c in row.terms()})
           for row in rows]
    assert len(raw) == 76
    variables = dict(zip(active, context.gens()))
    h, s, z = (variables[key] for key in ("h", "s", "k3v3"))
    v0, v1, v6 = (variables[key] for key in ("k8v0", "k8v1", "k8v6"))
    floor = dict.fromkeys(("k8v0", "k8v1", "k8v6"), 0)
    beta = (4*h**2 + 12*h*s - 8*z)/7 + fmpq(1, 14)
    parts = []
    for row in raw:
        low = row.subs(floor)
        a = row.derivative("k8v0") / s
        b = row.derivative("k8v6")
        d = (b - a*beta) / h
        assert row == low + a*(s*v0 - (2*h+s)*v1 + beta*v6) + d*h*v6
        parts.append((low, a, d))
    assert parts[56][1:] == (280, 0) and parts[54][1:] == (0, -96)
    projected = [low - a*parts[56][0]/280 + d*parts[54][0]/96
                 for low, a, d in parts]
    retained = [name for name in active if name not in floor]
    assert all(not row.derivative(name) for row in projected for name in floor)
    indices = [active.index(name) for name in retained]
    small = fmpq_mpoly_ctx.get(tuple(retained), ordering="degrevlex")
    return retained, [small.from_dict({tuple(m[i] for i in indices): c for m, c in row.terms()})
                      for row in projected if row]


def graph_test(names, rows):
    context = rows[0].context()
    generators = dict(zip(names, context.gens()))
    horizontal = ("h", "g1", "k4v0", "k5v0", "k6v0", "k7v0")
    normals = [name for name in names if name not in horizontal]
    graph = {name: context.constant(0) for name in normals}
    graph["k3v0"] = -generators["g1"]/12 - generators["h"]**3/3
    graph_replacement = [graph.get(name, generators[name]) for name in names]
    assert all(not row.compose(*graph_replacement) for row in rows)
    print("Q graph identity: every row vanishes for arbitrary h, g1 and k4v0..k7v0", flush=True)
    point = dict.fromkeys(names, 0)
    point.update(g1=1, k3v0=fmpq(-1, 12))
    assert all(row(*(point[name] for name in names)) == 0 for row in rows)
    print("Q corner control: h=s=0, g1=1, k3v0=-1/12, all other coordinates zero", flush=True)
    face = {name: value.subs({"h": 0}) for name, value in graph.items()}
    corner_replacement = [face.get(name, generators[name]) for name in names]
    matrix = [[row.derivative(name).compose(*corner_replacement).subs({"h": 0})
               for name in normals] for row in rows]
    sample = fmpq_mat([[entry(*(point[name] for name in names)) for entry in row]
                       for row in matrix])
    print("Q sample normal rank:", sample.rank(), "of", len(normals), flush=True)

    g_index = names.index("g1")
    g1 = generators["g1"]
    primes = (65521, 65519)

    def scalar_unit(coefficient):
        return all(coefficient.p % p and coefficient.q % p for p in primes)

    def pivot_unit(poly):
        if len(poly) != 1:
            return False
        monomial, coefficient = next(poly.terms())
        return sum(monomial) == monomial[g_index] and scalar_unit(coefficient)

    pivots = 0
    while matrix and matrix[0]:
        candidates = [(i, j) for i, row in enumerate(matrix) for j, v in enumerate(row)
                      if pivot_unit(v)]
        if not candidates:
            break
        i, j = min(candidates, key=lambda ij: sum(map(len, matrix[ij[0]])))
        leading = matrix.pop(i)
        unit = leading[j]
        reduced = []
        for row in matrix:
            if not row[j]:
                reduced.append(row[:j] + row[j+1:])
                continue
            new = [unit*v - row[j]*leading[k] for k, v in enumerate(row) if k != j]
            if any(new):
                power = min(v.term_content().monoms()[0][g_index] for v in new if v)
                scale = next((c for v in new for c in v.coeffs() if scalar_unit(c)), 1)
                reduced.append([v/(scale*g1**power) for v in new])
        matrix = reduced
        pivots += 1
    width = len(normals) - pivots
    print("Normal pivots with g1 inverted:", pivots, "remaining columns:", width, flush=True)
    assert width <= 2
    if width == 2:
        minors = [a[0]*b[1]-a[1]*b[0] for a, b in combinations(matrix, 2)]
    elif width == 1:
        minors = [row[0] for row in matrix]
    else:
        minors = [context.constant(1)]
    used = [names.index(n) for n in horizontal[1:]]
    assert all(all(not m[i] or i in used for i in range(len(names)))
               for minor in minors for m in minor.monoms())
    polys = [{tuple(m[i] for i in used) + (0,): Fraction(int(c.p), int(c.q))
              for m, c in minor.terms()} for minor in minors if minor]
    print("Nonzero maximal minors:", len(polys), flush=True)
    variables = [*horizontal[1:], "ig"]
    for prime in (0, *primes):
        code = "\n".join([singular.ring(prime, variables),
                          singular.ideal(polys, variables, char=prime),
                          "ideal J=I, ig*g1-1; ideal B=std(J);",
                          singular.emit("unit", "reduce(1, B)==0")])
        result = singular.run(code, timeout=30, max_rss_gb=1)
        print("Jacobian minor ideal, char", prime, result.summary(), flush=True)
        if not result.ok:
            print(result.error_lines, result.fatal_lines, flush=True)
            raise SystemExit(3)
        print("unit after inverting g1:", result.value("unit"), flush=True)


def thick_probe(names, rows, order, timeout):
    h_index, s_index = (names.index(name) for name in ("h", "s"))
    polys = [{m: Fraction(int(c.p), int(c.q)) for m, c in row.terms()
              if m[h_index] + m[s_index] < order} for row in rows]
    polys = [row for row in polys if row]
    relations = [f"h^{i}*s^{order-i}" for i in range(order+1)]
    print("Test input:", len(names), "coordinates", len(polys), "rows",
          sum(map(len, polys)), "terms", "char 0, order", order, flush=True)
    script = [singular.ring(0, names), singular.ideal(polys, names, char=0)]
    script += ["option(redSB);", "ideal J = " + ",".join(["I"] + relations) + ";",
               "ideal B = std(J);", singular.emit("size", "size(B)"),
               singular.emit("dimension", "dim(B)")]
    for m in range(1, min(order, 5)):
        for k in range(7):
            script.append(singular.emit(f"member_{m}_{k}", f"reduce(s^{m}*g1^{k}, B)==0"))
    code = "\n".join(script)
    print("Input SHA-256", hashlib.sha256(code.encode()).hexdigest(), flush=True)
    answer = singular.run(code, timeout=timeout, max_rss_gb=2.5)
    print(answer.summary(), flush=True)
    if not answer.ok:
        print(answer.error_lines, answer.fatal_lines, flush=True)
        raise SystemExit(3)
    for key, value in answer.values.items():
        print(key, value, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--order", type=int, help="Try a standard basis modulo (h,s)^order.")
    parser.add_argument("--timeout", type=int, default=220)
    args = parser.parse_args()
    names, rows = raw_quotient()
    print("Constant-pivot quotient:", len(rows), "rows", sum(map(len, rows)), "terms", flush=True)
    if args.order:
        thick_probe(names, rows, args.order, args.timeout)
    else:
        graph_test(names, rows)


if __name__ == "__main__":
    main()
