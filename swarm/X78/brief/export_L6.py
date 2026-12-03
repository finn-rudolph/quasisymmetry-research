"""X78 brief writer, first test (level 6 as a filter): build the level-6 rows with M126's engine.

Same construction as swarm/X73/brief/export_L5.py (M126's dalg/nearaxis, imported read-only), one order higher:
transverse degree N = 5, one more harmonic Y (the sextupole, solved from the pure zb^4 part of W_4), the Taylor
coefficients of h to order 5 from the profile relation h_G = G (log w)_F + h (log w)_G (derived below with sympy and
checked against export_L5's hand formulas at orders <= 4), and log w to order 4 (new constants n_FFFF..n_GGGG).
New constants at level 6: hFFFFF and the five n's.

Checks printed: the h formulas at orders <= 4 agree with export_L5; the level-4 and level-5 residuals rebuilt here
agree term by term with res_L45.json; the coefficient of Y0 in the zb^4 part of W_4 is a constant times i Kb^2.
Output: swarm/X78/scratch/res_L6.json (6.4 MB, not in git; rows L6_W13, L6_W22, L6_W31, L6_H05..L6_H50), term counts, timing, and the coefficient rank of
the level-6 rows in the six new constants at random rational points (with the level-5 analogue as a control).
Usage: swarm/sw run X78 swarm/X78/brief/export_L6.py
"""
import json
import random
import resource
import sys
import time
from fractions import Fraction
from math import factorial
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / 'scratch' / 'res_L6.json'   # 6.4 MB, regenerable in about 2 min; not in git
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'swarm' / 'M126' / 'lane' / 'code'))
import dalg, nearaxis
from dalg import P, S, I

t0 = time.time()

# ---------------------------------------------------------------- h Taylor coefficients to order 5 (sympy)
hF, hFF, hFFF, hFFFF, hFFFFF = sp.symbols('hF hFF hFFF hFFFF hFFFFF')
omF, omG, lFF, lFG, lGG = sp.symbols('omF omG lFF lFG lGG')
mFFF, mFFG, mFGG, mGGG = sp.symbols('mFFF mFFG mFGG mGGG')
nFFFF, nFFFG, nFFGG, nFGGG, nGGGG = sp.symbols('nFFFF nFFFG nFFGG nFGGG nGGGG')
Fv, Gv = sp.symbols('F G')
logw = (omF * Fv + omG * Gv + (lFF * Fv**2 + 2 * lFG * Fv * Gv + lGG * Gv**2) / 2
        + (mFFF * Fv**3 + 3 * mFFG * Fv**2 * Gv + 3 * mFGG * Fv * Gv**2 + mGGG * Gv**3) / 6
        + (nFFFF * Fv**4 + 4 * nFFFG * Fv**3 * Gv + 6 * nFFGG * Fv**2 * Gv**2 + 4 * nFGGG * Fv * Gv**3
           + nGGGG * Gv**4) / 24)
NMAX = 5
hc = {(1, 0): hF, (2, 0): hFF, (3, 0): hFFF, (4, 0): hFFFF, (5, 0): hFFFFF, (0, 0): sp.Integer(0)}
unk = {}
for n in range(1, NMAX + 1):
    for j in range(1, n + 1):
        unk[(n - j, j)] = sp.Symbol(f'h_{n - j}_{j}')
hc.update(unk)
hser = sum(hc[(i, j)] * Fv**i * Gv**j / (factorial(i) * factorial(j)) for (i, j) in hc)
rel = sp.expand(sp.diff(hser, Gv) - Gv * sp.diff(logw, Fv) - hser * sp.diff(logw, Gv))
sol = {}
for n in range(0, NMAX):          # coefficient of F^i G^j with i + j = n determines h_{i, j+1}
    for j in range(0, n + 1):
        i = n - j
        co = sp.Poly(rel, Fv, Gv).coeff_monomial(Fv**i * Gv**j)
        co = sp.expand(co.subs(sol))
        target = unk[(i, j + 1)]
        s = sp.solve(co, target)
        assert len(s) == 1
        sol[target] = sp.expand(s[0])
HTAY = {k: (sp.expand(v.subs(sol)) if k in unk else v) for k, v in hc.items()}
# check against export_L5's formulas (orders <= 4)
hFG_, hGG_ = hF * omG, omF
hFFG_ = hFF * omG + 2 * hF * lFG
hFGG_ = lFF + hFG_ * omG + hF * lGG
hGGG_ = 2 * lFG + hGG_ * omG
hFFFG_ = hFFF * omG + 3 * hFF * lFG + 3 * hF * mFFG
hFFGG_ = 2 * hF * mFGG + hFF * lGG + 2 * hFG_ * lFG + hFFG_ * omG + mFFF
hFGGG_ = 2 * mFFG + hF * mGGG + 2 * hFG_ * lGG + hGG_ * lFG + hFGG_ * omG
hGGGG_ = 3 * mFGG + 3 * hGG_ * lGG + hGGG_ * omG
ref = {(1, 1): hFG_, (0, 2): hGG_, (2, 1): hFFG_, (1, 2): hFGG_, (0, 3): hGGG_, (3, 1): hFFFG_, (2, 2): hFFGG_,
       (1, 3): hFGGG_, (0, 4): hGGGG_}
for k, v in ref.items():
    assert sp.expand(HTAY[k] - v) == 0, ('h Taylor mismatch', k, HTAY[k], v)
print('h Taylor coefficients to order 5 derived; orders <= 4 agree with export_L5 (9 formulas)', flush=True)
for k in sorted(HTAY):
    if sum(k) == 5 and k[1] > 0:
        print('  h_%s: %s' % ('F' * k[0] + 'G' * k[1], HTAY[k]), flush=True)

# ---------------------------------------------------------------- engine (as export_L5, one order higher)
nearaxis.JETS = nearaxis.JETS + ('V', 'Vb', 'Y', 'Yb')
nearaxis.CONJ_BASE.update({'V': 'Vb', 'Vb': 'V', 'Y': 'Yb', 'Yb': 'Y'})
K, Kb, g, gb, u, ub = (P.var(n) for n in ('K0', 'Kb0', 'g0', 'gb0', 'u0', 'ub0'))
Q, Qb = P.var('Q0'), P.var('Qb0')
CN = ('hF', 'hFF', 'omF', 'omG', 'hFFF', 'lFF', 'lFG', 'lGG', 'hFFFF', 'mFFF', 'mFFG', 'mFGG', 'mGGG',
      'hFFFFF', 'nFFFF', 'nFFFG', 'nFFGG', 'nFGGG', 'nGGGG')
NEW6 = ('hFFFFF', 'nFFFF', 'nFFFG', 'nFFGG', 'nFGGG', 'nGGGG')
NEW5 = ('hFFFF', 'mFFF', 'mFFG', 'mFGG', 'mGGG')
c = {n: P.var(n) for n in CN}
dalg.INV_PAIRS = [('K0', 'u0'), ('Kb0', 'ub0')]


def rule(v):          # = export_L5.rule, plus Y
    if v == 'K0':
        return g - 2 * Kb * Q
    if v == 'Kb0':
        return gb - 2 * K * Qb
    if v == 'g0':
        return c['hF'] * K - 2 * gb * Q
    if v == 'gb0':
        return c['hF'] * Kb - 2 * g * Qb
    if v == 'u0':
        return -(u * u) * (g - 2 * Kb * Q)
    if v == 'ub0':
        return -(ub * ub) * (gb - 2 * K * Qb)
    base, j = nearaxis.split(v)
    if base in ('Q', 'Qb', 'C', 'Cb', 'O', 'Ob', 'V', 'Vb', 'Y', 'Yb'):
        return P.var(f'{base}{j + 1}')
    return P()


CM = {'K0': 'Kb0', 'Kb0': 'K0', 'g0': 'gb0', 'gb0': 'g0', 'u0': 'ub0', 'ub0': 'u0'}


class CMap(dict):
    def get(self, v, default=None):
        return CM[v] if v in CM else nearaxis.conj_var(v)


def cj(p):
    return p.conj(CMap())


def subsS(ser, mp):
    return S({k: w for k, w in ((k, v.subs(mp)) for k, v in ser.c.items()) if not w.is_zero()})


def jets_of(expr, base, n):
    mp = {}
    e = expr
    for j in range(n + 1):
        mp[f'{base}{j}'] = e
        mp[f'{base}b{j}'] = cj(e)
        e = e.D()
    return mp


def to_P(expr):
    """sympy polynomial in the constants -> dalg P"""
    poly = sp.Poly(sp.expand(expr), *[sp.Symbol(n) for n in CN])
    tot = P()
    for mon, co in poly.terms():
        term = P.const(Fraction(int(sp.Rational(co).p), int(sp.Rational(co).q)))
        for n, e in zip(CN, mon):
            for _ in range(e):
                term = term * c[n]
        tot = tot + term
    return tot


HP = {k: to_P(v) for k, v in HTAY.items() if sum(k) > 0}

dalg.set_derivation(rule)
N = 5
r = nearaxis.build(N, harmonic_names=('Q', 'C', 'O', 'V', 'Y'))
W = nearaxis.Wseries(r, N)
F, G, H = r['F'], r['G'], r['H']
print('built to degree %d (%.1fs)' % (N, time.time() - t0), flush=True)
w0 = (-2 * I) * (Kb * g - K * gb)
f_ = F - S.mono(0, 0)


def series_pow(a, k, n):
    dalg.set_order(n)
    r_ = S.mono(0, 0)
    for _ in range(k):
        r_ = r_ * a
    return r_


def hpoly(fS, GS, n):
    dalg.set_order(n)
    tot = S()
    for (i, j), co in HP.items():
        if i + j <= n:
            tot = tot + (series_pow(fS, i, n) * series_pow(GS, j, n)) * (co * P.const(
                Fraction(1, factorial(i) * factorial(j))))
    return tot.upto(n)


def wpoly(fS, GS, n):
    """w0 exp(L), L = log w - log w0 to order n"""
    dalg.set_order(n)
    half, sixth, q24 = (P.const(Fraction(1, k)) for k in (2, 6, 24))
    L = fS * c['omF'] + GS * c['omG'] + (fS * fS * (c['lFF'] * half) + fS * GS * c['lFG']
                                         + GS * GS * (c['lGG'] * half))
    if n >= 3:
        L = L + (fS * fS * fS * (c['mFFF'] * sixth) + fS * fS * GS * (c['mFFG'] * half)
                 + fS * GS * GS * (c['mFGG'] * half) + GS * GS * GS * (c['mGGG'] * sixth))
    if n >= 4:
        f2, g2 = fS * fS, GS * GS
        L = L + (f2 * f2 * (c['nFFFF'] * q24) + f2 * fS * GS * (c['nFFFG'] * sixth)
                 + f2 * g2 * (c['nFFGG'] * P.const(Fraction(1, 4))) + fS * g2 * GS * (c['nFGGG'] * sixth)
                 + g2 * g2 * (c['nGGGG'] * q24))
    tot, Lk, fac = S.mono(0, 0), S.mono(0, 0), 1
    for k in range(1, n + 1):
        Lk = (Lk * L).upto(n)
        fac *= k
        tot = tot + Lk * P.const(Fraction(1, fac))
    return (tot * w0).upto(n)


def solve_harmonic(EW, n, name, lemma):
    dalg.set_order(n)
    ew = EW.get(0, n)
    a = ew.coeff(f'{name}0', 1)
    k0 = a.coeff('I', 1).coeff('Kb0', 2)
    assert (a - k0 * I * Kb * Kb).is_zero(), name
    kc = list(k0.d.values())[0]
    print('coefficient of %s0 in the zb^%d coefficient: %s i Kb^2 %s' % (name, n, kc, lemma), flush=True)
    return (ew.coeff(f'{name}0', 0) * I) / kc * ub * ub


# level 3: C from W_1
dalg.set_order(1)
EW1 = W.upto(1) - wpoly(f_.upto(1), G.upto(1), 1)
ew = EW1.get(0, 1)
a = ew.coeff('C0', 1)
assert (a + 12 * I * Kb * Kb).is_zero()
Cexpr = ((ew.coeff('C0', 0) * (-I)) / 12) * ub * ub
Cmap = jets_of(Cexpr, 'C', 5)
# level 4: O from W_2
dalg.set_order(2)
Ws = subsS(W.upto(2), Cmap)
Fs, Gs = subsS(F.upto(3), Cmap), subsS(G.upto(3), Cmap)
EW2 = Ws - wpoly((Fs - S.mono(0, 0)).upto(2), Gs.upto(2), 2)
Oexpr = solve_harmonic(EW2, 2, 'O', '')
Omap = jets_of(Oexpr, 'O', 4)
print('C, O solved (%.1fs)' % (time.time() - t0), flush=True)
# level 5: V from W_3
dalg.set_order(3)
Ws = subsS(subsS(W.upto(3), Cmap), Omap)
Fs = subsS(subsS(F.upto(4), Cmap), Omap)
Gs = subsS(subsS(G.upto(4), Cmap), Omap)
EW3 = Ws - wpoly((Fs - S.mono(0, 0)).upto(3), Gs.upto(3), 3)
Vexpr = solve_harmonic(EW3, 3, 'V', '(Lemma 4.2: -40)')
Vmap = jets_of(Vexpr, 'V', 3)
print('V solved (%.1fs); V: %d terms' % (time.time() - t0, Vexpr.nterms()), flush=True)
# control: rebuild the level-4/5 residuals exactly as export_L5 and compare with res_L45.json
dalg.set_order(4)
Hs4 = subsS(subsS(subsS(H.upto(4), Cmap), Omap), Vmap)
Fs4, Gs4 = subsS(Fs, Vmap), subsS(Gs, Vmap)
EH4 = (Hs4 - hpoly((Fs4 - S.mono(0, 0)).upto(4), Gs4.upto(4), 4)).upto(4)
EW3s = subsS(EW3, Vmap)


def enc(p):
    return [[c_.numerator, c_.denominator, [list(ve) for ve in m]] for m, c_ in p.d.items()]


def canon(rows):
    return sorted((Fraction(a, b), tuple(tuple(v) for v in m)) for a, b, m in rows)


old = json.loads((ROOT / 'swarm' / 'X73' / 'brief' / 'res_L45.json').read_text())
chk = {'L4_W11': EW3s.get(1, 1)}
for (i, j) in ((0, 3), (1, 2), (2, 1), (3, 0)):
    chk['L4_H%d%d' % (i, j)] = EH4.get(i, j)
for (i, j) in ((1, 2), (2, 1)):
    chk['L5_W%d%d' % (i, j)] = EW3s.get(i, j)
for (i, j) in ((0, 4), (1, 3), (2, 2), (3, 1), (4, 0)):
    chk['L5_H%d%d' % (i, j)] = EH4.get(i, j)
for k, v in chk.items():
    assert canon(enc(v)) == canon(old[k]), ('mismatch with res_L45', k)
print('control: the 12 level-4/5 rows rebuilt here equal res_L45.json term by term (%.1fs)' % (time.time() - t0),
      flush=True)
# level 6: Y from W_4
dalg.set_order(4)
Ws = subsS(subsS(subsS(W.upto(4), Cmap), Omap), Vmap)
Fs = subsS(subsS(subsS(F.upto(5), Cmap), Omap), Vmap)
Gs = subsS(subsS(subsS(G.upto(5), Cmap), Omap), Vmap)
EW4 = Ws - wpoly((Fs - S.mono(0, 0)).upto(4), Gs.upto(4), 4)
Yexpr = solve_harmonic(EW4, 4, 'Y', '')
Ymap = jets_of(Yexpr, 'Y', 2)
print('Y solved (%.1fs); Y: %d terms' % (time.time() - t0, Yexpr.nterms()), flush=True)
dalg.set_order(5)
Hs = subsS(subsS(subsS(subsS(H.upto(5), Cmap), Omap), Vmap), Ymap)
Fs, Gs = subsS(Fs, Ymap), subsS(Gs, Ymap)
EH = (Hs - hpoly((Fs - S.mono(0, 0)).upto(5), Gs.upto(5), 5)).upto(5)
EWs = subsS(EW4, Ymap)
# the pure parts of W_4 vanish after the Y solve
for (i, j) in ((0, 4), (4, 0)):
    assert EWs.get(i, j).is_zero(), ('pure W4 not solved', i, j)
RES6 = {}
for (i, j) in ((1, 3), (2, 2), (3, 1)):
    RES6['L6_W%d%d' % (i, j)] = EWs.get(i, j)
for (i, j) in ((0, 5), (1, 4), (2, 3), (3, 2), (4, 1), (5, 0)):
    RES6['L6_H%d%d' % (i, j)] = EH.get(i, j)
print('level-6 residuals built (%.1fs): %s' % (time.time() - t0, {k: v.nterms() for k, v in RES6.items()}),
      flush=True)
out = {k: enc(v) for k, v in RES6.items()}
allv = sorted({ve[0] for rows in out.values() for t in rows for ve in t[2]})
print('variables:', allv)
(OUT).write_text(json.dumps(out, separators=(',', ':')) + '\n')
print('written scratch/res_L6.json, sha256 %s' % __import__('hashlib').sha256(OUT.read_bytes()).hexdigest(), flush=True)
print('done writing (%.1fs, max RSS %.2f GB)' % (time.time() - t0,
      resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6), flush=True)


# ---------------------------------------------------------------- coefficient ranks in the new constants
def coeff_matrix(rows, new):
    """rows: dict name -> P. Coefficient of each new constant (all new constants enter linearly)."""
    mat = {}
    for name, p in rows.items():
        for n in new:
            assert p.coeff(n, 2).is_zero(), ('nonlinear', name, n)
            mat[(name, n)] = p.coeff(n, 1)
            for m in new:
                if m != n:
                    assert mat[(name, n)].coeff(m, 1).is_zero(), ('bilinear', name, n, m)
    return mat


PR = 2147483029        # prime, = 1 mod 4


def sqrt_m1(p):
    for a_ in range(2, 1000):
        r_ = pow(a_, (p - 1) // 4, p)
        if r_ * r_ % p == p - 1:
            return r_
    raise ValueError


IU = sqrt_m1(PR)


def ev_mod(p, env):
    tot = 0
    for m, co in p.d.items():
        v = co.numerator * pow(co.denominator, -1, PR) % PR
        for name, e in m:
            v = v * pow(IU if name == 'I' else env[name], e, PR) % PR
        tot = (tot + v) % PR
    return tot


def rank_mod(rows_):
    A = [list(r_) for r_ in rows_]
    rk, col, ncol = 0, 0, len(A[0]) if A else 0
    for col in range(ncol):
        piv = next((i for i in range(rk, len(A)) if A[i][col] % PR), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        inv = pow(A[rk][col], -1, PR)
        A[rk] = [x * inv % PR for x in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][col] % PR:
                f_ = A[i][col]
                A[i] = [(x - f_ * y) % PR for x, y in zip(A[i], A[rk])]
        rk += 1
    return rk


def rank_at(mat, rows, new, env):
    return rank_mod([[ev_mod(mat[(r_, n)], env) for n in new] for r_ in rows])


m6 = coeff_matrix(RES6, NEW6)
vars6 = sorted({v for p in m6.values() for m in p.d for v, e in m})
print('variables in the level-6 coefficients of the new constants:', vars6, flush=True)
L5rows = {k: v for k, v in chk.items() if k.startswith('L5')}
m5 = coeff_matrix(L5rows, NEW5)
vars5 = sorted({v for p in m5.values() for m in p.d for v, e in m})
print('variables in the level-5 coefficients of the new constants:', vars5, flush=True)
rnd = random.Random(78)
for trial in range(3):
    env = {v: rnd.randrange(1, PR) for v in set(vars6) | set(vars5) | {'K0', 'Kb0'}}
    env['u0'] = pow(env['K0'], -1, PR)
    env['ub0'] = pow(env['Kb0'], -1, PR)
    r6 = rank_at(m6, list(RES6), NEW6, env)
    r5 = rank_at(m5, list(L5rows), NEW5, env)
    print('trial %d (mod %d): coefficient rank of the 9 level-6 rows in the 6 new constants = %d; control: the 7 '
          'level-5 rows in their 5 constants = %d' % (trial, PR, r6, r5), flush=True)
print('done (%.1fs)' % (time.time() - t0))
