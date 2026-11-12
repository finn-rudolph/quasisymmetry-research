"""Symbolic verification (sympy) of two explicit NON-KILLING strong quasisymmetries (no force balance).

Strong QS (Burby et al. 2024):  div B = 0, div u = 0, [u,B] = 0, S_u B = 0 (S = sym grad u).

P1' (planar shear, Cartesian version):
    chi = x - Gam(y),  psi = z - f(chi),  B = k(psi) (Gam'(y), 1, 0),  u = (1, 0, f'(chi)).
P1 (rotational version):
    chi = Phi(r) - theta, psi = z - f(chi), B = k(psi) zhat x grad chi, u = (-y, x, -f'(chi)).
P2 (meridional):
    eta = z - Lam(r), psi = theta - K(eta), B = F(psi) (e_r + Lam'(r) zhat)/r, u = zhat + K'(eta) (-y, x, 0).

Also reports the force-balance obstruction: J x B = lam grad psi + rest.
Run: swarm/sw run C4 swarm/C4/verify_families.py
"""
import sympy as sp

x, y, z = sp.symbols('x y z', real=True)
X = (x, y, z)


def grad(f): return sp.Matrix([sp.diff(f, v) for v in X])
def div(V): return sum(sp.diff(V[i], X[i]) for i in range(3))
def curl(V): return sp.Matrix([sp.diff(V[2], y) - sp.diff(V[1], z), sp.diff(V[0], z) - sp.diff(V[2], x), sp.diff(V[1], x) - sp.diff(V[0], y)])
def adv(U, V): return sp.Matrix([sum(U[j] * sp.diff(V[i], X[j]) for j in range(3)) for i in range(3)])
def lie(U, V): return adv(U, V) - adv(V, U)
def strain(U): return sp.Matrix(3, 3, lambda i, j: (sp.diff(U[i], X[j]) + sp.diff(U[j], X[i])) / 2)


def check(name, B, u, psi):
    S = strain(u)
    res = dict(divB=sp.simplify(div(B)), divu=sp.simplify(div(u)),
               comm=sp.simplify(lie(u, B)), SB=sp.simplify(S * B),
               Bpsi=sp.simplify(B.dot(grad(psi))), upsi=sp.simplify(u.dot(grad(psi))),
               uB2=sp.simplify(u.dot(grad(B.dot(B)))))
    ok = all((v == 0) if not isinstance(v, sp.Matrix) else (v == sp.zeros(3, 1)) for v in res.values())
    print(f"{name}: strong-QS identities all zero: {ok}")
    if not ok:
        print(res)
    print("   S_u != 0 (non-Killing):", sp.simplify(S) != sp.zeros(3, 3))
    return ok


k, f, Gam, Phi, Lam, K, F = (sp.Function(n) for n in ('k', 'f', 'Gam', 'Phi', 'Lam', 'K', 'F'))

# P1'
chi = x - Gam(y)
psi = z - f(chi)
B = k(psi) * sp.Matrix([sp.diff(Gam(y), y), 1, 0])
u = sp.Matrix([1, 0, sp.diff(f(chi), x)])
check("P1' (planar shear, translation)", B.doit(), u.doit(), psi)
J = curl(B).doit()
JxB = sp.simplify(J.cross(B))
g = grad(psi).doit()
print("   (J x B) x grad psi =", sp.simplify(JxB.cross(g)).T)

# P1 rotational
r = sp.sqrt(x**2 + y**2)
th = sp.atan2(y, x)
chi = Phi(r) - th
psi = z - f(chi)
gc = grad(chi).doit()
B = k(psi) * sp.Matrix([-gc[1], gc[0], 0])
t = sp.Symbol('t')
u = sp.Matrix([-y, x, -sp.diff(f(t), t).subs(t, chi)])
check("P1 (planar shear, rotation)", sp.simplify(B), u, psi)

# P2 meridional
eta = z - Lam(r)
psi = th - K(eta)
er = sp.Matrix([x / r, y / r, 0])
B = F(psi) * (er + sp.diff(Lam(t), t).subs(t, r) * sp.Matrix([0, 0, 1])) / r
u = sp.Matrix([0, 0, 1]) + sp.diff(K(t), t).subs(t, eta) * sp.Matrix([-y, x, 0])
check("P2 (meridional)", sp.simplify(B.doit()), sp.simplify(u.doit()), psi)
C = sp.simplify(u.dot(B).doit())
print("   C = u.B =", C)
