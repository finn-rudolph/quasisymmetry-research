# Referee of X41 (Claude Opus 5.5), 2026-11-23: on h0 = 0 the top tail (-8 e_s7 + e_ni8) is an exact symmetry of the
# raw stage-11 conditions (M64's identity at h0 = 0). Is J11 injective MODULO the tail? Kernel vectors with v_s0 = 0 and
# the column ni8 removed (a slice of the tail orbits), random normalisation, all a free; prior's sigma.build (qexp's J).
# usage: iitail.py L p h0 g0 [g0 ...]
import sys, os
from fractions import Fraction
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
PRIOR = os.path.join(ROOT, 'swarm', 'X41', 'prior'); sys.path.insert(0, ROOT); sys.path.insert(0, PRIOR)
from qslib import msolve
import sigma, jrank
L, p, h = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
cache = jrank.load(L)
top_ni = 'ni%d' % (L - 3)
par, cols, rows = cache
sigma.load = lambda L_, suf='': (par, [c for c in cols if c != top_ni], rows)
for g in map(int, sys.argv[4:]):
    names, polys, av, cs = sigma.build(L, Fraction(h), Fraction(g), p, 'ii')
    assert top_ni not in cs and 's0' not in cs
    path = '/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad/iitail_%d_%d_%d.ms' % (p, h, g)
    msolve.write_input(path, polys, p, names)
    a = msolve.run_msolve(path, timeout=600, mode='g2', threads=1).answer
    print('L=%d p=%d (h0,g0)=(%d,%d) columns without s0, %s: %d cols, %d eqs: %s' % (
        L, p, h, g, top_ni, len(cs), len(polys), '[1]' if a.ok and a.is_unit else ('NO ANSWER' if not a.ok else 'NOT UNIT')), flush=True)
