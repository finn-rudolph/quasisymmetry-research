"""Check of Lemma 3 (c) with non-zero strain: for a harmonic odd chi built from random polynomial c_1, c_3 (not a solution),
u := grad F x grad G / W.  On l compare, exactly (sympy rationals at x = x0):
   (i)   u_c c_1 = 1 - i a  with a from 24 gamma_3 = (-5k^2-3h^2+3k'-2ga) + i(2g-6kh+h'), W = 2 k g |c_1|^6;
   (ii)  r = d_y u_x (normal form) = h - ka - a(2h^2-k')/k - (1+a^2) g/(2k),  t = a' + h - ka;
   (iii) the strain component S_u(e_x, e_perp) b = -(r + t)/2 with e_perp = e_x x e_par."""
import sympy as sp, random
random.seed(5)
x, y, z = sp.symbols('x y z', real=True)
I = sp.I
w = y + I*z; wb = y - I*z
def rpoly(deg):
    return sum((sp.Rational(random.randint(-3, 3), random.randint(1, 3)) + I*sp.Rational(random.randint(-3, 3), random.randint(1, 3)))*x**k for k in range(deg + 1))
from fractions import Fraction
from math import factorial
def a_coef(m, j): return sp.Rational((-1)**j*factorial(m), 4**j*factorial(j)*factorial(j + m))
cs = {1: 1 + sp.Rational(1, 3)*I + x*rpoly(2), 3: rpoly(2)}
N = 5
chi = 0
for m in (1, 3):
    for j in range(0, (N - m)//2 + 1):
        chi += a_coef(m, j)*(w*wb)**j*sp.diff(cs[m], x, 2*j)*w**m
chi = sp.expand(sp.re(sp.expand(chi)))
X = (x, y, z)
grad = lambda f: sp.Matrix([sp.diff(f, v) for v in X])
B = grad(chi); F = sp.expand((B.T*B)[0]); G = sp.expand((B.T*grad(F))[0])
cr = grad(F).cross(grad(G)); W = sp.expand((B.T*cr)[0])
on = lambda e: sp.simplify(e.subs({y: 0, z: 0}))
x0 = sp.Rational(1, 5)
# line functions
c1 = cs[1]; c1b = sp.expand(sp.conjugate(c1)); c3 = cs[3]
lam = sp.diff(c1, x)/c1
k = sp.simplify(sp.re(lam)); h = sp.simplify(sp.im(lam))
gam3 = c3*c1b/c1**2
g = sp.simplify((24*sp.im(gam3) + 6*k*h - sp.diff(h, x))/2)
a = sp.simplify((-5*k**2 - 3*h**2 + 3*sp.diff(k, x) - 24*sp.re(gam3))/(2*g))
b2 = sp.simplify(c1*c1b)
# (i) W on l and u on l
Wl = on(W); ul = [on(cr[i]/W) for i in range(3)]
print('(i)  W - 2 k g b^6 at x0:', sp.simplify((Wl - 2*k*g*b2**3).subs(x, x0)))
uc = ul[1] + I*ul[2]
print('     u_c c_1 - (1 - i a) at x0:', sp.simplify((uc*c1 - (1 - I*a)).subs(x, x0)), ' u_x on l:', sp.simplify(ul[0].subs(x, x0)))
# (iii) strain of u on l: S(e_x, e_perp), e_par = B0/b, e_perp = e_x x e_par
u = cr/W
def dl(expr, v): return on(sp.diff(expr, v))
Sxy = (dl(u[0], y) + dl(u[1], x))/2; Sxz = (dl(u[0], z) + dl(u[2], x))/2
B0 = [on(B[1]), on(B[2])]
bb = sp.sqrt(b2)
epar = [B0[0]/bb, B0[1]/bb]; eperp = [-epar[1], epar[0]]          # e_x x (0, p_y, p_z) = (0, -p_z, p_y)
S_perp = Sxy*eperp[0] + Sxz*eperp[1]
r = h - k*a - a*(2*h**2 - sp.diff(k, x))/k - (1 + a**2)*g/(2*k)
t = sp.diff(a, x) + h - k*a
s_formula = (2*sp.diff(k*a, x) + 4*k*h - 4*(k**2 + h**2)*a - (1 + a**2)*g)/(4*k)
print('(ii) (r + t)/2 - s_formula at x0:', sp.simplify(((r + t)/2 - s_formula).subs(x, x0)))
val = sp.simplify((S_perp*bb).subs(x, x0)); sf = sp.simplify(s_formula.subs(x, x0))
print('(iii) b S_u(e_x, e_perp) =', sp.nsimplify(val), '  -s_formula =', sp.nsimplify(-sf), '  equal:', sp.simplify(val + sf) == 0)
