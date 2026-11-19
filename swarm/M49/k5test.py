"""M49: the 5-variable functionals Lam_s = lam_s o rho at one parameter point and the modular check of the
certificate conditions (a), (b), (n) of m49lib.check_k5.  usage: k5test.py [h,g,s] [order=lex]"""
import sys, time
from fractions import Fraction
import numpy as np
import m49lib
from m49lib import Engine, frac
E = Engine()
p = tuple(Fraction(v) for v in (sys.argv[1] if len(sys.argv) > 1 else '1,-2,3/2').split(','))
order = sys.argv[2] if len(sys.argv) > 2 else 'lex'
res = tuple(frac(c.numerator, c.denominator) for c in p)
t0 = time.time()
K5, free, Phi = m49lib.k5_at(E, *res, order=order)
print('p =', [str(c) for c in p], 'order', order, ': K5 %s, non-zero entries %d (of which unit entries 38), %.2fs' % (K5.shape, int((K5 != 0).sum()), time.time() - t0))
print('violations: (b) Lam_s(Phi_j) %d, (a) closedness %d, (n) normalisation %d   %.2fs' % (m49lib.check_k5(E, K5, free, Phi) + (time.time() - t0,)))
K5b = K5.copy(); K5b[100, 3] = (K5b[100, 3] + 1) % m49lib.P
print('negative control (one entry changed): violations', m49lib.check_k5(E, K5b, free, Phi))
