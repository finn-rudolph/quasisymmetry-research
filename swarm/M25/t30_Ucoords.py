"""Zero-strain slice in U-coordinates: u1 = 2k U_re, v1 = 4k^2 U_im, u2 = u1', v2 = v1', u3 = u1'' replace h', g', h'', g'', h'''.
Structure of the conditions (degrees and linear parts in (u, v))."""
import sys, time, random
from pjet import *
from slice import dedupe
p = 65521
h0, a0, g0 = 6, 20, 29
L = int(sys.argv[1]) if len(sys.argv) > 1 else 8
core = ['k1', 'k2', 'k3', 'h1', 'h2', 'h3', 'g1', 'g2']
newv = ['U1', 'U2', 'U3', 'V1', 'V2']
E = Eng(p, L, {'k0': 1, 'h0': h0, 'a0': a0, 'g0': g0}, core, extra_vars=newv, verbose=False)
E.strain_zero = True
I = E.I
# series of U
n = 4
kx = E.taylor('k%d', 3); hx = E.taylor('h%d', 3); gx = E.taylor('g%d', 2)
ax = E.a_series_zero_strain(kx, hx, gx, 4)          # a to order 4 needs k to order 4? uses kx up to order m: pad
def pad(v, m): return v + [E.zero] * (m + 1 - len(v))
# U_re = -2 h a' + (k^2 - h^2 - k') + (2kh - h') a ; U_im = -a'' + 2 k a' + (2kh - h') - (k^2 - h^2 - k') a   (series to order 2)
m = 2
ad = E.xs_der(ax); add = E.xs_der(ad); kd = E.xs_der(kx); hd = E.xs_der(hx)
kk = E.xs_mul(kx, kx, m); hh = E.xs_mul(hx, hx, m); kh = E.xs_mul(kx, hx, m)
A_ = E.xs_add(E.xs_add(kk, E.xs_scale(hh, -1)), E.xs_scale(kd[:m + 1], -1))       # k^2 - h^2 - k'
B_ = E.xs_add(E.xs_scale(kh, 2), E.xs_scale(hd[:m + 1], -1))                      # 2kh - h'
Ure = E.xs_add(E.xs_add(E.xs_scale(E.xs_mul(hx, ad, m), -2), A_), E.xs_mul(B_, ax, m))
Uim = E.xs_add(E.xs_add(E.xs_add(E.xs_scale(add[:m + 1], -1), E.xs_scale(E.xs_mul(kx, ad, m), 2)), B_), E.xs_scale(E.xs_mul(A_, ax, m), -1))
u = E.xs_scale(E.xs_mul(kx, Ure, m), 2)             # 2k U_re  (Taylor coefficients)
v = E.xs_scale(E.xs_mul(kk, Uim, 1), 4)             # 4k^2 U_im
u1, u2, u3 = u[0], u[1], u[2] * 2
v1, v2 = v[0], v[1]
# invert: h1 from u1, g1 from v1, h2 from u2, g2 from v2, h3 from u3
def solve_for(expr, var, newname):
    iv = E.ix[var]
    cf = expr.derivative(iv)
    assert cf.is_constant() and not cf.is_zero(), (var, cf)
    c = int(cf.coefficient(0))
    return (E.gen[newname] - (expr - E.gen[var] * c)) * pow(c, -1, p)
subs = {}
def apply(expr):
    imgs = list(E.ctx.gens())
    for nm, e in subs.items():
        imgs[E.ix[nm]] = e
    return expr.compose(*imgs)
for expr, var, new in ((u1, 'h1', 'U1'), (v1, 'g1', 'V1'), (u2, 'h2', 'U2'), (v2, 'g2', 'V2'), (u3, 'h3', 'U3')):
    e = solve_for(apply(expr), var, new)
    subs[var] = e
    for nm in list(subs):
        subs[nm] = apply(subs[nm])
for var, e in subs.items():
    E.val[var] = e
E.core = ['k1', 'k2', 'k3'] + newv
uv = newv
def uvdeg(f):
    return max(sum(m[E.ix[x]] for x in uv) for m in f.monoms()), min(sum(m[E.ix[x]] for x in uv) for m in f.monoms())
for w in range(5, L + 1):
    E.solve_stage(w)
    E.conditions = dedupe(E.conditions, p)
    print('stage', w, ': pending', E.pending)
    for st, f in E.conditions:
        if st != w: continue
        dg = dict(zip(E.names, f.degrees()))
        hi, lo = uvdeg(f)
        print('   cond %4d terms: total (u,v)-degree max %d min %d; degrees %s' % (len(f), hi, lo, {x: dg[x] for x in E.names if dg[x]}))
        if len(f) < 12:
            print('        =', f)
