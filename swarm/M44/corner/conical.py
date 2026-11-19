"""M44 corner: the trivial component g'' = 0 (g = g1 (z - z0): B0 = 1/(g1 z)^2, the monopole field on the axis;
P1 = 0, mu = g1^2/2, y = y0 + (3 g1^2/2 - kappa) z).  There Rt vanishes identically (it carries the factor from
g2 y4 = h), and the order-5 condition is h = g^6 c0 = 0 along the trajectory.  This script evaluates h there."""
import sympy as sp, pickle
exec(open('gy.py').read().split("v4 = sym('v4')")[0])       # flow, jets, sub, sol, checks of order 3
c0r = sp.cancel(c0e.xreplace(rat).subs(sub).subs(sol))
h = sp.cancel(g ** 6 * c0r)
z, y0 = sp.symbols('z y0')
g1v = sp.Symbol('G1')
traj = {g: g1v * z, g1: g1v, g2: 0, y: y0 + (sp.Rational(3, 2) * g1v ** 2 - kap) * z, P1: 0, mu: g1v ** 2 / 2}
hz = sp.cancel(h.subs(traj))
num, den = sp.fraction(sp.together(hz))
num = sp.expand(num)
print('h on the conical trajectory: denominator', sp.factor(den))
cf = sp.Poly(num, z).all_coeffs()
print('numerator: degree in z', sp.Poly(num, z).degree(), '; coefficients:')
for c_ in cf:
    print('   ', sp.factor(c_))
solc = sp.solve([c_ for c_ in cf if c_ != 0], [a2, c2, P2, kap, y0], dict=True)
print('solutions (a2, c2, P2, kappa, y0) with h = 0 identically:', solc)
