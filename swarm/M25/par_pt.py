"""Pointwise slices with symbolic parameters and automatic PARAMETER guards (general second-jet point, including the
strata a = 0 (axis type) and h = 0 at the point).  k0 = 1; each of h0, a0, g0, s0 is an integer or the word 'sym'.
Pivots that are polynomials in the symbolic parameters only are declared as units (printed: finitely many hypersurfaces
in parameter space on which the run says nothing).  Exports the system saturated by all units."""
import sys, time, argparse, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pjet2 import *
from slice import write_msolve
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=10)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--h0', default='3'); ap.add_argument('--a0', default='0'); ap.add_argument('--g0', default='5'); ap.add_argument('--s0', default='sym')
ap.add_argument('--auto', type=int, default=12)
ap.add_argument('--tag', default='pt')
A = ap.parse_args()
p = A.p
spec = {'h0': A.h0, 'a0': A.a0, 'g0': A.g0, 's0': A.s0}
sym = [n for n in spec if spec[n] == 'sym']
num = {'k0': 1}
for n in ('h0', 'a0', 'g0'):
    if n not in sym: num[n] = int(spec[n])
core = ['k1', 'k2', 'k3', 'h1', 'h2', 'h3', 'g1', 'g2']
spare = ['zz%d' % i for i in range(A.auto)]
units = []
E = Eng2(p, A.L, num, [n for n in sym if n != 's0'], core, units, extra_vars=['s0', 'gd'] + spare, verbose=True)
E.params = list(sym)
E.spare_z = list(spare); E.auto_guard = A.auto; E.auto_guard_params_only = True
s0 = E.gen['s0'] if 's0' in sym else E.c(int(spec['s0']))
h0, a0, g0, k1 = E.val['h0'], E.val['a0'], E.val['g0'], E.val['k1']
E.val['a1'] = (s0 * 4 - h0 * 4 + (h0 * h0 + 1) * a0 * 4 + (a0 * a0 + 1) * g0 - k1 * a0 * 2) * pow(2, -1, p)
print('pointwise parametric: p=%d  h0=%s a0=%s g0=%s s0=%s  L=%d' % (p, A.h0, A.a0, A.g0, A.s0, A.L), flush=True)
t0 = time.time()
for w in range(5, A.L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    print('   after stage %d: eliminated %s; core %s; pending %s; %d conditions (%.1fs)' % (w, el, E.core, E.pending, len(E.conditions), time.time() - t0), flush=True)
conds = E.clean_conditions()
print('conditions: %d, terms %s' % (len(conds), [len(f) for st, f in conds]), flush=True)
print('PARAMETER GUARDS (units declared automatically):')
for z, q in E.auto_units:
    print('   ', str(q)[:300])
prod = E.one
for z, fj in E.units:
    prod = prod * fj
path = 'swarm/M25/runs/%s_L%d.ms' % (A.tag, A.L)
vs = write_msolve(path, E, list(conds) + ([(0, prod * E.gen['gd'] - 1)] if E.units else []), p)
print('EXPORTED', path, 'variables', vs, flush=True)
