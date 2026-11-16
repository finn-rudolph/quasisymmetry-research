"""Dimension of the solution set of the umbilic slice system (levels <= maxlevel) at nominal stage L:
fix nfix of the phase coordinates (k1, k2, g1) at random values and test for the unit ideal."""
import sys, time, random, argparse
from m27lib import *
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--pars', default='7,11,13')
ap.add_argument('--maxlevel', type=int, default=10**6)
ap.add_argument('--timeout', type=int, default=300)
ap.add_argument('--tag', default='u3')
ap.add_argument('--seed', type=int, default=5)
A = ap.parse_args()
p = A.p
random.seed(A.seed)
a0, g0, s0 = [int(v) % p for v in A.pars.split(',')]
num = {'k0': 1, 'a0': a0, 'g0': g0}
for j in range(A.L):
    num['h%d' % j] = 0
core = ['k1', 'k2', 'k3', 'g1', 'g2']
E = Eng(p, A.L, num, core, verbose=False)
E.max_level = A.maxlevel
k1 = E.val['k1']
E.val['a1'] = (E.c(4 * s0 + 4 * a0 + (1 + a0 * a0) * g0) - k1 * (2 * a0)) * pow(2, -1, p)
t0 = time.time()
for w in range(5, A.L + 1):
    E.solve_stage(w)
    E.solve_core_linear()
    E.conditions = dedupe(E.conditions, p)
    conds = [f for st, f in E.conditions]
    if w < 8:
        continue
    res = []
    fixes = [E.gen['k1'] - random.randrange(2, 1000), E.gen['k2'] - random.randrange(2, 1000), E.gen['g1'] - random.randrange(2, 1000)]
    for nfix in (0, 1, 2, 3):
        path = os.path.join(RUNS, '%s_L%d_f%d.ms' % (A.tag, w, nfix))
        vs = write_msolve(path, E.names, conds + fixes[:nfix], p)
        rc, dt, txt = run_msolve(path, timeout=A.timeout)
        res.append('fix%d: %s(%.0fs)' % (nfix, 'UNIT' if ms_is_unit(txt) else ('rc%d' % rc if rc else 'nonunit'), dt))
        os.remove(path)
        if os.path.exists(path + '.out'):
            os.remove(path + '.out')
        if ms_is_unit(txt):
            break
    print('maxlevel %s stage %d: %d conditions; %s  (%.1fs)' % (A.maxlevel, w, len(conds), '; '.join(res), time.time() - t0), flush=True)
