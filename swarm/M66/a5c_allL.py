# Last updated 2026-11-22 03:15 by M66 (Claude Fable 5.2)
"""M66 a5c: the third-order term R(c) = d_y Lap_2 (p_1 + 4 l p_2 + 12 l^2 p_3) of X(c) at stages L = 9, 10, 11.

R(c) in P_k(x, y), k = L - 8.  Decompose R = H_k + r^2 H_(k-2) (k <= 3), H_d = Re(a_d(c) zeta^d), and test:
complex-linearity a_d(i) = i a_d(1); whether a_(k-2) depends on the 2-jet only and equals
const * (-i sigma eta) * i (eta - sigma)(5 eta + 4 sigma) (+ other terms for k = 3).
usage: swarm/sw run M66 swarm/M66/a5c_allL.py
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
EC = cmul((eta[0] - sig[0], eta[1] - sig[1]), (cst(5) * eta[0] + cst(4) * sig[0], cst(5) * eta[1] + cst(4) * sig[1]))


def harm_coord(Hd, d):
    c = bysp(Hd)
    ar = c.get((d, 0, 0), ZERO)
    ai = -c.get((d - 1, 1, 0), ZERO) * cst(Fr(1, d)) if d >= 1 else ZERO
    # verify harmonic and equal to Re(a zeta^d)
    re_, im_ = ReIm(d)
    assert (Hd - ar * re_ + ai * im_).is_zero(), 'not harmonic of the expected form'
    return (ar, ai)


def vars_of(p):
    return sorted({VARS[i] for e in p.to_dict() for i in range(3, NV) if e[i]})


for L in (9, 10, 11):
    k = L - 8
    st = pickle.load(open('swarm/M66/runs/a3_xres_L%d.pkl' % L, 'rb'))
    R = {nm: ctx.from_dict({e: fmpq(Fr(c).numerator, Fr(c).denominator) for e, c in st[nm].items()})
         for nm in ('1', 'i')}
    a = {}
    for nm in ('1', 'i'):
        if k >= 2:
            low = lap2(R[nm]) * cst(Fr(1, 4 * (k - 1)))
            top = R[nm] - (x * x + y * y) * low
            a[nm] = {k: harm_coord(top, k), k - 2: harm_coord(low, k - 2)}
        else:
            a[nm] = {k: harm_coord(R[nm], k)}
    print('L = %d: R(c) of degree %d in (x, y)' % (L, k))
    for d in sorted(a['1'], reverse=True):
        lin_ok = (a['i'][d][0] + a['1'][d][1]).is_zero() and (a['i'][d][1] - a['1'][d][0]).is_zero()
        v = sorted(set(vars_of(a['1'][d][0])) | set(vars_of(a['1'][d][1])))
        print('   harmonic part of degree %d (r^%d coefficient): complex-linear in c: %s; (%d, %d) terms; variables: %s'
              % (d, k - d, lin_ok, len(a['1'][d][0].to_dict()), len(a['1'][d][1].to_dict()), ' '.join(v)))
        if d == k - 2:
            # divisible by -i sigma eta?  quotient?
            num = cmul(a['1'][d], (mis[0], -mis[1]))
            den = mis[0] * mis[0] + mis[1] * mis[1]
            qs = []
            okdiv = True
            for p in num:
                q, r = divmod(p, den)
                okdiv &= r.is_zero()
                qs.append(q)
            print('      divisible by -i sigma eta: %s' % okdiv)
            if okdiv:
                print('      quotient: Re = %s' % qs[0])
                print('                Im = %s' % qs[1])
                # compare with i * const * EC  (+ const' * W0 * (5 eta + 4 sigma) for k = 3)
                iEC = (-EC[1], EC[0])
                for cand in (1,):
                    # ratio test on the first monomial
                    d0 = qs[0].to_dict(); e0 = iEC[0].to_dict()
                    common = [e for e in d0 if e in e0]
                    if common:
                        rat = Fr(str(d0[common[0]])) / Fr(str(e0[common[0]]))
                        rest = (qs[0] - cst(rat) * iEC[0], qs[1] - cst(rat) * iEC[1])
                        print('      quotient = %s * i (eta - sigma)(5 eta + 4 sigma) + rest; rest = (%s, %s)'
                              % (rat, rest[0], rest[1]))
