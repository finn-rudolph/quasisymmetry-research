"""M32 ad1: look at the stage-by-stage conditions at an axis-type slice (h0, g0) with s0 symbolic or numeric, in M27's
adapted variables (ad_gen.gen).  Prints per stage: number of new conditions, their variables and degrees."""
import sys, argparse, time
from ad_gen import *
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--h0', type=int, default=1)
ap.add_argument('--g0', type=int, default=6)
ap.add_argument('--s0', default='sym')
ap.add_argument('--elim', type=int, default=1)
ap.add_argument('--maxlevel', type=int, default=10**6)
ap.add_argument('--show', type=int, default=0)
A = ap.parse_args()
t0 = time.time()
E, info = gen(A.L, A.p, A.h0, A.g0, A.s0 if A.s0 == 'sym' else int(A.s0), maxlevel=A.maxlevel, elim=bool(A.elim), verbose=True)
print('total conditions', len(E.conditions), 'core left', E.core, 'pending', E.pending, '(%.1fs)' % (time.time() - t0))
for st, f in E.conditions:
    print('  stage', st, desc(E, f))
    if A.show and len(f) <= A.show:
        print('      ', f)
