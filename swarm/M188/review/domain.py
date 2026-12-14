"""Locate loss of the regular Jacobi chart in web_check.py, without extrapolating the orbit.
Compare with one new reduced T2 run using the final rotation estimator.
"""
import numpy as np
from scipy.integrate import solve_ivp
from web import Parab
import web_test2 as t2

f = Parab(2.5, np.arccosh(3/np.cosh(np.pi/2.5)))
p = [f.u0 + .3*np.cos(2.), .3*np.sin(2.), 0.]


def domain(z, y):
    u, v = y[:2]
    return min(u-abs(v), f.K-f.kappa*abs(u-f.u0), f.K-f.kappa*abs(v))


domain.terminal = True
print('u, v, Phi and initial margin', *p, domain(0, p))
s = solve_ivp(f.rhs, [0, 6*np.pi], p, method='DOP853', rtol=1e-12, atol=1e-14, events=domain)
print('endpoint', s.t[-1], s.message, 'margin', domain(s.t[-1],s.y[:,-1]))
print('u,v, Phi', *s.y[:,-1])
t2.init('p5', 10)
row = t2.line(1.3/24)
assert row is not None
print('p5 10 turns, radius', row[0], 'label drift', row[2], 'rotation', row[3], 'maxima', row[6], 'spread', row[7])
