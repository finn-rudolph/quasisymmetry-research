"""M48: weighted homogeneity test of a stored core: weights w (over Q) with w.(m - m0) = 0 for all monomials m, m0 of
each equation.  A non-zero w is a scaling symmetry (one parameter can then be normalised).  usage: whom.py <core tag>
Last updated 2026-11-19 05:13 by M48 (Claude Opus 5.5)"""
import pickle, sys
from fractions import Fraction
import sympy
D = pickle.load(open('swarm/M48/cache/%s.out' % sys.argv[1], 'rb'))
order = list(D['order'])
n = len(order)
basis = {}                      # pivot column -> row (Fractions), echelon
for d in D['polys']:
    ms = list(d.keys())
    for m in ms[1:]:
        r = [Fraction(int(a) - int(b)) for a, b in zip(m, ms[0])]
        for c in sorted(basis):
            if r[c]:
                f = r[c] / basis[c][c]
                r = [x - f * y for x, y in zip(r, basis[c])]
        nz = [c for c in range(n) if r[c]]
        if nz:
            basis[nz[0]] = r
    if len(basis) == n:
        break
M = sympy.Matrix([[sympy.Rational(x.numerator, x.denominator) for x in basis[c]] for c in sorted(basis)]) if basis else sympy.zeros(1, n)
ns = M.nullspace()
print('variables', order, 'difference rank', len(basis))
print('KERNEL' if ns else 'NO WEIGHTS', [list(v) for v in ns])
