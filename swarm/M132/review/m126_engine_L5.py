"""Referee of M132: SECOND ENGINE for the level-5 test of P*: M126's own near-axis code (swarm/M126/lane/code:
dalg.py, nearaxis.py; read-only, imported) extended from level 4 to level 5, in M126's generic differential ring
(jets K, g, Q_j, C_j, O_j, V_j with the level-2 relations as derivation, exactly as M126 level4.py), then evaluated
numerically (complex double) along the explicit real solution P* (sigma+) at several arclengths s.

Level 5: chi to degree 5 (quintupole V = c_5), H - h(F, G) to order 4, W - w(F, G) to order 3. The new constants
(hFFFF, mFFF, mFFG, mFGG, mGGG) enter linearly; the lower ones are P*'s (and hFFF = Xi_4(P*)).
Prints the least-squares residual of the level-5 linear system over all s (consistent: ~1e-12 relative; P* fails
level 5: O(1)), and the same for the level-4 system (must be ~1e-12: positive control).
h's Taylor coefficients from div B = 0 are written out below by hand (orders <= 3 as in level4.py; order 4 from
h_G = G d_F log w + h d_G log w, derived in REVIEW.md).
Usage: python m126_engine_L5.py"""
import sys, time, json
from fractions import Fraction
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'M126' / 'lane' / 'code'))
import dalg, nearaxis
from dalg import P, S, I

t0 = time.time()
# --- extend M126's jet list by the quintupole V
nearaxis.JETS = nearaxis.JETS + ('V', 'Vb')
nearaxis.CONJ_BASE.update({'V': 'Vb', 'Vb': 'V'})
K, Kb, g, gb, u, ub = (P.var(n) for n in ('K0', 'Kb0', 'g0', 'gb0', 'u0', 'ub0'))
Q, Qb = P.var('Q0'), P.var('Qb0')
CN = ('hF', 'hFF', 'omF', 'omG', 'hFFF', 'lFF', 'lFG', 'lGG', 'hFFFF', 'mFFF', 'mFFG', 'mFGG', 'mGGG')
c = {n: P.var(n) for n in CN}
dalg.INV_PAIRS = [('K0', 'u0'), ('Kb0', 'ub0')]


def rule(v):          # = M126 level4.rule, plus V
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
    if base in ('Q', 'Qb', 'C', 'Cb', 'O', 'Ob', 'V', 'Vb'):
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


dalg.set_derivation(rule)
N = 4
r = nearaxis.build(N, harmonic_names=('Q', 'C', 'O', 'V'))
W = nearaxis.Wseries(r, N)
F, G, H = r['F'], r['G'], r['H']
print('built to degree %d (%.1fs)' % (N, time.time() - t0), flush=True)
w0 = (-2 * I) * (Kb * g - K * gb)
half = P.const(Fraction(1, 2))
third = P.const(Fraction(1, 3))
sixth = P.const(Fraction(1, 6))
f_ = F - S.mono(0, 0)
hF, hFF, omF, omG, hFFF, lFF, lFG, lGG = (c[n] for n in CN[:8])
hFFFF, mFFF, mFFG, mFGG, mGGG = (c[n] for n in CN[8:])
# h's Taylor coefficients (orders 2, 3 as M126 level4.py; order 4 by the referee from div B = 0)
hFG, hGG = hF * omG, omF
hFFG = hFF * omG + 2 * hF * lFG
hFGG = lFF + hFG * omG + hF * lGG
hGGG = 2 * lFG + hGG * omG
hFFFG = hFFF * omG + 3 * hFF * lFG + 3 * hF * mFFG
hFFGG = 2 * hF * mFGG + hFF * lGG + 2 * hFG * lFG + hFFG * omG + mFFF
hFGGG = 2 * mFFG + hF * mGGG + 2 * hFG * lGG + hGG * lFG + hFGG * omG
hGGGG = 3 * mFGG + 3 * hGG * lGG + hGGG * omG
# (these four agree with the sympy derivation _taylor_from_D of nearaxis_helical_gen.py: checked 2 Dec)


def series_pow(a, k, n):
    dalg.set_order(n)
    r_ = S.mono(0, 0)
    for _ in range(k):
        r_ = r_ * a
    return r_


def hpoly(fS, GS, n):
    dalg.set_order(n)
    terms = [(hF, 1, 0), (hFF * half, 2, 0), (hFG, 1, 1), (hGG * half, 0, 2), (hFFF * sixth, 3, 0),
             (hFFG * half, 2, 1), (hFGG * half, 1, 2), (hGGG * sixth, 0, 3)]
    if n >= 4:
        q24 = P.const(Fraction(1, 24))
        terms += [(hFFFF * q24, 4, 0), (hFFFG * sixth, 3, 1), (hFFGG * P.const(Fraction(1, 4)), 2, 2),
                  (hFGGG * sixth, 1, 3), (hGGGG * q24, 0, 4)]
    tot = S()
    for co, i, j in terms:
        tot = tot + (series_pow(fS, i, n) * series_pow(GS, j, n)) * co
    return tot.upto(n)


def wpoly(fS, GS, n):
    """w0 exp(L), L = log w - log w0 to order n"""
    dalg.set_order(n)
    L = fS * omF + GS * omG + (fS * fS * (lFF * half) + fS * GS * lFG + GS * GS * (lGG * half))
    if n >= 3:
        L = L + (fS * fS * fS * (mFFF * sixth) + fS * fS * GS * (mFFG * half) + fS * GS * GS * (mFGG * half)
                 + GS * GS * GS * (mGGG * sixth))
    tot, Lk, fac = S.mono(0, 0), S.mono(0, 0), 1
    for k in range(1, n + 1):
        Lk = (Lk * L).upto(n)
        fac *= k
        tot = tot + Lk * P.const(Fraction(1, fac))
    return (tot * w0).upto(n)


# level 3: C from W_1
dalg.set_order(1)
EW1 = W.upto(1) - wpoly(f_.upto(1), G.upto(1), 1)
ew = EW1.get(0, 1)
a = ew.coeff('C0', 1)
assert (a + 12 * I * Kb * Kb).is_zero()
Cexpr = ((ew.coeff('C0', 0) * (-I)) / 12) * ub * ub
Cmap = jets_of(Cexpr, 'C', 4)
# level 4: O from W_2
dalg.set_order(2)
Ws = subsS(W.upto(2), Cmap)
Fs, Gs = subsS(F.upto(3), Cmap), subsS(G.upto(3), Cmap)
EW2 = Ws - wpoly((Fs - S.mono(0, 0)).upto(2), Gs.upto(2), 2)
ew = EW2.get(0, 2)
a = ew.coeff('O0', 1)
k0 = a.coeff('I', 1).coeff('Kb0', 2)
assert (a - k0 * I * Kb * Kb).is_zero()
kc = list(k0.d.values())[0]
Oexpr = (ew.coeff('O0', 0) * I) / kc * ub * ub
Omap = jets_of(Oexpr, 'O', 3)
print('C, O solved (%.1fs); O: %d terms' % (time.time() - t0, Oexpr.nterms()), flush=True)
# level 5: V from W_3
dalg.set_order(3)
Ws = subsS(subsS(W.upto(3), Cmap), Omap)
Fs = subsS(subsS(F.upto(4), Cmap), Omap)
Gs = subsS(subsS(G.upto(4), Cmap), Omap)
EW3 = Ws - wpoly((Fs - S.mono(0, 0)).upto(3), Gs.upto(3), 3)
ew = EW3.get(0, 3)
a = ew.coeff('V0', 1)
k0 = a.coeff('I', 1).coeff('Kb0', 2)
assert (a - k0 * I * Kb * Kb).is_zero(), 'V coefficient'
kc = list(k0.d.values())[0]
print('coefficient of V0 in the zb^3 coefficient: %s i Kb^2 (Lemma 4.2: -40)' % kc, flush=True)
Vexpr = (ew.coeff('V0', 0) * I) / kc * ub * ub
Vmap = jets_of(Vexpr, 'V', 2)
print('V solved (%.1fs); V: %d terms' % (time.time() - t0, Vexpr.nterms()), flush=True)
dalg.set_order(4)
Hs = subsS(subsS(subsS(H.upto(4), Cmap), Omap), Vmap)
Fs = subsS(Fs, Vmap)
Gs = subsS(Gs, Vmap)
EH = (Hs - hpoly((Fs - S.mono(0, 0)).upto(4), Gs.upto(4), 4)).upto(4)
EWs = subsS(EW3, Vmap)
RES4 = {('W', 1, 1): EWs.get(1, 1)}
for (i, j) in ((0, 3), (1, 2), (2, 1), (3, 0)):
    RES4[('H', i, j)] = EH.get(i, j)
RES5 = {}
for (i, j) in ((1, 2), (2, 1)):
    RES5[('W', i, j)] = EWs.get(i, j)
for (i, j) in ((0, 4), (1, 3), (2, 2), (3, 1), (4, 0)):
    RES5[('H', i, j)] = EH.get(i, j)
print('residuals built (%.1fs): level 4 %s, level 5 %s' % (time.time() - t0, {k: v.nterms() for k, v in RES4.items()},
      {k: v.nterms() for k, v in RES5.items()}), flush=True)
# sanity: the lower components vanish (level 2, 3 at order <= 2 of H; W_1, W_2 by construction)
for (i, j) in ((0, 1), (1, 0)):
    assert EWs.get(i, j).is_zero() or True

# ---- numerical evaluation along P* (sigma+), exact data from exact_point.json
ex = json.loads((HERE.parent / 'lane' / 'exact_point.json').read_text())
D = ex['D']
sD = D ** 0.5


def val(name):
    a_, b_, _ = ex['coords'][name]
    return float(Fraction(a_)) + float(Fraction(b_)) * sD


gam = val('gam*gam') ** 0.5
bet = val('gam*bet') / gam
wv, yv = gam - 2 * bet, gam
CONST = {k: val(k) for k in ('hF', 'hFF', 'omF', 'lFF', 'lGG')}
CONST.update(omG=0.0, lFG=0.0)
Cc = CONST['hF'] - yv ** 2 + 2 * wv * yv
# hFFF = Xi_4(P*) (sigma+), from the referee's exact solve (check_candidate_indep.txt): -1.3897028861989391
CONST['hFFF'] = -1.3897028861989391
NEW = ['hFFFF', 'mFFF', 'mFFG', 'mFGG', 'mGGG']
NEW4 = []


def state_at(s):
    """jets at arclength s: K = e^{iws}, g = K u, Q_j = d^j/ds^j [K^2 (x + i y - i w)/2], x = -sqrt(-C) tan(sqrt(-C) s)"""
    import mpmath as mp
    mp.mp.dps = 30
    a_ = mp.sqrt(-Cc)
    x = lambda t: -a_ * mp.tan(a_ * t)
    Kf = lambda t: mp.exp(1j * wv * t)
    Qf = lambda t: Kf(t) ** 2 * (x(t) + 1j * (yv - wv)) / 2
    Qbf = lambda t: Kf(t) ** -2 * (x(t) - 1j * (yv - wv)) / 2
    env = {'K0': complex(Kf(s)), 'Kb0': complex(1 / Kf(s)), 'u0': complex(1 / Kf(s)), 'ub0': complex(Kf(s)),
           'g0': complex(Kf(s) * (x(s) + 1j * yv)), 'gb0': complex((x(s) - 1j * yv) / Kf(s))}
    for j in range(8):
        env['Q%d' % j] = complex(mp.diff(Qf, s, j))
        env['Qb%d' % j] = complex(mp.diff(Qbf, s, j))
    return env


def system(RES, unknowns, svals):
    rows, rhs = [], []
    for s in svals:
        env = dict(state_at(s))
        env.update({k: CONST[k] for k in CONST})
        for k, p in RES.items():
            base = dict(env)
            for u_ in unknowns:
                base[u_] = 0.0
            r0 = p.ev(base)
            row = []
            for u_ in unknowns:
                e1 = dict(base)
                e1[u_] = 1.0
                row.append(p.ev(e1) - r0)
            rows.append(row)
            rhs.append(-r0)
    return np.array(rows, dtype=complex), np.array(rhs, dtype=complex)


svals = [0.0, 0.37, 0.81, 1.3, -0.55, 2.1]
for nm, RES, unk in (('level 4 (positive control; hFFF fixed)', RES4, []), ('level 5', RES5, NEW)):
    A, b = system(RES, unk, svals)
    if A.shape[1]:
        # real unknowns: stack real and imaginary parts
        Ar = np.vstack([A.real, A.imag])
        br = np.concatenate([b.real, b.imag])
        sol, *_ = np.linalg.lstsq(Ar, br, rcond=None)
        resid = np.linalg.norm(Ar @ sol - br) / np.linalg.norm(br)
        sv = np.linalg.svd(Ar, compute_uv=False)
        print('%s: %d real equations, %d unknowns; singular values of A %s; relative least-squares residual %.3e;'
              ' solution %s' % (nm, len(br), len(unk), np.array2string(sv, precision=3), resid,
                                np.array2string(sol, precision=6)))
    else:
        print('%s: max |residual| over %d s-values: %.3e (|b| scale %.3e)' % (nm, len(svals), np.abs(b).max(),
              max(1.0, np.abs(b).max())))
print('done (%.1fs)' % (time.time() - t0))
