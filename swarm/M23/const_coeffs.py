"""How the prescribed constants enter Q2, C3, Q3 (vacuum, g = eta = 1): coefficient functions on the axis."""
from engine import Engine
E = Engine()
E.setB(); E.first_order()
c2, ode2 = E.level(2)
c3, ode3 = E.level(3)
z = {'I2': 0}
Q2, A3, B3, C3, Q3 = [E.subs(p, z) for p in (ode2, c3[0], c3[1], c3[2], ode3)]
def lin(P, names):
    out = {}
    for n in names:
        dP = P.derivative(E.idx[n])
        out[n] = dP
    return out
print('--- Q2: d/d(b20,b11,b02)')
for n, p in lin(Q2, ['b20', 'b11', 'b02']).items(): print(' ', n, ':', p)
for nm, P in (('A3', A3), ('B3', B3), ('C3', C3), ('Q3', Q3)):
    print('---', nm, ': d/d(c30,c21,c12,c03,j2)')
    for n, p in lin(P, ['c30', 'c21', 'c12', 'c03', 'j2']).items(): print(' ', n, ':', p)
    print('  degree in b:', [P.degrees()[E.idx[n]] for n in ('b20', 'b11', 'b02')])
