"""Level 1: structure of Th10 (= i T at w^1) and Dn10 in gamma_5; elimination; the principal ODE R1."""
import sys, time, pickle
from linesys import *
S = build(5)
R = S['R']
Th, Dn = S['Th'].get(1, 0), S['Dn'].get(1, 0)
V0, Om0 = S['V'].get(0, 0), S['Om'].get(0, 0)
g5, k5 = R.idx['G5_0'], R.idx['K5_0']
def lin(f, i):
    """f = a*gen_i + b with a, b free of gen_i (asserts linearity)"""
    a = f.derivative(i)
    assert a.derivative(i).is_zero()
    b = f - a*R.gens[i]
    return a, b
aT, bT = lin(Th, g5)
print('Th10: coeff of G5_0:', aT.factor(), '| K5_0 present:', not Th.derivative(k5).is_zero())
print('V00 =', V0.factor()); print('Om00 =', Om0.factor())
aD, bD = lin(Dn, g5)
aDk, bD = lin(bD, k5)
print('Dn10: coeff of G5_0:', aD.factor()); print('Dn10: coeff of K5_0:', aDk.factor())
# eliminate gamma_5 (and its conjugate) from Dn10 using Th10 and conj(Th01)
ThB = R.conj(Th)             # = coefficient (0,1) of Th up to sign: Th is anti-self-conjugate (Th = iT): Th01 = -conj(Th10)
aTb, bTb = lin(ThB, k5)
# Dn10 * aT * aTb - aD * aTb * Th - aDk * aT * ThB
E1 = Dn*aT*aTb - aD*aTb*Th - aDk*aT*ThB
assert E1.derivative(g5).is_zero() and E1.derivative(k5).is_zero()
print('E1 terms', len(E1), 'weights', sorted(R.wdeg(E1)))
c, fs = E1.factor()
print('E1 factorisation: const', c)
for f, e in fs:
    s = str(f)
    print('   factor^%d: terms %d weights %s : %s' % (e, len(f), sorted(R.wdeg(f)), s if len(s) < 300 else s[:300] + ' ...'))
pickle.dump({'names': R.names, 'E1': E1.to_dict(), 'Th10': Th.to_dict(), 'Dn10': Dn.to_dict()}, open('swarm/M25/runs/level1.pkl', 'wb'))
