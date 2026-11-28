"""M112: is the matrix of the experiment's Singular (ii-a) rank run (.symII.sing) the A_O its final generic.py builds?

.symII.sing (written by the experiment's .symrank.py at 20:30 from an earlier pipeline) eliminates, over the
rational function field Q(p, g) in Singular, 813 pivots and checks that every remaining row is zero; its log ends with
"exact symbolic rank bound verified" (20:31). This parses its coefficients cs[i] and rows rs[i] = sum cs[c]*gen(j)
and compares them with the input the final pipeline would send to parameter_rank.c (pipeline.py generic-ii-a;
(A, B) = (p, g)), entry by entry up to one global rational factor.

Usage: swarm/sw run M112 swarm/M112/review/compare_symII.py SYMII NEW
"""
import re
import sys
from fractions import Fraction

from compare_rank_inputs import load, parse_poly


def parse_sing_poly(s):
    """A polynomial in p, g as Singular prints it in .symII.sing (rational coefficients, ^1 written)."""
    out = {}
    for term in re.findall(r"[+-]?[^+-]+", s):
        sign = -1 if term.startswith("-") else 1
        e = [0, 0]
        coeff = Fraction(sign)
        for tok in term.lstrip("+-").split("*"):
            if tok[0].isdigit():
                coeff *= Fraction(tok)
            else:
                name, _, k = tok.partition("^")
                e["pg".index(name)] += int(k or 1)
        out[tuple(e) + (0,)] = out.get(tuple(e) + (0,), 0) + coeff
    return {e: c for e, c in out.items() if c}


def main():
    cs, rows, pivots = {}, {}, 0
    for line in open(sys.argv[1]):
        m = re.match(r"cs\[(\d+)\]=(.*);$", line.strip())
        if m:
            cs[int(m.group(1))] = parse_sing_poly(m.group(2))
            continue
        m = re.match(r"rs\[(\d+)\]=(.*);$", line.strip())
        if m:
            rows[int(m.group(1))] = {int(j) - 1: int(c) for c, j in re.findall(r"cs\[(\d+)\]\*gen\((\d+)\)", m.group(2))}
            continue
        pivots += line.startswith("v=rs[")
    old = [{j: cs[c] for j, c in rows[i].items()} for i in sorted(rows)]
    (h, new, schedule) = load(sys.argv[2])
    print(f".symII.sing: {len(old)} rows, {1 + max(j for r in old for j in r)} columns, {pivots} pivots")
    print(f"new: rows {h[0]}, columns {h[1]}, parameters {h[2]}, schedule {h[3]}")
    ratio, bad, entries = None, 0, 0
    for a, b in zip(old, new):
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
    ok = len(old) == len(new) == h[0] and bad == 0 and pivots == h[3]
    print(f"{entries} entries compared; global factor new/old = {ratio}; mismatches: {bad}")
    print("RESULT", "SAME MATRIX" if ok else "DIFFERENT")
    sys.exit(0 if ok else 3)


if __name__ == "__main__":
    main()
