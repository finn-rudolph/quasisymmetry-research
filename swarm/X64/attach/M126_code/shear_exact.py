"""
The sheared form of levels 3 and 4 (result.md, Section 7f, Proposition 7.15 and Theorem 9'').  Exact.

If g/K is real to leading order, W|axis = 4 Im(conj(K) g) is of higher order than g.  Write
    g = c1 K + e^2 G        (c1 a real constant of the order of g;  e^2 the scale of W|axis;  G bounded),
so that (L2) reads  K' = c1 K + e^2 G - 2 Kb Q,   G' = e^2 eta K - c1 G - 2 Gb Q   with  hF = c1^2 + e^4 eta.
This is the linear change  (F, G) -> (F, G - c1 (F - 1))  of the invariant coordinates.  The Taylor coefficients of h
and log w in the new coordinates (the "sheared constants", marked ~) are related to the old ones by
    hF = hF~ + c1^2,   hFF = hFF~ - 2 c1 hF omG - c1^2 omF,
    hFFF = hFFF~ - 3 c1 (hFF omG + 2 hF lFG) - 3 c1^2 (lFF + hF omG^2 + hF lGG) - c1^3 (2 lFG + omF omG),
    omF = omF~ - c1 omG~,  omG = omG~,  lFF = lFF~ - 2 c1 lFG~ + c1^2 lGG~,  lFG = lFG~ - c1 lGG~,  lGG = lGG~
(a bijective reparametrisation of the constants; nothing else is used).  Scaling of the sheared constants:
    hF~ = e^4 eta,  hFF~ = e^2 aFF,  hFFF~ = aFFF,  omF~ = aF/e^2,  omG~ = aG/e^4,  lFF~ = bFF/e^4,  lFG~ = bFG/e^6,  lGG~ = bGG/e^8.
Notation: d = G Kb - Gb K (constant), D = the sheared derivation, D0 = its limit e -> 0 at fixed c1,
    I3 as in code/small_w.py,   Ih = I3 - 2 c1 |Q|^2/|K|^2 + (3/2) c1,   Jt = 2 aG Ih + al0,   al0 = aF^2 + bFF,
    d1 = bFG + 2 aF aG,  d2 = bGG + 2 aG^2,   X = K^2 Jt + 2 d1 G K + d2 G^2,   v = (aFFF, aFF, eta) = (3 al0, 2 aF, 1).
The program substitutes all this into the exact polynomials C3, w11, e03, e12, c (sextupole), O (octupole), with c1
kept as a symbol, and asserts (identities of polynomials):
 (1) no power of e below e^0 (C3, c), e^-2 (w11, e03, e12, O) occurs, for any power of c1;
 (2) leading coefficients:  C3 = 2 |K|^4 (D0 + 3 c1) Ih + O(e^2);   w11 = e^-2 2i d [ |K|^2 Jt + d1 (G Kb + Gb K) + d2 |G|^2 ] + O(1);
     O = e^-2 d/(24 Kb^2) X + O(1);  and exactly  c = (d/6)(aF K + aG G) + (terms without constants);
     the terms O(1) of w11 and O do not contain bFF, bFG, bGG, aFF, aFFF, and contain eta only with a factor e^2 or higher;
 (3) C3, w11, e03, e12 are of joint degree 1 in (aFFF, aFF, eta);
     C3 = 2 |K|^4 (D Ih + 3 c1 Ih) - e^2 |K|^4 (aFF - 2 aF eta) + T,  T = O(e^2) without aFF, eta entering T only as e^4 eta;
 (4) in case II (bFF = al0 - aF^2, bFG = -2 aF aG + e^2 dFG, bGG = -2 aG^2 + e^2 dGG), for the combinations X1, X2, X3 of
     Proposition 7.12 formed with D:  the coefficient of e^-2 is  c1 (Lam_j Ih + M_j al0)  with
         Lam_1 = 2i |K|^4 (2 G Kb + Gb K) aG - 6i |K|^6 aF,   M_1 = -2i |K|^4 (2 G Kb + Gb K),
         Lam_2 = (K^2/(3 Kb)) (2 G Kb + Gb K) aG - K^3 aF,    M_2 = -(K^2/(3 Kb)) (2 G Kb + Gb K),
         Lam_3 = -12 i d aG,                                  M_3 = 0;
 (5) with E_j = the coefficient of e^0 at c1 = 0 (the E_j of code/thin_tube4.py; asserted):
         Lam_j - 2 aG M_j = -6 dE_j/daFF + 6 aF dE_j/daFFF,
     so the singular terms are a shift of the constants (aFFF, aFF) by (6 aF, -6) c1 Ih/e^2, plus c1 M_j Jt/e^2;
 (6) for the full coefficient of e^0 of X_j (all powers of c1):  d/dx . v = -3i |K|^6 Jt, -(1/2) K^3 Jt, 0  (j = 1, 2, 3),
     and its derivatives with respect to aFFF and aFF do not contain c1.
Run: python3 code/shear_exact.py        (5 s)
"""
import time
from fractions import Fraction as Fr
import dalg
from dalg import P
import level4

t0 = time.time()
d4 = level4.compute(3, verbose=False)
polys = {'C3': d4['C3'], 'w11': d4['w11'], 'e03': d4['e03'], 'e12': d4['e12'], 'c': d4['c'], 'O': d4['O']}
dalg.INV_PAIRS[:] = [('e', 'ei'), ('K0', 'u0'), ('Kb0', 'ub0')]
c = lambda x: P.const(Fr(x))
V = P.var
I, e, ei = V('I'), V('e'), V('ei')
K, Kb, G, Gb, u, ub = V('K0'), V('Kb0'), V('G'), V('Gb'), V('u0'), V('ub0')
aF, aG, eta, c1 = V('aF'), V('aG'), V('eta'), V('c1')
Q = [V(f'Q{j}') for j in range(8)]
Qb = [V(f'Qb{j}') for j in range(8)]
half, third = c(Fr(1, 2)), c(Fr(1, 3))


def shear_sub(bFF, bFG, bGG):
    omG = ei ** 4 * aG
    omF = ei ** 2 * aF - c1 * omG
    lGG = ei ** 8 * bGG
    lFG = ei ** 6 * bFG - c1 * lGG
    lFF = ei ** 4 * bFF - c(2) * c1 * ei ** 6 * bFG + c1 * c1 * lGG
    hF = c1 * c1 + e ** 4 * eta
    hFF = e ** 2 * V('aFF') - c(2) * c1 * hF * omG - c1 * c1 * omF
    hFFF = (V('aFFF') - c(3) * c1 * (hFF * omG + c(2) * hF * lFG) - c(3) * c1 * c1 * (lFF + hF * omG * omG + hF * lGG)
            - c1 ** 3 * (c(2) * lFG + omF * omG))
    return {'g0': c1 * K + e * e * G, 'gb0': c1 * Kb + e * e * Gb, 'hF': hF, 'hFF': hFF, 'hFFF': hFFF,
            'omF': omF, 'omG': omG, 'lFF': lFF, 'lFG': lFG, 'lGG': lGG}


def by_order(p, omax=None):
    out = {}
    for mono, cf in p.d.items():
        dd = dict(mono)
        o = dd.pop('e', 0) - dd.pop('ei', 0)
        if omax is not None and o > omax:
            continue
        key = tuple(sorted(dd.items()))
        out.setdefault(o, {})
        out[o][key] = out[o].get(key, 0) + cf
    return {o: P({m: v for m, v in dct.items() if v != 0}) for o, dct in out.items() if any(v != 0 for v in dct.values())}


def rule_sh(v, with_e=True):
    """the sheared derivation; with_e=False: its limit e -> 0 at fixed c1"""
    ee = e * e if with_e else P()
    if v == 'K0':
        return c1 * K + ee * G - c(2) * Kb * Q[0]
    if v == 'Kb0':
        return c1 * Kb + ee * Gb - c(2) * K * Qb[0]
    if v == 'G':
        return ee * eta * K - c1 * G - c(2) * Gb * Q[0]
    if v == 'Gb':
        return ee * eta * Kb - c1 * Gb - c(2) * G * Qb[0]
    if v == 'u0':
        return c(-1) * u * u * (c1 * K + ee * G - c(2) * Kb * Q[0])
    if v == 'ub0':
        return c(-1) * ub * ub * (c1 * Kb + ee * Gb - c(2) * K * Qb[0])
    if v[:2] == 'Qb' and v[2:].isdigit():
        return V('Qb%d' % (int(v[2:]) + 1))
    if v[0] == 'Q' and v[1:].isdigit():
        return V('Q%d' % (int(v[1:]) + 1))
    return P()


def div_var(p, v):
    outd = {}
    for mono, cf in p.d.items():
        dd = dict(mono)
        assert dd.get(v, 0) >= 1, (v, mono)
        dd[v] -= 1
        if dd[v] == 0:
            del dd[v]
        outd[tuple(sorted(dd.items()))] = cf
    return P(outd)


d = G * Kb - Gb * K
rho1 = Q[1] * Qb[0] + Q[0] * Qb[1]                    # (|Q|^2)'
A3 = K * K * Qb[0] + Kb * Kb * Q[0]                   # 2 Re(Kb^2 Q)
I3 = c(4) * rho1 * u * ub - A3 * half * u * ub - aF * (G * u + Gb * ub) * half - aG * half * G * Gb * u * ub
Ih = I3 - c(2) * c1 * Q[0] * Qb[0] * u * ub + c(Fr(3, 2)) * c1

# ---------------- general constants: (1), (2), (3)
bFF, bFG, bGG = V('bFF'), V('bFG'), V('bGG')
S = {nm: p.subs(shear_sub(bFF, bFG, bGG)) for nm, p in polys.items()}
low = {'C3': 0, 'c': 0, 'w11': -2, 'e03': -2, 'e12': -2, 'O': -2}
exp = {nm: by_order(p) for nm, p in S.items()}
for nm in S:
    degc = max(dict(m).get('c1', 0) for m in S[nm].d)
    print("  %-4s lowest power of e: %d;  degree in c1: %d" % (nm, min(exp[nm]), degc))
    assert min(exp[nm]) == low[nm], nm
print("(1) no additional negative powers of e for c1 != 0: OK   [%.0fs]" % (time.time() - t0), flush=True)

dalg.INV_PAIRS[:] = [('K0', 'u0'), ('Kb0', 'ub0')]
dalg.set_derivation(lambda v: rule_sh(v, False))
assert d.D().is_zero()
al0g, d1, d2 = aF * aF + bFF, bFG + c(2) * aF * aG, bGG + c(2) * aG * aG
Jg = c(2) * aG * Ih + al0g
Xg = K * K * Jg + c(2) * d1 * G * K + d2 * G * G
assert (exp['C3'][0] - c(2) * (K * Kb) ** 2 * (Ih.D() + c(3) * c1 * Ih)).is_zero()
assert (exp['w11'][-2] - c(2) * I * d * (K * Kb * Jg + d1 * (G * Kb + Gb * K) + d2 * G * Gb)).is_zero()
assert (exp['O'][-2] - d * ub * ub * Xg / 24).is_zero()
dalg.INV_PAIRS[:] = [('e', 'ei'), ('K0', 'u0'), ('Kb0', 'ub0')]
rest_c = S['c'] - d * (aF * K + aG * G) / 6
assert not ({'aF', 'aG', 'bFF', 'bFG', 'bGG', 'aFF', 'aFFF', 'eta'} & set(rest_c.vars()))
for nm in ('w11', 'O'):
    for o, q in exp[nm].items():
        if o >= 0:
            assert not ({'bFF', 'bFG', 'bGG', 'aFF', 'aFFF'} & set(q.vars())), (nm, o)
        if o < 2:
            assert 'eta' not in q.vars(), (nm, o)
print("(2) C3 = 2|K|^4 (D0 + 3 c1) Ih + O(e^2);  w11 = e^-2 2i d [|K|^2 Jt + ...] + O(1);  O = e^-2 d/(24 Kb^2) X + O(1);")
print("    c = (d/6)(aF K + aG G) + (no constants);  the O(1) parts of w11, O are free of bFF, bFG, bGG, aFF, aFFF,")
print("    and eta enters them only as e^2 eta or higher: OK   [%.0fs]" % (time.time() - t0), flush=True)

for nm in ('C3', 'w11', 'e03', 'e12'):
    assert max(sum(x for v, x in mono if v in ('eta', 'aFF', 'aFFF')) for mono in S[nm].d) == 1, nm
dalg.set_derivation(rule_sh)
assert d.D().is_zero()
T = S['C3'] - c(2) * (K * Kb) ** 2 * (Ih.D() + c(3) * c1 * Ih) + e * e * (K * Kb) ** 2 * (V('aFF') - c(2) * aF * eta)
bT = by_order(T)
assert min(bT) >= 2 and 'aFF' not in T.vars()
assert all(o >= 4 for o, q in bT.items() if 'eta' in q.vars())
print("(3) joint degree 1 in (aFFF, aFF, eta);  C3 = 2|K|^4 (D Ih + 3 c1 Ih) - e^2 |K|^4 (aFF - 2 aF eta) + T,")
print("    T = O(e^2), free of aFF, with eta only as e^4 eta: OK   [%.0fs]" % (time.time() - t0), flush=True)

# ---------------- case II: (4), (5), (6)
al0, dFG, dGG = V('al0'), V('dFG'), V('dGG')
S = {nm: polys[nm].subs(shear_sub(al0 - aF * aF, c(-2) * aF * aG + e * e * dFG, c(-2) * aG * aG + e * e * dGG))
     for nm in ('C3', 'w11', 'e03', 'e12')}
m0 = (K ** 3 * Qb[0] * ub * ub - c(2) * K * Q[0]) * third
X = {'X1': c(2) * I * K * Kb * Kb * S['e12'] - Qb[0] * K * K * S['w11'],
     'X2': S['e03'] - ei * ei * aG * d * K * K * ub * (u * ub) ** 2 * S['C3'] / 6 + I * half * m0 * u * ub * S['w11'],
     'X3': (S['w11'] * u * ub).D() - ei * ei * c(2) * I * d * aG * (u * ub) ** 2 * S['C3']}
bo = {nm: by_order(x, 0) for nm, x in X.items()}
print("formed X1, X2, X3 with the sheared derivation   [%.0fs]" % (time.time() - t0), flush=True)
dalg.INV_PAIRS[:] = [('K0', 'u0'), ('Kb0', 'ub0')]
Jt = c(2) * aG * Ih + al0
two = c(2) * G * Kb + Gb * K
Lam = {'X1': c(2) * I * (K * Kb) ** 2 * two * aG - c(6) * I * (K * Kb) ** 3 * aF,
       'X2': third * K * K * ub * two * aG - K ** 3 * aF,
       'X3': c(-12) * I * d * aG}
M = {'X1': c(-2) * I * (K * Kb) ** 2 * two, 'X2': c(-1) * third * K * K * ub * two, 'X3': P()}
cj = {'X1': c(-3) * I * (K * Kb) ** 3, 'X2': c(Fr(-1, 2)) * K ** 3, 'X3': P()}
for nm in ('X1', 'X2', 'X3'):
    assert sorted(bo[nm]) == [-2, 0], (nm, sorted(bo[nm]))
    assert (bo[nm][-2] - c1 * (Lam[nm] * Ih + M[nm] * al0)).is_zero(), nm
print("(4) coefficient of e^-2 of X_j = c1 (Lam_j Ih + M_j al0): OK")
for nm in ('X1', 'X2', 'X3'):
    E0 = bo[nm][0].coeff('c1', 0)
    assert (Lam[nm] - c(2) * aG * M[nm] + c(6) * E0.coeff('aFF', 1) - c(6) * aF * E0.coeff('aFFF', 1)).is_zero(), nm
print("(5) Lam_j - 2 aG M_j = -6 dE_j/daFF + 6 aF dE_j/daFFF: OK")
for nm in ('X1', 'X2', 'X3'):
    E0 = bo[nm][0]
    assert max(sum(x for v, x in mono if v in ('eta', 'aFF', 'aFFF')) for mono in E0.d) <= 1, nm
    Lv = E0.coeff('aFFF', 1) * c(3) * al0 + E0.coeff('aFF', 1) * c(2) * aF + E0.coeff('eta', 1)
    assert (Lv - cj[nm] * Jt).is_zero(), nm
    assert 'c1' not in E0.coeff('aFFF', 1).vars() and 'c1' not in E0.coeff('aFF', 1).vars(), nm
print("(6) d(coefficient of e^0 of X_j)/dx . v = -3i |K|^6 Jt, -(1/2) K^3 Jt, 0, for all powers of c1;")
print("    the derivatives of that coefficient with respect to aFFF and aFF do not contain c1: OK")

# at c1 = 0 the coefficients of e^0 are the E_j of code/thin_tube4.py (same substitution): compare with its formulas
dalg.INV_PAIRS[:] = [('e', 'ei'), ('K0', 'u0'), ('Kb0', 'ub0')]
sub0 = {'g0': e * e * G, 'gb0': e * e * Gb, 'hF': e ** 4 * eta, 'hFF': e ** 2 * V('aFF'), 'hFFF': V('aFFF'),
        'omF': ei ** 2 * aF, 'omG': ei ** 4 * aG, 'lFF': ei ** 4 * (al0 - aF * aF),
        'lFG': ei ** 6 * (c(-2) * aF * aG) + ei ** 4 * dFG, 'lGG': ei ** 8 * (c(-2) * aG * aG) + ei ** 6 * dGG}
S0 = {nm: polys[nm].subs(sub0) for nm in ('C3', 'w11', 'e03', 'e12')}


def rule_eps(v):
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
    return rule_sh(v)


dalg.set_derivation(rule_eps)
X0 = {'X1': c(2) * I * K * Kb * Kb * S0['e12'] - Qb[0] * K * K * S0['w11'],
      'X2': S0['e03'] - ei * ei * aG * d * K * K * ub * (u * ub) ** 2 * S0['C3'] / 6 + I * half * m0 * u * ub * S0['w11'],
      'X3': (S0['w11'] * u * ub).D() - ei * ei * c(2) * I * d * aG * (u * ub) ** 2 * S0['C3']}
for nm in ('X1', 'X2', 'X3'):
    b0 = by_order(X0[nm], 0)
    assert sorted(b0) == [0] and (b0[0] - bo[nm][0].coeff('c1', 0)).is_zero(), nm
print("    (at c1 = 0 the coefficients of e^0 are E1, E2, E3 of code/thin_tube4.py: OK)")
print("ALL CHECKS PASSED   [%.0fs]" % (time.time() - t0))
