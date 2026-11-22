# Last updated 2026-11-22 14:31 by the prior-art checker of M72 (Claude Opus 5.5)
"""Height probe for a fixed-support certificate: the exact canonical solution at ONE parameter point.
Input: a point system (chartq72.py --line a,0,c,0 --json: every row free of t, integer coefficients) and a pivot
structure written by cert72.py struct on a line system of the SAME chart (pivot unknowns (row, x-monomial) and pivot
monomials). Builds the square integer matrix A at the point and solves A u = e (e = the constant monomial) over Q
exactly (flint). Prints the bits of the common denominator and of the largest numerator: a proxy for the coefficient
heights of the plane certificate (M57's prior-art check: exact solutions at small points had 462-618 bits where the
certificate had <= 538).
usage: heights72.py POINT.json STRUCT.json LINE_LABELS (comma list: the core labels of the line system's rows, in order;
the inverse row is 'inv'; rows are matched by label)"""
import sys, json, time
from flint import fmpz_mat, fmpz

t0 = time.time()
P = json.load(open(sys.argv[1]))
st = json.load(open(sys.argv[2]))
line_labels = sys.argv[3].split(',')
polys_by = {}
for p in P['polys']:
    d = {}
    for k, e, c in p['terms']:
        assert int(k) == 0, 'point system must be free of t'
        d[tuple(e)] = d.get(tuple(e), 0) + int(c)
    polys_by[p['label']] = d
polys = [polys_by.get(l, {}) for l in line_labels]
used = sorted({int(i) for i, m in st['pivot_unknowns']})
assert all(line_labels[i] in polys_by for i in used), ('a row used by the struct is missing at the point',
       [line_labels[i] for i in used if line_labels[i] not in polys_by])
piv_unk = [(int(i), tuple(m)) for i, m in st['pivot_unknowns']]
rows = [tuple(m) for m in st['pivot_monomials']]
rpos = {m: a for a, m in enumerate(rows)}
n = len(piv_unk)
assert n == len(rows)
A = [[0] * n for _ in range(n)]
for c, (i, m) in enumerate(piv_unk):
    for e, v in polys[i].items():
        mu = tuple(a + b for a, b in zip(m, e))
        if mu in rpos:
            A[rpos[mu]][c] += v
zero = tuple([0] * len(rows[0]))
assert zero in rpos, 'constant monomial not a pivot row'
b = [[0] for _ in range(n)]
b[rpos[zero]][0] = 1
M = fmpz_mat(A)
maxin = max(abs(int(x)).bit_length() for row in A for x in row)
X = M.solve(fmpz_mat(b))          # fmpq_mat
num = [X[k, 0] for k in range(n)]
from math import lcm
den = 1
for q in num:
    den = lcm(den, int(q.q))
nb = max(abs(int(q.p) * (den // int(q.q))).bit_length() for q in num)
nz = sum(1 for q in num if q != 0)
print('n %d, matrix entries <= %d bits, non-zero unknowns %d; common denominator %d bits, largest numerator %d bits; '
      '%.1f s' % (n, maxin, nz, den.bit_length(), nb, time.time() - t0))
