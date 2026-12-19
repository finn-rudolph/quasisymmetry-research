"""Checks for the flux-surface objects of result.md (object O7).

 (1) Boozer net:  for tangent v,  |v|^2 = beta(v)^2/b^2 + |grad s|^2 gamma(v)^2/b^2,
     beta = B.dx,  gamma = |grad s|^-2 (grad s x B).dx      (pure algebra; checked at sample points)
 (2) Gauss curvature of a flux surface of an equilibrium:
        K = bhat(c) + t(a) - a^2 - c^2,   a = t(log b),  c = -bhat(log(sigma/b)),  sigma = |grad s|,
     compared with the implicit-surface formula  K = grad s^T adj(Hess s) grad s / |grad s|^4.
     Tested on TS (Solov'ev torus, axisymmetric) and on T8 (item 8 of the brief: no rotational symmetry,
     surfaces = level sets of p).
Run:  ../pyenv/bin/python check_surface.py      (every line must end in True)
"""
import sympy as sp
from vc import *

def K_implicit(s):
    g = grad(s); H = hess(s)
    return (g.T*H.adjugate()*g)[0]/((g.T*g)[0])**2

def K_frame(B, s):
    b = sp.sqrt((B.T*B)[0]); g = grad(s); sig = sp.sqrt((g.T*g)[0])
    bh = B/b; n = g/sig; t = n.cross(bh)
    D = lambda v, f: (v.T*grad(f))[0]
    a = D(t, sp.log(b)); c = -D(bh, sp.log(sig/b))
    return D(bh, c) + D(t, a) - a**2 - c**2, (bh, t, n, b, sig)

def numeric_zero(expr, pts, tol=1e-25):
    ok = True
    for pt in pts:
        v = sp.N(expr.subs(pt), 40)
        ok &= abs(v) < tol
    return ok

ok = True
# ---- TS
c, F0 = sp.Rational(1, 2), 3
q = x**2 + y**2
s = (q - 1)**2 + q*z**2 + c*z**2/2
gphi = sp.Matrix([-y/q, x/q, 0])
B = grad(s).cross(gphi) + sp.sqrt(F0**2 - 2*c*s)*gphi
pts = [{x: sp.Rational(6, 5), y: sp.Rational(1, 4), z: sp.Rational(1, 7)},
       {x: sp.Rational(-3, 4), y: sp.Rational(2, 3), z: sp.Rational(-1, 5)}]
Kf, (bh, t, n, b, sig) = K_frame(B, s)
r1 = numeric_zero(Kf - K_implicit(s), pts); ok &= r1
print("[TS] Gauss curvature: frame formula = implicit formula".ljust(72), r1)
v = 2*bh - 3*t          # a tangent vector
beta = lambda w: (B.T*w)[0]
gam = lambda w: (grad(s).cross(B).T*w)[0]/sig**2
r2 = numeric_zero((v.T*v)[0] - beta(v)**2/b**2 - sig**2*gam(v)**2/b**2, pts); ok &= r2
print("[TS] Boozer net is orthogonal: |v|^2 = beta^2/b^2 + sigma^2 gamma^2/b^2".ljust(72), r2)

# ---- T8 (item 8), surfaces p = const
A_, al, k, ell = 1, sp.Rational(3, 2), sp.Rational(2, 3), sp.Rational(1, 2)
r = sp.sqrt(x**2 + y**2); phi = sp.atan2(y, x); L = phi + k*sp.log(r) + ell
ephi = sp.Matrix([-y/r, x/r, 0]); ez = sp.Matrix([0, 0, 1])
B = A_*ephi + A_*al*r*L*ez
p = A_**2*(al*z - sp.log(r) - sp.Rational(1, 2)*al**2*r**2*L**2)
pts = [{x: sp.Rational(6, 5), y: sp.Rational(1, 4), z: sp.Rational(1, 7)},
       {x: sp.Rational(3, 4), y: sp.Rational(2, 3), z: sp.Rational(-1, 5)}]
Kf, (bh, t, n, b, sig) = K_frame(B, p)
r3 = numeric_zero(Kf - K_implicit(p), pts); ok &= r3
print("[T8] Gauss curvature: frame formula = implicit formula".ljust(72), r3)
v = 2*bh - 3*t
gam = lambda w: (grad(p).cross(B).T*w)[0]/sig**2
r4 = numeric_zero((v.T*v)[0] - beta(v)**2/b**2 - sig**2*gam(v)**2/b**2, pts); ok &= r4
print("[T8] Boozer net is orthogonal".ljust(72), r4)
# geodesic curvature of field lines in the surface and surface divergence of bhat
kg = (t.T*adv(bh, bh))[0]
r5 = numeric_zero(kg - (t.T*grad(sp.log(b)))[0], pts); ok &= r5
print("[T8] geodesic curvature of field lines = t(log b)".ljust(72), r5)
divS = (t.T*adv(t, bh))[0]
r6 = numeric_zero(divS - (bh.T*grad(sp.log(sig/b)))[0], pts); ok &= r6
print("[T8] surface divergence of bhat = bhat(log(sigma/b))".ljust(72), r6)
print("\nALL SURFACE CHECKS PASSED:", ok)
