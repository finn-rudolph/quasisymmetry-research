"""Symbolic checks (sympy, exact) for rounds/R13/FORCE_BALANCE.md.

Run: swarm/sw run ORCH rounds/R13/force_balance_checks.py   (about a minute)

(1) Identities (I) for all vector fields u, B (J = curl B, S = sym grad u):
      [u,B] = grad(u.B) + J x u - 2 S B,      u.grad|B|^2 = 2 B.S.B + 2 B.[u,B].
(2) Lemma 1 (B.grad C = J.grad psi under weak QS) on C4's strong-QS family P1', where both sides are non-zero.
(3) Sato, Sci. Rep. 12, 11322 (2022): B = grad(z - eps sin eta) x grad(log r), eta = m phi + z/r,
    u = r (m e_z - e_phi), Psi = ((r - r0)^2 + E (z - eps sin eta)^2)/2 (cylindrical coordinates).
(4) Anisotropic pressure P_perp = P0 - B^2/2, P_par = P0 + B^2/2: div Pi = (curl B) x B for every B = curl A.
"""
import sympy as sp


def out(*a):
    print(*a, flush=True)


x, y, z = sp.symbols('x y z', real=True)
X = (x, y, z)


def grad(f): return sp.Matrix([sp.diff(f, v) for v in X])
def div(V): return sum(sp.diff(V[i], X[i]) for i in range(3))
def curl(V): return sp.Matrix([sp.diff(V[2], y) - sp.diff(V[1], z), sp.diff(V[0], z) - sp.diff(V[2], x),
                               sp.diff(V[1], x) - sp.diff(V[0], y)])
def adv(U, V): return sp.Matrix([sum(U[j] * sp.diff(V[i], X[j]) for j in range(3)) for i in range(3)])
def lie(U, V): return adv(U, V) - adv(V, U)
def strain(U): return sp.Matrix(3, 3, lambda i, j: (sp.diff(U[i], X[j]) + sp.diff(U[j], X[i])) / 2)
def zero(M): return all(sp.expand(e) == 0 for e in M)


# (1) generic identities
u = sp.Matrix([sp.Function(f'u{i}')(x, y, z) for i in range(3)])
B = sp.Matrix([sp.Function(f'B{i}')(x, y, z) for i in range(3)])
S = strain(u)
out("(1) [u,B] = grad(u.B) + J x u - 2 S B :", zero(lie(u, B) - (grad(u.dot(B)) + curl(B).cross(u) - 2 * S * B)))
out("    u.grad|B|^2 = 2 B.S.B + 2 B.[u,B]  :",
    zero([u.dot(grad(B.dot(B))) - 2 * (B.T * S * B)[0] - 2 * B.dot(lie(u, B))]))

# (2) P1' of C4
k, f, Gam = sp.Function('k'), sp.Function('f'), sp.Function('Gam')
psi = z - f(x - Gam(y))
B = (k(psi) * sp.Matrix([sp.diff(Gam(y), y), 1, 0])).doit()
u = sp.Matrix([1, 0, sp.diff(f(x - Gam(y)), x)]).doit()
C = u.dot(B)
# here B x u = -k(psi) grad psi = grad(psit), psit = -K(psi), K' = k: the label of (W) is psit
out("(2) P1': B x u + k(psi) grad psi = 0 :", zero(sp.simplify(B.cross(u) + k(psi) * grad(psi))))
out("    B.grad C - J.grad psit = 0 (grad psit = -k grad psi) :",
    sp.simplify(B.dot(grad(C)) + k(psi) * curl(B).dot(grad(psi))) == 0)
out("    B.grad C =", sp.simplify(B.dot(grad(C))))

# (3) Sato's example in cylindrical coordinates (r, phi, z), orthonormal frame (e_r, e_phi, e_z)
r, ph = sp.symbols('r phi', positive=True)
eps, m, r0, E = sp.symbols('epsilon m r0 E', positive=True)
Y = (r, ph, z)


def cgrad(F): return sp.Matrix([sp.diff(F, r), sp.diff(F, ph) / r, sp.diff(F, z)])
def cdiv(V): return sp.diff(r * V[0], r) / r + sp.diff(V[1], ph) / r + sp.diff(V[2], z)
def ccurl(V): return sp.Matrix([sp.diff(V[2], ph) / r - sp.diff(V[1], z), sp.diff(V[0], z) - sp.diff(V[2], r),
                                (sp.diff(r * V[1], r) - sp.diff(V[0], ph)) / r])


eta = m * ph + z / r
w = z - eps * sp.sin(eta)
B = cgrad(w).cross(cgrad(sp.log(r)))
u = sp.Matrix([0, -r, m * r])
Psi = ((r - r0)**2 + E * w**2) / 2
B2 = sp.simplify(B.dot(B))
out("(3) Sato: B =", sp.simplify(B).T)
out("    |B|^2 =", sp.factor(B2))
out("    div B =", sp.simplify(cdiv(B)), "; div u =", sp.simplify(cdiv(u)))
out("    B x u - m grad r =", sp.simplify(B.cross(u) - m * cgrad(r)).T)
out("    u.grad|B|^2 =", sp.simplify(u.dot(cgrad(B2))))
out("    B.grad Psi =", sp.simplify(B.dot(cgrad(Psi))), "; B.grad r =", sp.simplify(B.dot(cgrad(r))))
out("    u.grad Psi =", sp.factor(sp.simplify(u.dot(cgrad(Psi)))))
F = ccurl(B).cross(B)
cF = ccurl(F)
pt = {r: sp.Rational(3, 2), ph: sp.Rational(1, 3), z: sp.Rational(1, 5), eps: sp.Rational(1, 10), m: 2}
out("    curl(J x B) at (r,phi,z) = (3/2,1/3,1/5), eps = 1/10, m = 2:", [sp.N(c.subs(pt), 6) for c in cF])

# (4) anisotropic identity for B = curl A
A = sp.Matrix([sp.Function(f'A{i}')(x, y, z) for i in range(3)])
B = curl(A)
P0 = sp.Symbol('P0')
Bsq = B.dot(B)
Pi = sp.Matrix(3, 3, lambda i, j: (P0 - Bsq / 2) * (1 if i == j else 0) + B[i] * B[j])  # (P_par - P_perp) b b = B B
divPi = sp.Matrix([sum(sp.diff(Pi[i, j], X[j]) for j in range(3)) for i in range(3)])
out("(4) div Pi = J x B for B = curl A, P_par - P_perp = B^2:", zero(divPi - curl(B).cross(B)))
