"""M42: for w = B - eps*e_nr3 (eps small): is the w-face of each stage-9 polynomial the nr3-free part of its B-face
(for all p, i.e. some nr3-free B-face monomial has a non-zero coefficient polynomial)?  And is the facial system's
torus zero set positive-dimensional (contains C5 with s1, s2, nr2, ni2 != 0)?  Exact (symbolic coefficients)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
B = (2, 4, 1, 3, 2)
for j, q in enumerate(load_sym()):
    fq, m = face(q, B)
    free = {e: cp for e, cp in fq.items() if e[3] == 0}
    # sub-face for w = B - eps e_nr3: minimal nr3-degree among B-face terms
    mn = min(e[3] for e in fq)
    print('poly %d: B-degree %d, B-face terms %d, nr3-free terms %d (min nr3-degree %d)' % (j, m, len(fq), len(free), mn))
# a point of C5 in the 4-torus: choose ni2 = 1, nr2 = 1, s1 = -1, s2 from 4 g0 s0 s2 + 96 nr2^2 ni2 - 3 g0 ni2^2 = 0, at p0
import random
for pt in [P0, (Fraction(3), Fraction(5), Fraction(7))]:
    h0, g0, s0 = pt
    for (nr2, ni2) in [(Fraction(1), Fraction(1)), (Fraction(2), Fraction(-3))]:
        s1 = -ni2; s2 = (3 * g0 * ni2 ** 2 - 96 * nr2 ** 2 * ni2) / (4 * g0 * s0)
        x = (s1, s2, nr2, Fraction(0), ni2)
        vals = []
        for q in specialise(load_sym(), pt):
            fq, m = face(q, B)
            v = sum(c * x[0] ** e[0] * x[1] ** e[1] * x[2] ** e[2] * x[3] ** e[3] * x[4] ** e[4] for e, c in fq.items())
            vals.append(v)
        print('p =', tuple(map(str, pt)), 'C5 point', tuple(map(str, x)), 'B-faces:', [str(v) for v in vals])
