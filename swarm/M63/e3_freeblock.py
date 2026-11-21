"""M63 e3: the free block of the invariant stage-10 system as POLYNOMIALS in the low jet, along the five free
directions written in canonical kernel coordinates (NOTES.md):
    G  = g(Im z^8)            SH = s(Re z^8)           SB = s(x^8)
    K  = kk(Re z^7) + s(psi_d),  psi_d = -(h+s) (x^2+y^2) Re z^6      (in ker T_9)
    X0 = (2h+s) g(Im z^7) - s s(Re z^7) + level-8 stream compensation (solved here from the stage-9 rows)
    F8 = (2h+s) G - s SH      (the predicted kernel direction f*_8)
No stage-9 point is used: the stage-10 polynomials of M40's engine are differentiated.  Level-3 coordinates are
replaced by canonical ones and then by q = 2[x^2]u_z, r = 2[x^2]u_y where these are affine in one of them.
usage: swarm/sw run M63 swarm/M63/e3_freeblock.py p h g s [sym] [L]   (sym = 1: h, g, s -> h+ph, g+pg, s+ps symbolic;
       L = top stage, default 10; for L != 10 the names G, SH, SB, K, F8, X0 mean the same directions at levels L-2, L-3)
Last updated 2026-11-21 by M63 (Claude Fable 5.2)
"""
import sys, time
import numpy as np
import m63lib as L
from m63lib import Model, modp
from fractions import Fraction

p = int(sys.argv[1])
h, g, s = [Fraction(a) for a in sys.argv[2:5]]
sym = len(sys.argv) > 5 and sys.argv[5] == '1'
LT = int(sys.argv[6]) if len(sys.argv) > 6 else 10        # top stage (10 = the lane's case; 9, 11 for comparison)
NL = LT - 2                                               # level of the four top free directions
t0 = time.time()
M = Model(p, LT, verbose=False)
params = {'ph': (1, 0, 0), 'pg': (0, 1, 0), 'ps': (0, 0, 1)} if sym else None
B = M.build(h, g, s, params=params, verbose=False)
names = B['names']
ctx = B['ctx']
gens = B['gens']
ix = {n: i for i, n in enumerate(names)}
nv = len(names)
print('model: (%s,%s,%s) p=%d sym=%s; top-stage terms %s (%.1fs)'
      % (h, g, s, p, sym, [len(f) for st, m, f in B['inv'] if st == LT], time.time() - t0), flush=True)
print('top stage %d: free directions of level %d (G, SH, SB, K) and level %d (X0)' % (LT, NL, NL - 1))
eqs = {st: [(tuple(int(x) for x in mon), f) for stg, mon, f in B['inv'] if stg == st] for st in (LT - 1, LT)}
can = {n: L.to_canon(M, n, 'even') for n in (3, NL - 1, NL, NL + 1)}
inv = {n: L.solve_mod(can[n][1], np.eye(can[n][1].shape[0], dtype=np.int64), p) for n in can}
ZERO = ctx.from_dict({})


def const(c):
    c = int(c) % p
    return ctx.from_dict({(0,) * nv: c}) if c else ZERO


hP = const(modp(h, p)) + (gens['ph'] if sym else ZERO)
gP = const(modp(g, p)) + (gens['pg'] if sym else ZERO)
sP = const(modp(s, p)) + (gens['ps'] if sym else ZERO)


def lev_vars(n):
    return [m for m in names if m.startswith('e%d_' % n)]


_colcache = {}


def basis_cols(stage, n):
    """columns (lists of polynomials over the rows of the stage) of the canonical basis elements of level n"""
    key = (stage, n)
    if key not in _colcache:
        ders = [[f.derivative(ix[nm]) for nm in lev_vars(n)] for mon, f in eqs[stage]]
        cols = []
        for k in range(len(can[n][0])):
            col = []
            for i in range(len(eqs[stage])):
                acc = ZERO
                for j in range(len(lev_vars(n))):
                    c = int(inv[n][j, k])
                    if c:
                        acc = acc + c * ders[i][j]
                col.append(acc)
            cols.append(col)
        _colcache[key] = cols
    return _colcache[key]


def combo(stage, parts):
    """parts: list of (weight polynomial, level, {canonical name: integer}); returns the column of the direction"""
    out = [ZERO] * len(eqs[stage])
    for w, n, cv in parts:
        bc = basis_cols(stage, n)
        for nm, c in cv.items():
            k = can[n][0].index(nm)
            for i in range(len(out)):
                out[i] = out[i] + (w * int(c % p)) * bc[k][i]
    return out


def stream_coeffs(poly):
    return {'s%d' % m[1]: c for m, c in poly.items()}


re8, im8 = L.re_im_zeta(NL)
re7, im7 = L.re_im_zeta(NL - 1)
re6, im6 = L.re_im_zeta(NL - 2)
r2re6 = L.padd(L.pmulmon(re6, (2, 0, 0)), L.pmulmon(re6, (0, 2, 0)))
ONE = const(1)
DIR = {
    'G': [(ONE, NL, {'g': 1})],
    'SH': [(ONE, NL, stream_coeffs(re8))],
    'SB': [(ONE, NL, {'s0': 1})],
    'K': [(ONE, NL, {'k': 1}), (ZERO - (hP + sP), NL, stream_coeffs(r2re6))],
    'F8': [(2 * hP + sP, NL, {'g': 1}), (ZERO - sP, NL, stream_coeffs(re8))],
}
F7 = [(2 * hP + sP, NL - 1, {'g': 1}), (ZERO - sP, NL - 1, stream_coeffs(re7))]
# ---- the level-8 directions lie in ker T_9 (stage-9 columns vanish identically)
for nm, parts in DIR.items():
    c9 = combo(LT - 1, parts)
    print('stage-%d column of %s vanishes identically: %s' % (LT - 1, nm, all(f.is_zero() for f in c9)))
# ---- X0: the stage-9 column of F7 must vanish on the z-type rows; compensation on the z-free rows by level-8 streams
mons9 = [m for m, f in eqs[LT - 1]]
c9 = combo(LT - 1, F7)
zt = [i for i, m in enumerate(mons9) if m[2] >= 1]
zf = [i for i, m in enumerate(mons9) if m[2] == 0]
print('lower-stage column of F7 = (2h+s) g(Im z^n) - s s(Re z^n), n = NL - 1: zero on the z-type rows: %s'
      % all(c9[i].is_zero() for i in zt))
for alt, parts in (('g(Im z^n) alone', [(ONE, NL - 1, {'g': 1})]), ('s(Re z^n) alone', [(ONE, NL - 1, stream_coeffs(re7))])):
    ca = combo(LT - 1, parts)
    print('   %s: non-zero z-type rows of the lower stage: %s' % (alt, [mons9[i] for i in zt if not ca[i].is_zero()]))
T9 = basis_cols(LT - 1, NL)
piv = ['s%d' % (2 * i) for i in range(1, len(zf) + 1)]
Q = np.zeros((len(zf), len(zf)), dtype=np.int64)
for a, i in enumerate(zf):
    for b, nm in enumerate(piv):
        f = T9[can[NL][0].index(nm)][i]
        assert f.is_constant()
        Q[a, b] = 0 if f.is_zero() else int(f.coefficient(0))
Qinv = L.solve_mod(Q, np.eye(len(zf), dtype=np.int64), p)
comp = []
for b, nm in enumerate(piv):
    w = ZERO
    for a, i in enumerate(zf):
        w = w - int(Qinv[b, a]) * c9[i]
    comp.append((w, NL, {nm: 1}))
X0 = F7 + comp
print('X0 built: stage-%d column vanishes identically: %s' % (LT - 1, all(f.is_zero() for f in combo(LT - 1, X0))))
DIR['X0'] = X0

# ---- change of variables for printing: e3 -> canonical level-3 coordinates -> (q, r) where possible
e3 = lev_vars(3)
imgs = list(ctx.gens())
for j, nm in enumerate(e3):
    acc = ZERO
    for k in range(len(e3)):
        acc = acc + int(inv[3][j, k]) * gens[e3[k]]
    imgs[ix[nm]] = acc
show_names = {e3[k]: can[3][0][k] + '3' for k in range(len(e3))}
qpoly = (2 * B['extras']['u2_200']).compose(*imgs)
rpoly = (2 * B['extras']['u1_200']).compose(*imgs)


def pstr(f, limit=14):
    if f.is_zero():
        return '0'
    d = f.to_dict()
    if len(d) > limit:
        vs = sorted({show_names.get(names[i], names[i]) for mon in d for i, e in enumerate(mon) if e})
        return '<%d terms, degree %d, in %s>' % (len(d), f.total_degree(), ','.join(vs))
    terms = []
    for mon, c in sorted(d.items(), reverse=True):
        ms = '*'.join('%s%s' % (show_names.get(names[i], names[i]), ('^%d' % e) if e > 1 else '')
                      for i, e in enumerate(mon) if e)
        cs = L.ratstr(int(c), p)
        terms.append(cs + ('*' + ms if ms else ''))
    return ' + '.join(terms).replace('+ -', '- ')


print('q = %s ;  r = %s   (canonical level-3 coordinates %s)' % (pstr(qpoly), pstr(rpoly), [show_names[n] for n in e3]))


def single_var_affine(f, nm):
    """f = a * var + b with a a non-zero constant and b free of level-3 variables?  returns (a, b) or None"""
    i = ix[nm]
    if f.degrees()[i] != 1:
        return None
    a = f.derivative(i)
    b = f - a * gens[nm]
    if not a.is_constant() or a.is_zero():
        return None
    if any(b.degrees()[ix[m]] for m in e3):
        return None
    return int(a.coefficient(0)), b


subs2 = list(ctx.gens())
for poly, target, label in ((qpoly, e3[can[3][0].index('k')], 'q'), (rpoly, e3[can[3][0].index('s0')], 'r')):
    ab = single_var_affine(poly, target)
    if ab is not None:
        a, b = ab
        subs2[ix[target]] = (gens[target] - b) * pow(a, -1, p)
        show_names[target] = label
        print('   %s replaces the canonical coordinate %s' % (label, can[3][0][e3.index(target)] + '3'))


def nice(f):
    return f.compose(*imgs).compose(*subs2) if not f.is_zero() else f


# intrinsic meaning of the canonical level-3 coordinates: Taylor coefficients of the jet (for independent checks)
S_ = M.S
free_ = M.R.harmonic_basis()[2]
for i_, c_ in enumerate(S_.cols):
    if c_[0] == 'chi' and c_[1] == 3 and tuple(free_[c_[2]]) == (2, 1, 0):
        print('[x^2 y] chi = %s' % pstr(nice(B['X0'][i_])))
for key in ('u0_110', 'u0_101', 'u1_200', 'u1_020', 'u2_200', 'u2_020'):
    if key in B['extras'] and not isinstance(B['extras'][key], dict):
        print('[%s] = %s' % (key, pstr(nice(B['extras'][key]))))
mons = [m for m, f in eqs[LT]]
zc = L.zclass(mons)
for nm in ('G', 'SH', 'SB', 'F8', 'K', 'X0'):
    col = combo(LT, DIR[nm])
    print('\n%s:' % nm)
    for c in sorted(zc):
        if c == 0:
            print('   z^0 rows: ' + '; '.join('%s: %s' % (mons[i], pstr(nice(col[i]), limit=4)) for i in zc[c]))
            continue
        for i in zc[c]:
            print('   z^%d %s: %s' % (c, mons[i], pstr(nice(col[i]))))
# ---- the left kernel on the z-type rows: lambda_1..lambda_4 constant, lambda_5 with one jet-dependent coefficient
if LT != 10:
    print('\ndone (%.1fs)' % (time.time() - t0))
    sys.exit(0)
row = {m: i for i, m in enumerate(mons)}
LAM = {
    'l1 = [x z^5]': {(1, 0, 5): ONE},
    'l2 = [x y z^4]': {(1, 1, 4): ONE},
    'l3 = 3[x^3 z^3] + [x y^2 z^3]': {(3, 0, 3): const(3), (1, 2, 3): ONE},
    'l4 = [x^3 y z^2] + [x y^3 z^2] - 12(h+2s)[x^3 z^3]': {(3, 1, 2): ONE, (1, 3, 2): ONE, (3, 0, 3): ZERO - 12 * (hP + 2 * sP)},
    'l5o = [x^3 y^2 z] + 2[x y^4 z] - 2(h+2s)([x^3 y z^2] - [x y^3 z^2])':
        {(3, 2, 1): ONE, (1, 4, 1): const(2), (3, 1, 2): ZERO - 2 * (hP + 2 * sP), (1, 3, 2): 2 * (hP + 2 * sP)},
}
cols10 = {nm: combo(10, DIR[nm]) for nm in ('G', 'SH', 'SB', 'K', 'X0')}
print()
for lab, lam in LAM.items():
    vals = {}
    for nm, col in cols10.items():
        acc = ZERO
        for m, w in lam.items():
            acc = acc + w * col[row[m]]
        vals[nm] = acc
    print('%s: zero on G, SH, SB, K: %s; on X0: %s' % (lab, all(vals[n].is_zero() for n in ('G', 'SH', 'SB', 'K')),
                                                     vals['X0'].is_zero()))
    if not vals['X0'].is_zero():
        om = nice(vals['X0'])
        print('   Omega := l5o(X0) = %s' % pstr(om, limit=60))
        print('   (l5 = l5o - Omega / (2240 h s) [x^3 z^3];  [x^3 z^3](X0) = %s)' % pstr(nice(cols10['X0'][row[(3, 0, 3)]])))
print('X0, z^1 rows in full:')
for m in ((5, 0, 1), (3, 2, 1), (1, 4, 1)):
    print('   %s: %s' % (m, pstr(nice(cols10['X0'][row[m]]), limit=60)))
print('\ndone (%.1fs)' % (time.time() - t0))
