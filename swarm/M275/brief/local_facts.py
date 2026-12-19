"""M275 brief writer, first test: exact checks of the two local facts the brief states.

(a) Without force balance: a divergence-free B and a non-Killing divergence-free u with [u,B] = 0,
    (sym grad u) B = 0, u.grad|B|^2 = 0, a common invariant psi, |B| varying on the level sets of psi
    (the planar-shear family of the earlier search, with explicit sample functions), and J.B = 0.
(b) With force balance: the analytic family B = A e_phi + A alpha r L e_z, L = phi + k log r + l,
    p = A^2 (alpha z - log r - alpha^2 r^2 L^2 / 2), u = -curl B: J x B = grad p, div B = 0, [u,B] = 0,
    (sym grad u) B = 0, u.grad|B|^2 = 0, u.B = A^2 alpha k, u not Killing, d_z B = 0 (a Euclidean symmetry of B),
    B.grad|B|^2 != 0.
Run: SW_CORES=4-7 swarm/sw run M275 swarm/M275/brief/local_facts.py
"""
import sys
import sympy as sp

x, y, z = sp.symbols('x y z', real=True)
X = (x, y, z)


def grad(f): return sp.Matrix([sp.diff(f, v) for v in X])
def div(V): return sp.simplify(sum(sp.diff(V[i], X[i]) for i in range(3)))
def curl(V): return sp.Matrix([sp.diff(V[2], y) - sp.diff(V[1], z), sp.diff(V[0], z) - sp.diff(V[2], x),
                               sp.diff(V[1], x) - sp.diff(V[0], y)])
def adv(U, V): return sp.Matrix([sum(U[j] * sp.diff(V[i], X[j]) for j in range(3)) for i in range(3)])
def lie(U, V): return adv(U, V) - adv(V, U)
def strain(U): return sp.Matrix(3, 3, lambda i, j: (sp.diff(U[i], X[j]) + sp.diff(U[j], X[i])) / 2)
def zero(e): return sp.simplify(e) == 0
def zerov(V): return all(zero(c) for c in V)


fail = []


def report(name, ok):
    print(f"  {name}: {ok}")
    if not ok:
        fail.append(name)


# (a) planar-shear family with sample functions: chi = x - Gam(y), psi = z - f(chi),
#     B = k(psi) (Gam'(y), 1, 0), u = (1, 0, f'(chi)).
print("(a) no force balance, planar shear family, Gam = y^2/2, f = sin, k = 1 + t^2 (t = psi)")
Gam = y**2 / 2
chi = x - Gam
psi = z - sp.sin(chi)
kk = 1 + psi**2
B = kk * sp.Matrix([sp.diff(Gam, y), 1, 0])
u = sp.Matrix([1, 0, sp.cos(chi)])
F = sp.simplify(B.dot(B))
report("div B = 0", zero(div(B)))
report("div u = 0", zero(div(u)))
report("[u,B] = 0", zerov(lie(u, B)))
report("(sym grad u) B = 0", zerov(strain(u) * B))
report("u.grad|B|^2 = 0", zero(u.dot(grad(F))))
report("B.grad psi = u.grad psi = 0", zero(B.dot(grad(psi))) and zero(u.dot(grad(psi))))
report("u not Killing (strain nonzero)", not all(zero(c) for c in strain(u)))
# |B| varies on a level set of psi: along the invariant direction grad psi x B at a sample point
tdir = grad(psi).cross(B)
dF = sp.simplify(tdir.dot(grad(F)))
pt = {x: sp.Rational(1, 3), y: sp.Rational(1, 2), z: sp.Rational(1, 5)}
report("|B| varies on the level set of psi (sample point)", sp.nsimplify(dF.subs(pt)) != 0)
J = curl(B)
report("J.B = 0", zero(J.dot(B)))
JxB = J.cross(B)
# force balance would need J x B to be a gradient: test curl(J x B) at the sample point
report("J x B is not a gradient (curl nonzero at sample point)",
       any(sp.simplify(c.subs(pt)) != 0 for c in curl(JxB)))

# (b) force-balance family in Cartesian form, r > 0, a single-valued branch of phi near (1, 0, 0)
print("(b) force balance, translation-invariant B, non-Killing u")
A, al, k, l = sp.symbols('A alpha k ell', positive=True)
r = sp.sqrt(x**2 + y**2)
phi = sp.atan2(y, x)
L = phi + k * sp.log(r) + l
ephi = sp.Matrix([-y / r, x / r, 0])
B = A * ephi + A * al * r * L * sp.Matrix([0, 0, 1])
p = A**2 * (al * z - sp.log(r) - al**2 * r**2 * L**2 / 2)
J = curl(B)
u = -J
F = sp.simplify(B.dot(B))
report("div B = 0", zero(div(B)))
report("J x B = grad p", zerov(J.cross(B) - grad(p)))
report("div u = 0", zero(div(u)))
report("[u,B] = 0", zerov(lie(u, B)))
report("(sym grad u) B = 0", zerov(strain(u) * B))
report("u.grad|B|^2 = 0", zero(u.dot(grad(F))))
report("u.B = A^2 alpha k", zero(u.dot(B) - A**2 * al * k))
report("u not Killing (strain nonzero)", not all(zero(c) for c in strain(u)))
report("d_z B = 0", zerov(sp.diff(B, z)))
report("grad p has nonzero z component (no compact pressure surfaces)", zero(sp.diff(p, z) - A**2 * al))
GB = sp.simplify(B.dot(grad(F)))
report("B.grad|B|^2 = 2 A^3 alpha^2 r L", zero(GB - 2 * A**3 * al**2 * r * L))

if fail:
    print("FAILED:", fail)
    sys.exit(1)
print("all checks passed")
