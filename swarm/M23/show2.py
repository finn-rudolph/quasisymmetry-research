"""Print the explicit second-order data: A2 = c0, B2 = c1, Q2 (g = eta = 1, vacuum)."""
from engine import Engine
E = Engine()
E.setB(); E.first_order()
c2, ode2 = E.level(2)
I2z = {'I2': 0}
A2, B2, Q2 = [E.subs(p, I2z) for p in (c2[0], c2[1], ode2)]
def orders(p):
    dg = p.degrees()
    ko = max([i for i in range(E.kmax + 1) if dg[E.idx['k%d' % i]] > 0], default=-1)
    to = max([i for i in range(E.tmax + 1) if dg[E.idx['t%d' % i]] > 0], default=-1)
    return ko, to
print('A2 =', A2, '\n orders', orders(A2))
print('B2 =', B2, '\n orders', orders(B2))
print('Q2 =', Q2, '\n orders', orders(Q2), 'terms', len(Q2))
print('V2 =', [E.subs(p, I2z) for p in E.V[2]])
print('f2 =', E.subs(E.f[2], I2z))
