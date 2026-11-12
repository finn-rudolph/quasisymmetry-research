"""Symbolic derivation/verification of an exact helically symmetric equilibrium.

Helical Killing field u = e_z + k r e_theta (|u|^2 = 1 + k^2 r^2), xi = theta - k z.
B = (u x grad psi + C u)/|u|^2 with psi = psi(r, xi), C const, p = P1 * psi.
We verify (i) div B = 0 for any psi, (ii) force balance reduces to one scalar equation
(the helical Grad-Shafranov / JOKF equation), and (iii) the explicit solution
    psi = a2 r^2 + a4 r^4 + delta * r * I_m'(m k r) * cos(m xi).

Run:  .venv/bin/python src/helical_derive.py
"""
import sympy as sp

r, th, z, k, C, P1 = sp.symbols("r theta z k C P1", real=True)
xi = sp.Symbol("xi", real=True)
psi = sp.Function("psi")(r, xi)


def to_phys(expr):
    return expr


def grad(f):   # cylindrical components (r, theta, z); f = f(r, xi), xi = theta - k z
    return sp.Matrix([sp.diff(f, r), sp.diff(f, xi) / r, -k * sp.diff(f, xi)])


def curl(V):   # V components may depend on (r, xi); d/dtheta = d/dxi, d/dz = -k d/dxi
    Vr, Vt, Vz = V
    dth = lambda f: sp.diff(f, xi)
    dz = lambda f: -k * sp.diff(f, xi)
    return sp.Matrix([dth(Vz) / r - dz(Vt), dz(Vr) - sp.diff(Vz, r), (sp.diff(r * Vt, r) - dth(Vr)) / r])


def div(V):
    Vr, Vt, Vz = V
    return sp.diff(r * Vr, r) / r + sp.diff(Vt, xi) / r - k * sp.diff(Vz, xi)


u = sp.Matrix([0, k * r, 1])
u2 = 1 + k**2 * r**2
B = (u.cross(grad(psi)) + C * u) / u2
print("div B =", sp.simplify(div(B)))
J = curl(B)
F = J.cross(B) - P1 * grad(psi)
# force residual must be proportional to grad psi: F = -(GS operator residual) * grad(psi)/|u|^2 ...
ratio_r = sp.simplify(F[0] / sp.diff(psi, r))
ratio_t = sp.simplify(F[1] / (sp.diff(psi, xi) / r))
print("F is parallel to grad psi:", sp.simplify(ratio_r - ratio_t) == 0, "| F.u =", sp.simplify(F.dot(u)))
GS = sp.simplify(-ratio_r * u2)
print("helical GS residual (must vanish):")
sp.pprint(sp.collect(sp.expand(GS), [P1, C]))

# explicit solution
m = sp.Symbol("m", positive=True, integer=True)
a2, a4, delta = sp.symbols("a2 a4 delta", real=True)
x = sp.Symbol("x", positive=True)
g = r * sp.diff(sp.besseli(m, x), x).subs(x, m * k * r)
cand = a2 * r**2 + a4 * r**4 + delta * g * sp.cos(m * xi)
res = GS.subs(psi, cand).doit()
res0 = sp.simplify(res.subs(delta, 0))
sol = sp.solve(sp.Poly(sp.expand(res0 * u2**2), r).all_coeffs(), [a2, a4], dict=True)
print("axisymmetric part: ", sol)
res1 = sp.diff(res, delta)
for mm in (1, 2, 3):
    val = sp.N(res1.subs({m: mm, k: sp.Rational(3, 5), r: sp.Rational(7, 10), xi: sp.Rational(1, 3)}).doit(), 30)
    print(f"m={mm}: homogeneous residual at a test point = {val}")
