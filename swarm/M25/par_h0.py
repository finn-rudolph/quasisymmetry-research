"""Umbilic line (h = 0 on l), parametric: k0 = 1; parameters among (a0, g0, s0) symbolic (others via --num);
units: g0, a0, a0 +- i, s0.  Engine to nominal stage L; msolve on the z-free conditions, saturated by the units."""
import sys, time, random, argparse
from pjet2 import *
from slice import write_msolve, run_msolve
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--num', default='')
ap.add_argument('--timeout', type=int, default=900)
ap.add_argument('--tag', default='ph0')
ap.add_argument('--msolve', type=int, default=1)
ap.add_argument('--guard', type=int, default=1)
A = ap.parse_args()
p = A.p
num = {'k0': 1}
for j in range(A.L):
    num['h%d' % j] = 0
spec = {}
if A.num:
    for it in A.num.split(','):
        n, v = it.split('='); spec[n] = int(v)
params = [n for n in ('a0', 'g0', 's0') if n not in spec]
for n in ('a0', 'g0'):
    if n in spec: num[n] = spec[n]
print('umbilic parametric: p=%d specialised %s parameters %s' % (p, spec, params), flush=True)
core = ['k1', 'k2', 'k3', 'g1', 'g2']
units = []
if 'g0' in params: units.append(('zg', lambda g, E: g['g0']))
if 'a0' in params:
    units.append(('za', lambda g, E: g['a0']))
    units.append(('zp', lambda g, E: g['a0'] + E.I))
    units.append(('zm', lambda g, E: g['a0'] - E.I))
if 's0' in params: units.append(('zs', lambda g, E: g['s0']))
jetpars = [n for n in params if n != 's0']
E = Eng2(p, A.L, num, jetpars, core, units, extra_vars=['s0', 'gd'], verbose=True)
E.params = list(params)
s0 = E.gen['s0'] if 's0' in params else E.c(spec['s0'])
a0, g0, k1 = E.val['a0'], E.val['g0'], E.val['k1']
E.val['a1'] = (s0 * 4 + a0 * 4 + (a0 * a0 + 1) * g0 - k1 * a0 * 2) * pow(2, -1, p)
t0 = time.time()
for w in range(5, A.L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    print('   after stage %d: eliminated %s; core %s; pending %s; %d conditions (%.1fs)' % (w, el, E.core, E.pending, len(E.conditions), time.time() - t0), flush=True)
conds = E.clean_conditions()
print('conditions: %d, terms %s, degrees %s' % (len(conds), [len(f) for st, f in conds], [f.total_degree() for st, f in conds]), flush=True)
for m in E.guard_log:
    print('GUARD NOTE:', m)
if A.msolve:
    cl = list(conds)
    if A.guard and E.units:
        prod = E.one
        for z, fj in E.units:
            prod = prod * fj
        cl.append((0, prod * E.gen['gd'] - 1))
    path = 'swarm/M25/runs/%s_L%d.ms' % (A.tag, A.L)
    vs = write_msolve(path, E, cl, p)
    rc, dt, txt = run_msolve(path, timeout=A.timeout)
    print('msolve: vars %s rc %d %.1fs -> %s' % (vs, rc, dt, txt.strip().replace('\n', ' ')[-70:]), flush=True)
