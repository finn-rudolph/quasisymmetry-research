"""Exploration: the radicand F^2 of Issan et al. (asymmetric iota=2 family) on their field-line map.

refs/equilibria_without_stellarator_symmetry.tex l. 115-116 (F), l. 167-176 (map).
Prints the reduced radicand so that a closed form for F can be guessed; the guess is then
checked in claim2_stretched_solovev.py.
"""
import sympy as sp

u, c, s, t0, eps = sp.symbols('u c s tau0 epsilon', real=True)
v = sp.Symbol('v', real=True)
L, Om = sp.symbols('L Omega', positive=True)
a = sp.sqrt(1 + eps)
b = sp.sqrt(1 - eps)

# relations: s^2 = 1 - c^2, v^2 = L^2 - L^4 - u^2, tau0^2 = 1 - Omega^2
RULES = [(s, 1 - c**2), (v, L**2 - L**4 - u**2), (t0, 1 - Om**2)]


def red(expr):
    num, den = sp.fraction(sp.together(sp.expand(expr)))
    num = sp.expand(num)
    for var, rhs in RULES:
        num = sp.Poly(num, var).rem(sp.Poly(var**2 - rhs, var)).as_expr()
        num = sp.expand(num)
    return num, den


cg, sg = Om, t0                     # cos(gamma), sin(gamma), gamma = arcsin(tau0)
c2, s2 = c**2 - s**2, 2 * s * c     # cos 2 zeta, sin 2 zeta
cos2g = c2 * cg - s2 * sg
sin2g = s2 * cg + c2 * sg
zc = -t0 / (2 * Om**2)
x = a / Om * (L * c + (u * c + v * s) / L)
y = b / Om * (L * s + (v * c - u * s) / L)
z = zc + (v * cos2g - u * sin2g) / Om**2
S = x**2 / a**2 + y**2 / b**2
R = 1 - (1 - S)**2 - 4 * z**2 - 4 * t0 * S * z
num, den = red(R)
print('radicand numerator (reduced):', sp.factor(num))
print('radicand denominator:', sp.factor(den))
num0, den0 = red(sp.expand(R).subs(t0, 0).subs(Om, 1))
print('tau0=0 radicand:', sp.factor(num0), '/', sp.factor(den0))
