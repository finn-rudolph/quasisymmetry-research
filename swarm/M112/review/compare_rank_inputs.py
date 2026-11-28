"""M112: is the matrix of the experiment's earlier (i) symbolic rank run the matrix its final generic.py builds?

The experiment's final `generic.py i` (copy: swarm/M112/astra/) left an empty log: it did not finish before the memory
cap. An earlier program, .rankpoly.c (same algorithm: fraction-free row elimination over Z[a, g, p] along a pivot
schedule, then a test that every remaining row is identically zero), printed "rank upper verified" at 20:50:48 on its
input .rankpoly.dat (built by .fpdata.py from an earlier pipeline). This compares that input with the input the
final pipeline would send to parameter_rank.c (written by pipeline.py generic-i): header, schedule, and every matrix
entry as a polynomial in (A, B, C) = (a, g, p), up to one global rational factor (the two scripts clear denominators
with different common multiples).

Usage: swarm/sw run M112 swarm/M112/review/compare_rank_inputs.py OLD NEW
"""
import re
import sys
from fractions import Fraction


def parse_poly(s):
    out = {}
    for term in re.findall(r"[+-]?[^+-]+", s):
        sign = -1 if term.startswith("-") else 1
        e = [0, 0, 0]
        coeff = Fraction(sign)
        for tok in term.lstrip("+-").split("*"):
            if tok[0].isdigit():
                coeff *= int(tok)
            else:
                name, _, k = tok.partition("^")
                e["ABC".index(name)] += int(k or 1)
        out[tuple(e)] = out.get(tuple(e), 0) + coeff
    return {e: c for e, c in out.items() if c}


def load(path):
    tokens = open(path).read().split("\n")
    rows, cols, ncoeff, nvars, steps = map(int, tokens[0].split())
    coeffs = [parse_poly(tokens[1 + i].strip()) for i in range(ncoeff)]
    matrix = []
    for r in range(rows):
        nums = list(map(int, tokens[1 + ncoeff + r].split()))
        n, pairs = nums[0], nums[1:]
        assert len(pairs) == 2 * n
        matrix.append({pairs[2 * t]: coeffs[pairs[2 * t + 1]] for t in range(n)})
    schedule = [tuple(map(int, tokens[1 + ncoeff + rows + s].split())) for s in range(steps)]
    return (rows, cols, nvars, steps), matrix, schedule


def main():
    (h1, m1, s1), (h2, m2, s2) = load(sys.argv[1]), load(sys.argv[2])
    print(f"old: rows {h1[0]}, columns {h1[1]}, parameters {h1[2]}, schedule {h1[3]}")
    print(f"new: rows {h2[0]}, columns {h2[1]}, parameters {h2[2]}, schedule {h2[3]}")
    same = h1 == h2 and s1 == s2
    print(f"headers equal: {h1 == h2}; schedules equal: {s1 == s2}")
    ratio, bad, entries = None, 0, 0
    for r, (a, b) in enumerate(zip(m1, m2)):
        if set(a) != set(b):
            bad += 1
            continue
        for j in a:
            entries += 1
            pa, pb = a[j], b[j]
            if set(pa) != set(pb):
                bad += 1
                continue
            for e in pa:
                q = pb[e] / pa[e]
                if ratio is None:
                    ratio = q
                elif q != ratio:
                    bad += 1
                    break
    print(f"{entries} entries compared; global factor new/old = {ratio}; mismatches: {bad}")
    ok = same and bad == 0 and len(m1) == len(m2)
    print("RESULT", "SAME MATRIX" if ok else "DIFFERENT")
    sys.exit(0 if ok else 3)


if __name__ == "__main__":
    main()
