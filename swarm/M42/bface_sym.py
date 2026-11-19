"""M42: B- and A-face initial forms of the symbolic stage-9 core: coefficient polynomials in (h0, g0, s0)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
import sympy as sp
h0, g0, s0 = sp.symbols('h0 g0 s0')
sym = load_sym()
def cpoly(cp):
    return sum(sp.Rational(v.numerator, v.denominator) * h0**a * g0**b * s0**c for (a, b, c), v in cp.items())
for w in [(2, 3, 2, 3, 2), (2, 4, 1, 3, 2)]:
    print('weight', w)
    for i, q in enumerate(sym):
        fq, m = face(q, w)
        cs = [sp.factor(cpoly(cp)) for e, cp in sorted(fq.items())]
        degs = [sp.Poly(cpoly(cp), h0, g0, s0).total_degree() for e, cp in fq.items()]
        print('  poly %d: max %d, %d terms, coeff tdeg in params %s' % (i, m, len(fq), sorted(set(degs))))
        if len(fq) <= 3 or i == 2:
            for e, c in zip(sorted(fq), cs):
                print('     ', e, c)
