"""M32 q2: the (AX)(i) system at a rational axis-type second jet (h0, g0, s0), s0 != 0, exactly over Q (qad.QAd):
after constant-pivot elimination, the conditions of nominal stage <= L in the remaining adapted variables.
Writes an msolve input over Q (runs/<tag>_L<L>.ms)."""
import sys, argparse, time, os
from qad import *
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--h0', default='1'); ap.add_argument('--g0', default='6'); ap.add_argument('--s0', default='1')
ap.add_argument('--tag', default='q2')
A = ap.parse_args()
t0 = time.time()
E = QAd(A.L, A.h0, A.g0, A.s0)
conds = E.run(verbose=True)
for st, f in conds:
    print('  stage %d: %d terms, degree %d, vars %s' % (st, len(f), f.total_degree(), E.used([f])))
path = os.path.join(HERE, 'runs', '%s_L%d.ms' % (A.tag, A.L))
vs = write_msolve_Q(path, E, [f for st, f in conds])
print('EXPORTED', os.path.relpath(path, os.path.join(HERE, '..', '..')), vs, '(%.1fs)' % (time.time() - t0))
