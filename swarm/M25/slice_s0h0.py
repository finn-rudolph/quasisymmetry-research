"""Zero strain AND umbilic (s = 0 and h = 0 identically on l).  Slice: k0 = 1, a0, g0 numeric; core k1, g1, k2, g2, k3.
Targets U_re, U_im (u0'' = 0).  The symmetric solutions here are X17's family chi = d phi + c asinh(z/R)."""
import sys, time, random, argparse
from pjet import *
from slice import dedupe, write_msolve, run_msolve
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--timeout', type=int, default=300)
A = ap.parse_args()
p = A.p
random.seed(A.seed)
a0, g0 = [random.randrange(2, 30) for _ in range(2)]
num = {'k0': 1, 'a0': a0, 'g0': g0}
for j in range(A.L):
    num['h%d' % j] = 0
core = ['k1', 'g1', 'k2', 'g2', 'k3']
print('zero-strain umbilic slice: p=%d k0=1 h=0 a0=%d g0=%d' % (p, a0, g0), flush=True)
E = Eng(p, A.L, num, core, extra_vars=['tt'], verbose=False)
E.strain_zero = True
t0 = time.time()
for w in range(5, A.L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    E.conditions = dedupe(E.conditions, p)
    print('   after stage %d: eliminated %s; core %s; pending %s; %d conditions, terms %s (%.1fs)'
          % (w, el, E.core, E.pending, len(E.conditions), [len(f) for st, f in E.conditions][:14], time.time() - t0), flush=True)
kx = E.taylor('k%d', 3); hx = E.taylor('h%d', 3); gx = E.taylor('g%d', 2)
ax = E.a_series_zero_strain(kx, hx, gx, 2)
a_0, a_1, a_2 = ax[0], ax[1], ax[2] * 2
k_0, k_1, h_0, h_1 = E.val['k0'], E.val['k1'], E.val['h0'], E.val['h1']
Ure = a_1 * h_0 * (-2) + (k_0 * k_0 - h_0 * h_0 - k_1) + (k_0 * h_0 * 2 - h_1) * a_0
Uim = -a_2 + a_1 * k_0 * 2 + (k_0 * h_0 * 2 - h_1) - (k_0 * k_0 - h_0 * h_0 - k_1) * a_0
print('targets: U_re =', Ure if len(Ure) < 10 else len(Ure), ' U_im terms', len(Uim))
tt = E.gen['tt']
for nm, U in (('U_re', Ure), ('U_im', Uim)):
    if U.is_zero():
        print('  ', nm, 'vanishes identically'); continue
    cl = list(E.conditions) + [(0, U * tt - 1)]
    path = 'swarm/M25/runs/s0h0_%s_L%d.ms' % (nm, A.L)
    vs = write_msolve(path, E, cl, p)
    rc, dt, txt = run_msolve(path, timeout=A.timeout)
    print('   Rabinowitsch %s: vars %s rc %d %.1fs -> %s' % (nm, vs, rc, dt, txt.strip().replace('\n', ' ')[-60:]), flush=True)
