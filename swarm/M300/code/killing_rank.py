"""NOT RUN: its run (13:48) was denied by the session's permission system and not retried (LANE.md).

M300 side check: the rank of the Jacobian of c_1..c_n (16 unknowns, as rigid_modp.py) at X64's Killing point
(r4_mod.KILLING_PAR, killing_point) for n up to NMAX.  rigid_modp.txt found rank 7 for n = 13..22, one less than
the codimension 8 of the Killing family (dimension 8 in the 16 unknowns): the tangent space of the solution set there
has dimension 9.  Do more rows raise the rank to 8?  Also: is the Killing family's tangent space (8 directions,
numerically: the kernel) the whole kernel?  Printed: the ranks, and the kernel dimension.
Usage: swarm/sw run M300 swarm/M300/code/killing_rank.py [NMAX] [primes...]
"""
import sys
import time
from fractions import Fraction

import numpy as np
from sympy.ntheory.residue_ntheory import sqrt_mod

T0 = time.time()
SRC = 'swarm/M300/code/rigid_modp.py'
src = open(SRC).read()
R = {'__name__': 'rigid_modp_head'}
exec(compile(src[:src.index("d = json.load(open('swarm/M132")], SRC, 'exec'), R)   # helpers only, no main
NMAX = R['N']
eng = R['eng']
primes = [int(a) for a in sys.argv[2:]] or [41, 53, 1000537]
print('X64 Killing point, rows c_1..c_%d, 16 unknowns' % NMAX, flush=True)
for p in primes:
    assert p % 4 == 1 and p > NMAX + 1
    ii = int(sqrt_mod(p - 1, p))
    H = {k: R['horner'](R['gpoly'](eng.DATA[k], p, ii)) for k in ('Q2', 'Qb2', 'ImQQ3', 'Xi')}
    TP = {}
    for k in ('Q2', 'Qb2', 'ImQQ3'):
        TP[k] = []
        R['flatten'](H[k], TP[k])
    kp = [Fraction(v) for v in ('-4/5', '-616/125', '3/10', '-1/5', '-11241/700', '2/5', '1/2')]
    ck = [v.numerator * pow(v.denominator, -1, p) % p for v in kp]
    q = (1 + 2 * ii) * pow(10, -1, p) % p
    qb = (1 - 2 * ii) * pow(10, -1, p) % p
    xk = [1, 1, (ii + 2 * q) % p, (-ii + 2 * qb) % p, q, qb, 2 * ii * q % p, -2 * ii * qb % p, 0]
    t = time.time()
    xik, _ = R['coeffs'](R['jets'](xk + ck, p)[:9], R['jets'](xk + ck, p)[9:], p, ii, H, TP)
    zero = all(int(xik[k][0]) == 0 for k in range(1, NMAX + 1))
    Jk = np.array([xik[k][1:] for k in range(1, NMAX + 1)])
    ranks = {n: R['rank_mod'](Jk[:n], p) for n in range(2, NMAX + 1, 2)}
    print('p = %d: c_k = 0 for k <= %d: %s; rank of c_1..c_n: %s; kernel dimension at n = %d: %d   (%.0f s)'
          % (p, NMAX, zero, ranks, NMAX, 16 - ranks[max(ranks)], time.time() - t), flush=True)
print('time %.0f s' % (time.time() - T0))
