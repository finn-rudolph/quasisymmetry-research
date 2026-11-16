"""Zero-strain branch in U-coordinates, parametric.  k0 = 1; (h0, a0, g0) numeric or symbolic (--sym).
New core variables U1 = 2k U_re, V1 = 4k^2 U_im, U2 = U1', V2 = V1', U3 = U1'' replace h', g', h'', g'', h'''
(triangular affine change, pivots -2ka and -2k(1+a^2)).  Engine to nominal stage L; conditions are polynomials in
(U, V; k-jets; parameters) without constant term in (U, V).  Rabinowitsch tests for U1 (and V1)."""
import sys, time, random, argparse, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pjet2 import *
from slice import write_msolve
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--pars', default='6,20,29')
ap.add_argument('--sym', default='')
ap.add_argument('--tag', default='s0u')
ap.add_argument('--export', type=int, default=1)
A = ap.parse_args()
p = A.p
vals = dict(zip(('h0', 'a0', 'g0'), [int(v) for v in A.pars.split(',')]))
sym = [n for n in A.sym.split(',') if n]
num = {'k0': 1}
for n in ('h0', 'a0', 'g0'):
    if n not in sym: num[n] = vals[n]
print('zero strain, U-coordinates: p=%d numeric %s symbolic %s' % (p, {n: vals[n] for n in vals if n not in sym}, sym), flush=True)
core = ['k1', 'k2', 'k3', 'h1', 'h2', 'h3', 'g1', 'g2']
newv = ['U1', 'U2', 'U3', 'V1', 'V2']
units = []
if 'g0' in sym: units.append(('zg', lambda g, E: g['g0']))
if 'a0' in sym:
    units += [('za', lambda g, E: g['a0']), ('zp', lambda g, E: g['a0'] + E.I), ('zm', lambda g, E: g['a0'] - E.I)]
if 'h0' in sym: units.append(('zh', lambda g, E: g['h0']))
if 'h0' in sym or 'g0' in sym:
    units.append(('ze', lambda g, E: E.val['h0'] * 8 + E.val['g0']))
E = Eng2(p, A.L, num, sym, core, units, extra_vars=newv + ['tt', 'gd'], verbose=True)
E.strain_zero = True
t0 = time.time()
m = 2
kx = E.taylor('k%d', 3); hx = E.taylor('h%d', 3); gx = E.taylor('g%d', 2)
ax = E.a_series_zero_strain(kx, hx, gx, 4)
ad = E.xs_der(ax); add = E.xs_der(ad); kd = E.xs_der(kx); hd = E.xs_der(hx)
kk = E.xs_mul(kx, kx, m); hh = E.xs_mul(hx, hx, m); kh = E.xs_mul(kx, hx, m)
A_ = E.xs_add(E.xs_add(kk, E.xs_scale(hh, -1)), E.xs_scale(kd[:m + 1], -1))
B_ = E.xs_add(E.xs_scale(kh, 2), E.xs_scale(hd[:m + 1], -1))
Ure = E.xs_add(E.xs_add(E.xs_scale(E.xs_mul(hx, ad, m), -2), A_), E.xs_mul(B_, ax, m))
Uim = E.xs_add(E.xs_add(E.xs_add(E.xs_scale(add[:m + 1], -1), E.xs_scale(E.xs_mul(kx, ad, m), 2)), B_), E.xs_scale(E.xs_mul(A_, ax, m), -1))
u = E.xs_scale(E.xs_mul(kx, Ure, m), 2)
v = E.xs_scale(E.xs_mul(kk, Uim, 1), 4)
u1, u2, u3 = u[0], u[1], u[2] * 2
v1, v2 = v[0], v[1]
subs = {}
def apply(expr):
    imgs = list(E.ctx.gens())
    for nm, e in subs.items():
        imgs[E.ix[nm]] = e
    return E.cnf(expr.compose(*imgs))
for expr, var, new in ((u1, 'h1', 'U1'), (v1, 'g1', 'V1'), (u2, 'h2', 'U2'), (v2, 'g2', 'V2'), (u3, 'h3', 'U3')):
    ex = apply(expr)
    iv = E.ix[var]
    cf = ex.derivative(iv)
    inv = E.unit_inverse(cf)
    assert inv is not None, ('pivot not a unit for', var, E.numerator(cf).factor())
    e = E.cnf((E.gen[new] - (ex - E.gen[var] * cf)) * inv)
    subs[var] = e
    for nm in list(subs):
        subs[nm] = apply(subs[nm])
for var, e in subs.items():
    E.val[var] = e
E.core = ['k1', 'k2', 'k3'] + newv
print('coordinate change done (%.1fs)' % (time.time() - t0), flush=True)
uv = newv
for w in range(5, A.L + 1):
    E.solve_stage(w)
    conds = E.clean_conditions()
    print('   after stage %d: core %s; pending %s; %d conditions, terms %s (%.1fs)' % (w, E.core, E.pending, len(conds), [len(f) for st, f in conds], time.time() - t0), flush=True)
for mm in E.guard_log:
    print('GUARD NOTE:', mm)
if A.export:
    conds = [f for st, f in E.conditions]
    sat = []
    if E.units:
        prod = E.one
        for z, fj in E.units:
            prod = prod * fj
        sat = [prod * E.gen['gd'] - 1]
    for nm in ('U1', 'V1'):
        path = 'swarm/M25/runs/%s_%s_L%d.ms' % (A.tag, nm, A.L)
        vs = write_msolve(path, E, [(0, f) for f in conds] + [(0, E.gen[nm] * E.gen['tt'] - 1)] + [(0, f) for f in sat], p)
        print('EXPORTED', path, 'variables', vs, flush=True)
