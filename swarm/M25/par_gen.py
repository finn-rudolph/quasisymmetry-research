"""Generic branch, parametric: k0 = 1; parameters among (h0, a0, g0, s0) symbolic (--sym), the others numeric (--pars);
units: g0, a0, a0 +- i, s0, h0.  Engine to nominal stage L; exports the z-free conditions (+ saturation by the units) as an
msolve input; optionally runs msolve.  Expected: unit ideal at nominal stage 10."""
import sys, time, random, argparse, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pjet2 import *
from slice import write_msolve, run_msolve
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=10)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--pars', default='5,7,11,13')      # h0,a0,g0,s0 for the non-symbolic ones
ap.add_argument('--sym', default='s0')
ap.add_argument('--timeout', type=int, default=3000)
ap.add_argument('--tag', default='pgen')
ap.add_argument('--msolve', type=int, default=0)
ap.add_argument('--out', default='')
A = ap.parse_args()
p = A.p
vals = dict(zip(('h0', 'a0', 'g0', 's0'), [int(v) for v in A.pars.split(',')]))
sym = [n for n in A.sym.split(',') if n]
num = {'k0': 1}
for n in ('h0', 'a0', 'g0'):
    if n not in sym:
        num[n] = vals[n]
print('generic parametric: p=%d numeric %s symbolic %s' % (p, {n: vals[n] for n in vals if n not in sym}, sym), flush=True)
core = ['k1', 'k2', 'k3', 'h1', 'h2', 'h3', 'g1', 'g2']
units = []
if 'g0' in sym:
    units.append(('zg', lambda g, E: g['g0']))
if 'a0' in sym:
    units += [('za', lambda g, E: g['a0']), ('zp', lambda g, E: g['a0'] + E.I), ('zm', lambda g, E: g['a0'] - E.I)]
if 's0' in sym:
    units.append(('zs', lambda g, E: g['s0']))
if 'h0' in sym:
    units.append(('zh', lambda g, E: g['h0']))
jetpars = [n for n in sym if n != 's0']
E = Eng2(p, A.L, num, jetpars, core, units, extra_vars=['s0', 'gd'], verbose=True)
E.params = list(sym)
s0 = E.gen['s0'] if 's0' in sym else E.c(vals['s0'])
h0, a0, g0, k1 = E.val['h0'], E.val['a0'], E.val['g0'], E.val['k1']
E.val['a1'] = (s0 * 4 - h0 * 4 + (h0 * h0 + 1) * a0 * 4 + (a0 * a0 + 1) * g0 - k1 * a0 * 2) * pow(2, -1, p)
t0 = time.time()
for w in range(5, A.L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    print('   after stage %d: eliminated %s; core %s; pending %s; %d conditions (%.1fs)' % (w, el, E.core, E.pending, len(E.conditions), time.time() - t0), flush=True)
conds = E.clean_conditions()
print('conditions: %d, terms %s, degrees %s' % (len(conds), [len(f) for st, f in conds], [f.total_degree() for st, f in conds]), flush=True)
for m in E.guard_log:
    print('GUARD NOTE:', m)
cl = list(conds)
if E.units:
    prod = E.one
    for z, fj in E.units:
        prod = prod * fj
    cl.append((0, prod * E.gen['gd'] - 1))
path = A.out or 'swarm/M25/runs/%s_L%d.ms' % (A.tag, A.L)
vs = write_msolve(path, E, cl, p)
print('EXPORTED', path, ' variables', vs, flush=True)
if A.msolve:
    rc, dt, txt = run_msolve(path, timeout=A.timeout)
    print('msolve: rc %d %.1fs -> %s' % (rc, dt, txt.strip().replace('\n', ' ')[-70:]), flush=True)
