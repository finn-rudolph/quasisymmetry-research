"""Zero-strain branch (s = 0 along the line): slice with (k0 = 1, h0, a0, g0) numeric; a(x) from the ODE (Z0);
core = jets of k, h, g of stage 3..5.  Engine to nominal stage L; then test the targets U_re, U_im
(U = (u_c)'' c_1 = -i a'' + 2 i lambda a' + (lambda^2 - lambda')(1 - i a): u restricted to l affine in x)."""
import sys, time, random, subprocess, os, argparse
from pjet import *
from slice import dedupe, write_msolve, run_msolve

ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--pars', default='')       # h0,a0,g0
ap.add_argument('--timeout', type=int, default=600)
ap.add_argument('--tag', default='s0')
ap.add_argument('--msolve', type=int, default=1)
ap.add_argument('--maxlevel', type=int, default=10**6)
A = ap.parse_args()
random.seed(A.seed)
p = A.p
if A.pars:
    h0, a0, g0 = [int(x) for x in A.pars.split(',')]
else:
    h0, a0, g0 = [random.randrange(2, 30) for _ in range(3)]
print('zero-strain slice: p=%d k0=1 h0=%d a0=%d g0=%d' % (p, h0, a0, g0), flush=True)
core = ['k1', 'h1', 'g1', 'k2', 'h2', 'g2', 'k3', 'h3']
E = Eng(p, A.L, {'k0': 1, 'h0': h0, 'a0': a0, 'g0': g0}, core, extra_vars=['tt'], verbose=True)
E.strain_zero = True
E.max_level = A.maxlevel
t0 = time.time()
for w in range(5, A.L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    E.conditions = dedupe(E.conditions, p)
    print('   after stage %d: eliminated %s; core %s; pending %s; %d conditions, terms %s, degrees %s (%.1fs)'
          % (w, el, E.core, E.pending, len(E.conditions), [len(f) for st, f in E.conditions][:14], [f.total_degree() for st, f in E.conditions][:14], time.time() - t0), flush=True)
# targets: U = -i a'' + 2 i lam a' + (lam^2 - lam')(1 - i a) with a', a'' from the ODE series
kx = E.taylor('k%d', 3); hx = E.taylor('h%d', 3); gx = E.taylor('g%d', 2)
ax = E.a_series_zero_strain(kx, hx, gx, 2)
a_0, a_1, a_2 = ax[0], ax[1], ax[2] * 2
k_0, k_1, h_0, h_1 = E.val['k0'], E.val['k1'], E.val['h0'], E.val['h1']
# real and imaginary parts (lam = k + i h):
#   U = -i a2 + 2i(k + ih)a1 + ((k^2 - h^2 - k1) + i(2kh - h1))(1 - i a)
Ure = a_1 * h_0 * (-2) + (k_0 * k_0 - h_0 * h_0 - k_1) + (k_0 * h_0 * 2 - h_1) * a_0
Uim = -a_2 + a_1 * k_0 * 2 + (k_0 * h_0 * 2 - h_1) - (k_0 * k_0 - h_0 * h_0 - k_1) * a_0
print('targets: U_re terms', len(Ure), 'U_im terms', len(Uim))
if A.msolve:
    tt = E.gen['tt']
    base = [f for st, f in E.conditions]
    for nm, U in (('U_re', Ure), ('U_im', Uim)):
        conds = [(0, f) for f in base] + [(0, U * tt - 1)]
        path = 'swarm/M25/runs/%s_%s_L%d.ms' % (A.tag, nm, A.L)
        vs = write_msolve(path, E, conds, p)
        rc, dt, txt = run_msolve(path, timeout=A.timeout)
        print('   Rabinowitsch %s: vars %s rc %d %.1fs -> %s' % (nm, vs, rc, dt, txt.strip().replace('\n', ' ')[:160]), flush=True)
