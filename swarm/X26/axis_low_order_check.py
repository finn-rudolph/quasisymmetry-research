"""Exact checks of X26's lowest-order axis strain identities.

Run only as swarm/sw run X26 swarm/X26/axis_low_order_check.py.
This script writes nowhere; redirect stdout inside swarm/X26/runs/.
"""
import json
import sympy as s

x, y = s.symbols('x y')
rho, i0, alpha, gamma, u, v, w, t, h = s.symbols(
    'rho i0 alpha gamma u v w t h', nonzero=True)
R = rho+x
k = rho*alpha*gamma/i0**2
q = alpha*x+u*x*x/2+v*x*y+w*y*y/2
r = gamma*y+v*x*x/2+w*x*y+t*y*y/2
A = -k*x*y
Z = x+h*x*x+k*y*y/2
d = s.diff(A, y)+s.diff(Z, x)

def jet(f, n):
    ee = s.symbols('ee')
    return s.expand(s.series(f.subs({x: ee*x, y: ee*y}), ee, 0, n+1)
                    .removeO().subs(ee, 1))

eta_R = jet((q*d-2*r*s.diff(A, x))/(i0*R), 2)
eta_z = jet((-r*d+2*q*s.diff(Z, y))/(i0*R), 2)
closure = s.expand(i0*rho*(s.diff(eta_R, y)-s.diff(eta_z, x)))
cx = s.expand(closure).coeff(x, 1).coeff(y, 0)
cy = s.expand(closure).coeff(y, 1).coeff(x, 0)
assert s.simplify(cx-2*v) == 0
target = 2*w+(3*gamma-2*alpha)*k+2*gamma*h-gamma/rho
assert s.simplify(cy-target) == 0

beta, lam, av, cv, shear = s.symbols('beta lam av cv shear')
ax = (1+lam**2)*av/rho
ay = lam**2*cv/rho
cz = -ax
dd = ay+shear
rhs = (-2*gamma*ax+beta*dd-(-beta*dd+2*alpha*cz))/i0
lhs = lam*(lam**2+2)*cv/rho**2-lam*shear/rho
condition = s.expand(lhs-rhs)
expected = (lam*(lam**2+2)*cv/rho**2
            -2*beta*lam**2*cv/(i0*rho)
            -2*(alpha-gamma)*(1+lam**2)*av/(i0*rho)
            -(lam/rho+2*beta/i0)*shear)
assert s.simplify(condition-expected) == 0

print(json.dumps({
    'arithmetic': 'exact symbolic over Q(rho,I0,axis derivatives,lambda)',
    'invariant_closure_x': str(cx),
    'invariant_closure_y': str(s.factor(cy)),
    'general_mode_first_compatibility': str(expected),
    'checks': 'all identities passed',
}, indent=2))
