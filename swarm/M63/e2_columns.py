"""M63 e2: the columns of the invariant stage-10 system along canonical kernel directions, as POLYNOMIALS in the low
jet (no stage-9 point needed): differentiate M40's 12 even stage-10 polynomials.
usage: swarm/sw run M63 swarm/M63/e2_columns.py p h g s [sym]
   sym = 1: (h, g, s) = base + (ph, pg, ps) symbolic (parameters of M40's build), so the entries are polynomials in them.
Printed, by z-exponent of the row:
  level 9 canonical elements (constants, hand formula H1), level 8 canonical elements (affine in the level-3 canonical
  coordinates), and the level-7 direction X0 = (2h+s) g(Im z^7) - s s(Re z^7) with its level-8 stream compensation.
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
t0 = time.time()
M = Model(p, 10, verbose=False)
params = {'ph': (1, 0, 0), 'pg': (0, 1, 0), 'ps': (0, 0, 1)} if sym else None
B = M.build(h, g, s, params=params, verbose=False)
names = B['names']
ctx = B['ctx']
ix = {n: i for i, n in enumerate(names)}
print('model built: (%s,%s,%s) p=%d sym=%s (%.1fs)' % (h, g, s, p, sym, time.time() - t0), flush=True)
eqs = {st: [(tuple(int(x) for x in mon), f) for stg, mon, f in B['inv'] if stg == st] for st in (9, 10)}
print('stage-10 even conditions: terms %s' % [len(f) for m, f in eqs[10]])
can = {n: L.to_canon(M, n, 'even') for n in (3, 7, 8, 9)}
inv = {n: L.solve_mod(can[n][1], np.eye(can[n][1].shape[0], dtype=np.int64), p) for n in can}
parnames = ['ph', 'pg', 'ps'] if sym else []


def lev_vars(n):
    return [m for m in names if m.startswith('e%d_' % n)]


def column(stage, n, cvec):
    """derivative of the stage's conditions along the level-n direction with canonical coordinates cvec"""
    de = inv[n] @ np.array(cvec, dtype=object) % p
    out = []
    for mon, f in eqs[stage]:
        acc = None
        for j, nm in enumerate(lev_vars(n)):
            c = int(de[j])
            if c:
                t = c * f.derivative(ix[nm])
                acc = t if acc is None else acc + t
        out.append(acc if acc is not None else 0 * f)
    return out


def describe(f):
    """short description of a polynomial: 0, constant, or its variables and degree; parameters shown symbolically"""
    if f.is_zero():
        return '0'
    d = f.to_dict()
    vars_ = sorted({names[i] for mon in d for i, e in enumerate(mon) if e})
    nonpar = [v for v in vars_ if v not in parnames]
    if not nonpar:
        if not vars_:
            return L.ratstr(int(list(d.values())[0]), p)
        return 'PAR[' + parpoly(f) + ']'
    lv = sorted({v[:2] for v in nonpar})
    return 'poly(%s; deg %d; %d terms)' % (','.join(lv), f.total_degree(), len(d))


def parpoly(f):
    d = f.to_dict()
    terms = []
    for mon, c in sorted(d.items(), reverse=True):
        ms = ''.join('%s%s' % (names[i][1], ('^%d' % e) if e > 1 else '') for i, e in enumerate(mon) if e)
        terms.append('%s%s' % (L.ratstr(int(c), p), ('*' + ms) if ms else ''))
    return ' + '.join(terms)


def affine_in_level3(f):
    """for f affine in the level-3 coordinates (coefficients constants or parameter polynomials): returns the list
    [const, coefficient of each canonical level-3 coordinate] as strings, or None"""
    if f.is_zero():
        return ['0'] * 5
    e3 = lev_vars(3)
    d = f.to_dict()
    allowed = set(e3) | set(parnames)
    for mon in d:
        if any(e and names[i] not in allowed for i, e in enumerate(mon)):
            return None
        if sum(e for i, e in enumerate(mon) if names[i] in e3) > 1:
            return None
    parts = [f]
    for nm in e3:
        parts.append(f.derivative(ix[nm]))
    const = f
    for nm, dpart in zip(e3, parts[1:]):
        const = const - dpart * B['gens'][nm]
    lin = parts[1:]
    # canonical level-3 coordinates c3 = Tm3 e3, so sum_j lin_j e3_j = sum_k (lin . inv3)_k c3_k
    canlin = []
    for k in range(len(e3)):
        acc = 0 * f
        for j in range(len(e3)):
            c = int(inv[3][j, k])
            if c:
                acc = acc + c * lin[j]
        canlin.append(acc)
    return [describe(x) for x in [const] + canlin]


def show(title, cols, stage=10):
    print('\n' + title)
    mons = [m for m, f in eqs[stage]]
    zc = L.zclass(mons)
    for c in sorted(zc):
        for i in zc[c]:
            a = affine_in_level3(cols[i])
            if a is None:
                txt = describe(cols[i])
            elif all(x == '0' for x in a):
                txt = '0'
            elif all(x == '0' for x in a[1:]):
                txt = a[0]
            else:
                txt = '%s + level-3 part: %s' % (a[0], ', '.join('%s: %s' % (nm, x) for nm, x in zip(can[3][0], a[1:]) if x != '0'))
            print('   z^%d %s: %s' % (c, mons[i], txt))


def cvec(n, **kw):
    v = [0] * len(can[n][0])
    for k, x in kw.items():
        v[can[n][0].index(k)] = x
    return v


def re_coeffs(n):
    """stream coordinates of psi = Re zeta^n (y-even monomials)"""
    re, im = L.re_im_zeta(n)
    return {'s%d' % m[1]: c for m, c in re.items()}


print('level-3 canonical coordinates:', can[3][0], '(q = 2[x^2]u_z, r = 2[x^2]u_y are affine in them)')
hh, gg, ss = [modp(a, p) for a in (h, g, s)]
# ---- level 9 (first generation)
for nm in can[9][0]:
    show('level 9, canonical element %s' % nm, column(10, 9, cvec(9, **{nm: 1})))
# ---- level 8 (second generation)
show('level 8: g(Im z^8)', column(10, 8, cvec(8, g=1)))
show('level 8: s(Re z^8) (harmonic stream)', column(10, 8, cvec(8, **re_coeffs(8))))
show('level 8: s(x^8)', column(10, 8, cvec(8, s0=1)))
show('level 8: kk(Re z^7)', column(10, 8, cvec(8, k=1)))
for nm in ('s2', 's4', 's6', 's8'):
    show('level 8: s(%s) [not a free direction: enters stage 9]' % nm, column(10, 8, cvec(8, **{nm: 1})))
# ---- level 7: stage-9 columns of g and the harmonic stream (second generation into stage 9)
show('STAGE 9 rows, level 7: g(Im z^7)', column(9, 7, cvec(7, g=1)), stage=9)
show('STAGE 9 rows, level 7: s(Re z^7)', column(9, 7, cvec(7, **re_coeffs(7))), stage=9)
show('STAGE 9 rows, level 7: s(x^7)', column(9, 7, cvec(7, s0=1)), stage=9)
show('STAGE 9 rows, level 7: kk(Re z^6)', column(9, 7, cvec(7, k=1)), stage=9)
show('STAGE 10 rows, level 7: g(Im z^7) (third generation, no compensation)', column(10, 7, cvec(7, g=1)))
show('STAGE 10 rows, level 7: s(Re z^7) (third generation, no compensation)', column(10, 7, cvec(7, **re_coeffs(7))))
print('\ndone (%.1fs)' % (time.time() - t0))
