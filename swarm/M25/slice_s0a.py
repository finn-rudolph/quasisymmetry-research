"""Zero-strain branch, sub-branch S.a (U_re != 0): slice with numeric (k0 = 1, h0, a0, g0); core variable
u1 := 2 k U_re replaces h1 (h1 affine in k1, u1; pivot a0); u1 is a UNIT.  Engine to nominal stage L; is the system
inconsistent?  (2k U_re = -4k^2 h a - 8h^3 a - 2h g a^2 + 2k^3 + 6k h^2 + 4k' h a - 2k h' a - 2k k' - 2h g.)"""
import sys, time, random, argparse
from pjet2 import *
from slice import write_msolve, run_msolve
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--pars', default='6,20,29')
ap.add_argument('--timeout', type=int, default=300)
ap.add_argument('--unit', type=int, default=1)
A = ap.parse_args()
p = A.p
h0, a0, g0 = [int(v) for v in A.pars.split(',')]
core = ['k1', 'u1', 'g1', 'k2', 'h2', 'g2', 'k3', 'h3']
units = [('zu', lambda g, E: g['u1'])] if A.unit else []
E = Eng2(p, A.L, {'k0': 1, 'h0': h0, 'a0': a0, 'g0': g0}, [], core, units, extra_vars=['u1', 'tt'], verbose=True)
E.strain_zero = True
k1, u1 = E.gen['k1'], E.gen['u1']
# 2k U_re = u1  =>  h1 = [ -4h a - 8h^3 a - 2h g a^2 + 2 + 6h^2 + 4 k1 h a - 2 k1 - 2 h g - u1 ] / (2 a)      (k0 = 1)
cst = (-4 * h0 * a0 - 8 * h0 ** 3 * a0 - 2 * h0 * g0 * a0 * a0 + 2 + 6 * h0 * h0 - 2 * h0 * g0) % p
E.val['h1'] = (E.c(cst) + k1 * ((4 * h0 * a0 - 2) % p) - u1) * pow(2 * a0, -1, p)
t0 = time.time()
for w in range(5, A.L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    conds = E.clean_conditions()
    print('   after stage %d: eliminated %s; core %s; pending %s; %d conditions, terms %s, degrees %s (%.1fs)'
          % (w, el, E.core, E.pending, len(conds), [len(f) for st, f in conds][:12], [f.total_degree() for st, f in conds][:12], time.time() - t0), flush=True)
    for st, f in conds:
        if st == w and len(f) < 60:
            c, fs = f.factor()
            print('      cond (%d terms): factors %s' % (len(f), [(str(q) if len(q) <= 3 else '%d terms in %s' % (len(q), [n for n, dd in zip(E.names, q.degrees()) if dd]), e) for q, e in fs]))
for m in E.guard_log:
    print('GUARD NOTE:', m)
conds = E.conditions
cl = list(conds) + [(0, u1 * E.gen['tt'] - 1)]
path = 'swarm/M25/runs/s0a_L%d.ms' % A.L
vs = write_msolve(path, E, cl, p)
rc, dt, txt = run_msolve(path, timeout=A.timeout)
print('msolve (conditions, u1*tt - 1): vars %s rc %d %.1fs -> %s' % (vs, rc, dt, txt.strip().replace('\n', ' ')[-80:]), flush=True)
