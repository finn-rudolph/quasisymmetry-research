"""
The small-W limit of levels 3 and 4 for an axis of ARBITRARY shape (result.md, Section 7f, Proposition 7.10).  Exact.

Scaling (only the smallness of g, h_F and W|axis = 4 Im(conj(K) g) is used; K and Q are O(1)):
    g = e^2 G,   hF = e^4 eta,   hFF = e^2 aFF,   hFFF = aFFF,
    omF = aF/e^2,  omG = aG/e^4,  lFF = bFF/e^4,  lFG = bFG/e^6,  lGG = bGG/e^8.
Put  d = G Kb - Gb K (= 2i Im(conj(K) G), a nonzero constant),  al0 = aF^2 + bFF,  d1 = bFG + 2 aF aG,  d2 = bGG + 2 aG^2
(case II of Proposition 7.8 is d1 = d2 = 0),  D0 = the limiting derivation  K' = -2 Kb Q,  G' = -2 Gb Q,  and
    I3 = 4 (|Q|^2)'/|K|^2 - Re(Kb^2 Q)/|K|^2 - aF Re(G/K) - (aG/2) |G/K|^2 ,        J = 2 aG I3 + al0 .
The program substitutes the scaling into the exact polynomials C3, w11, e03, e12 and proves the identities
 (1) C3  = M3 + O(e^2),   M3 = 2 |K|^4 D0(I3)                                  (level 3 is a conservation law);
 (2) w11 = e^-2 * 2i d [ |K|^2 J + d1 (G Kb + Gb K) + d2 |G|^2 ] + O(1);
 (3) e12 = e^-2 * (Qb d / Kb) [ K^2 J + 2 d1 G K + d2 G^2 ] + O(1);
 (4) e03 = e^-2 * d [ K^2/(6 Kb) D0(J) + (K^3 Qb/Kb^2 - 2 K Q)/3 * J
                      + (2 d1/3) (G K^2 Qb/Kb^2 - Q (G Kb + Gb K)/Kb) + (d2/3) (G^2 K Qb/Kb^2 - 2 |G|^2 Q/Kb) ] + O(1).
 (5) the multipoles of the potential:  hexapole  Kb^2 C = (d/6)(aF K + aG G) + (terms that vanish with Q) + O(e^2),
     octupole  O = e^-2 * d/(24 Kb^2) [ K^2 J + 2 d1 G K + d2 G^2 ] + O(1).
 (7) C3, w11, e03, e12 have joint degree 1 in (hF, hFF, hFFF)                                        (used in Theorem 9').
 (6) elimination of J:  2i K Kb^2 e12 - Qb K^2 w11 = e^-2 * 2i d^2 Qb K (d1 K + d2 G) + O(1)     (used in Theorem 9).
Consequences (result.md): if (d1, d2) != (0, 0) then Q = 0 to leading order (the axis is a circle to leading order);
in case II the whole leading order of levels 3 and 4 is the single equation J = 0, and the octupole stays bounded.
Run: python3 code/small_w.py        (3 s)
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
aF, aG, bFF, bFG, bGG = V('aF'), V('aG'), V('bFF'), V('bFG'), V('bGG')
sub = {'g0': e * e * G, 'gb0': e * e * Gb, 'hF': e ** 4 * V('eta'), 'hFF': e ** 2 * V('aFF'), 'omF': ei ** 2 * aF,
       'omG': ei ** 4 * aG, 'hFFF': V('aFFF'), 'lFF': ei ** 4 * bFF, 'lFG': ei ** 6 * bFG, 'lGG': ei ** 8 * bGG}


def by_order(p):
    out = {}
    for mono, cf in p.d.items():
        dd = dict(mono)
        o = dd.pop('e', 0) - dd.pop('ei', 0)
        key = tuple(sorted(dd.items()))
        out.setdefault(o, {})
        out[o][key] = out[o].get(key, 0) + cf
    return {o: P({m: v for m, v in dct.items() if v != 0}) for o, dct in out.items() if any(v != 0 for v in dct.values())}


exp = {nm: by_order(p.subs(sub)) for nm, p in polys.items()}
for nm, bo in exp.items():
    print("%s: powers of e present %s; number of terms %s" % (nm, sorted(bo), [bo[o].nterms() for o in sorted(bo)]))
assert min(exp['C3']) == 0 and all(min(exp[nm]) == -2 for nm in ('w11', 'e03', 'e12'))

# the limiting derivation D0
dalg.INV_PAIRS[:] = [('K0', 'u0'), ('Kb0', 'ub0')]
Q = [V(f'Q{j}') for j in range(6)]
Qb = [V(f'Qb{j}') for j in range(6)]


def rule0(v):
    if v == 'K0':
        return c(-2) * Kb * Q[0]
    if v == 'Kb0':
        return c(-2) * K * Qb[0]
    if v == 'G':
        return c(-2) * Gb * Q[0]
    if v == 'Gb':
        return c(-2) * G * Qb[0]
    if v == 'u0':
        return c(2) * u * u * Kb * Q[0]
    if v == 'ub0':
        return c(2) * ub * ub * K * Qb[0]
    if v[:2] == 'Qb' and v[2:].isdigit():
        return V('Qb%d' % (int(v[2:]) + 1))
    if v[0] == 'Q' and v[1:].isdigit():
        return V('Q%d' % (int(v[1:]) + 1))
    return P()


dalg.set_derivation(rule0)
half, third = c(Fr(1, 2)), c(Fr(1, 3))
rho1 = Q[1] * Qb[0] + Q[0] * Qb[1]                    # (|Q|^2)'
A3 = K * K * Qb[0] + Kb * Kb * Q[0]                   # 2 Re(Kb^2 Q)
I3 = c(4) * rho1 * u * ub - A3 * half * u * ub - aF * (G * u + Gb * ub) * half - aG * half * G * Gb * u * ub
d = G * Kb - Gb * K
assert d.D().is_zero()
al0, d1, d2 = aF * aF + bFF, bFG + c(2) * aF * aG, bGG + c(2) * aG * aG
J = c(2) * aG * I3 + al0

# (1)
M3 = exp['C3'][0]
assert (M3 - c(2) * (K * Kb) ** 2 * I3.D()).is_zero()
print("(1) C3 = M3 + O(e^2),  M3 = 2 |K|^4 D0(I3): OK   (M3 has %d terms)" % M3.nterms())
# (2)
rhs = c(2) * I * d * (K * Kb * J + d1 * (G * Kb + Gb * K) + d2 * G * Gb)
assert (exp['w11'][-2] - rhs).is_zero()
print("(2) w11 = e^-2 * 2i d [ |K|^2 J + d1 (G Kb + Gb K) + d2 |G|^2 ] + O(1): OK")
# (3)
rhs = Qb[0] * d * ub * (K * K * J + c(2) * d1 * G * K + d2 * G * G)
assert (exp['e12'][-2] - rhs).is_zero()
print("(3) e12 = e^-2 * (Qb d/Kb) [ K^2 J + 2 d1 G K + d2 G^2 ] + O(1): OK")
# (4)
m0 = (K ** 3 * Qb[0] * ub * ub - c(2) * K * Q[0]) * third
rhs = d * (K * K * ub * J.D() / 6 + m0 * J
           + c(2) * third * d1 * (G * K * K * Qb[0] * ub * ub - Q[0] * (G * Kb + Gb * K) * ub)
           + third * d2 * (G * G * K * Qb[0] * ub * ub - c(2) * G * Gb * Q[0] * ub))
assert (exp['e03'][-2] - rhs).is_zero()
print("(4) e03 = e^-2 * d [ K^2/(6 Kb) D0(J) + m0 J + (2 d1/3)(...) + (d2/3)(...) ] + O(1): OK")
# (5)
noQ = {f'Q{j}': P() for j in range(6)}
noQ.update({f'Qb{j}': P() for j in range(6)})
assert min(exp['c']) == 0 and (exp['c'][0].subs(noQ) - d * (aF * K + aG * G) / 6).is_zero()
assert min(exp['O']) == -2
assert (exp['O'][-2] - d * ub * ub * (K * K * J + c(2) * d1 * G * K + d2 * G * G) / 24).is_zero()
print("(5) Kb^2 C = (d/6)(aF K + aG G) at Q = 0;  O = e^-2 * d/(24 Kb^2) [ K^2 J + 2 d1 G K + d2 G^2 ] + O(1): OK")
# (6)
lhs = c(2) * I * K * Kb * Kb * exp['e12'][-2] - Qb[0] * K * K * exp['w11'][-2]
assert (lhs - c(2) * I * d * d * Qb[0] * K * (d1 * K + d2 * G)).is_zero()
print("(6) 2i K Kb^2 e12 - Qb K^2 w11 = e^-2 * 2i d^2 Qb K (d1 K + d2 G) + O(1): OK")
# (7) the constants hF, hFF, hFFF enter the four polynomials jointly with degree 1, and w11 contains hF only from order e^4 on
for nm in ('C3', 'w11', 'e03', 'e12'):
    assert max(sum(x for v, x in mono if v in ('hF', 'hFF', 'hFFF')) for mono in d4[nm].d) == 1, nm
assert all('eta' not in exp['w11'][o].vars() for o in (-2, 0)) and 'hFF' not in d4['w11'].vars() and 'hFFF' not in d4['w11'].vars()
w2eta = exp['w11'][2].coeff('eta', 1)
assert all(dict(mono).get('aG', 0) >= 1 and (dict(mono).get('Q0', 0) + dict(mono).get('Qb0', 0)) >= 1 for mono in w2eta.d)
print("(7) C3, w11, e03, e12 are of joint degree 1 in (hF, hFF, hFFF); w11 is free of eta at the orders e^-2, e^0,")
print("    and at the order e^2 its eta-terms carry the factors aG and Q: OK")
print("ALL CHECKS PASSED   [%.1fs]" % (time.time() - t0))
