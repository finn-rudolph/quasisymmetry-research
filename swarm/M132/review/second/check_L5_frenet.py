#!/usr/bin/env python3
"""Second referee of M132: does P* extend to level 5?  Independent engine (frenet_engine.py), exact over Q(t),
t = gam a root of m(t) = 378254065877 t^4 + 7952080297 t^2 - 605052 (irreducible; its four roots are P*, its Galois
conjugate and their sign images, all at once).

Input taken from the lane: the constants of P* (lane/exact_point.json) and the form of its orbit (Theorem A,
ACCEPTED in REVIEW verdict 1): the axis is a circular helix with curvature 1 and torsion tau = w = gam - 2 bet; in the
Frenet frame the quadrupole is Q~ = Q Kb/K = (x + i (y - w))/2 with y = gam and x' = C - x^2,
C = h_F - y^2 + 2 w y (x(0) = 0 is P*). So chi_2 = Re(Q~ (y1 - i y2)^2) = (x/2)(y1^2 - y2^2) + (y - w) y1 y2.
Everything else (chi_3, chi_4, chi_5, F, G, H, W, the conditions) is derived here. Levels 2-4 must hold exactly
(positive control at non-Killing data); level 4 determines h_FFF; level 5 is the test.

Usage: check_L5_frenet.py [--free-order4]   (--free-order4: the five order-4 Taylor coefficients of h are
independent unknowns, not tied by div B = 0: 9 unknowns at level 5 instead of 5; a weaker hypothesis)
"""
import json
import sys
import time

import mpmath as mp
from flint import fmpq, fmpq_poly

sys.path.insert(0, __file__.rsplit('/', 1)[0])
from frenet_engine import Engine, MARKERS, run_levels  # noqa: E402

FREE4 = '--free-order4' in sys.argv
ROOT = __file__.rsplit('/review/', 1)[0]
T0 = time.time()


def log(*a):
    print(*a, flush=True)


MINPOLY = [-605052, 0, 7952080297, 0, 378254065877]
E = Engine(minpoly=MINPOLY, ncap=6)
V = E.V
t, x, y1, y2 = V['t'], V['x'], V['y1'], V['y2']
ep = json.load(open(f'{ROOT}/lane/exact_point.json'))
Dnum = ep['D']
sqrtD = (756508131754 * t**2 + 7952080297) * fmpq(1, 1225)
assert E.red(sqrtD * sqrtD - Dnum).is_zero()


def val(key):
    a, b = ep['coords'][key][:2]
    return E.red(fmpq(*map(int, a.split('/'))) + fmpq(*map(int, b.split('/'))) * sqrtD)


def to_fp(p):  # mpoly in t only -> fmpq_poly
    d = p.to_dict()
    deg = max((e[0] for e in d), default=0)
    cs = [fmpq(0)] * (deg + 1)
    for e, c in d.items():
        assert sum(e) == e[0]
        cs[e[0]] = c
    return fmpq_poly(cs)


def inv(p):
    return E.from_tpoly(E.finv(to_fp(p)))


g2, gb, b2 = val('gam*gam'), val('gam*bet'), val('bet*bet')
assert E.red(t * t - g2).is_zero(), 'gam^2'
beta = E.red(gb * t * inv(g2))
assert E.red(beta * beta - b2).is_zero(), 'bet^2'
y = t
w = E.red(t - 2 * beta)
hF, hFF, omF, lFF, lGG, rho = (val(k) for k in ('hF', 'hFF', 'omF', 'lFF', 'lGG', 'rho'))
C = E.red(hF - y * y + 2 * w * y)
log('data checks (exact in Q(t)):')
log(f'  14 w - 51 y = {E.red(14 * w - 51 * y)}   (the lane classification: 14 w = 51 y)')
log(f'  rho - Re Q\'(0) = {E.red(rho - (w * w - w * y + C / 2))}   (Q\'(0) = w^2 - w y + C/2 at x = 0)')

E.der = {'x': C - x * x, 'y1': w * y2, 'y2': -w * y1,
         'a': V['da'], 'da': V['dda'], 'dda': V['ddda'], 'b': V['db'], 'db': V['ddb'], 'ddb': V['dddb']}
chi2 = fmpq(1, 2) * x * (y1**2 - y2**2) + (y - w) * y1 * y2
consts = {n: V[n] for n in ('h30', 'h40', 'h31', 'h22', 'h13', 'h04', 'l30', 'l21', 'l12', 'l03')}
consts.update(h10=hF, h20=hFF, l10=omF, l01=E.Z, l20=lFF, l11=E.Z, l02=lGG)

L5 = ['h40', 'l30', 'l21', 'l12', 'l03'] + (['h31', 'h22', 'h13', 'h04'] if FREE4 else [])
plan = {3: ([], 'solve'), 4: (['h30'], 'solve'), 5: (L5, 'stop')}
log(f'\nlevels (free order-4 h coefficients: {FREE4}):')
out = run_levels(E, chi2, consts, plan, log, free_order4=FREE4)

log('\nresults:')
log(f'  W_0 - 4 y = {E.red(out["w0"] - 4 * y)}')
log(f'  level 2 [H - h]_1 identically zero: {out["EH1"].is_zero()}')
for n in (3, 4, 5):
    r = out[n]
    log(f'  level {n}: terms before cancellation: W_{n-2} {r["rawW"]}, w(F,G)_{n-2} {r["raww"]}, H_{n-1} {r["rawH"]}, '
        f'h(F,G)_{n-1} {r["rawh"]}; nonzero coefficient equations (monomial x^i y1^j y2^k) {r["nW"]} + {r["nH"]}; '
        f'unknowns {r["unknowns"]}: rank {r["rankA"]}, augmented rank {r["rankAug"]}')
r5 = out[5]
k5 = len(r5['unknowns'])
for name, rows in (('[W - w]_3 alone', r5['rowsW']), ('[H - h]_4 alone', r5['rowsH'])):
    rA, rAug, _ = E.rank_solve(rows, k5)
    used = [u for j, u in enumerate(r5['unknowns']) if any(not row[j].is_zero() for row in rows)]
    log(f'  level 5, {name}: {len(rows)} equations, unknowns present {used}: rank {rA}, augmented rank {rAug}')

# chi_6 leak test: an arbitrary degree-6 term must not change the level-5 components
from frenet_engine import Ser  # noqa: E402
chi6 = dict(r5['chi'].c)
chi6[6] = (x**3 - 2 * t * x + 5) * y1**6 + (t**2 * x + 7) * y1**3 * y2**3 + x**5 * y2**6 + V['a'] * y1 * y2**5
chi6s = Ser(chi6, 2, 6)
F6, G6, H6, W6 = E.fields(chi6s)
hS6, wS6 = E.hw_series(F6, G6, consts, out['w0'], FREE4)
same = (E.get(E.sub(W6, wS6), 3) - r5['EW']).is_zero() and (E.get(E.sub(H6, hS6), 4) - r5['EH']).is_zero()
log(f'  chi_6 leak test (arbitrary chi_6 added; precisions now F {F6.p} G {G6.p} H {H6.p} W {W6.p}): '
    f'level-5 components unchanged: {same}')

# numerical value of h_FFF in the embeddings
mp.mp.dps = 50
roots = mp.polyroots(MINPOLY[::-1], maxsteps=200, extraprec=200)


def ev(fp, r):
    return sum(mp.mpf(int(c.p)) / int(c.q) * r**i for i, c in enumerate(fp.coeffs()))


h30 = out[4]['sol'][0]
for r in roots:
    log(f'  embedding t = {mp.nstr(r, 12)}: h_FFF = {mp.nstr(ev(h30, r), 15)}')
log('  (lane: Xi_4(P*) = h_FFF = -1.38970288619894 in sigma+)')

# level 5: numerical picture in each embedding
r5 = out[5]
k = len(r5['unknowns'])
for r in roots:
    A = mp.matrix([[ev(e, r) for e in row[:k]] for row in r5['rows']])
    c = mp.matrix([ev(row[k], r) for row in r5['rows']])
    Ah = A.H
    u = mp.lu_solve(Ah * A, -(Ah * c))
    res = A * u + c
    sv = mp.svd_c(A, compute_uv=False) if any(abs(mp.im(e)) > 0 for e in A) else mp.svd_r(A, compute_uv=False)
    log(f'  embedding t = {mp.nstr(r, 8)}: singular values of A {[mp.nstr(s_, 4) for s_ in sv]}; '
        f'least-squares |A u + c| / |c| = {mp.nstr(mp.norm(res) / mp.norm(c), 6)}')

verdict = 'INCONSISTENT: P* does not extend to level 5' if r5['rankAug'] > r5['rankA'] else 'CONSISTENT at level 5'
log(f'\nVERDICT (exact over Q(t)): {verdict}  [{time.time() - T0:.1f} s, {E.nred} reductions]')

# ------------------------------------------------------------------ structure of the obstruction
log('\nstructure of the level-5 equations (key = (i, j, k) for x^i y1^j y2^k):')
nW = r5['nW']
keysW = [kk[1:] for kk in r5['keys'][:nW]]
keysH = [kk[1:] for kk in r5['keys'][nW:]]
noU_W = [(kk, row) for kk, row in zip(keysW, r5['rowsW']) if all(e.is_zero() for e in row[:k5])]
noU_H = [(kk, row) for kk, row in zip(keysH, r5['rowsH']) if all(e.is_zero() for e in row[:k5])]
log(f'  x-degrees in [W - w]_3 equations: {sorted(set(kk[0] for kk in keysW))}; '
    f'columns of the unknowns have x-degree <= {max(kk[0] for kk, row in zip(keysW, r5["rowsW"]) if any(not e.is_zero() for e in row[:k5]))}')
log(f'  equations free of all unknowns but nonzero: {len(noU_W)} in [W - w]_3, {len(noU_H)} in [H - h]_4')
for kk, row in sorted(noU_W, reverse=True)[:2] + noU_W[:2]:
    vals = [mp.nstr(ev(row[k5], r), 10) for r in roots]
    log(f'    [W - w]_3, x^{kk[0]} y1^{kk[1]} y2^{kk[2]}: c = {str(row[k5]).replace("x", "t")}  (embeddings: {vals})')
if noU_W:
    kk, row = sorted(noU_W, reverse=True)[0]
    cpoly = row[k5]
    norm = 1
    for r in roots:
        norm *= ev(cpoly, r)
    log(f'  single-coefficient certificate: the coefficient of x^{kk[0]} y1^{kk[1]} y2^{kk[2]} in [W - w(F,G)]_3 '
        f'(after c_5 is fixed, no unknown constant enters it) is a nonzero element of Q(t); '
        f'its norm is {mp.nstr(mp.re(norm), 15)}')
    log(f'  (here it is the rational number {cpoly[0]}: no arithmetic in Q(t) is needed; helical_family_W3.py shows '
        f'that this coefficient is 5760 on the whole helical family)' if cpoly.degree() == 0 else '')
