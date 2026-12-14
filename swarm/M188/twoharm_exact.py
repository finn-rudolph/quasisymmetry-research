"""Exact check (sympy) of the example in proof.md section 8, remark 4: the pointwise statement of Proposition 8
fails for two harmonics.  phi1 = sinh(k x), phi2 = A e^{2kx} + i y e^{-2kx}."""
import sympy as sp

x, y, k = sp.symbols('x y k', real=True, positive=True)
ar, ai = sp.symbols('a_r a_i', real=True)
A = ar + sp.I * ai


def lap(f):
    return sp.diff(f, x, 2) + sp.diff(f, y, 2)


def jac(f):
    """Jacobian of the map (Re f, Im f) = |d f|^2 - |dbar f|^2 = Im( conj(f_x) f_y )."""
    return sp.simplify(sp.im(sp.expand(sp.conjugate(sp.diff(f, x)) * sp.diff(f, y))))


p1 = sp.sinh(k * x)
p2 = A * sp.exp(2 * k * x) + sp.I * y * sp.exp(-2 * k * x)
print("(Delta - k^2) phi1   =", sp.simplify(lap(p1) - k**2 * p1))
print("(Delta - 4k^2) phi2  =", sp.simplify(lap(p2) - 4 * k**2 * p2))
J1, J2 = jac(p1), jac(p2)
print("J[phi1]              =", J1)
print("J[phi2]              =", J2)
tot = sp.simplify(J1 + J2 / 2)
print("J[phi1] + J[phi2]/2  =", tot, "  Laplacian:", sp.simplify(lap(tot)))
print("value on the zero line x = 0 of phi1:", sp.simplify(tot.subs(x, 0)))
ok = (sp.simplify(lap(p1) - k**2 * p1) == 0 and sp.simplify(lap(p2) - 4 * k**2 * p2) == 0
      and sp.simplify(tot - k * ar) == 0)
print("PASS" if ok else "FAIL")
