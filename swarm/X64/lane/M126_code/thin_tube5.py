"""
The exceptional case of Theorem 9 at second order (result.md, Section 7f, Proposition 7.13): sub-case a_G = 0 of
case II, first-order solution with one Fourier mode of frequency nu, second harmonic 2 nu.

Constants as in thin_tube3.py:  omF = aF/e^2, omG = aG2/e^2, lFF = (-aF^2 + e^2 dFF)/e^4, lFG = dFG/e^4, lGG = dGG/e^6,
hF = e^4 eta, hFF = e^2 aFF, hFFF = aFFF.   Ansatz:  K = k0 + e K1 + e^2 K2,  Q = e Q1 + e^2 Q2,
g = e^2 (gamma + e g3 + e^2 g4), with Q1, g3, Q2, g4 from (L2) as in thin_tube2.py.
The coefficients of e^2 of C3, w11, e03, conj e03, e12, conj e12 at the frequency 2 nu are
        rowA(2 nu) A2 + rowB(2 nu) conj(B2) + t^2 S = 0            (six complex equations for (A2, conj B2)),
where (A2, B2) are the amplitudes of K2 at exp(+-2 i nu s) and S is quadratic in the first-order solution.
The program computes the 6 x 3 matrix [rowA, rowB, S] symbolically, inserts the exceptional constants of
Proposition 7.11 (a := Gm aF, Qnu(a^2) = 0), and proves that the 3 x 3 minors formed with the rows of C3, w11 and one
of e12, conj e12, e03, conj e03 are, modulo Qnu(a^2), non-zero multiples of
        Phi = N(nu) - a^2 Dn(nu),
and that the resultant of Phi and Qnu has no zero with |nu| >= k0.  So the exceptional first-order solutions do not
extend to second order.   Run: python3 code/thin_tube5.py        (40 s)
"""
import os
import pickle
import sys
import time
from fractions import Fraction as Fr
import dalg
from dalg import P
import level4
from level4 import cj

t0 = time.time()
d4 = level4.compute(3, verbose=False)
polys = {'C3': d4['C3'], 'w11': d4['w11'], 'e03': d4['e03'], 'e03c': cj(d4['e03']), 'e12': d4['e12'], 'e12c': cj(d4['e12'])}
dalg.INV_PAIRS[:] = [('e', 'ei'), ('k0', 'k0i'), ('nu', 'nui')]
c = lambda x: P.const(Fr(x))
V = P.var
I, e, ei, k0, k0i, ga, gab, nu, nui = V('I'), V('e'), V('ei'), V('k0'), V('k0i'), V('ga'), V('gab'), V('nu'), V('nui')
aF, aG2, dFF, dFG, dGG = V('aF'), V('aG2'), V('dFF'), V('dFG'), V('dGG')
K1, Kb1, G3, Gb3, K2, Kb2, G4, Gb4 = (V(x) for x in ('K1', 'Kb1', 'G3', 'Gb3', 'K2', 'Kb2', 'G4', 'Gb4'))
sub = {'K0': k0 + e * K1 + e * e * K2, 'Kb0': k0 + e * Kb1 + e * e * Kb2,
       'u0': k0i - e * K1 * k0i ** 2 + e * e * (K1 * K1 * k0i ** 3 - K2 * k0i ** 2),
       'ub0': k0i - e * Kb1 * k0i ** 2 + e * e * (Kb1 * Kb1 * k0i ** 3 - Kb2 * k0i ** 2),
       'g0': e * e * (ga + e * G3 + e * e * G4), 'gb0': e * e * (gab + e * Gb3 + e * e * Gb4),
       'hF': e ** 4 * V('eta'), 'hFF': e ** 2 * V('aFF'), 'hFFF': V('aFFF'),
       'omF': ei ** 2 * aF, 'omG': ei ** 2 * aG2,
       'lFF': ei ** 4 * (c(-1) * aF * aF) + ei ** 2 * dFF, 'lFG': ei ** 4 * dFG, 'lGG': ei ** 6 * dGG}
for j in range(6):
    sub[f'Q{j}'] = e * V(f'q{j}') + e * e * V(f'r{j}')
    sub[f'Qb{j}'] = e * V(f'qb{j}') + e * e * V(f'rb{j}')
first = {'K1', 'Kb1', 'G3', 'Gb3'} | {f'q{j}' for j in range(6)} | {f'qb{j}' for j in range(6)}
second = {'K2', 'Kb2', 'G4', 'Gb4'} | {f'r{j}' for j in range(6)} | {f'rb{j}' for j in range(6)}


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


lin, sec = {}, {}
for nm, p in polys.items():
    bo = by_order(p.subs(sub), 2)
    assert min(bo) >= (1 if nm == 'C3' else 0), (nm, sorted(bo))
    lin[nm], sec[nm] = bo[1], bo[2]
    k1 = set((sum(x for v, x in mono if v in first), sum(x for v, x in mono if v in second)) for mono in lin[nm].d)
    k2 = set((sum(x for v, x in mono if v in first), sum(x for v, x in mono if v in second)) for mono in sec[nm].d)
    assert k1 == {(1, 0)} and k2 <= {(0, 0), (0, 1), (2, 0)}, (nm, k1, k2)
    print("%s: order e^1 linear in first-order fields; order e^2 = constants + linear in second-order + quadratic in first-order   [%.0fs]" % (nm, time.time() - t0), flush=True)
dalg.INV_PAIRS[:] = [('k0', 'k0i'), ('nu', 'nui')]
dgam = ga - gab


def amp(w, Am, Bm):
    m = {'K1': Am, 'Kb1': Bm, 'G3': gab * Am * k0i, 'Gb3': ga * Bm * k0i}
    for j in range(6):
        m[f'q{j}'] = c(Fr(-1, 2)) * (I * w) ** (j + 1) * Am * k0i
        m[f'qb{j}'] = c(Fr(-1, 2)) * (I * w) ** (j + 1) * Bm * k0i
    return m


def row(nm, w):
    q = lin[nm].subs(amp(w, V('XA'), V('XB')))
    assert (q - q.coeff('XA', 1) * V('XA') - q.coeff('XB', 1) * V('XB')).is_zero()
    return q.coeff('XA', 1), q.coeff('XB', 1)


def parts(nm):
    Sx = sec[nm]
    p01 = P({m: v for m, v in Sx.d.items() if sum(x for vv, x in m if vv in second) == 1})
    p20 = P({m: v for m, v in Sx.d.items() if sum(x for vv, x in m if vv in first) == 2})
    return p01, p20


# one mode of frequency nu with amplitudes (A, Bb) of (K1, conj K1) at exp(i nu s); second harmonic S = 2 nu
A, Bb, A2, Bb2 = V('A'), V('Bb'), V('A2'), V('Bb2')
S, Si = c(2) * nu, nui / 2
m1 = amp(nu, A, Bb)
KbQ = Bb * m1['q0']                       # exp(2 i nu s)-coefficient of conj(K1) Q1
KQb = A * m1['qb0']                       # ... of K1 conj(Q1)
Q2 = (c(-1) * I * S * A2 - c(2) * KbQ) * k0i / 2
Qb2 = (c(-1) * I * S * Bb2 - c(2) * KQb) * k0i / 2
msub2 = {'K2': A2, 'Kb2': Bb2, 'G4': gab * A2 * k0i + c(2) * I * dgam * Si * k0i * KbQ,
         'Gb4': ga * Bb2 * k0i - c(2) * I * dgam * Si * k0i * KQb}
for j in range(6):
    msub2[f'r{j}'] = (I * S) ** j * Q2
    msub2[f'rb{j}'] = (I * S) ** j * Qb2
gr, Gm = V('gr'), V('Gm')
rs = {'ga': gr + I * Gm, 'gab': gr - I * Gm}
kerA, kerB = c(2) * Gm * aF - k0 * nu / 2, c(2) * Gm * aF + k0 * nu / 2
cA, cB = row('C3', nu)
assert (cA.subs(rs) * kerA + cB.subs(rs) * kerB).is_zero()
sol1 = {'A': kerA, 'Bb': kerB}
mat = {}
for nm in polys:
    p01, p20 = parts(nm)
    Tn = p01.subs(msub2) + p20.subs(m1)
    rA, rB = Tn.coeff('A2', 1), Tn.coeff('Bb2', 1)
    r0 = row(nm, S)
    assert (rA - r0[0]).is_zero() and (rB - r0[1]).is_zero(), nm
    Sq = (Tn - rA * A2 - rB * Bb2).subs(rs).subs(sol1)
    mat[nm] = (rA.subs(rs), rB.subs(rs), Sq)
    print("%s: rows at 2 nu agree with the first-order rows; source term %d terms   [%.0fs]" % (nm, Sq.nterms(), time.time() - t0), flush=True)
out = os.path.join(os.environ.get('TMPDIR', '.'), 'tt5_mat.pkl')
pickle.dump({nm: tuple(x.d for x in v) for nm, v in mat.items()}, open(out, 'wb'))
print("stored the 6 x 3 matrix in", out, "(used by code/thin_tube5_num.py)")

# ---------------- the exceptional constants (Proposition 7.11), with a := Gm aF
dalg.INV_PAIRS[:] = [('k0', 'k0i'), ('nu', 'nui'), ('a', 'ai'), ('Gm', 'Gmi')]
a, ai, Gmi = V('a'), V('ai'), V('Gmi')
aFx = a * Gmi
D = c(Fr(-3, 2)) * aFx * nu ** 2 + k0 ** 2 * nu ** 4 * Gmi * ai / 32       # D = Gm^2 dGG  (R1 = 0, U + D = 6 aF k0^2)
dGGx = D * Gmi ** 2
dFGx = c(-1) * (c(2) * aFx * aG2 * k0 + dGGx * gr) * k0i                    # E1 = 0
Ux = c(6) * aFx * k0 ** 2 - D
dFFx = (Ux - c(2) * dFGx * gr * k0 - dGGx * gr ** 2 - c(2) * aFx * aG2 * gr * k0) * k0i ** 2
aFFFx = c(3) * aFx ** 2 * (gr ** 2 + Gm ** 2) * k0i ** 2
exc = {'aF': aFx, 'dGG': dGGx, 'dFG': dFGx, 'dFF': dFFx, 'aFFF': aFFFx}
M = {nm: tuple(x.subs(exc) for x in v) for nm, v in mat.items()}
Qa = c(384) * a ** 4 + (c(64) * k0 ** 2 * nu ** 2 - c(16) * nu ** 4) * a ** 2 + k0 ** 2 * nu ** 6       # Qnu(a^2)


def reduce_Q(p):
    """remainder modulo Qnu(a^2) = 0, using a^4 = ... and 1/a = ..."""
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


assert reduce_Q(Qa).is_zero() and reduce_Q(a * ai - c(1)).is_zero()


def det3(r1, r2, r3):
    return (r1[0] * (r2[1] * r3[2] - r2[2] * r3[1]) - r1[1] * (r2[0] * r3[2] - r2[2] * r3[0]) + r1[2] * (r2[0] * r3[1] - r2[1] * r3[0]))


# first-order consistency at the exceptional constants (Proposition 7.11 in this parametrisation)
for nm in ('w11', 'e03', 'e03c', 'e12', 'e12c'):
    rA, rB = row(nm, nu)
    v1 = (rA.subs(rs) * kerA + rB.subs(rs) * kerB).subs(exc)
    assert reduce_Q(v1).is_zero(), nm
print("first order: all five level-4 rows vanish on the kernel vector modulo Qnu(a^2), a = Gm aF: OK   [%.0fs]" % (time.time() - t0), flush=True)
# second order, frequency 2 nu: the 3 x 3 minors formed with the rows of C3 and w11
Nn = nu ** 4 * (c(18) * nu ** 4 + c(Fr(667, 8)) * k0 ** 2 * nu ** 2 - c(Fr(325, 16)) * k0 ** 4)
Dn = c(288) * nu ** 6 - c(250) * k0 ** 2 * nu ** 4 - c(4086) * k0 ** 4 * nu ** 2 + c(754) * k0 ** 6
Phi = k0 ** 2 * Nn - a ** 2 * Dn
for nm, fac in (('e12', c(1)), ('e12c', c(1)), ('e03', c(Fr(1, 3))), ('e03c', c(Fr(1, 3)))):
    R = reduce_Q(det3(M['C3'], M['w11'], M[nm]))
    assert (R - fac * nu ** 7 * k0i * Phi).is_zero(), nm
print("second order, frequency 2 nu: modulo Qnu(a^2) the minors (C3, w11, x), x = e12, conj e12, e03, conj e03, are")
print("     (1, 1, 1/3, 1/3) * nu^7/k0 * Phi,   Phi = k0^2 N - a^2 Dn,   independent of gr, aG2, Gm,")
print("     N = nu^4 (18 nu^4 + 667/8 k0^2 nu^2 - 325/16 k0^4),  Dn = 288 nu^6 - 250 k0^2 nu^4 - 4086 k0^4 nu^2 + 754 k0^6: OK   [%.0fs]" % (time.time() - t0), flush=True)
# resultant of Phi and Qnu:  Dn^2 Qnu(k0^2 N/Dn) = k0^6 nu^6 Rres(nu^2/k0^2) k0^8
Res = c(384) * k0 ** 4 * Nn * Nn + (c(64) * k0 ** 2 * nu ** 2 - c(16) * nu ** 4) * k0 ** 2 * Nn * Dn + k0 ** 2 * nu ** 6 * Dn * Dn
coef = [Fr(-411684), Fr(7153887, 2), Fr(-7925328), Fr(3602688), Fr(1714176)]
Rx = P()
for j, cj_ in enumerate(coef):
    Rx = Rx + c(cj_) * nu ** (2 * j) * k0 ** (8 - 2 * j)
assert (Res - nu ** 6 * k0 ** 6 * Rx).is_zero()
from math import comb
shift = [sum(coef[k] * comb(k, j) for k in range(j, 5)) for j in range(5)]
assert all(v > 0 for v in shift), shift
print("Dn^2 Qnu(k0^2 N/Dn) = nu^6 k0^14 Rres(x), x = nu^2/k0^2,  Rres(x) = 1714176 x^4 + 3602688 x^3 - 7925328 x^2 + 7153887/2 x - 411684;")
print("the coefficients of Rres(1 + u) are %s, all positive, so Rres > 0 for |nu| >= k0: OK" % [str(v) for v in shift])
print("=> at every exceptional point (a_G = 0, Qnu(Gm^2 aF^2) = 0) the six second-order equations at the frequency 2 nu")
print("   are incompatible unless the first-order amplitude t vanishes.")
print("ALL CHECKS PASSED   [%.0fs]" % (time.time() - t0))
