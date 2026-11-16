"""The class G = 0 (P = T = 0 identically): tau = -nu/kappa^2, sigma = kappa'/(nu kappa),
kappa'' = -nu^2 kappa + nu^2/kappa^3 (energy: kappa'^2 + nu^2 kappa^2 + nu^2/kappa^2 = 2 En).
Second- and third-order conditions on this class, exactly (Engine2 with P_i = T_i = 0)."""
from flint import fmpq
from engine2 import Engine2
E = Engine2()
g = E.g
E.setB(); E.first_order()
c2, Q2 = E.level(2)
c3, Q3 = E.level(3)
zero = {('P%d' % i): fmpq(0) for i in range(E.kmax + 1)}
zero.update({('T%d' % i): fmpq(0) for i in range(E.kmax + 1)})
def show(name, p):
    p = E.red(p.subs(zero))
    print(name, ': terms', len(p))
    return p
Q2g = show('Q2|G=0', Q2)
print('  ', Q2g)
b = {'b20': fmpq(1, 2), 'b11': fmpq(0), 'b02': fmpq(0)}
print('Q2|G=0 at b=(1/2,0,0):', Q2g.subs(b))
for nm, p in (('A3', c3[0]), ('B3', c3[1]), ('C3', c3[2]), ('Q3', Q3)):
    pg = show(nm + '|G=0', p)
    pgb = E.red(pg.subs(b))
    print('   at b=(1/2,0,0): terms', len(pgb))
    print('  ', pgb)
