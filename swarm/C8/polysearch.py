"""2a: closed-form Grad-Shafranov solutions psi = w^n with w polynomial in x=R^2 and z.

Delta* psi = n w^(n-2) [ (n-1)|grad w|^2 + w Delta* w ],  Delta* w = 4 x w_xx + w_zz, |grad w|^2 = 4 x w_x^2 + w_z^2.
psi = w^n solves GS with power-law (non-Lipschitz for n>2) profiles iff
    (n-1)|grad w|^2 + w Delta* w = a0 + b0 x + (a1 + b1 x) w        (polynomial identity; higher powers of w
                                                                      are excluded by degree count for poly w)
A solution with a closed regular zero level curve of w away from x=0 would be an exact equilibrium with
B = 0 on a flux torus.  We solve the coefficient system for the general quartic (weighted degree 4) w.
"""
import sympy as sp

import sys
x, z = sp.symbols("x z")
n = sp.Rational(sys.argv[1]) if len(sys.argv) > 1 else sp.Integer(2)
print("n =", n)
c = sp.symbols("c0:9")
a0, b0, a1, b1 = sp.symbols("a0 b0 a1 b1")


def system(w):
    lap = 4 * x * sp.diff(w, x, 2) + sp.diff(w, z, 2)
    g2 = 4 * x * sp.diff(w, x) ** 2 + sp.diff(w, z) ** 2
    E = sp.expand((n - 1) * g2 + w * lap - (a0 + b0 * x) - (a1 + b1 * x) * w)
    return [sp.factor(co) for co in sp.Poly(E, x, z).coeffs()]


def report(name, w, extra=()):
    eqs = system(w)
    unknowns = [s for s in list(c) + [a0, b0, a1, b1] if any(e.has(s) for e in eqs)]
    print(f"== {name}: {len(eqs)} equations, unknowns {unknowns}")
    sols = sp.solve(eqs + list(extra), unknowns, dict=True)
    for s in sols:
        ws = sp.factor(w.subs(s))
        print("   w =", ws, "| profile:", {k: sp.simplify(v) for k, v in s.items() if k in (a0, b0, a1, b1)})
    return sols


# up-down symmetric quartic
w_sym = c[0] + c[1] * x + c[2] * x**2 + c[3] * z**2 + c[4] * x * z**2 + c[5] * z**4
report("symmetric quartic", w_sym)
# general quartic (weighted degree: x~2, z~1)
w_gen = w_sym + c[6] * z + c[7] * x * z + c[8] * z**3
report("general quartic", w_gen)
