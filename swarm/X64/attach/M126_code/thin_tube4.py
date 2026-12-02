"""
Case II of the small-W scaling with a_G != 0: the next order of levels 3 and 4, linearised at the circle
(result.md, Section 7f, Proposition 7.12).

Scaling (S) with case-II constants and corrections of relative order e^2:
    g = e^2 G, hF = e^4 eta, hFF = e^2 aFF, hFFF = aFFF, omF = aF/e^2, omG = aG/e^4,
    lFF = (al0 - aF^2 + e^2 dFF)/e^4,  lFG = (-2 aF aG + e^2 dFG)/e^6,  lGG = (-2 aG^2 + e^2 dGG)/e^8.
By Proposition 7.10 the coefficients of e^-2 in w11, e12, e03 and the leading part of C3 are multiples of J and D0 J.
Hence the following combinations of the exact residuals have NO term of order e^-2 (asserted):
    X1 = 2i K Kb^2 e12 - Qb K^2 w11,
    X2 = e03 - e^-2 (aG d K^2/(6 Kb |K|^4)) C3 - m0 w11/(2i |K|^2),        m0 = (K^3 Qb/Kb^2 - 2 K Q)/3,
    X3 = D(w11/|K|^2) - e^-2 (2i d aG/|K|^4) C3          (D = the exact derivation of (L2)),
and their coefficients E1, E2, E3 of order e^0 must vanish on the limit of a family of solutions.  E1, E2 are complex,
E3 is real: five real ODEs.  (dFF drops out: it only shifts J.)  The program linearises them at the circle (K = k0 + e K1, Q = e Q1,
G = gamma + e conj(gamma) K1/k0), inserts a Fourier mode K1 = A exp(i nu s) + B exp(-i nu s) in the kernel of the
row of C3 (first-order solution of J = 0), and analyses the resulting linear equations for the correction constants
x = (dFG, dGG, aFFF, aFF, eta):  order e^0 = background relations, order e^1 = ten real equations per mode.
Run: python3 code/thin_tube4.py        (2 s)
"""
import sys
import time
import random
from fractions import Fraction as Fr
import dalg
from dalg import P
import level4

t0 = time.time()
d4 = level4.compute(3, verbose=False)
polys = {'C3': d4['C3'], 'w11': d4['w11'], 'e03': d4['e03'], 'e12': d4['e12']}
dalg.INV_PAIRS[:] = [('e', 'ei'), ('K0', 'u0'), ('Kb0', 'ub0')]
c = lambda x: P.const(Fr(x))
V = P.var
I, e, ei = V('I'), V('e'), V('ei')
K, Kb, G, Gb, u, ub = V('K0'), V('Kb0'), V('G'), V('Gb'), V('u0'), V('ub0')
aF, aG, al0, dFF, dFG, dGG, eta = V('aF'), V('aG'), V('al0'), V('dFF'), V('dFG'), V('dGG'), V('eta')
Q = [V(f'Q{j}') for j in range(8)]
Qb = [V(f'Qb{j}') for j in range(8)]
sub = {'g0': e * e * G, 'gb0': e * e * Gb, 'hF': e ** 4 * eta, 'hFF': e ** 2 * V('aFF'), 'hFFF': V('aFFF'),
       'omF': ei ** 2 * aF, 'omG': ei ** 4 * aG,
       'lFF': ei ** 4 * (al0 - aF * aF) + ei ** 2 * dFF,
       'lFG': ei ** 6 * (c(-2) * aF * aG) + ei ** 4 * dFG,
       'lGG': ei ** 8 * (c(-2) * aG * aG) + ei ** 6 * dGG}
S = {nm: p.subs(sub) for nm, p in polys.items()}
print("substituted the scaling   [%.0fs]" % (time.time() - t0), flush=True)


def rule_eps(v):
    """the exact derivation of (L2) in the scaled variables"""
    if v == 'K0':
        return e * e * G - c(2) * Kb * Q[0]
    if v == 'Kb0':
        return e * e * Gb - c(2) * K * Qb[0]
    if v == 'G':
        return e * e * eta * K - c(2) * Gb * Q[0]
    if v == 'Gb':
        return e * e * eta * Kb - c(2) * G * Qb[0]
    if v == 'u0':
        return c(-1) * u * u * (e * e * G - c(2) * Kb * Q[0])
    if v == 'ub0':
        return c(-1) * ub * ub * (e * e * Gb - c(2) * K * Qb[0])
    if v[:2] == 'Qb' and v[2:].isdigit():
        return V('Qb%d' % (int(v[2:]) + 1))
    if v[0] == 'Q' and v[1:].isdigit():
        return V('Q%d' % (int(v[1:]) + 1))
    return P()


dalg.set_derivation(rule_eps)
d = G * Kb - Gb * K
assert d.D().is_zero()
half, third = c(Fr(1, 2)), c(Fr(1, 3))
m0 = (K ** 3 * Qb[0] * ub * ub - c(2) * K * Q[0]) * third
X1 = c(2) * I * K * Kb * Kb * S['e12'] - Qb[0] * K * K * S['w11']
X2 = S['e03'] - ei * ei * aG * d * K * K * ub * (u * ub) ** 2 * S['C3'] / 6 + I * half * m0 * u * ub * S['w11']
X3 = (S['w11'] * u * ub).D() - ei * ei * c(2) * I * d * aG * (u * ub) ** 2 * S['C3']
print("formed X1, X2, X3   [%.0fs]" % (time.time() - t0), flush=True)


def by_order(p, omax):
    out = {}
    for mono, cf in p.d.items():
        dd = dict(mono)
        o = dd.pop('e', 0) - dd.pop('ei', 0)
        if o > omax:
            continue
        key = tuple(sorted(dd.items()))
        out.setdefault(o, {})
        out[o][key] = out[o].get(key, 0) + cf
    return {o: P({m: v for m, v in dct.items() if v != 0}) for o, dct in out.items() if any(v != 0 for v in dct.values())}


E = {}
for nm, X in (('E1', X1), ('E2', X2), ('E3', X3)):
    bo = by_order(X, 0)
    assert min(bo) == 0, (nm, sorted(bo))
    E[nm] = bo[0]
    print("%s: no terms of order e^-2; coefficient of e^0: %d terms, constants %s" % (
        nm, E[nm].nterms(), sorted(v for v in E[nm].vars() if v[0] in 'ade' and v not in ('e', 'ei'))), flush=True)
C30 = by_order(S['C3'], 0)[0]
# E1, E2, E3 are affine in (eta, aFF, aFFF), and eta, aFF occur only with a factor aG   (used in Theorem 9')
for nm in ('E1', 'E2', 'E3'):
    assert max(sum(x for v, x in mono if v in ('eta', 'aFF', 'aFFF')) for mono in E[nm].d) <= 1, nm
    for cst in ('eta', 'aFF'):
        assert all(dict(mono).get('aG', 0) >= 1 for mono in E[nm].coeff(cst, 1).d), (nm, cst)
print("E1, E2, E3 are affine in (eta, aFF, aFFF); eta and aFF occur only multiplied by aG: OK")


class CMapS(dict):
    pairs = {'K0': 'Kb0', 'Kb0': 'K0', 'u0': 'ub0', 'ub0': 'u0', 'G': 'Gb', 'Gb': 'G'}

    def get(self, v, default=None):
        if v in self.pairs:
            return self.pairs[v]
        if v[:2] == 'Qb' and v[2:].isdigit():
            return 'Q' + v[2:]
        if v[0] == 'Q' and v[1:].isdigit():
            return 'Qb' + v[1:]
        return v


cjS = lambda p: p.conj(CMapS())
assert (E['E3'] - cjS(E['E3'])).is_zero()            # E3 is real
E['E1c'], E['E2c'] = cjS(E['E1']), cjS(E['E2'])

# ---------------- linearisation at the circle
dalg.INV_PAIRS[:] = [('e', 'ei'), ('k0', 'k0i')]
k0, k0i, ga, gab, nu = V('k0'), V('k0i'), V('ga'), V('gab'), V('nu')
K1, Kb1 = V('K1'), V('Kb1')
lin = {'K0': k0 + e * K1, 'Kb0': k0 + e * Kb1, 'u0': k0i - e * K1 * k0i ** 2, 'ub0': k0i - e * Kb1 * k0i ** 2,
       'G': ga + e * gab * K1 * k0i, 'Gb': gab + e * ga * Kb1 * k0i}
for j in range(8):
    lin[f'Q{j}'] = e * V(f'q{j}')
    lin[f'Qb{j}'] = e * V(f'qb{j}')
A, Bb = V('A'), V('Bb')
msub = {'K1': A, 'Kb1': Bb}
for j in range(8):
    msub[f'q{j}'] = c(Fr(-1, 2)) * (I * nu) ** (j + 1) * A * k0i
    msub[f'qb{j}'] = c(Fr(-1, 2)) * (I * nu) ** (j + 1) * Bb * k0i
gr, Gm = V('gr'), V('Gm')
rs = {'ga': gr + I * Gm, 'gab': gr - I * Gm}
bgal0 = {'al0': (c(2) * aF * aG * gr * k0 + aG * aG * (gr * gr + Gm * Gm)) * k0i * k0i}       # J = 0 on the circle


def circle(p):
    bo = by_order(p.subs(lin), 1)
    z = bo.get(0, P()).subs(rs).subs(bgal0)
    f = bo.get(1, P()).subs(msub).subs(rs).subs(bgal0)
    return z, (f.coeff('A', 1), f.coeff('Bb', 1))


zC, (cA, cB) = circle(C30)
assert zC.is_zero()
print("row of C3 (first order): A * (%s)  +  conj(B) * (%s)" % (cA, cB))
bg, val = {}, {}
for nm in ('E1', 'E1c', 'E2', 'E2c', 'E3'):
    z, (rA, rB) = circle(E[nm])
    bg[nm] = z
    val[nm] = rA * cB - rB * cA                        # on the kernel (A, conj B) = (cB, -cA)
    print("%s: background part %d terms, first-order value %d terms   [%.0fs]" % (nm, z.nterms(), val[nm].nterms(), time.time() - t0), flush=True)

import os
import pickle
pickle.dump({'val': {k: v.d for k, v in val.items()}, 'bg': {k: v.d for k, v in bg.items()}},
            open(os.path.join(os.environ.get('TMPDIR', '.'), 'tt4_val.pkl'), 'wb'))          # for code/thin_tube4_num.py

# ---------------- the linear system for the correction constants
unknowns = ['dFG', 'dGG', 'aFFF', 'aFF', 'eta']
assert all('dFF' not in E[nm].vars() for nm in E)
params = ['k0', 'gr', 'Gm', 'aF', 'aG', 'nu']
eqs = {}          # real equations: polynomials in the unknowns (affine) and the parameters
for nm in ('E1', 'E2', 'E3'):
    for part in (0, 1):
        q = bg[nm].coeff('I', part)
        if not q.is_zero():
            eqs['bg ' + nm + (' re', ' im')[part]] = q
for nm in ('E1', 'E1c', 'E2', 'E2c', 'E3'):
    for part in (0, 1):
        q = val[nm].coeff('I', part)
        if not q.is_zero():
            eqs[nm + (' re', ' im')[part]] = q
for nm, q in eqs.items():
    assert max(q.degree_in(x) for x in unknowns) <= 1, nm
print("%d real equations, affine in %s:  %s" % (len(eqs), unknowns, ", ".join(eqs)))

# ---------------- certificates: two combinations of the equations that contain no unknown
dalg.INV_PAIRS[:] = [('k0', 'k0i'), ('nu', 'nui'), ('Gm', 'Gmi')]
nui, Gmi = V('nui'), V('Gmi')
b = aF * k0 + aG * gr


def div_aG(p):
    out = {}
    for mono, cf in p.d.items():
        dd = dict(mono)
        assert dd.get('aG', 0) >= 1, "not divisible by aG"
        dd['aG'] -= 1
        if dd['aG'] == 0:
            del dd['aG']
        out[tuple(sorted(dd.items()))] = cf
    return P(out)


e3r, e3i, b1, b2 = eqs['E3 re'], eqs['E3 im'], eqs['bg E1 re'], eqs['bg E1 im']
# pivots:  E3 re = 8 Gm^2 k0 nu^3 (k0 dFG + gr dGG) + ...,   E3 im = 32 Gm^4 nu^2 (-aG dFG + aF dGG) + ...
assert (e3r.coeff('dFG', 1) - c(8) * Gm ** 2 * k0 ** 2 * nu ** 3).is_zero() and (e3r.coeff('dGG', 1) - c(8) * Gm ** 2 * gr * k0 * nu ** 3).is_zero()
assert (e3i.coeff('dFG', 1) + c(32) * Gm ** 4 * aG * nu ** 2).is_zero() and (e3i.coeff('dGG', 1) - c(32) * Gm ** 4 * aF * nu ** 2).is_zero()
assert all(e3r.coeff(x, 1).is_zero() and e3i.coeff(x, 1).is_zero() for x in ('aFFF', 'aFF', 'eta'))
# bg E1 re = Gm aG k0^5 (aFF - 2 aF eta) + ...,   bg E1 im = -k0^6 aFFF + ...
assert (b1.coeff('aFF', 1) - Gm * aG * k0 ** 5).is_zero() and (b1.coeff('eta', 1) + c(2) * Gm * aF * aG * k0 ** 5).is_zero()
assert all(b1.coeff(x, 1).is_zero() for x in ('dFG', 'dGG', 'aFFF'))
assert (b2.coeff('aFFF', 1) + k0 ** 6).is_zero() and all(b2.coeff(x, 1).is_zero() for x in ('dFG', 'dGG'))


def eliminate(T):
    """b*T + (Laurent multiples of E3 re, E3 im, bg E1 im, bg E1 re): returns the combination (no unknowns left)"""
    T = T + T.coeff('aFFF', 1) * k0i ** 6 * b2                       # remove aFFF
    assert T.coeff('aFFF', 1).is_zero()
    c1, c2 = T.coeff('dFG', 1), T.coeff('dGG', 1)
    R = b * T - (c1 * aF + c2 * aG) * Gmi ** 2 * k0i * nui ** 3 / 8 * e3r - (k0 * c2 - gr * c1) * Gmi ** 4 * nui ** 2 / 32 * e3i
    assert R.coeff('dFG', 1).is_zero() and R.coeff('dGG', 1).is_zero()
    R = R - div_aG(R.coeff('aFF', 1)) * Gmi * k0i ** 5 * b1         # remove aFF and eta together
    assert all(x not in R.vars() for x in unknowns), sorted(R.vars())
    return R


Y = Gm ** 2 * (b * b + Gm ** 2 * aG ** 2)
Pos = k0 ** 6 * nu ** 6 / 4 + (c(4) * k0 ** 2 * nu ** 4 + c(2) * k0 ** 4 * nu ** 2) * Y + c(32) * Y * Y
P2 = (k0 ** 6 * nu ** 6 + (c(64) * k0 ** 4 * nu ** 2 - c(16) * k0 ** 2 * nu ** 4) * Gm ** 2 * b * b + c(384) * Gm ** 4 * b ** 4
      + aG ** 2 * Gm ** 4 * (c(16) * k0 ** 2 * nu ** 4 + c(8) * k0 ** 4 * nu ** 2 + c(512) * Gm ** 2 * b * b + c(128) * Gm ** 4 * aG ** 2))
assert (eliminate(eqs['E1 re']) + Gm * aG * Pos).is_zero()
print("certificate 1:  b*[E1 re] + (multiples of E3 re, E3 im, bg E1 re, bg E1 im)  =  - Gm aG Pos,")
print("     Pos = k0^6 nu^6/4 + (4 k0^2 nu^4 + 2 k0^4 nu^2) Y + 32 Y^2 > 0,   Y = Gm^2 (b^2 + Gm^2 aG^2),  b = aF k0 + aG gr:  OK")
assert (eliminate(eqs['E1 im']) + k0 ** 2 * nu * Gmi * P2 / 16).is_zero()
print("certificate 2:  b*[E1 im] + (multiples ...)  =  - k0^2 nu/(16 Gm) * P2,")
print("     P2 = k0^6 nu^6 + (64 k0^4 nu^2 - 16 k0^2 nu^4) Gm^2 b^2 + 384 Gm^4 b^4 + aG^2 Gm^4 (16 k0^2 nu^4 + 8 k0^4 nu^2 + 512 Gm^2 b^2 + 128 Gm^4 aG^2):  OK")
# at aG = 0:  P2 = k0^4 Qnu(Gm^2 aF^2)
yv = Gm ** 2 * aF ** 2
Qnu = c(384) * yv * yv + (c(64) * k0 ** 2 * nu ** 2 - c(16) * nu ** 4) * yv + k0 ** 2 * nu ** 6
assert (P2.subs({'aG': P()}) - k0 ** 4 * Qnu).is_zero()
print("at aG = 0:  P2 = k0^4 Qnu(Gm^2 aF^2),  Qnu(y) = 384 y^2 + (64 k0^2 nu^2 - 16 nu^4) y + k0^2 nu^6  (Proposition 7.11): OK")
# the remaining six equations give nothing new
for nm, fac, ref in (('E1c re', c(-1), 'E1 re'), ('E1c im', c(-1), 'E1 im'), ('E2 im', c(Fr(-1, 6)) * k0i ** 3, 'E1 re'),
                     ('E2c im', c(Fr(-1, 6)) * k0i ** 3, 'E1 re'), ('E2 re', c(Fr(1, 6)) * k0i ** 3, 'E1 im'), ('E2c re', c(Fr(1, 6)) * k0i ** 3, 'E1 im')):
    assert (eliminate(eqs[nm]) - fac * eliminate(eqs[ref])).is_zero()
for nm in ('bg E2 re', 'bg E2 im', 'bg E3 re'):
    T = eqs[nm]
    T = T + T.coeff('aFFF', 1) * k0i ** 6 * b2
    T = T - div_aG(T.coeff('aFF', 1)) * Gmi * k0i ** 5 * b1
    assert T.is_zero()
print("the other equations are combinations of these (E1c = -E1, E2 im ~ E1 re, E2 re ~ E1 im after elimination; bg E2, bg E3 ~ bg E1): OK")
# comparison with Proposition 7.6:  n^2 PP/8 = Pos at k0 = 1, nu = n, Y = 9 rho,  PP = 2 n^4 + 20736 rho^2/n^2 + 144 rho (2 n^2 + 1)
n, rho = V('n'), V('rho')
Pos1 = n ** 6 / 4 + (c(4) * n ** 4 + c(2) * n ** 2) * (c(9) * rho) + c(32) * (c(9) * rho) ** 2
PPn2 = c(2) * n ** 6 + c(20736) * rho ** 2 + c(144) * rho * (c(2) * n ** 2 + c(1)) * n ** 2
assert (c(8) * Pos1 - PPn2).is_zero()
print("Pos at k0 = 1, nu = n, Y = 9 rho  equals  n^2/8 * (2 n^4 + 20736 rho^2/n^2 + 144 rho (2 n^2 + 1))   (the polynomial of Proposition 7.6): OK")


def rank(rows):
    rows = [list(r) for r in rows]
    rk = 0
    ncol = len(rows[0]) if rows else 0
    for col in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][col] != 0), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        pv = rows[rk][col]
        for i in range(len(rows)):
            if i != rk and rows[i][col] != 0:
                f = rows[i][col] / pv
                rows[i] = [a_ - f * b_ for a_, b_ in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def ev_exact(q, env):
    """exact value (Fraction) of a real polynomial at a rational point (P.ev is floating point)"""
    tot = Fr(0)
    for mono, cf in q.d.items():
        term = Fr(cf)
        for v, x in mono:
            assert v != 'I'
            term *= env[v] ** x
        tot += term
    return tot


def matrix_at(pt):
    env = dict(pt)
    env['k0i'] = 1 / env['k0']
    rows = []
    for nm, q in eqs.items():
        row = [ev_exact(q.coeff(x, 1), env) for x in unknowns]
        rest = q
        for x in unknowns:
            rest = rest.coeff(x, 0)
        row.append(ev_exact(rest, env))
        rows.append(row)
    return rows


# the constants (aFFF, aFF, eta) enter all fifteen equations only through two combinations: the direction
#   v = (dFG, dGG, aFFF, aFF, eta) = (0, 0, 3 aG (aG |gamma|^2 + 2 aF gr k0)/k0^2, 2 aF, 1)
# is in the kernel of the coefficient matrix (so large values of hF, hFF, hFFF along v do not matter)
vFFF = c(3) * aG * (aG * (gr * gr + Gm * Gm) + c(2) * aF * gr * k0) * k0i * k0i
for nm, q in eqs.items():
    assert (q.coeff('aFFF', 1) * vFFF + q.coeff('aFF', 1) * c(2) * aF + q.coeff('eta', 1)).is_zero(), nm
print("the direction (0, 0, 3 aG (aG |gamma|^2 + 2 aF gr k0)/k0^2, 2 aF, 1) of (dFG, dGG, aFFF, aFF, eta) is in the kernel of all 15 equations: OK")


random.seed(7)
print("\nillustration: exact ranks at random rational parameter points (coefficient matrix | augmented matrix):")
for trial in range(6):
    pt = {p_: Fr(random.randint(1, 9), random.randint(1, 5)) * random.choice((1, -1)) for p_ in params}
    pt['k0'] = abs(pt['k0'])
    pt['nu'] = pt['k0'] * random.randint(2, 6)
    if trial >= 4:
        pt['aG'] = Fr(0)
    M = matrix_at(pt)
    r1, r2 = rank([r[:-1] for r in M]), rank(M)
    print("   k0=%s gr=%s Gm=%s aF=%s aG=%s n=%s:  rank %d | %d   %s" % (
        pt['k0'], pt['gr'], pt['Gm'], pt['aF'], pt['aG'], pt['nu'] / pt['k0'], r1, r2, "inconsistent" if r2 > r1 else "consistent"))
print("ALL CHECKS PASSED   [%.0fs]" % (time.time() - t0))
