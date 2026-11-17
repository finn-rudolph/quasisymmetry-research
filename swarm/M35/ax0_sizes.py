"""sizes and sanity of the pointwise crossing engine: Killing jets satisfy all conditions; sizes per stage"""
import sys, time
from fractions import Fraction
from pcross import *
L = int(sys.argv[1]); vac = int(sys.argv[2]) if len(sys.argv) > 2 else 0
par = dict(h0=1, g0=6, s0=0, p0=Fraction(1, 2), l0=Fraction(-1, 3))
T = L
dev = ['s%d' % n for n in range(1, T)] + ['nr%d' % n for n in range(2, T + 1)] + ['ni%d' % n for n in range(2, T + 1)]
t0 = time.time()
SB, LS, info = crossing(L, par, vac=bool(vac), extra_zero=dev, verbose=False)
cs = conditions(SB, LS, L)
print('stage %d, vac=%d: Killing jets: %d non-zero conditions (must be 0)  (%.1f s)' % (L, vac, len(cs), time.time() - t0), flush=True)
t0 = time.time()
SB, LS, info = crossing(L, par, vac=bool(vac), n2zero=True, verbose=False)
cs = conditions(SB, LS, L)
by = {}
for n, nm, r, f in cs:
    by.setdefault(n, []).append(len(f))
print('stage %d, vac=%d, s0 = 0, n2 = 0: conditions per level (count, max terms):' % (L, vac), {n: (len(v), max(v)) for n, v in by.items()}, '(%.1f s)' % (time.time() - t0), flush=True)
