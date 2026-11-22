"""X41 prior-art test (I3): census of the (h0, g0) in F_p^2 (h0 g0 != 0) over which Sigma_L (mode s0) is non-empty.

For each point: sigma.py's system (J(a) v = 0, v_s0 = 1) mod p, msolve [1] or not. Evidence for the size of the
projection Gamma_L of Sigma_L to the (h0, g0)-plane (expected about p points per curve component over F_p).
usage: sigcensus.py L p
"""
import sys, os, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)
from qslib import msolve
import sigma
import jrank

L, p = int(sys.argv[1]), int(sys.argv[2])
_cache = jrank.load(L)
sigma.load = lambda L_, suf='': _cache          # parse J once
t0 = time.time()
hits, noans, n = [], [], 0
work = os.path.join(HERE, 'runs', 'census_tmp_L%d_p%d.ms' % (L, p))
for h in range(0, p):
    for g in range(1, p):
        names, polys, av, cols = sigma.build(L, Fraction(h), Fraction(g), p, 's0')
        msolve.write_input(work, polys, p, names)
        ans = msolve.run_msolve(work, timeout=120, mode='g2', threads=1).answer
        n += 1
        if not ans.ok:
            noans.append((h, g))
        elif not ans.is_unit:
            hits.append((h, g))
for f in (work, work + '.out'):
    if os.path.exists(f):
        os.remove(f)
print('L=%d p=%d: %d points (h0 in F_p, g0 != 0), %d with Sigma non-empty, %d no answer; %.0fs' % (
    L, p, n, len(hits), len(noans), time.time() - t0))
print('hits:', hits)
print('no answer:', noans)
