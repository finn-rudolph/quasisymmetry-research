"""Referee checks for X314 trace.md (6) and trace-geometry.md §2 (circle example).

1. Q (6): minimum over z of the integrand (G - 2 A z + F z^2)/M equals the dual norm of a covector with
   xi(B)=1, xi(Y)=z in the Gram metric [[F,A],[A,G]], M = F G - A^2.
2. Prop 15 (3) on a circular torus of revolution with f constant: the per-meridian value of K and
   the exceptional condition |t*| a/d = 1 (one azimuthal turn per meridian).
Exact (sympy), plus a numerical quadrature cross-check of the meridian integrals.
"""
import sympy as sp

F, A, G, z = sp.symbols('F A G z', real=True)
gram = sp.Matrix([[F, A], [A, G]])
cov = sp.Matrix([1, z])
dual = sp.simplify((cov.T * gram.inv() * cov)[0])
assert sp.simplify(dual - (G - 2*A*z + F*z**2)/(F*G - A**2)) == 0
print("Q (6) dual-norm integrand: passed")

# circle example
R0, a, f, l, th = sp.symbols('R0 a f ell theta', positive=True)
r = R0 + a*sp.cos(th)
v = 1/(f*r)                     # f = 1/(r v) constant
dt = a/v                        # dt = dl / v, dl = a dtheta
Fs = v**2 + l**2/r**2
d = sp.sqrt(R0**2 - a**2)
tstar = l*f
# c = l * int (r^2 v^2)^-1 dt / int F/(r^2 v^2) dt  (over one meridian; f constant so orbit = meridian multiple)
num_c = l*(1/(r**2*v**2))*dt
den_c = (Fs/(r**2*v**2))*dt
# integrate numerically at sample values, compare with closed forms
vals = {R0: sp.Rational(3, 1), a: sp.Rational(1, 1), f: sp.Rational(2, 5), l: sp.Rational(7, 3)}
I = lambda e: sp.Integral(e.subs(vals), (th, 0, 2*sp.pi)).evalf(30)
c_num = I(num_c)/I(den_c)
c_closed = (tstar**2*R0*d/(1 + tstar**2)/l).subs(vals).evalf(30)
assert abs(c_num - c_closed) < 1e-25, (c_num, c_closed)
print("c*ell closed form: passed", c_num)
k = 1/a
n_r = -sp.cos(th)               # inward normal
c = sp.Symbol('c')
Kint = f*((1 - c*l/r**2)*k - c*l*n_r/r**3)*dt
K_num = I(Kint.subs(c, c_closed))
K_closed = (2*sp.pi*f**2*(R0 - c*l*R0**2/d**3)).subs(c, c_closed).subs(vals).evalf(30)
assert abs(K_num - K_closed) < 1e-25, (K_num, K_closed)
print("K per meridian closed form: passed", K_num)
# exceptional condition: c l R0 = d^3  <=>  t*^2 a^2 = d^2
cl = tstar**2*R0*d/(1 + tstar**2)
expr = sp.simplify((cl*R0 - d**3)*(1 + tstar**2)/d)
assert sp.simplify(expr - (tstar**2*a**2 - d**2)) == 0
# azimuthal advance per meridian = int l / r^2 dt = 2 pi t* a / d
adv = sp.integrate((l/r**2*dt).subs(vals), (th, 0, 2*sp.pi)).evalf(30)
assert abs(adv - (2*sp.pi*tstar*a/d).subs(vals).evalf(30)) < 1e-25
print("exceptional slope <=> one azimuthal turn per meridian: passed")
