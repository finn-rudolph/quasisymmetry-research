"""X40 prior test 1: pointwise (AX)-type line system of M25 at a point of the symmetry line with a0 SYMBOLIC
(h0, g0, s0 fixed integers mod p, k0 = 1), nominal stage L. Same engine as swarm/M25/par_pt.py (pjet2.Eng2, guards
in a0 declared automatically); output into swarm/X40/prior/. Also exports the crossing system a0 = 0 (slice.setup).
Usage: t1_export.py L h0 g0 s0 p
"""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'M25'))
from pjet2 import *
from slice import write_msolve, setup, dedupe

L, h0n, g0n, s0n, p = (int(x) for x in sys.argv[1:6])
out = os.environ.get('X40_OUT', os.path.dirname(os.path.abspath(__file__)))
tag = 'L%d_%d_%d_%d_p%d' % (L, h0n, g0n, s0n, p)

# (1) a0 symbolic
core = ['k1', 'k2', 'k3', 'h1', 'h2', 'h3', 'g1', 'g2']
spare = ['zz%d' % i for i in range(12)]
num = {'k0': 1, 'h0': h0n % p, 'g0': g0n % p}
E = Eng2(p, L, num, ['a0'], core, [], extra_vars=['gd'] + spare, verbose=False)
E.params = ['a0']
E.spare_z = list(spare); E.auto_guard = 12; E.auto_guard_params_only = True
s0 = E.c(s0n)
h0, a0, g0, k1 = E.val['h0'], E.val['a0'], E.val['g0'], E.val['k1']
E.val['a1'] = (s0 * 4 - h0 * 4 + (h0 * h0 + 1) * a0 * 4 + (a0 * a0 + 1) * g0 - k1 * a0 * 2) * pow(2, -1, p)
t0 = time.time()
for w in range(5, L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    print('a0 sym: after stage %d: eliminated %s; core %s; pending %s; %d conditions (%.1fs)'
          % (w, el, E.core, E.pending, len(E.conditions), time.time() - t0), flush=True)
conds = E.clean_conditions()
print('a0 sym: conditions %d, terms %s' % (len(conds), [len(f) for st, f in conds]))
print('a0 sym: guards (units declared automatically):')
for z, q in E.auto_units:
    print('    ', z, str(q)[:200])
prod = E.one
for z, fj in E.units:
    prod = prod * fj
path = os.path.join(out, 't1_asym_%s.ms' % tag)
# guard variable first so that msolve -e 1 eliminates it (closure of the regular part)
conds2 = list(conds) + ([(0, prod * E.gen['gd'] - 1)] if E.units else [])
vs = write_msolve(path, E, conds2, p)
# reorder: gd first, then a0, then the rest
txt = open(path).read().split('\n')
names = txt[0].split(',')
order = [n for n in ['gd', 'a0'] if n in names] + [n for n in names if n not in ('gd', 'a0')]
txt[0] = ','.join(order)
open(path, 'w').write('\n'.join(txt))
print('EXPORTED', path, 'variables', order, flush=True)

# (2) crossing a0 = 0
E0 = setup(p, L, h0n, 0, g0n, s0n, verbose=False)
for w in range(5, L + 1):
    E0.solve_stage(w)
    el = E0.solve_core_linear()
    print('a0 = 0: after stage %d: eliminated %s; core %s; pending %s; %d conditions'
          % (w, el, E0.core, E0.pending, len(E0.conditions)), flush=True)
c0 = dedupe(E0.conditions, p)
path0 = os.path.join(out, 't1_a0_%s.ms' % tag)
vs0 = write_msolve(path0, E0, c0, p)
print('EXPORTED', path0, 'variables', vs0, 'conditions', len(c0), flush=True)
