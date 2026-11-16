"""Umbilic line slice (h = 0 identically), numeric (a0, g0, s0), k0 = 1; engine to nominal stage L; prints the
conditions per stage and (optionally) uses only levels <= maxlevel."""
import sys, time, random, argparse
from m27lib import *
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--pars', default='7,11,13')
ap.add_argument('--maxlevel', type=int, default=10**6)
ap.add_argument('--timeout', type=int, default=300)
ap.add_argument('--tag', default='u2')
A = ap.parse_args()
p = A.p
a0, g0, s0 = [int(v) % p for v in A.pars.split(',')]
num = {'k0': 1, 'a0': a0, 'g0': g0}
for j in range(A.L):
    num['h%d' % j] = 0
core = ['k1', 'k2', 'k3', 'g1', 'g2']
E = Eng(p, A.L, num, core, verbose=True)
E.max_level = A.maxlevel
k1 = E.val['k1']
E.val['a1'] = (E.c(4 * s0 + 4 * a0 + (1 + a0 * a0) * g0) - k1 * (2 * a0)) * pow(2, -1, p)
t0 = time.time()
for w in range(5, A.L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    E.conditions = dedupe(E.conditions, p)
    conds = E.conditions
    print('   after stage %d: eliminated %s; core %s; pending %s; %d conditions, (stage,terms,deg) %s (%.1fs)'
          % (w, el, E.core, E.pending, len(conds), [(st, len(f), f.total_degree()) for st, f in conds][:30], time.time() - t0), flush=True)
    if conds and w >= 7:
        path = os.path.join(RUNS, '%s_L%d.ms' % (A.tag, w))
        vs = write_msolve(path, E.names, [f for st, f in conds], p)
        rc, dt, txt = run_msolve(path, timeout=A.timeout)
        print('   msolve stage %d: vars %s rc %d %.1fs unit=%s -> %s' % (w, vs, rc, dt, ms_is_unit(txt), txt.strip().replace('\n', ' ')[-100:]), flush=True)
