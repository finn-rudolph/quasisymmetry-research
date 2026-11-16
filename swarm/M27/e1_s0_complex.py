"""Experiment 1: zero-strain line slice at the complex locus 4h^2 + k^2 = 0 (h0 = +- i/2 in F_p), and at ordinary h0.
Are U_re, U_im still in the radical at nominal stage 9?  (M25's slice_s0.py with arbitrary residues for h0, a0, g0.)"""
import sys, time, argparse
from m27lib import *

ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--h0', default='I/2')      # 'I/2', '-I/2' or an integer
ap.add_argument('--a0', type=int, default=20)
ap.add_argument('--g0', type=int, default=29)
ap.add_argument('--timeout', type=int, default=600)
ap.add_argument("--tag", default="e1")
ap.add_argument("--maxlevel", type=int, default=10**6)
A = ap.parse_args()
p = A.p
I = sqrtm1(p)
if 'I' in A.h0:
    sgn = -1 if A.h0.startswith('-') else 1
    h0 = sgn * I * pow(2, -1, p) % p
else:
    h0 = int(A.h0) % p
a0, g0 = A.a0 % p, A.g0 % p
print('zero-strain slice: p=%d k0=1 h0=%s (=%d; 4h0^2+1 = %d) a0=%d g0=%d' % (p, A.h0, h0, (4 * h0 * h0 + 1) % p, a0, g0), flush=True)
core = ['k1', 'h1', 'g1', 'k2', 'h2', 'g2', 'k3', 'h3']
E = Eng(p, A.L, {'k0': 1, 'h0': h0, 'a0': a0, 'g0': g0}, core, extra_vars=['tt'], verbose=True)
E.strain_zero = True
E.max_level = A.maxlevel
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
tt = E.gen['tt']
base = [f for st, f in E.conditions]
path = os.path.join(RUNS, '%s_base_L%d.ms' % (A.tag, A.L))
vs = write_msolve(path, E.names, base, p)
rc, dt, txt = run_msolve(path, timeout=A.timeout)
print('   base ideal: vars %s rc %d %.1fs unit=%s basis %d' % (vs, rc, dt, ms_is_unit(txt), ms_basis_len(txt)), flush=True)
for nm, U in (('U_re', Ure), ('U_im', Uim)):
    path = os.path.join(RUNS, '%s_%s_L%d.ms' % (A.tag, nm, A.L))
    vs = write_msolve(path, E.names, base + [U * tt - 1], p)
    rc, dt, txt = run_msolve(path, timeout=A.timeout)
    print('   Rabinowitsch %s: vars %s rc %d %.1fs unit=%s -> %s' % (nm, vs, rc, dt, ms_is_unit(txt), txt.strip().replace('\n', ' ')[-80:]), flush=True)
