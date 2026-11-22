"""M70 prior-art check: the small entries of the odd core N at two slices mod 65521 (after the even substitution): row 18 has
an o4_2 entry affine in e3_3 (= -q/2 - 2s), a candidate chart pivot for eliminating one kernel coordinate w.
usage: core_small.py (no arguments)"""
import sys, os
sys.path.insert(0, 'swarm/M40'); sys.path.insert(0, '.')
from fractions import Fraction
from m40_engine import Model
import m40_red
PIVCOLS = ['o3_1', 'o4_1', 'o4_3', 'o4_0', 'o5_1', 'o5_2', 'o5_4', 'o5_0', 'o6_1', 'o6_4', 'o6_2', 'o5_3', 'o6_0', 'o7_3',
           'o6_3', 'o7_5', 'o7_1', 'o7_2', 'o7_0', 'o8_3', 'o8_2', 'o8_1']
CORE = ['o3_0', 'o3_2', 'o3_3', 'o4_2', 'Pp', 'q11']
p = 65521
M = Model(p, 9, verbose=False); cols = M.onames_all
for hgs in [(3, 5, 7), (1, 6, 1)]:
    B = M.build(*[Fraction(x) for x in hgs], verbose=False)
    ZERO = B['ctx'].from_dict({})
    A = [[d.get(c, ZERO) for c in cols] for (st, mon, d) in B['odd']]
    used = set()
    for c in PIVCOLS:
        j = cols.index(c)
        cand = [i for i in range(len(A)) if i not in used and A[i][j].is_constant() and not A[i][j].is_zero()]
        i = min(cand, key=lambda i: sum(len(x) for x in A[i])); used.add(i)
        pinv = pow(int(A[i][j].coefficient(0)), -1, p)
        for k in range(len(A)):
            if k != i and not A[k][j].is_zero():
                a = A[k][j]; A[k] = [A[k][t] - (a * pinv) * A[i][t] for t in range(len(cols))]
    left = [i for i in range(len(A)) if i not in used]
    Rd = m40_red.reduce_even(B, verbose=False)
    print(hgs, 'rows', left)
    for i in left:
        r = [m40_red.compose(A[i][cols.index(c)], Rd['esub']) for c in CORE]
        print('  row', i, [len(f) for f in r], ' o4_2 entry:', str(r[3])[:120])
