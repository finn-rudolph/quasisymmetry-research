"""Check of the reduced line ODEs on an exact stellarator-symmetric axisymmetric vacuum field with Killing witness:
     chi = d*atan2(y, x) + c1 z + c2 (z^3 - 3/2 (x^2+y^2) z) + c3 (harmonic quintic),   u = (-y, x, 0)/d.
l = x-axis (rotation by pi about it maps phi -> -phi, z -> -z: chi odd).  Line functions at x = X0 (exact rationals):
lambda = c_1'/c_1, gamma_3 = c_3 cbar_1/c_1^2, then k, h, a, g; checks: a = X f_z/d (direction of u), s = 0,
S1 = 0 (R1), CA = 0, U = 0."""
import sympy as sp, pickle
from flint import fmpq_mpoly_ctx, Ordering
x, y, z = sp.symbols('x y z', real=True)
d, c1, c2, c3 = sp.Rational(2), sp.Rational(1, 3), sp.Rational(-2, 5), sp.Rational(1, 7)
R2 = x**2 + y**2
f = c1*z + c2*(z**3 - sp.Rational(3, 2)*R2*z) + c3*(z**5 - 5*R2*z**3 + sp.Rational(15, 8)*R2**2*z)
assert sp.simplify(sp.diff(f, x, 2) + sp.diff(f, y, 2) + sp.diff(f, z, 2)) == 0
chi = d*sp.atan2(y, x) + f
I = sp.I
dw = lambda e: (sp.diff(e, y) - I*sp.diff(e, z))/2
on = lambda e: sp.simplify(e.subs({y: 0, z: 0}))
C1 = on(sp.diff(chi, y) - I*sp.diff(chi, z))                 # c_1(x) = B_y - i B_z
C3 = on(dw(dw(dw(chi))))/3                                    # chi = Re(c_3 w^3) + ...: coefficient of w^3 is c_3/2 = d_w^3 chi/6
C1b, C3b = sp.conjugate(C1), sp.conjugate(C3)
xr = sp.symbols('xr', positive=True)
C1, C3 = C1.subs(x, xr), C3.subs(x, xr)
C1b = sp.simplify(sp.conjugate(C1)); C3b = sp.simplify(sp.conjugate(C3))
lam = sp.simplify(sp.diff(C1, xr)/C1)
gam3 = sp.simplify(C3*C1b/C1**2)
k = sp.simplify(sp.re(lam)); h = sp.simplify(sp.im(lam))
g = sp.simplify((24*sp.im(gam3) + 6*k*h - sp.diff(h, xr))/2)
a = sp.simplify((-5*k**2 - 3*h**2 + 3*sp.diff(k, xr) - 24*sp.re(gam3))/(2*g))
X0 = sp.Rational(3, 2)
print('k, h, g, a at X0:', [sp.nsimplify(v.subs(xr, X0)) for v in (k, h, g, a)])
fz = sp.diff(f, z).subs({y: 0, z: 0, x: xr})
print('a - X f_z/d =', sp.simplify(a - xr*fz/d), '   (direction of the Killing witness)')
s = sp.simplify((2*sp.diff(k*a, xr) + 4*k*h - 4*(k**2 + h**2)*a - (1 + a**2)*g)/(4*k))
print('strain s =', s)
# S1 and CA from the saved symbolic results
e = pickle.load(open('swarm/M25/runs/stage6_phase.pkl', 'rb')); dd = pickle.load(open('swarm/M25/runs/stage5_conditions.pkl', 'rb'))
names = e['names']
vals = {}
for b, fn in (('k', k), ('h', h), ('g', g)):
    for j in range(5):
        vals['%s%d' % (b, j)] = sp.nsimplify(sp.diff(fn, xr, j).subs(xr, X0))
vals['a0'] = sp.nsimplify(a.subs(xr, X0)); vals['s0'] = sp.Integer(0)
def ev(dct):
    tot = 0
    for m, c in dct.items():
        t = sp.Rational(int(c.p), int(c.q))
        for n, ex in zip(names, m):
            if ex:
                t *= vals[n]**ex
        tot += t
    return sp.nsimplify(tot)
print('S1 (R1 at s = 0) =', ev(e['S1']))
print('CA =', ev(dd['CA']))
lamv = k + I*h
U = sp.simplify(-I*sp.diff(a, xr, 2) + 2*I*lamv*sp.diff(a, xr) + (lamv**2 - sp.diff(lamv, xr))*(1 - I*a))
print('U =', U)
