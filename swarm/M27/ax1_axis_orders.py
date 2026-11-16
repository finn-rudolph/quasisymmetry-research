"""Axis-type point (a0 = 0) on the symmetry line, numeric (h0, g0) and s0 (default 0), k0 = 1; pointwise engine to nominal
stage L.  Exports Rabinowitsch inputs for the Taylor coefficients at the point of the strain s(x) and of U(x)
(U = c_1 (u_c)''), to see how many orders of s and U are forced to vanish at stage L.
Files: runs/<tag>_L<L>_<target>.ms (run them with msrun.sh from the plain shell)."""
import sys, time, argparse
from m27lib import *
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=10)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--h0', type=int, default=3)
ap.add_argument('--g0', type=int, default=5)
ap.add_argument('--s0', type=int, default=0)
ap.add_argument('--a0', type=int, default=0)
ap.add_argument('--maxlevel', type=int, default=10**6)
ap.add_argument('--tag', default='ax1')
ap.add_argument('--jmax', type=int, default=3)
A = ap.parse_args()
p = A.p; h0, g0, s0, a0 = A.h0 % p, A.g0 % p, A.s0 % p, A.a0 % p
core = ['k1', 'k2', 'k3', 'h1', 'h2', 'h3', 'g1', 'g2']
E = Eng(p, A.L, {'k0': 1, 'h0': h0, 'a0': a0, 'g0': g0}, core, extra_vars=['tt'], verbose=False)
E.max_level = A.maxlevel
k1 = E.val['k1']
E.val['a1'] = (E.c(4 * s0 - 4 * h0 + 4 * (1 + h0 * h0) * a0 + (1 + a0 * a0) * g0) - k1 * (2 * a0)) * pow(2, -1, p)
t0 = time.time()
for w in range(5, A.L + 1):
    E.solve_stage(w)
    E.solve_core_linear()
    E.conditions = dedupe(E.conditions, p)
print('axis-type point a0=%d h0=%d g0=%d s0=%d: after stage %d: core %s, pending %s, %d conditions (%.1fs)'
      % (a0, h0, g0, s0, A.L, E.core, E.pending, len(E.conditions), time.time() - t0), flush=True)
# series at the point
def have(base):
    n = 0
    while (base % n) in E.val:
        n += 1
    return n - 1
nk, nh, ng, na = have('k%d'), have('h%d'), have('g%d'), have('a%d')
print('jets available: k %d, h %d, g %d, a %d' % (nk, nh, ng, na))
kx = E.taylor('k%d', nk); hx = E.taylor('h%d', nh); gx = E.taylor('g%d', ng); ax = E.taylor('a%d', na)
ns = min(nk - 1, na - 1, ng, nh)                       # order to which 4ks is known
m = ns
ka = E.xs_mul(kx, ax, m + 1)
kk = E.xs_mul(kx, kx, m); hh = E.xs_mul(hx, hx, m); kh = E.xs_mul(kx, hx, m)
aa = E.xs_mul(ax, ax, m)
s4k = E.xs_scale(E.xs_der(ka)[:m + 1], 2)
s4k = E.xs_add(s4k, E.xs_scale(kh, 4))
s4k = E.xs_add(s4k, E.xs_scale(E.xs_mul(E.xs_add(kk, hh), ax, m), -4))
s4k = E.xs_add(s4k, E.xs_scale(E.xs_mul(E.xs_add([E.one], aa), gx, m), -1))
kinv = E.xs_inv(kx, m)                                # k0 = 1
sx = E.xs_scale(E.xs_mul(s4k, kinv, m), pow(4, -1, p))
# U_re = -2 h a' + (k^2 - h^2 - k') + (2kh - h') a ; U_im = -a'' + 2 k a' + (2kh - h') - (k^2 - h^2 - k') a
mu = min(na - 2, nk - 1, nh - 1)
ad = E.xs_der(ax); add = E.xs_der(ad); kd = E.xs_der(kx); hd = E.xs_der(hx)
kk = E.xs_mul(kx, kx, mu); hh = E.xs_mul(hx, hx, mu); kh = E.xs_mul(kx, hx, mu)
A_ = E.xs_add(E.xs_add(kk, E.xs_scale(hh, -1)), E.xs_scale(kd[:mu + 1], -1))
B_ = E.xs_add(E.xs_scale(kh, 2), E.xs_scale(hd[:mu + 1], -1))
Ure = E.xs_add(E.xs_add(E.xs_scale(E.xs_mul(hx, ad, mu), -2), A_), E.xs_mul(B_, ax, mu))
Uim = E.xs_add(E.xs_add(E.xs_add(E.xs_scale(add[:mu + 1], -1), E.xs_scale(E.xs_mul(kx, ad, mu), 2)), B_), E.xs_scale(E.xs_mul(A_, ax, mu), -1))
tt = E.gen['tt']
base = [f for st, f in E.conditions]
path = os.path.join(RUNS, '%s_L%d_base.ms' % (A.tag, A.L))
vs = write_msolve(path, E.names, base, p)
print('EXPORTED', relp(path), 'vars', vs)
for nm, ser, top in (('s', sx, ns), ('Ure', Ure, mu), ('Uim', Uim, mu)):
    for j in range(0, min(top, A.jmax) + 1):
        if j >= len(ser):
            break
        f = ser[j]
        if f.is_zero():
            print('   %s_%d is identically 0 at this point' % (nm, j)); continue
        if f.is_constant():
            print('   %s_%d is the non-zero constant %d' % (nm, j, int(f.coefficient(0)))); continue
        path = os.path.join(RUNS, '%s_L%d_%s%d.ms' % (A.tag, A.L, nm, j))
        write_msolve(path, E.names, base + [f * tt - 1], p)
        print('EXPORTED', relp(path))
