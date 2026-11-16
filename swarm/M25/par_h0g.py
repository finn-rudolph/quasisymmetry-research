"""Umbilic line (h = 0 on l) with automatic guards: variables that occur linearly are eliminated, the factors of
non-unit pivots are declared as units (guards; each guard is a sub-branch 'guard = 0 identically on the line').
k0 = 1; parameters (a0, g0, s0) numeric or symbolic (--sym).  Exports the reduced system (saturated by all units)."""
import sys, time, random, argparse, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pjet2 import *
from slice import write_msolve, run_msolve
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--pars', default='7,11,13')        # a0, g0, s0
ap.add_argument('--sym', default='')
ap.add_argument('--auto', type=int, default=10)
ap.add_argument('--tag', default='h0g')
ap.add_argument('--msolve', type=int, default=1)
ap.add_argument('--timeout', type=int, default=600)
ap.add_argument('--maxlevel', type=int, default=10**6)
A = ap.parse_args()
p = A.p
vals = dict(zip(('a0', 'g0', 's0'), [int(v) for v in A.pars.split(',')]))
sym = [n for n in A.sym.split(',') if n]
num = {'k0': 1}
for j in range(A.L):
    num['h%d' % j] = 0
for n in ('a0', 'g0'):
    if n not in sym: num[n] = vals[n]
core = ['k1', 'k2', 'k3', 'g1', 'g2']
units = []
if 'g0' in sym: units.append(('zg', lambda g, E: g['g0']))
if 'a0' in sym:
    units += [('za', lambda g, E: g['a0']), ('zp', lambda g, E: g['a0'] + E.I), ('zm', lambda g, E: g['a0'] - E.I)]
if 's0' in sym: units.append(('zs', lambda g, E: g['s0']))
spare = ['zz%d' % i for i in range(A.auto)]
jetpars = [n for n in sym if n != 's0']
E = Eng2(p, A.L, num, jetpars, core, units, extra_vars=['s0', 'gd'] + spare, verbose=True)
E.params = list(sym)
E.spare_z = list(spare); E.auto_guard = A.auto
E.max_level = A.maxlevel
s0 = E.gen['s0'] if 's0' in sym else E.c(vals['s0'])
a0, g0, k1 = E.val['a0'], E.val['g0'], E.val['k1']
E.val['a1'] = (s0 * 4 + a0 * 4 + (a0 * a0 + 1) * g0 - k1 * a0 * 2) * pow(2, -1, p)
t0 = time.time()
for w in range(5, A.L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    order = sorted(E.pending + E.core, key=lambda n: (-jet_stage(n), n))
    order = [n for n in order if n not in ('k1',)]
    el2 = E.solve_core_auto(order)
    conds = E.clean_conditions()
    print('   after stage %d: eliminated %s + %s; core %s; pending %s; %d conditions, terms %s, degrees %s (%.1fs)'
          % (w, el, el2, E.core, E.pending, len(conds), [len(f) for st, f in conds][:12], [f.total_degree() for st, f in conds][:12], time.time() - t0), flush=True)
print('GUARDS (units declared automatically):')
for z, q in E.auto_units:
    sq = str(q)
    print('   ', sq if len(sq) < 300 else '%d terms in %s' % (len(q), [v for v, dd in zip(E.names, q.degrees()) if dd]))
prod = E.one
for z, fj in E.units:
    prod = prod * fj
cl = list(E.conditions) + ([(0, prod * E.gen['gd'] - 1)] if E.units else [])
path = 'swarm/M25/runs/%s_L%d.ms' % (A.tag, A.L)
vs = write_msolve(path, E, cl, p)
print('EXPORTED', path, 'variables', vs, flush=True)
if A.msolve:
    rc, dt, txt = run_msolve(path, timeout=A.timeout)
    print('msolve: rc %d %.1fs -> %s' % (rc, dt, txt.strip().replace('\n', ' ')[-70:]), flush=True)
