"""(AX) with symbolic parameters: pointwise line system at an axis-type point (a0 = 0), k0 = 1; each of h0, g0, s0 is an
integer or 'sym'.  M25's parametric engine (pjet2.Eng2; pivots that are polynomials in the parameters are declared as
units = guards and printed).  Exports
   runs/<tag>_L<L>_base.ms            conditions + guard (unit ideal expected when s0 != 0)
   runs/<tag>_L<L>_<target>.ms        Rabinowitsch inputs for the targets s_1, U_re0, U_im0, U_re1, U_im1 (when s0 = 0)
--s0 m2h: s0 = -2 h0 (a parameter guard locus of M25's job AX; base expected unit).
Run msolve on them with msrun.sh (from the plain shell)."""
import sys, time, argparse
from m27lib import *
from pjet2 import Eng2
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=10)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--h0', default='sym'); ap.add_argument('--g0', default='sym'); ap.add_argument('--s0', default='0')
ap.add_argument('--auto', type=int, default=14)
ap.add_argument('--tag', default='ax2')
ap.add_argument('--jmax', type=int, default=1)
A = ap.parse_args()
p = A.p
spec = {'h0': A.h0, 'g0': A.g0, 's0': A.s0}
sym = [n for n in spec if spec[n] == 'sym']
num = {'k0': 1, 'a0': 0}
for n in ('h0', 'g0'):
    if n not in sym:
        num[n] = int(spec[n]) % p
core = ['k1', 'k2', 'k3', 'h1', 'h2', 'h3', 'g1', 'g2']
spare = ['zz%d' % i for i in range(A.auto)]
units = []
if 'g0' in sym:
    units.append(('zg', lambda g, E: g['g0']))
if 's0' in sym:
    units.append(('zs', lambda g, E: g['s0']))
if spec['s0'] == 'm2h' and 'h0' in sym:
    units.append(('zh', lambda g, E: g['h0']))
E = Eng2(p, A.L, num, [n for n in sym if n != 's0'], core, units, extra_vars=['s0', 'gd', 'tt'] + spare, verbose=True)
E.params = list(sym)
E.spare_z = list(spare); E.auto_guard = A.auto; E.auto_guard_params_only = True
if spec['s0'] == 'm2h':            # the guard locus s0 = -2 h0 of M25's job AX
    s0 = E.val['h0'] * (p - 2)
else:
    s0 = E.gen['s0'] if 's0' in sym else E.c(int(spec['s0']))
h0, g0 = E.val['h0'], E.val['g0']
E.val['a1'] = (s0 * 4 - h0 * 4 + g0) * pow(2, -1, p)          # (E0) at a = 0, k = 1
print('axis point, parametric: p=%d h0=%s g0=%s s0=%s L=%d' % (p, A.h0, A.g0, A.s0, A.L), flush=True)
t0 = time.time()
for w in range(5, A.L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    print('   after stage %d: eliminated %s; core %s; pending %s; %d conditions (%.1fs)' % (w, el, E.core, E.pending, len(E.conditions), time.time() - t0), flush=True)
conds = E.clean_conditions()
print('conditions: %d, terms %s' % (len(conds), [len(f) for st, f in conds]), flush=True)
print('PARAMETER GUARDS (units):')
for z, q in E.units:
    print('   ', str(q)[:300])
prod = E.one
for z, fj in E.units:
    prod = prod * fj
base = [f for st, f in conds] + ([prod * E.gen['gd'] - 1] if E.units else [])
path = os.path.join(RUNS, '%s_L%d_base.ms' % (A.tag, A.L))
vs = write_msolve(path, E.names, base, p)
print('EXPORTED', relp(path), 'variables', vs, flush=True)
if A.s0 == '0':
    def have(basename):
        n = 0
        while (basename % n) in E.val:
            n += 1
        return n - 1
    nk, nh, ng, na = have('k%d'), have('h%d'), have('g%d'), have('a%d')
    kx = E.taylor('k%d', nk); hx = E.taylor('h%d', nh); gx = E.taylor('g%d', ng); ax = E.taylor('a%d', na)
    m = min(nk - 1, na - 1, ng, nh, A.jmax)
    ka = E.xs_mul(kx, ax, m + 1)
    kk = E.xs_mul(kx, kx, m); hh = E.xs_mul(hx, hx, m); kh = E.xs_mul(kx, hx, m); aa = E.xs_mul(ax, ax, m)
    s4k = E.xs_scale(E.xs_der(ka)[:m + 1], 2)
    s4k = E.xs_add(s4k, E.xs_scale(kh, 4))
    s4k = E.xs_add(s4k, E.xs_scale(E.xs_mul(E.xs_add(kk, hh), ax, m), -4))
    s4k = E.xs_add(s4k, E.xs_scale(E.xs_mul(E.xs_add([E.one], aa), gx, m), -1))
    sx = E.xs_mul(s4k, E.xs_inv(kx, m), m)
    mu = min(na - 2, nk - 1, nh - 1, A.jmax)
    ad = E.xs_der(ax); add = E.xs_der(ad); kd = E.xs_der(kx); hd = E.xs_der(hx)
    kk = E.xs_mul(kx, kx, mu); hh = E.xs_mul(hx, hx, mu); kh = E.xs_mul(kx, hx, mu)
    A_ = E.xs_add(E.xs_add(kk, E.xs_scale(hh, -1)), E.xs_scale(kd[:mu + 1], -1))
    B_ = E.xs_add(E.xs_scale(kh, 2), E.xs_scale(hd[:mu + 1], -1))
    Ure = E.xs_add(E.xs_add(E.xs_scale(E.xs_mul(hx, ad, mu), -2), A_), E.xs_mul(B_, ax, mu))
    Uim = E.xs_add(E.xs_add(E.xs_add(E.xs_scale(add[:mu + 1], -1), E.xs_scale(E.xs_mul(kx, ad, mu), 2)), B_), E.xs_scale(E.xs_mul(A_, ax, mu), -1))
    tt = E.gen['tt']
    for nm, ser, lo in (('s', sx, 1), ('Ure', Ure, 0), ('Uim', Uim, 0)):
        for j in range(lo, min(len(ser) - 1, A.jmax) + 1):
            f = E.numerator(E.cnf(ser[j]))
            if f.is_zero():
                print('   %s_%d is identically 0' % (nm, j)); continue
            path = os.path.join(RUNS, '%s_L%d_%s%d.ms' % (A.tag, A.L, nm, j))
            write_msolve(path, E.names, base + [f * tt - 1], p)
            print('EXPORTED', relp(path), '(target numerator: %d terms)' % len(f), flush=True)
print('done (%.1fs)' % (time.time() - t0))
