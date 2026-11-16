"""Separants (leading jet coefficients) of Q2, C3, Q3 (vacuum, g = eta = 1)."""
from engine import Engine
E = Engine()
E.setB(); E.first_order()
c2, ode2 = E.level(2)
c3, ode3 = E.level(3)
z = {'I2': 0}
Q2, C3, Q3 = E.subs(ode2, z), E.subs(c3[2], z), E.subs(ode3, z)
def orders(p):
    dg = p.degrees()
    ko = max([i for i in range(E.kmax + 1) if dg[E.idx['k%d' % i]] > 0], default=-1)
    to = max([i for i in range(E.tmax + 1) if dg[E.idx['t%d' % i]] > 0], default=-1)
    return ko, to
for name, P in (('Q2', Q2), ('C3', C3), ('Q3', Q3), ('A3=c0', E.subs(c3[0], z)), ('B3=c1', E.subs(c3[1], z))):
    ko, to = orders(P)
    dg = P.degrees()
    print(name, 'orders', (ko, to), 'terms', len(P), 'deg in top k,t:', dg[E.idx['k%d' % ko]], dg[E.idx['t%d' % to]])
    sk = P.derivative(E.idx['k%d' % ko]); st = P.derivative(E.idx['t%d' % to])
    print('  d/dk%d =' % ko, sk if len(sk) < 40 else '(%d terms)' % len(sk))
    print('  d/dt%d =' % to, st if len(st) < 40 else '(%d terms)' % len(st))
    try:
        print('  factor d/dk:', sk.factor())
        print('  factor d/dt:', st.factor())
    except Exception as ex:
        print('  factor failed', ex)
