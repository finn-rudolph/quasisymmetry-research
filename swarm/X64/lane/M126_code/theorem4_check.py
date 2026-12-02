"""
Exact verification of the statements of Theorem 4 (result.md, Section 5).

(1) level 2, derived in the raw differential ring (no relation assumed):
        F_1 = Kb z + K zb,  G_1 = gb z + g zb,  H_1 = (g' + 2 gb Q) zb + conj,   g := K' + 2 Kb Q,
        W|axis = -2i (Kb g - K gb) = 4 Im(Kb g).
(2) level 3 in the ring reduced by level 2 (K' = g - 2 Kb Q, g' = hF K - 2 gb Q):
        the zb-coefficient of W_1 - w0 (omF F_1 + omG G_1) is  -12 i (Kb^2 C - c)  with c as displayed in result.md;
        after C = c / Kb^2 the degree-2 part E2 of H - h(F,G) is
              E2 = C3/(2 K^2) z^2 + C3/|K|^2 z zb + C3/(2 Kb^2) zb^2
        with the real polynomial C3 displayed in result.md (35 terms).
(3) for Q = 0:  C3 = |K|^2 [ (4 - omF) |g|^2 - omG hF (Kb g + K gb) + (5 hF - hFF) |K|^2 ].
(4) the family Q = 0, K = al e^{i s} + be e^{-i s} (hF = -1, omF = 4, omG = 0, hFF = -5) violates level 4 for
    al = 1, be = 1/2: the linear system for the four level-4 constants at five points with rational e^{is} is
    inconsistent (exact arithmetic over Q(i)).
(5) for Q = 0, omF = 4, omG = 0, hFF = 5 hF:
        w11 = i (Kb g - K gb) [ (8 + 2 lFF)|K|^2 + hF + 2 lGG |g|^2 + 2 lFG (Kb g + K gb) ],
    and if moreover lFG = 0, lFF = -4 - hF lGG:
        8 Kb e12 = (44 hF - 4 hFFF) |K|^4 - (K gb - Kb g)^2        (used in Theorem 6).
Run: python3 code/theorem4_check.py
"""
from fractions import Fraction as Fr
import dalg, nearaxis, level4
from dalg import P, S, I
from nearaxis import build, Wseries, raw_rule, jet
from level4 import compute, cj, K, Kb, g, gb, Q, Qb, hF, hFF, omF, omG
from rigidity_cert import GQ, ev, rank_exact

half = P.const(Fr(1, 2))

# ---------------------------------------------------------------- (1) raw ring
dalg.INV_PAIRS = []
dalg.set_derivation(raw_rule)
r = build(1)
K0, Kb0, K1, Kb1, Q0r, Qb0r, Q1r, Qb1r, K2 = (P.var(v) for v in ('K0', 'Kb0', 'K1', 'Kb1', 'Q0', 'Qb0', 'Q1', 'Qb1', 'K2'))
graw = K1 + 2 * Kb0 * Q0r
gbraw = Kb1 + 2 * K0 * Qb0r
assert (r['F'].get(0, 1) - K0).is_zero() and (r['F'].get(1, 0) - Kb0).is_zero()
assert (r['G'].get(0, 1) - graw).is_zero() and (r['G'].get(1, 0) - gbraw).is_zero()
assert (r['H'].get(0, 1) - (graw.D() + 2 * gbraw * Q0r)).is_zero()
Wr = Wseries(r, 1)
assert (Wr.get(0, 0) - (-2 * I) * (Kb0 * graw - K0 * gbraw)).is_zero()
print("(1) level 2 in the raw ring: OK")

# ---------------------------------------------------------------- (2) level 3
dalg.INV_PAIRS = [('K0', 'u0'), ('Kb0', 'ub0')]
d = compute(3, verbose=False)        # asserts inside: E2 = C3-multiples after C = c/Kb^2
Q1, Qb1, Q2, Qb2 = (P.var(v) for v in ('Q1', 'Qb1', 'Q2', 'Qb2'))
QQ = Q * Qb
dQQ = Q1 * Qb + Q * Qb1                               # (|Q|^2)'
ddQQ = Q2 * Qb + 2 * Q1 * Qb1 + Q * Qb2               # (|Q|^2)''
wr = Kb * g - K * gb                                  # = (i/2) w0
c_text = (P.const(Fr(1, 3)) * Kb * (K * Kb * Q - Q2 - 8 * Q * QQ) + P.const(Fr(4, 3)) * K * dQQ
          + P.const(Fr(1, 3)) * Q1 * gb - P.const(Fr(2, 3)) * QQ * g - P.const(Fr(1, 6)) * K * K * K * Qb
          + P.const(Fr(17, 24)) * K * K * gb - P.const(Fr(3, 4)) * K * Kb * g
          + P.const(Fr(1, 6)) * (omF * K + omG * g) * wr)
assert (d['c'] - c_text).is_zero()
KK = K * Kb
A1 = K * Qb * g + Kb * Q * gb
A2 = K * K * K * Qb * gb + Kb * Kb * Kb * Q * g
A3 = K * K * Qb + Kb * Kb * Q
C3_text = (8 * KK * ddQQ + 16 * A3 * dQQ - KK * (Kb * Kb * Q1 + K * K * Qb1) + 4 * (K * Qb * gb * Q1 + Kb * Q * g * Qb1)
           + 4 * KK * QQ * (KK - hF) - 8 * QQ * A1 - 2 * (K ** 4 * Qb * Qb + Kb ** 4 * Q * Q)
           + P.const(Fr(17, 2)) * A2 - P.const(Fr(23, 2)) * KK * A1 + 4 * KK * g * gb + 5 * hF * KK * KK
           - hFF * KK * KK
           - omF * (KK * g * gb - 2 * KK * A1 + 2 * A2)
           - omG * (hF * KK * (Kb * g + K * gb) - 2 * KK * (Q * gb * gb + Qb * g * g) + 2 * g * gb * A3))
assert (d['C3'] - C3_text).is_zero() and d['C3'].nterms() == 35
print("(2) level 3: c and C3 agree with the formulas displayed in result.md (C3 has %d terms): OK" % d['C3'].nterms())

# ---------------------------------------------------------------- (3) Q = 0
zero = {v: P() for v in ('Q0', 'Qb0', 'Q1', 'Qb1', 'Q2', 'Qb2')}
C3_0 = d['C3'].subs(zero)
assert (C3_0 - KK * ((4 - omF) * g * gb - omG * hF * (Kb * g + K * gb) + (5 * hF - hFF) * KK)).is_zero()
print("(3) C3 at Q = 0: OK")

# ---------------------------------------------------------------- (4) two-mode family fails level 4
al, be = GQ(1), GQ(Fr(1, 2))
pts = [GQ(1), GQ(Fr(3, 5), Fr(4, 5)), GQ(Fr(5, 13), Fr(12, 13)), GQ(Fr(8, 17), Fr(15, 17)), GQ(Fr(7, 25), Fr(24, 25))]
rows = []
unknowns = ['hFFF', 'lFF', 'lFG', 'lGG']
for e in pts:
    Kv = al * e + be * e.conj()
    gv = GQ(0, 1) * (al * e - be * e.conj())
    env = {'K0': Kv, 'Kb0': Kv.conj(), 'g0': gv, 'gb0': gv.conj(), 'u0': Kv.inv(), 'ub0': Kv.conj().inv(),
           'hF': GQ(-1), 'omF': GQ(4), 'omG': GQ(0), 'hFF': GQ(-5)}
    for j in range(6):
        env[f'Q{j}'] = GQ(0); env[f'Qb{j}'] = GQ(0)
    assert ev(d['C3'], env).is_zero()
    for p in (d['w11'], d['e03'], cj(d['e03']), d['e12'], cj(d['e12'])):
        p0 = p; a = []
        for nm in unknowns:
            a.append(ev(p.coeff(nm, 1), env)); p0 = p0.coeff(nm, 0)
        rows.append(a + [-ev(p0, env)])
rkA = rank_exact([row[:4] for row in rows]); rkAug = rank_exact(rows)
print("(4) two-mode family: C3 = 0 at the sample points; level-4 system: rank %d, augmented rank %d -> %s" % (
    rkA, rkAug, "INCONSISTENT (family fails level 4)" if rkAug > rkA else "consistent"))
assert rkAug > rkA
# ---------------------------------------------------------------- (5) quadrupole-free germs (Theorem 6)
lFF, lFG, lGG, hFFF = (P.var(v) for v in ('lFF', 'lFG', 'lGG', 'hFFF'))
sub0 = {f'Q{j}': P() for j in range(6)}
sub0.update({f'Qb{j}': P() for j in range(6)})
sub0.update({'omF': P.const(4), 'omG': P(), 'hFF': 5 * hF})
w11_0 = d['w11'].subs(sub0)
assert (w11_0 - I * (Kb * g - K * gb) * ((8 + 2 * lFF) * KK + hF + 2 * lGG * g * gb + 2 * lFG * (Kb * g + K * gb))).is_zero()
sub1 = dict(sub0); sub1.update({'lFG': P(), 'lFF': -4 - hF * lGG})
e12_1 = d['e12'].subs(sub1)
assert (8 * Kb * e12_1 - ((44 * hF - 4 * hFFF) * KK * KK - (K * gb - Kb * g) * (K * gb - Kb * g))).is_zero()
print("(5) Q = 0: w11 and e12 reduce to the expressions used in the proof of Theorem 6: OK")
print("ALL CHECKS PASSED")
