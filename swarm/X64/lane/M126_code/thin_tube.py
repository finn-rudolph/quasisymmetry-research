"""
Leading-order form of levels 3 and 4 on a closed axis near the purely toroidal field (result.md, Section 7f, Prop. 7.8).

Scaling ansatz (T):   K = k0 + e K1(s) + ...,  Q = e Q1(s) + ...,  g = e^2 (gamma + e g3(s)) + ...,  hF = e^4 eta,
  hFF = e^2 aFF,  omF = aF/e^2,  omG = aG/e^4,  hFFF = aFFF,  lFF = bFF/e^4,  lFG = bFG/e^6,  lGG = bGG/e^8
(e -> 0; k0 real, Im gamma != 0).  By (L2):  Q1 = -K1'/(2 k0),  g3 = conj(gamma) K1/k0 + const.
The program substitutes the ansatz into the exact polynomials C3, w11, e03, e12 (and the formal conjugates) and proves:
 (1) C3 = e * [linear in Q1] + O(e^2);   w11 = e^-2 * BG + e^-1 * [linear] + ...;   e03, e12 = e^-1 * [linear] + ...
     where BG = 2i(gamma - conj gamma) k0 * [ al0 k0^2 + 2 al1 k0 Re(gamma) + al2 |gamma|^2 ],
     al0 = aF^2 + bFF,  al1 = aF aG + bFG,  al2 = aG^2 + bGG   (rescaled w_FF/w, w_FG/w, w_GG/w);
 (2) for a Fourier mode K1 = A exp(i nu s) + B exp(-i nu s), nu != 0, the linear parts are the rows (in A, conj B)
       C3 :  [ -k0^3 nu^2/2 + i d k0 nu (aF k0 + aG conj(gamma)) ] A + [ -k0^3 nu^2/2 - i d k0 nu (aF k0 + aG gamma) ] conj(B),
       w11:  d * { [2 i Qf(conj gamma) - aG k0^2 nu] A + [2 i Qf(gamma) - aG k0^2 nu] conj(B) },
       e12:  -(i nu d/(2 k0)) [ Qf(gamma) + aG d (aF k0 + aG gamma) ] conj(B)          (no A),
       conj(e12):  (i nu d/(2 k0)) [ Qf(conj gamma) - aG d (aF k0 + aG conj gamma) ] A   (no conj(B)),
     with d = gamma - conj(gamma), Qf(X) = al0 k0^2 + 2 al1 k0 X + al2 X^2;
 (3) if al1 = -aF aG, al2 = -aG^2 ("case II": (w^2)_FG = (w^2)_GG = 0 at leading order) and BG = 0, then the rows of
     w11, e03, conj(e03), e12, conj(e12) are all multiples of the row of C3 (or zero), identically in nu.
Run: python3 code/thin_tube.py        (2 s)
"""
import sys, time
from fractions import Fraction as Fr
import dalg
from dalg import P
import level4
from level4 import cj

t0 = time.time()
d4 = level4.compute(3, verbose=False)
polys = {'C3': d4['C3'], 'w11': d4['w11'], 'e03': d4['e03'], 'e03c': cj(d4['e03']), 'e12': d4['e12'], 'e12c': cj(d4['e12'])}
dalg.INV_PAIRS[:] = [('e', 'ei'), ('k0', 'k0i')]
c = lambda x: P.const(Fr(x))
V = P.var
I, e, ei, k0, k0i, ga, gab, nu = V('I'), V('e'), V('ei'), V('k0'), V('k0i'), V('ga'), V('gab'), V('nu')
K1, Kb1, G3, Gb3 = V('K1'), V('Kb1'), V('G3'), V('Gb3')
aF, aG, bFF, bFG, bGG = V('aF'), V('aG'), V('bFF'), V('bFG'), V('bGG')
sub = {'K0': k0 + e * K1, 'Kb0': k0 + e * Kb1, 'u0': k0i - e * K1 * k0i * k0i, 'ub0': k0i - e * Kb1 * k0i * k0i,
       'g0': e * e * (ga + e * G3), 'gb0': e * e * (gab + e * Gb3),
       'hF': e ** 4 * V('eta'), 'hFF': e ** 2 * V('aFF'), 'omF': ei ** 2 * aF, 'omG': ei ** 4 * aG,
       'hFFF': V('aFFF'), 'lFF': ei ** 4 * bFF, 'lFG': ei ** 6 * bFG, 'lGG': ei ** 8 * bGG}
for j in range(6):
    sub[f'Q{j}'] = e * V(f'q{j}'); sub[f'Qb{j}'] = e * V(f'qb{j}')
pert = {'K1', 'Kb1', 'G3', 'Gb3'} | {f'q{j}' for j in range(6)} | {f'qb{j}' for j in range(6)}


def by_order(p):
    out = {}
    for mono, cf in p.d.items():
        dd = dict(mono)
        o = dd.pop('e', 0) - dd.pop('ei', 0)
        key = tuple(sorted(dd.items()))
        out.setdefault(o, {})
        out[o][key] = out[o].get(key, 0) + cf
    return {o: P({m: v for m, v in dct.items() if v != 0}) for o, dct in out.items() if any(v != 0 for v in dct.values())}


def pdeg(pp):
    return sorted(set(sum(x for v, x in mono if v in pert) for mono in pp.d))


# (1)
lin = {}
for nm, p in polys.items():
    bo = by_order(p.subs(sub))
    L = min(bo)
    if nm == 'w11':
        assert L == -2 and pdeg(bo[L]) == [0] and pdeg(bo[L + 1]) == [1]
        BG = bo[L]
        lin[nm] = bo[L + 1]
    else:
        assert L == (1 if nm == 'C3' else -1) and pdeg(bo[L]) == [1], (nm, L, pdeg(bo[L]))
        lin[nm] = bo[L]
al0, al1, al2 = aF * aF + bFF, aF * aG + bFG, aG * aG + bGG
dgam = ga - gab
assert (BG - c(2) * I * dgam * k0 * (al0 * k0 * k0 + al1 * k0 * (ga + gab) + al2 * ga * gab)).is_zero()
print("(1) leading orders: C3 ~ e^1 (linear), w11 ~ e^-2 (background relation BG) and e^-1 (linear), e03, e12 ~ e^-1 (linear): OK")
# (2)
dalg.INV_PAIRS[:] = [('k0', 'k0i')]
A, Bb = V('A'), V('Bb')
msub = {'K1': A, 'Kb1': Bb, 'G3': gab * A * k0i, 'Gb3': ga * Bb * k0i}
for j in range(6):
    msub[f'q{j}'] = c(Fr(-1, 2)) * (I * nu) ** (j + 1) * A * k0i
    msub[f'qb{j}'] = c(Fr(-1, 2)) * (I * nu) ** (j + 1) * Bb * k0i
rows = {}
for nm, p in lin.items():
    q = P(dict(p.d)).subs(msub)
    a_, b_ = q.coeff('A', 1), q.coeff('Bb', 1)
    assert (q - a_ * A - b_ * Bb).is_zero()
    rows[nm] = (a_, b_)
Qf = lambda X: al0 * k0 * k0 + c(2) * al1 * k0 * X + al2 * X * X
C3A = c(Fr(-1, 2)) * k0 ** 3 * nu * nu + I * dgam * k0 * nu * (aF * k0 + aG * gab)
C3B = c(Fr(-1, 2)) * k0 ** 3 * nu * nu - I * dgam * k0 * nu * (aF * k0 + aG * ga)
assert (rows['C3'][0] - C3A).is_zero() and (rows['C3'][1] - C3B).is_zero()
assert (rows['w11'][0] - dgam * (c(2) * I * Qf(gab) - aG * k0 * k0 * nu)).is_zero()
assert (rows['w11'][1] - dgam * (c(2) * I * Qf(ga) - aG * k0 * k0 * nu)).is_zero()
assert rows['e12'][0].is_zero() and (rows['e12'][1] + c(Fr(1, 2)) * I * nu * dgam * k0i * (Qf(ga) + aG * dgam * (aF * k0 + aG * ga))).is_zero()
assert rows['e12c'][1].is_zero() and (rows['e12c'][0] - c(Fr(1, 2)) * I * nu * dgam * k0i * (Qf(gab) - aG * dgam * (aF * k0 + aG * gab))).is_zero()
print("(2) rows of C3, w11, e12 for a Fourier mode: as stated; conj(e12) has no conj(B)-term: OK")
# (3)
caseII = {'bFG': c(-2) * aF * aG, 'bGG': c(-2) * aG * aG,
          'bFF': c(-1) * aF * aF + (aF * aG * k0 * (ga + gab) + aG * aG * ga * gab) * k0i * k0i}
assert BG.subs(caseII).is_zero()
for nm in ('w11', 'e03', 'e03c', 'e12', 'e12c'):
    a_, b_ = rows[nm][0].subs(caseII), rows[nm][1].subs(caseII)
    assert (a_ * C3B - b_ * C3A).is_zero(), nm
assert rows['e12'][1].subs(caseII).is_zero() and rows['e12c'][0].subs(caseII).is_zero()
assert not rows['e03'][0].subs(caseII).is_zero()
print("(3) case II: BG = 0 and all rows are multiples of the C3 row (e12 rows vanish): OK")
print("ALL CHECKS PASSED   [%.1fs]" % (time.time() - t0))
