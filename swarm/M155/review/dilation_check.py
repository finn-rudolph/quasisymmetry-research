#!/usr/bin/env python3
"""Referee of M155: the hand step "the dilation of (R2) normalizes X = 1" -- is every twisted row (my
review/twisted_rows.json) weighted homogeneous for weights t: wt (unknown), c,d,a:1 (so x, l, w, sigma: 1, D: +1), T1 = Dt: 1,
A1 = Da: 2, C_j, E_j: 1 + j, with suitable weights of the 14 constants?  Solves the linear system for the constants'
weights (exact, fractions) and prints them."""
import json, sys
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from engine import parse_terms, CONSTS, NAMES

tw = json.loads((Path(__file__).resolve().parent / "twisted_rows.json").read_text())
base = {"t": 0, "c": 1, "d": 1, "a": 1, "T1": 1, "A1": 2}     # plus wt * (exponent of t and of T1): unknown "wt"
for j in range(1, 8):
    base[f"C{j}"] = base[f"E{j}"] = 1 + j
# unknowns: weights of CONSTS and one weight per row; equations: weight(monomial) - row weight = 0
unk = CONSTS + ["wt"] + [f"row:{n}" for n in NAMES]
rows = []
for n in NAMES:
    for co, mono in parse_terms(tw[n]["poly"]):
        r = [Fraction(0)] * (len(unk) + 1)
        for v, e in mono.items():
            if v in base:
                r[-1] -= base[v] * e
                if v in ("t", "T1"):
                    r[unk.index("wt")] += e
            else:
                r[unk.index(v)] += e
        r[unk.index(f"row:{n}")] -= 1
        rows.append(r)
# Gaussian elimination over Q
m = [list(r) for r in {tuple(r) for r in rows}]
piv, k = [], 0
for col in range(len(unk)):
    i = next((i for i in range(k, len(m)) if m[i][col] != 0), None)
    if i is None:
        continue
    m[k], m[i] = m[i], m[k]
    p = m[k][col]
    m[k] = [x / p for x in m[k]]
    for i2 in range(len(m)):
        if i2 != k and m[i2][col] != 0:
            f = m[i2][col]
            m[i2] = [a - f * b for a, b in zip(m[i2], m[k])]
    piv.append(col)
    k += 1
incons = [r for r in m[k:] if r[-1] != 0]
print("equations:", len(m), "rank:", k, "unknowns:", len(unk), "inconsistent rows:", len(incons))
free = [unk[c] for c in range(len(unk)) if c not in piv]
print("free unknowns:", free)
for c, r in zip(piv, m):
    if all(r[j] == 0 for j in range(len(unk)) if j != c):
        print(f"  {unk[c]} = {r[-1]}")       # row: unk[c] = r[-1] (the system is sum coeff*unk = const)
    else:
        print(f"  {unk[c]} = {r[-1]} - ({' + '.join(f'{r[j]}*{unk[j]}' for j in range(len(unk)) if j != c and r[j])})")
print("HOMOGENEOUS" if not incons else "NOT homogeneous for these weights")
