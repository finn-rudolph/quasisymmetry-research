"""Exact small audits of pressure beta/terminal-source formulas.

Run only with PYTHONDONTWRITEBYTECODE=1 swarm/sw run X28 this_file.py.
No file writes; redirect output to swarm/X28/runs/pressure_checks.txt.
"""
import sympy as s

t = s.symbols('theta', real=True)
g, P, P2, nu, j, eta = s.symbols('g P P2 nu j eta', nonzero=True)
I2, I4, G2, G4 = s.symbols('I2 I4 G2 G4')
b20, b2c, b2s = s.symbols('b20 b2c b2s')
b31c, b31s, b33c, b33s = s.symbols('b31c b31s b33c b33s')
b1 = eta*s.cos(t)
b2 = b20+b2c*s.cos(2*t)+b2s*s.sin(2*t)
b3 = b31c*s.cos(t)+b31s*s.sin(t)+b33c*s.cos(3*t)+b33s*s.sin(3*t)
S1 = -2*g*b1
S2 = g*(3*b1**2-2*b2-P/2)
S3 = g*(-4*b1**3+6*b1*b2-2*b3)+P*g*b1
be1 = -2*P*g*eta/nu*s.sin(t)
be2 = P*g/nu*((3*eta**2/s.Integer(4)-b2c)*s.sin(2*t)+b2s*s.cos(2*t))

def check(name, expr):
    z = s.trigsimp(s.expand_trig(s.expand(expr)))
    assert z == 0, (name, z)
    print(name + ': exact zero')

check('E5 degree1', nu*s.diff(be1,t)-P*S1)
S20=g*(3*eta**2/s.Integer(2)-2*b20-P/2)
check('E5 degree2 nonmean', nu*s.diff(be2,t)-P*(S2-S20))
Q3=(2*P*g**2/nu-6*g*I2)*b1
check('terminal pressure source N3',3*I2*S1-g*s.diff(be1,t)-Q3)
Q40=4*g*(I4+I2*(3*eta**2/s.Integer(2)-2*b20-P/2))
Q4c=4*g*I2*(3*eta**2/s.Integer(2)-2*b2c)-P*g**2/nu*(11*eta**2/s.Integer(2)-2*b2c)
Q4s=-8*g*I2*b2s+2*P*g**2*b2s/nu
Q4=Q40+Q4c*s.cos(2*t)+Q4s*s.sin(2*t)
check('terminal pressure source N4',4*(I2*S2+g*I4)-s.diff(g*be2+S1*be1,t)-Q4)
force3=P*S3+P2*S1-j*s.diff(be1,t)
check('E5 degree3 zero mean',s.integrate(force3,(t,0,2*s.pi)))
print('All five exact symbolic checks passed.')
