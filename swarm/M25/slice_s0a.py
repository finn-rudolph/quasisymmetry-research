"""Zero-strain branch, sub-branch S.a (U_re != 0).  k0 = 1; (h0, a0, g0) numeric or symbolic (--sym);
core variable u1 := 2 k U_re replaces h1 (h1 affine in k1, u1; pivot a0); u1 is a UNIT; further pivots are declared as
units automatically (guards, printed).  Engine to nominal stage L; is the system inconsistent?
(2k U_re = -4k^2 h a - 8h^3 a - 2h g a^2 + 2k^3 + 6k h^2 + 4k' h a - 2k h' a - 2k k' - 2h g.)"""
import sys, time, random, argparse
from pjet2 import *
from slice import write_msolve, run_msolve
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--pars', default='6,20,29')         # h0,a0,g0 values for the non-symbolic ones
ap.add_argument('--sym', default='')                 # e.g. g0 or h0,a0,g0
ap.add_argument('--timeout', type=int, default=300)
ap.add_argument('--auto', type=int, default=8)
ap.add_argument('--tag', default='s0a')
ap.add_argument('--msolve', type=int, default=1)
ap.add_argument('--maxlevel', type=int, default=10**6)
A = ap.parse_args()
p = A.p
vals = dict(zip(('h0', 'a0', 'g0'), [int(v) for v in A.pars.split(',')]))
sym = [n for n in A.sym.split(',') if n]
num = {'k0': 1}
for n in ('h0', 'a0', 'g0'):
    if n not in sym: num[n] = vals[n]
core = ['k1', 'u1', 'g1', 'k2', 'h2', 'g2', 'k3', 'h3']
units = [('zu', lambda g, E: g['u1'])]
if 'g0' in sym: units.append(('zg', lambda g, E: g['g0']))
if 'a0' in sym:
    units += [('za', lambda g, E: g['a0']), ('zp', lambda g, E: g['a0'] + E.I), ('zm', lambda g, E: g['a0'] - E.I)]
if 'h0' in sym: units.append(('zh', lambda g, E: g['h0']))
if 'h0' in sym or 'g0' in sym:
    units.append(('ze', lambda g, E: E.val['h0'] * 8 + E.val['g0']))
spare = ['zz%d' % i for i in range(A.auto)]
E = Eng2(p, A.L, num, sym, core, units, extra_vars=['u1', 'tt'] + spare, verbose=True)
E.spare_z = list(spare); E.auto_guard = A.auto
E.max_level = A.maxlevel
E.strain_zero = True
k1, u1 = E.gen['k1'], E.gen['u1']
h0, a0, g0 = E.val['h0'], E.val['a0'], E.val['g0']
# 2k U_re = u1  =>  h1 = [ -4h a - 8h^3 a - 2h g a^2 + 2 + 6h^2 + 4 k1 h a - 2 k1 - 2 h g - u1 ] / (2 a)      (k0 = 1)
cst = h0 * a0 * (-4) - h0 ** 3 * a0 * 8 - h0 * g0 * a0 * a0 * 2 + 2 + h0 * h0 * 6 - h0 * g0 * 2
inva = E.gen['za'] if 'a0' in sym else E.c(pow(vals['a0'], -1, p))
E.val['h1'] = (cst + k1 * (h0 * a0 * 4 - 2) - u1) * inva * pow(2, -1, p)
t0 = time.time()
for w in range(5, A.L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    order = sorted(E.pending + E.core, key=lambda n: (-jet_stage(n) if n != 'u1' else 0, n))
    order = [n for n in order if n not in ('u1', 'k1')]
    el2 = E.solve_core_auto(order)
    conds = E.clean_conditions()
    print('   after stage %d: eliminated %s + %s; core %s; pending %s; %d conditions, terms %s, degrees %s (%.1fs)'
          % (w, el, el2, E.core, E.pending, len(conds), [len(f) for st, f in conds][:12], [f.total_degree() for st, f in conds][:12], time.time() - t0), flush=True)
print('GUARDS (units declared automatically):')
for z, q in E.auto_units:
    sq = str(q)
    print('   ', sq if len(sq) < 400 else '%d terms in %s' % (len(q), [v for v, dd in zip(E.names, q.degrees()) if dd]))
conds = E.conditions
if A.msolve:
    prod = E.one
    for z, fj in E.units:
        prod = prod * fj
    cl = list(conds) + [(0, prod * E.gen['tt'] - 1)]
    path = 'swarm/M25/runs/%s_L%d.ms' % (A.tag, A.L)
    vs = write_msolve(path, E, cl, p)
    rc, dt, txt = run_msolve(path, timeout=A.timeout)
    print('msolve (conditions, prod(units)*tt - 1): vars %s rc %d %.1fs -> %s' % (vs, rc, dt, txt.strip().replace('\n', ' ')[-80:]), flush=True)
