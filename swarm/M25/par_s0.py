"""Zero-strain branch, parametric: k0 = 1; (h0, a0, g0) parameters (symbolic, or numeric via --num);
a(x) from the ODE; engine to nominal stage L; Rabinowitsch tests of U_re, U_im.
Guards (units): g0, a0, h0, a0 +- i, 8 h0 + g0 (+ any passed by --units as polynomials in h0,a0,g0)."""
import sys, time, random, subprocess, os, argparse
from pjet2 import *
from slice import write_msolve, run_msolve

ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--num', default='')            # e.g. h0=6,a0=20 : parameters specialised to numbers
ap.add_argument('--timeout', type=int, default=900)
ap.add_argument('--tag', default='ps0')
ap.add_argument('--msolve', type=int, default=1)
ap.add_argument('--guard', type=int, default=0)  # 1: saturate by the product of the units in the Rabinowitsch run
A = ap.parse_args()
p = A.p
num = {'k0': 1}
if A.num:
    for it in A.num.split(','):
        n, v = it.split('='); num[n] = int(v)
params = [n for n in ('h0', 'a0', 'g0') if n not in num]
print('zero-strain parametric: p=%d numeric %s parameters %s' % (p, num, params), flush=True)
core = ['k1', 'h1', 'g1', 'k2', 'h2', 'g2', 'k3', 'h3']
def val(E, n):
    return E.gen[n] if n in params else E.c(num[n])
units = []
if 'g0' in params: units.append(('zg', lambda g, E: g['g0']))
if 'a0' in params:
    units.append(('za', lambda g, E: g['a0']))
    units.append(('zp', lambda g, E: g['a0'] + E.I))
    units.append(('zm', lambda g, E: g['a0'] - E.I))
if 'h0' in params: units.append(('zh', lambda g, E: g['h0']))
if 'h0' in params or 'g0' in params:
    units.append(('ze', lambda g, E: val(E, 'h0') * 8 + val(E, 'g0')))
E = Eng2(p, A.L, num, params, core, units, extra_vars=['tt', 'gd'], verbose=True)
E.strain_zero = True
t0 = time.time()
for w in range(5, A.L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    print('   after stage %d: eliminated %s; core %s; pending %s; %d conditions (%.1fs)' % (w, el, E.core, E.pending, len(E.conditions), time.time() - t0), flush=True)
conds = E.clean_conditions()
print('conditions: %d, terms %s, degrees %s' % (len(conds), [len(f) for st, f in conds], [f.total_degree() for st, f in conds]), flush=True)
for m in E.guard_log:
    print('GUARD NOTE:', m)
kx = E.taylor('k%d', 3); hx = E.taylor('h%d', 3); gx = E.taylor('g%d', 2)
ax = E.a_series_zero_strain(kx, hx, gx, 2)
a_0, a_1, a_2 = ax[0], ax[1], ax[2] * 2
k_0, k_1, h_0, h_1 = E.val['k0'], E.val['k1'], E.val['h0'], E.val['h1']
Ure = E.clear_z(a_1 * h_0 * (-2) + (k_0 * k_0 - h_0 * h_0 - k_1) + (k_0 * h_0 * 2 - h_1) * a_0)
Uim = E.clear_z(-a_2 + a_1 * k_0 * 2 + (k_0 * h_0 * 2 - h_1) - (k_0 * k_0 - h_0 * h_0 - k_1) * a_0)
print('targets: U_re terms', len(Ure), 'U_im terms', len(Uim), flush=True)
if A.msolve:
    tt = E.gen['tt']
    base = [f for st, f in conds]
    extra = []
    if A.guard:
        prod = E.one
        for z, fj, rel in E.units:
            prod = prod * fj
        extra = [prod * E.gen['gd'] - 1]
    for nm, U in (('U_re', Ure), ('U_im', Uim)):
        cl = [(0, f) for f in base] + [(0, U * tt - 1)] + [(0, f) for f in extra]
        path = 'swarm/M25/runs/%s_%s_L%d.ms' % (A.tag, nm, A.L)
        vs = write_msolve(path, E, cl, p)
        rc, dt, txt = run_msolve(path, timeout=A.timeout)
        print('   Rabinowitsch %s: vars %s rc %d %.1fs -> %s' % (nm, vs, rc, dt, txt.strip().replace('\n', ' ')[-60:]), flush=True)
