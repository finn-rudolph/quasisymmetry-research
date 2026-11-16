"""Exact second-order condition on P=0, T=constant (MHS particular beta branch).

Run only via swarm/sw run X31. Imports the read-only M23 engine; no imported main runs.
"""
import sys
sys.path.insert(0, 'swarm/M23')
from engine_p import EngineP

E = EngineP()
g = E.g
E.setB()
E.first_order()
_, Q2 = E.level(2)
zero = {'P%d' % i: 0 for i in range(E.kmax+1)}
zero.update({'T%d' % i: 0 for i in range(1, E.kmax+1)})
R = E.subs(Q2, zero)
L, k, w, t, nu, I = [g[n] for n in ['L','k0','k1','T0','nu','I2']]
b20,b11,b02,pp = [g[n] for n in ['b20','b11','b02','pp']]
a = (-4*b20+2*b02-pp+2)/3
cm4 = 8*nu**2*t**2/3
cm2 = (-4*nu*t**3 - 8*nu*I*t**2/3 + 4*nu*I**2*t/3
       - 4*nu**2*b20/3 + 2*nu**2*b02/3 - nu**2*pp/3 + 2*nu**2/3)
c0 = (2*nu**2*t**2/3 + 16*nu*t*b20/3 - 8*nu*t*b02/3
      +4*nu*t*pp/3 -4*nu*t -2*nu**2*I**2/3 +4*nu*I/3 -2*pp/3)
c2 = nu**2*(2*b20-4*b02-pp-1)/3
display = a*w*w-b11*(4*t*L+2*nu*k)*w+cm4*L**4+cm2*L**2+c0+c2*k*k
assert E.red(R-display) == 0
print('EXACT_Q_CONSTANT_QUADRUPOLE_FORMULA_PASS')
print('kappa prime squared coefficient:', a)
print('kappa^-4 coefficient:', cm4)
