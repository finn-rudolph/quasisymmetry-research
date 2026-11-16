"""Structure of Q2 in terms of Theta = [(kappa'/kappa - nu sigma)^2 + (tau + nu/kappa^2)^2]/2 (vacuum, g = eta = 1)."""
from flint import fmpq
from engine import Engine
E = Engine()
g = E.g
E.setB(); E.first_order()
c2, ode2 = E.level(2)
z = {'I2': 0}
Q2 = E.subs(ode2, z)
L, k0, k1, t0, s, nu = g['L'], g['k0'], g['k1'], g['t0'], g['s'], g['nu']
P = E.red(L * k1 - nu * s)          # kappa'/kappa - nu sigma  (= -h/2)
T = E.red(t0 + nu * L * L)          # tau + nu a^2
Theta = E.red((P * P + T * T) / 2)
def D(p): return E.subs(E.dphi(p), z)
def orders(p):
    dg = p.degrees()
    ko = max([i for i in range(E.kmax + 1) if dg[E.idx['k%d' % i]] > 0], default=-1)
    to = max([i for i in range(E.tmax + 1) if dg[E.idx['t%d' % i]] > 0], default=-1)
    return ko, to
D1, D2 = D(Theta), D(D(Theta))
R1 = E.red(Q2 - fmpq(8, 3) * D2)
print('R1 = Q2 - (8/3) Theta\'\' : orders', orders(R1), 'terms', len(R1))
ko, to = orders(R1)
print(' d/dk%d:' % ko, R1.derivative(E.idx['k%d' % ko]))
print(' d/dt%d:' % to, R1.derivative(E.idx['t%d' % to]))
print('R1 =', R1)
print('P\' =', D(P)); print('T\' =', D(T))
