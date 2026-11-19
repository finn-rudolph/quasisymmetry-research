"""M49: checks of m49lib.Engine against M46's code (m46lib/locmult/reduce3, copied): the shifted chart polynomials
at a rational point, the reduced rows psi, and the Hilbert function.  usage: test_engine.py [h,g,s]"""
import sys, time
from fractions import Fraction
import numpy as np
import m49lib
from m49lib import Engine, P, frac

t0 = time.time()
E = Engine()
print('tables %.1fs: sources %d, coefficient terms %d, expansion entries %d' % (time.time() - t0, E.nsrc, len(E.csrc), len(E.esrc)))
p = tuple(Fraction(v) for v in (sys.argv[1] if len(sys.argv) > 1 else '1,-2,3/2').split(','))
res = tuple(frac(c.numerator, c.denominator) for c in p)
t1 = time.time()
Phi = E.shifted(*res)
print('shifted %.3fs' % (time.time() - t1))
t1 = time.time()
psi, (Y1, Y3), det = E.reduced(*res)
M = E.macaulay3(psi)
print('reduced + macaulay %.3fs, M shape' % (time.time() - t1), M.shape)
for order in ('Ds', 'dp', 'lex'):
    t1 = time.time()
    rk, piv, free, C = E.rref(M, order)
    hf = [sum(1 for i in free if E.deg3[i] == d) for d in range(8)]
    print(order, 'rank', rk, 'free', len(free), 'free columns by degree', hf, '%.3fs' % (time.time() - t1))
    if order == 'Ds':
        print('  standard monomials (sig,y2,y4):', [''.join(map(str, E.M3[i])) for i in free])
# ---- against M46
from m46lib import load_core, chart_nr2
from locmult import shifted
F = load_core()
z = [-32 / p[1], Fraction(0), Fraction(0), 32 / p[1]]
bad = 0
for j in range(19):
    sh = shifted(chart_nr2(F[j], p), z)
    mine = Phi[j]
    seen = np.zeros(len(E.M5), dtype=bool)
    for k, c in sh.items():
        if sum(k) <= 7:
            i = E.i5[k]
            seen[i] = True
            if frac(c.numerator, c.denominator) != int(mine[i]):
                bad += 1
    if mine[~seen].any():
        bad += 1
print('shifted polynomials vs M46 locmult.shifted (19 rows, degree <= 7): mismatches', bad, '%.1fs' % (time.time() - t0))
from reduce3 import reduced
t1 = time.time()
psi46, names, subs = reduced('nr2', z, p, list(range(19)), [0, 2], [1, 3], 7, P)
bad = 0
for a, b in zip(psi46, psi):
    v = np.zeros(120, dtype=np.int64)
    for k, c in a.items():
        v[E.i3[k]] = c
    if (v != b).any():
        bad += 1
print('reduced rows psi vs M46 reduce3.reduced: names', names, 'mismatching rows', bad, '(M46 engine %.1fs)' % (time.time() - t1))
