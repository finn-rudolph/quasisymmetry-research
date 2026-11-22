# Last updated 2026-11-22 01:13 by M66 (Claude Fable 5.2)
"""M66 a5: structure of the third-order term of X(c) (the general Omega), stage 10.

R(c) := d_y Lap_2 (p_1 + 4 l p_2 + 12 l^2 p_3) of the column X(c) (c = 1, i), a quadratic form in (x, y), read from
`runs/a3_xres_L10.pkl`.  Decompose R(c) = Re(A(c) zeta^2) + B(c) r^2 and test: B = 0?  A complex-linear in c?
Which part of A(c) is divisible by -i sigma eta (so that the functional has polynomial coefficients)?
usage: swarm/sw run M66 swarm/M66/a5_omega.py
"""
import pickle
from fractions import Fraction as Fr
from m66lib import *

st = pickle.load(open('swarm/M66/runs/a3_xres_L10.pkl', 'rb'))
R = {}
for nm in ('1', 'i'):
    R[nm] = ctx.from_dict({e: fmpq(Fr(c).numerator, Fr(c).denominator) for e, c in st[nm].items()})
P, h, u11, u12, u21 = [GEN[v] for v in J2]
half = cst(Fr(1, 2))
s2 = half * (u12 + u21)
sig = (u11, s2)
eta = (-P, h)
A, Bc = {}, {}
for nm in ('1', 'i'):
    c = bysp(R[nm])
    a20, a11, a02 = c.get((2, 0, 0), ZERO), c.get((1, 1, 0), ZERO), c.get((0, 2, 0), ZERO)
    # R = a20 x^2 + a11 x y + a02 y^2 = Ar (x^2 - y^2) - 2 Ai x y + B (x^2 + y^2)
    Bc[nm] = half * (a20 + a02)
    A[nm] = (half * (a20 - a02), -half * a11)
    print('c = %s: B(c) has %d terms; A(c) = (%d, %d) terms' % (nm, len(Bc[nm].to_dict()), len(A[nm][0].to_dict()),
                                                             len(A[nm][1].to_dict())))
# complex-linear?  A(i) = i A(1)  <=>  A_i = (-Im A_1, Re A_1)
lin_ok = (A['i'][0] + A['1'][1]).is_zero() and (A['i'][1] - A['1'][0]).is_zero()
print('A complex-linear in c (A(i) = i A(1)): %s' % lin_ok)
print('B(1) = %s' % (Bc['1'] if len(str(Bc['1'])) < 600 else str(Bc['1'])[:600] + ' ...'))
print('B(i) = %s' % (Bc['i'] if len(str(Bc['i'])) < 600 else str(Bc['i'])[:600] + ' ...'))
# split A(c) = alpha c + beta conj(c): alpha = (A(1) - i A(i))/2, beta = (A(1) + i A(i))/2
def cadd(a, b): return (a[0] + b[0], a[1] + b[1])
def csc(k, a): return (cst(k) * a[0], cst(k) * a[1])
iAi = (-A['i'][1], A['i'][0])
alpha = csc(Fr(1, 2), (A['1'][0] + iAi[1] * cst(0) + A['i'][1], A['1'][1] - A['i'][0]))   # (A1 - i Ai)/2
beta = csc(Fr(1, 2), (A['1'][0] - A['i'][1], A['1'][1] + A['i'][0]))                        # (A1 + i Ai)/2
print('alpha: (%d, %d) terms; beta: (%d, %d) terms' % (len(alpha[0].to_dict()), len(alpha[1].to_dict()),
                                                      len(beta[0].to_dict()), len(beta[1].to_dict())))
for nm, v in (('alpha', alpha), ('beta', beta)):
    for part, p in zip(('Re', 'Im'), v):
        used = sorted({VARS[i] for e in p.to_dict() for i in range(3, NV) if e[i]})
        s_ = str(p)
        print('%s %s [%d terms; %s]: %s' % (part, nm, len(p.to_dict()), ' '.join(used), s_ if len(s_) < 1500 else s_[:1500] + ' ...'))
pickle.dump({'alpha': [str(alpha[0]), str(alpha[1])], 'beta': [str(beta[0]), str(beta[1])]},
            open('swarm/M66/runs/a5_alpha_beta_L10.pkl', 'wb'))
