# Referee of X41 (Claude Opus 5.5), 2026-11-23. Census of the full normalized Gamma11 over F_p (prior-art driver
# swarm/X41/prior/sigcensus.py, temp files in a scratch dir): for every (h0, g0) in F_p^2 with g0 != 0, is
# {J_L(h0, g0, a) v = 0, v_s0 = 1} (qexp's J, prior/runs/J_L<L>.json.gz; all a free) non-empty over the closure of F_p?
# usage: census.py L p scratchdir [hmin hmax [mode]]   mode s0 (default) or ii (column s0 removed, random
# normalisation: kernels with v_s0 = 0; on h0 = 0 the top tail is a kernel, the positive control)
import sys, os, time
from fractions import Fraction
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
PRIOR = os.path.join(ROOT, 'swarm', 'X41', 'prior')
sys.path.insert(0, ROOT); sys.path.insert(0, PRIOR)
from qslib import msolve
import sigma, jrank
L, p, scratch = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
hmin, hmax = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, p)
mode = sys.argv[6] if len(sys.argv) > 6 else 's0'
_cache = jrank.load(L)
sigma.load = lambda L_, suf='': _cache
t0 = time.time(); hits, noans, n = [], [], 0
work = os.path.join(scratch, 'census_L%d_p%d_%d_%s.ms' % (L, p, hmin, mode))
for h in range(hmin, hmax):
    for g in range(1, p):
        names, polys, av, cols = sigma.build(L, Fraction(h), Fraction(g), p, mode)
        msolve.write_input(work, polys, p, names)
        ans = msolve.run_msolve(work, timeout=300, mode='g2', threads=1).answer
        n += 1
        if not ans.ok: noans.append((h, g))
        elif not ans.is_unit: hits.append((h, g)); print('hit', h, g, flush=True)
print('mode %s L=%d p=%d h in [%d,%d): %d points (g0 != 0), %d with Sigma non-empty, %d no answer; %.0fs' % (
    mode, L, p, hmin, hmax, n, len(hits), len(noans), time.time() - t0))
print('hits:', hits); print('no answer:', noans)
