# Last updated 2026-11-22 03:25 by M66 (Claude Fable 5.2)
"""M66 a5d: m-dependence of the third-order term (m = L - 7 = 2, 3, 4), against the complexified X39 canonical form.

R_L(c) = d_y Lap_2 p~_1(X(c)) = Re(alpha_L c zeta^(m-1)) + r^2 Re(beta_L c zeta^(m-3))   [m = 2: r^2 zeta^(-1) = conj(zeta)]
With c5(L) = (8/3)(n-1)(n-2)(n-3)(n-4), n = L-2 (the Z^3 pivot constant) put ah_m = alpha_L / c5(L), bh_m = beta_L / c5(L).
Tests: bh_m = -24 m (m-1) * (-i sigma eta) * i E_C * sgn,  E_C = (eta - sigma)(5 eta + 4 sigma);
       ah_m / m affine in m:  ah_4/4 - ah_3/3 = ah_3/3 - ah_2/2 =: A1 (2-jet only?), and A1 in closed form.
usage: swarm/sw run M66 swarm/M66/a5d_mdep.py
"""
import pickle
from fractions import Fraction as Fr
from m66lib import *

P, h, u11, u12, u21 = [GEN[v] for v in J2]
half = cst(Fr(1, 2))
s2 = half * (u12 + u21)
sig = (u11, s2)
eta = (-P, h)
W0 = cst(4) * (h - u12)
mis = cmul((ZERO, -ONE), cmul(sig, eta))
e_s = (eta[0] - sig[0], eta[1] - sig[1])
f_s = (cst(5) * eta[0] + cst(4) * sig[0], cst(5) * eta[1] + cst(4) * sig[1])
EC = cmul(e_s, f_s)


def csub(a, b): return (a[0] - b[0], a[1] - b[1])
def cadd(a, b): return (a[0] + b[0], a[1] + b[1])
def csc(k, a): return (cst(k) * a[0], cst(k) * a[1])
def czero(a): return a[0].is_zero() and a[1].is_zero()
def vars_of(a): return sorted({VARS[i] for p in a for e in p.to_dict() for i in range(3, NV) if e[i]})


def harm_coord(Hd, d):
    c = bysp(Hd)
    ar = c.get((d, 0, 0), ZERO)
    ai = -c.get((d - 1, 1, 0), ZERO) * cst(Fr(1, d)) if d >= 1 else ZERO
    re_, im_ = ReIm(d)
    assert (Hd - ar * re_ + ai * im_).is_zero()
    return (ar, ai)


ah, bh = {}, {}
for L in (9, 10, 11):
    m, n = L - 7, L - 2
    k = m - 1
    c5 = Fr(8, 3) * (n - 1) * (n - 2) * (n - 3) * (n - 4)
    st = pickle.load(open('swarm/M66/runs/a3_xres_L%d.pkl' % L, 'rb'))
    R = {nm: ctx.from_dict({e: fmpq(Fr(c).numerator, Fr(c).denominator) for e, c in st[nm].items()})
         for nm in ('1', 'i')}
    if m == 2:
        a1, ai = harm_coord(R['1'], 1), harm_coord(R['i'], 1)
        iai = (-ai[1], ai[0])
        alpha = csc(Fr(1, 2), csub(a1, iai))
        gam = csc(Fr(1, 2), cadd(a1, iai))          # a(c) = alpha c + gam conj(c);  r^2 Re(beta c conj(zeta)^1)/r^2...
        beta = (gam[0], -gam[1])                     # Re(gam conj(c) zeta) = Re(conj(gam) c conj(zeta)): beta = conj(gam)
    elif m == 3:
        B1 = lap2(R['1']) * cst(Fr(1, 4))
        Bi = lap2(R['i']) * cst(Fr(1, 4))
        beta = (B1, -Bi)                             # B(c) = Re(beta c)
        alpha = harm_coord(R['1'] - (x * x + y * y) * B1, 2)
    else:
        low = lap2(R['1']) * cst(Fr(1, 4 * (k - 1)))
        beta = harm_coord(low, k - 2)
        alpha = harm_coord(R['1'] - (x * x + y * y) * low, k)
    ah[m] = csc(1 / c5, alpha)
    bh[m] = csc(1 / c5, beta)
    # beta-test
    want = cmul(mis, (-EC[1], EC[0]))                # (-i sigma eta) * i E_C
    for sgn in (1, -1):
        if czero(csub(bh[m], csc(sgn * 24 * m * (m - 1), want))):
            print('m = %d: beta_L / c5 = %+d * (-i sigma eta) * i E_C    (24 m (m-1) = %d): True' % (m, sgn * 24 * m * (m - 1), 24 * m * (m - 1)))
            break
    else:
        print('m = %d: beta test FAILED' % m)
    print('   alpha_L / c5: variables %s' % ' '.join(vars_of(ah[m])))
d43 = csub(csc(Fr(1, 4), ah[4]), csc(Fr(1, 3), ah[3]))
d32 = csub(csc(Fr(1, 3), ah[3]), csc(Fr(1, 2), ah[2]))
print('ah_m / m affine in m (second difference zero): %s' % czero(csub(d43, d32)))
print('A1 := ah_4/4 - ah_3/3: variables %s; (%d, %d) terms' % (' '.join(vars_of(d43)), len(d43[0].to_dict()), len(d43[1].to_dict())))
num = cmul(d43, (mis[0], -mis[1]))
den = mis[0] * mis[0] + mis[1] * mis[1]
qs = [divmod(p, den) for p in num]
print('A1 divisible by -i sigma eta: %s' % all(r.is_zero() for q, r in qs))
print('A1 / (-i sigma eta) = (%s) + i (%s)' % (qs[0][0], qs[1][0]))
A0 = csub(csc(Fr(1, 3), ah[3]), csc(0, d43))       # ah_3/3 = A0  (the (m-3) term vanishes at m = 3)
print('A0 := ah_3/3: variables %s; (%d, %d) terms' % (' '.join(vars_of(A0)), len(A0[0].to_dict()), len(A0[1].to_dict())))
pickle.dump({'A0': [str(A0[0]), str(A0[1])], 'A1': [str(d43[0]), str(d43[1])]}, open('swarm/M66/runs/a5d_A0A1.pkl', 'wb'))
