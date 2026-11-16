"""Zero-strain line, non-symmetric sub-branch (U_re != 0 as a unit, automatic guards), numeric slice (h0, a0, g0), k0 = 1.
M25's slice_s0a.py with outputs in M27/runs; used to find the nominal stage at which levels <= maxlevel decide."""
import sys, time, random, argparse
from m27lib import *
from pjet2 import Eng2
from pjet import jet_stage
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--pars', default='6,20,29')
ap.add_argument('--timeout', type=int, default=600)
ap.add_argument('--auto', type=int, default=10)
ap.add_argument('--tag', default='s2')
ap.add_argument('--maxlevel', type=int, default=10**6)
ap.add_argument('--from', dest='frm', type=int, default=8)
A = ap.parse_args()
p = A.p
vals = dict(zip(('h0', 'a0', 'g0'), [int(v) % p for v in A.pars.split(',')]))
num = {'k0': 1}
num.update(vals)
core = ['k1', 'u1', 'g1', 'k2', 'h2', 'g2', 'k3', 'h3']
units = [('zu', lambda g, E: g['u1'])]
spare = ['zz%d' % i for i in range(A.auto)]
E = Eng2(p, A.L, num, [], core, units, extra_vars=['u1', 'tt'] + spare, verbose=False)
E.spare_z = list(spare); E.auto_guard = A.auto
E.max_level = A.maxlevel
E.strain_zero = True
k1, u1 = E.gen['k1'], E.gen['u1']
h0, a0, g0 = E.val['h0'], E.val['a0'], E.val['g0']
cst = h0 * a0 * (-4) - h0 ** 3 * a0 * 8 - h0 * g0 * a0 * a0 * 2 + 2 + h0 * h0 * 6 - h0 * g0 * 2
inva = E.c(pow(vals['a0'], -1, p))
E.val['h1'] = (cst + k1 * (h0 * a0 * 4 - 2) - u1) * inva * pow(2, -1, p)
t0 = time.time()
for w in range(5, A.L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    order = sorted(E.pending + E.core, key=lambda n: (-jet_stage(n) if n != 'u1' else 0, n))
    order = [n for n in order if n not in ('u1', 'k1')]
    el2 = E.solve_core_auto(order)
    conds = E.clean_conditions()
    print('   after stage %d: eliminated %s + %s; core %s; pending %s; %d conditions, terms %s (%.1fs)'
          % (w, el, el2, E.core, E.pending, len(conds), [len(f) for st, f in conds][:14], time.time() - t0), flush=True)
    if conds and w >= A.frm:
        prod = E.one
        for z, fj in E.units:
            prod = prod * fj
        polys = [f for st, f in conds] + [prod * E.gen['tt'] - 1]
        path = os.path.join(RUNS, '%s_L%d.ms' % (A.tag, w))
        vs = write_msolve(path, E.names, polys, p)
        rc, dt, txt = run_msolve(path, timeout=A.timeout)
        print('   msolve stage %d: vars %s rc %d %.1fs unit=%s' % (w, vs, rc, dt, ms_is_unit(txt)), flush=True)
        if ms_is_unit(txt):
            break
print('GUARDS:')
for z, q in E.auto_units:
    sq = str(q)
    print('   ', sq if len(sq) < 200 else '%d terms in %s' % (len(q), [v for v, dd in zip(E.names, q.degrees()) if dd]))
