"""X29's pointwise umbilic slice with W free: second jet (a,h,k,r,t) = (1,0,1,1,1), i.e. h0 = 0 (h', h'', ... FREE), a0 = 1,
s0 = 1, k' = 2 + g (from r = 1), and g = W/2 SYMBOLIC.  Engine to nominal stage L; pivots that are polynomials in g are
declared as units automatically (finitely many exceptional values of W, printed).  Exports the saturated system."""
import sys, time, argparse, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pjet2 import *
from slice import write_msolve
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=10)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--auto', type=int, default=10)
ap.add_argument('--tag', default='umbptW')
A = ap.parse_args()
p = A.p
core = ['k2', 'k3', 'h1', 'h2', 'h3', 'g1', 'g2']
spare = ['zz%d' % i for i in range(A.auto)]
units = [('zg', lambda g, E: g['g0'])]
E = Eng2(p, A.L, {'k0': 1, 'h0': 0, 'a0': 1}, ['g0'], core, units, extra_vars=['gd'] + spare, verbose=True)
E.spare_z = list(spare); E.auto_guard = A.auto
g0 = E.gen['g0']
E.val['k1'] = g0 + 2
# (E0) at k0 = 1, h0 = 0, a0 = 1, s0 = 1:  2 a1 = 4 s - 2 k1 a + 4 a + (1 + a^2) g
E.val['a1'] = (E.c(4) - E.val['k1'] * 2 + 4 + g0 * 2) * pow(2, -1, p)
t0 = time.time()
for w in range(5, A.L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    print('   after stage %d: eliminated %s; core %s; pending %s; %d conditions (%.1fs)' % (w, el, E.core, E.pending, len(E.conditions), time.time() - t0), flush=True)
conds = E.clean_conditions()
print('conditions: %d, terms %s' % (len(conds), [len(f) for st, f in conds]), flush=True)
print('GUARDS declared automatically (polynomials in g0 expected):')
for z, q in E.auto_units:
    print('   ', str(q)[:300])
for m in E.guard_log:
    print('GUARD NOTE:', m[:300])
prod = E.one
for z, fj in E.units:
    prod = prod * fj
path = 'swarm/M25/runs/%s_L%d.ms' % (A.tag, A.L)
vs = write_msolve(path, E, list(conds) + [(0, prod * E.gen['gd'] - 1)], p)
print('EXPORTED', path, 'variables', vs, flush=True)
