"""Degree of regularity of a semi-regular system with the given degrees (generic heuristic), and monomial counts."""
from math import comb
import sys
def dreg(degs, n, top=400):
    # coefficients of prod(1-z^d)/(1-z)^n
    c = [comb(k + n - 1, n - 1) for k in range(top)]
    for d in degs:
        c = [c[k] - (c[k - d] if k >= d else 0) for k in range(top)]
    for k, x in enumerate(c):
        if x <= 0:
            return k
    return None
for label, n, base in (('A: 6 free + z', 7, [3]), ('B: 7 free + z', 8, [4]), ('5 free + z', 6, [3])):
    for K in range(6, 14):
        degs = base + [11 + 3 * (k - 1) for k in range(1, K + 1)]
        D = dreg(degs, n)
        print(label, 'K', K, 'D_reg', D, 'monomials of degree <= D:', comb(D + n, n) if D else None)
