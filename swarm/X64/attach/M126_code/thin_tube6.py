"""
Proposition 7.13 once more, in the form with the first integral eliminated (result.md, Section 7f, Proposition 7.13
and Remark 2(a) after Theorem 9).

The equations E1 = E2 = 0, E3 = 0 of Proposition 7.12(a) (built in code/thin_tube4.py from the exact polynomials) are
taken at a_G = 0 and expanded to second order at the circle:
    K = k0 + e K1 + e^2 K2,   Q = e Q1 + e^2 Q2,   G = gamma + e G1 + e^2 G2,
with the relations of the limit derivation D0 (K' = -2 conj(K) Q, G' = -2 conj(G) Q):
    Q1 = -K1'/(2 k0),  G1 = conj(gamma) K1/k0,  Q2 = (-K2' - 2 conj(K1) Q1)/(2 k0),  G2' = -2 conj(gamma) Q2 - 2 conj(G1) Q1
(at the frequency 2 nu).  Together with the leading part M3 of C3 these are six complex equations at the frequency
2 nu for the amplitudes of K2.  The program proves, at the exceptional constants (Qnu(a^2) = 0, a = Gm aF; dGG, dFG,
aFFF from the first-order equations), that
  (1) the first-order values vanish modulo Qnu(a^2)                       [Proposition 7.12(b), sufficiency];
  (2) the 3 x 3 minors of the second-order system formed with the rows of M3, E3 and one of E1, conj E1, E2, conj E2
      are, modulo Qnu(a^2), non-zero multiples of the same Phi = k0^2 N - a^2 Dn as in code/thin_tube5.py.
So the incompatibility of Proposition 7.13 does not use a_G = O(e^2)-corrections of the direct expansion: it holds
for the limit equations themselves.
Run: python3 code/thin_tube6.py        (about 3 min)
"""
import sys
import time
from fractions import Fraction as Fr

src = open(__file__.replace('thin_tube6.py', 'thin_tube4.py')).read()
exec(src[:src.index("# ---------------- linearisation at the circle")])          # defines E (E1, E2, E3, E1c, E2c), C30, ...

dalg.INV_PAIRS[:] = [('e', 'ei'), ('k0', 'k0i'), ('nu', 'nui')]
k0, k0i, ga, gab, nu, nui = V('k0'), V('k0i'), V('ga'), V('gab'), V('nu'), V('nui')
zero = P()
Ez = {nm: p.subs({'aG': zero, 'al0': zero}) for nm, p in E.items()}
Ez['M3'] = C30.subs({'aG': zero})
assert all('eta' not in p.vars() and 'aFF' not in p.vars() for p in Ez.values())
print("at aG = 0 the constants eta, aFF do not occur; terms:", {nm: p.nterms() for nm, p in Ez.items()}, flush=True)
K1, Kb1, G1, Gb1, K2, Kb2, G2, Gb2 = (V(x) for x in ('K1', 'Kb1', 'G1', 'Gb1', 'K2', 'Kb2', 'G2', 'Gb2'))
sub2 = {'K0': k0 + e * K1 + e * e * K2, 'Kb0': k0 + e * Kb1 + e * e * Kb2,
        'u0': k0i - e * K1 * k0i ** 2 + e * e * (K1 * K1 * k0i ** 3 - K2 * k0i ** 2),
        'ub0': k0i - e * Kb1 * k0i ** 2 + e * e * (Kb1 * Kb1 * k0i ** 3 - Kb2 * k0i ** 2),
        'G': ga + e * G1 + e * e * G2, 'Gb': gab + e * Gb1 + e * e * Gb2}
NJ = 8
for j in range(NJ):
    sub2[f'Q{j}'] = e * V(f'q{j}') + e * e * V(f'r{j}')
    sub2[f'Qb{j}'] = e * V(f'qb{j}') + e * e * V(f'rb{j}')
first = {'K1', 'Kb1', 'G1', 'Gb1'} | {f'q{j}' for j in range(NJ)} | {f'qb{j}' for j in range(NJ)}
second = {'K2', 'Kb2', 'G2', 'Gb2'} | {f'r{j}' for j in range(NJ)} | {f'rb{j}' for j in range(NJ)}
names = ('M3', 'E3', 'E1', 'E1c', 'E2', 'E2c')
bgd, lin, sec = {}, {}, {}
for nm in names:
    bo = by_order(Ez[nm].subs(sub2), 2)
    bgd[nm], lin[nm], sec[nm] = bo.get(0, P()), bo.get(1, P()), bo.get(2, P())
    k1 = set((sum(x for v, x in mono if v in first), sum(x for v, x in mono if v in second)) for mono in lin[nm].d)
    k2 = set((sum(x for v, x in mono if v in first), sum(x for v, x in mono if v in second)) for mono in sec[nm].d)
    assert k1 <= {(1, 0)} and k2 <= {(0, 1), (2, 0)}, (nm, k1, k2)
    print("%s expanded to second order   [%.0fs]" % (nm, time.time() - t0), flush=True)
dalg.INV_PAIRS[:] = [('k0', 'k0i'), ('nu', 'nui')]
dgam = ga - gab


def amp(w, Am, Bm):
    m = {'K1': Am, 'Kb1': Bm, 'G1': gab * Am * k0i, 'Gb1': ga * Bm * k0i}
    for j in range(NJ):
        m[f'q{j}'] = c(Fr(-1, 2)) * (I * w) ** (j + 1) * Am * k0i
        m[f'qb{j}'] = c(Fr(-1, 2)) * (I * w) ** (j + 1) * Bm * k0i
    return m


def row(nm, w):
    q = lin[nm].subs(amp(w, V('XA'), V('XB')))
    assert (q - q.coeff('XA', 1) * V('XA') - q.coeff('XB', 1) * V('XB')).is_zero()
    return q.coeff('XA', 1), q.coeff('XB', 1)


A, Bb, A2, Bb2 = V('A'), V('Bb'), V('A2'), V('Bb2')
S2, S2i = c(2) * nu, nui / 2
m1 = amp(nu, A, Bb)
KbQ, KQb = Bb * m1['q0'], A * m1['qb0']
Q2 = (c(-1) * I * S2 * A2 - c(2) * KbQ) * k0i / 2
Qb2 = (c(-1) * I * S2 * Bb2 - c(2) * KQb) * k0i / 2
msub2 = {'K2': A2, 'Kb2': Bb2, 'G2': gab * A2 * k0i + c(2) * I * dgam * S2i * k0i * KbQ,
         'Gb2': ga * Bb2 * k0i - c(2) * I * dgam * S2i * k0i * KQb}
for j in range(NJ):
    msub2[f'r{j}'] = (I * S2) ** j * Q2
    msub2[f'rb{j}'] = (I * S2) ** j * Qb2
gr, Gm = V('gr'), V('Gm')
rs = {'ga': gr + I * Gm, 'gab': gr - I * Gm}
aF = V('aF')
kerA, kerB = c(2) * Gm * aF - k0 * nu / 2, c(2) * Gm * aF + k0 * nu / 2
cA, cB = row('M3', nu)
assert (cA.subs(rs) * kerA + cB.subs(rs) * kerB).is_zero()
sol1 = {'A': kerA, 'Bb': kerB}
mat = {}
for nm in names:
    p01 = P({m: v for m, v in sec[nm].d.items() if sum(x for vv, x in m if vv in second) == 1})
    p20 = P({m: v for m, v in sec[nm].d.items() if sum(x for vv, x in m if vv in first) == 2})
    Tn = p01.subs(msub2) + p20.subs(m1)
    rA, rB = Tn.coeff('A2', 1), Tn.coeff('Bb2', 1)
    r0 = row(nm, S2)
    assert (rA - r0[0]).is_zero() and (rB - r0[1]).is_zero(), nm
    mat[nm] = (rA.subs(rs), rB.subs(rs), (Tn - rA * A2 - rB * Bb2).subs(rs).subs(sol1))
print("second-order rows at 2 nu = first-order rows at 2 nu: OK   [%.0fs]" % (time.time() - t0), flush=True)

# exceptional constants (a_G = 0):  E3-equations give dGG, dFG; the background equation gives aFFF
dalg.INV_PAIRS[:] = [('k0', 'k0i'), ('nu', 'nui'), ('a', 'ai'), ('Gm', 'Gmi')]
a, ai, Gmi = V('a'), V('ai'), V('Gmi')
aFx = a * Gmi
Dx = c(Fr(-3, 2)) * aFx * nu ** 2 + k0 ** 2 * nu ** 4 * Gmi * ai / 32
exc = {'aF': aFx, 'dGG': Dx * Gmi ** 2, 'dFG': c(-1) * Dx * Gmi ** 2 * gr * k0i, 'aFFF': c(3) * aFx ** 2 * (gr ** 2 + Gm ** 2) * k0i ** 2}


def reduce_Q(p):
    a4 = c(-1) * ((c(64) * k0 ** 2 * nu ** 2 - c(16) * nu ** 4) * a ** 2 + k0 ** 2 * nu ** 6) / 384
    inv = c(-1) * (c(384) * a ** 3 + (c(64) * k0 ** 2 * nu ** 2 - c(16) * nu ** 4) * a) * k0i ** 2 * nui ** 6
    while True:
        outp, changed = P(), False
        for mono, cf in p.d.items():
            dd = dict(mono)
            ea, ei_ = dd.pop('a', 0), dd.pop('ai', 0)
            term = P({tuple(sorted(dd.items())): cf})
            if ea:
                term = term * a ** (ea % 4 if ea >= 4 else ea)
            if ei_:
                term, changed = term * inv ** ei_, True
            if ea >= 4:
                term, changed = term * a4 ** (ea // 4), True
            outp = outp + term
        p = outp
        if not changed:
            return p


for nm in names:
    assert bgd[nm].subs(rs).subs(exc).is_zero(), nm
    rA, rB = row(nm, nu)
    v1 = (rA.subs(rs) * kerA + rB.subs(rs) * kerB).subs(exc)
    assert reduce_Q(v1).is_zero(), nm
print("(1) background parts vanish and the first-order values vanish modulo Qnu(a^2): OK   [%.0fs]" % (time.time() - t0), flush=True)


def det3(r1, r2, r3):
    return (r1[0] * (r2[1] * r3[2] - r2[2] * r3[1]) - r1[1] * (r2[0] * r3[2] - r2[2] * r3[0]) + r1[2] * (r2[0] * r3[1] - r2[1] * r3[0]))


M = {nm: tuple(x.subs(exc) for x in v) for nm, v in mat.items()}
Nn = nu ** 4 * (c(18) * nu ** 4 + c(Fr(667, 8)) * k0 ** 2 * nu ** 2 - c(Fr(325, 16)) * k0 ** 4)
Dn = c(288) * nu ** 6 - c(250) * k0 ** 2 * nu ** 4 - c(4086) * k0 ** 4 * nu ** 2 + c(754) * k0 ** 6
Phi = k0 ** 2 * Nn - a ** 2 * Dn
for nm in ('E1', 'E1c', 'E2', 'E2c'):
    R = reduce_Q(det3(M['M3'], M['E3'], M[nm]))
    assert not R.is_zero()
    # R must be (monomial in nu, k0, Gm with a rational or imaginary coefficient) * Phi : divide by the leading term
    lead = R.coeff('a', 2)                       # = -fac * Dn
    assert lead.nterms() == 4, lead
    mono, cf = next((m, v) for m, v in lead.d.items() if dict(m).get('nu', 0) == max(dict(mm).get('nu', 0) for mm in lead.d))
    dd = dict(mono)
    dd['nu'] = dd.get('nu', 0) - 6
    fac = P({tuple(sorted((v, x) for v, x in dd.items() if x != 0)): cf / (-288)})
    assert (R - fac * Phi).is_zero(), nm
    print("(2) minor(M3, E3, %s) = (%s) * Phi   modulo Qnu(a^2)" % (nm, fac), flush=True)
print("ALL CHECKS PASSED   [%.0fs]" % (time.time() - t0))
