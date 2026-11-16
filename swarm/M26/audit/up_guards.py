"""M26 audit: which values of W = 2 g0 are excluded (declared units) by M25's job UP (par_umbpt.py)?

This is M25's par_umbpt.py with the export removed: it runs M25's engine (read-only import of swarm/M25/pjet2.py) on
X29's pointwise umbilic second jet (a,h,k,r,t) = (1,0,1,1,1) with g0 = W/2 symbolic and prints the automatically
declared guards (polynomials in g0).  Nothing is written outside swarm/M26.
Usage: swarm/sw run M26 swarm/M26/audit/up_guards.py --L 9 --p 65521
"""
import sys, time, argparse, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'M25'))
from pjet2 import *            # noqa
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--auto', type=int, default=10)
A = ap.parse_args()
p = A.p
core = ['k2', 'k3', 'h1', 'h2', 'h3', 'g1', 'g2']
spare = ['zz%d' % i for i in range(A.auto)]
units = [('zg', lambda g, E: g['g0'])]
E = Eng2(p, A.L, {'k0': 1, 'h0': 0, 'a0': 1}, ['g0'], core, units, extra_vars=['gd'] + spare, verbose=False)
E.spare_z = list(spare); E.auto_guard = A.auto
g0 = E.gen['g0']
E.val['k1'] = g0 + 2
E.val['a1'] = (E.c(4) - E.val['k1'] * 2 + 4 + g0 * 2) * pow(2, -1, p)
t0 = time.time()
for w in range(5, A.L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    print('after stage %d: eliminated %s; core %s; %d conditions (%.1fs)' % (w, el, E.core, len(E.conditions), time.time() - t0), flush=True)
print('GUARDS declared automatically at L = %d, p = %d:' % (A.L, p))
for z, q in E.auto_units:
    print('   ', str(q)[:400])
for m in E.guard_log:
    print('GUARD NOTE:', m[:400])
