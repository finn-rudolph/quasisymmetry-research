"""M26 check c02: the axis lemmas (Lemma A, B, N, K of the document) on explicit fields (sympy, exact).

(1) Lemma B and the formula for W of Lemma N on an axisymmetric field B = grad Psi x grad phi + I0 grad phi with an
    ARBITRARY polynomial flux function Psi(R,z) (no force balance needed in Lemma B) and u = c d/dphi:
        grad G = (h sqrt(F0))^(-1) Q J grad F,   W = det(grad F, grad G, B) = (1/h) (J q).Q(J q),
    where grad psi = u x B (the document's convention; X27 uses B x u, which flips the sign of Q), Q = transverse
    Hessian of psi, J w = t x w, t = B/|B|, q = grad F, u = h B on the axis.
(2) Lemma A: grad F = 2 F0 kappa on the axis, for a vacuum field.
(3) Lemma K: for an axisymmetric vacuum field the normalised witness is the rotation field R e_phi / I0, it equals
    grad F x grad G / W, and psi (grad psi = u x B) satisfies Delta^* psi = 0.
"""
import sys
import sympy as sp

x, y, z = X = sp.symbols('x y z', real=True)
ok_all = True


def report(name, exprs):
    global ok_all
    good = all(sp.simplify(e) == 0 for e in exprs)
    ok_all &= good
    print(('PASS' if good else 'FAIL'), name)


def grad(f):
    return sp.Matrix([sp.diff(f, v) for v in X])


def curl(v):
    return sp.Matrix([sp.diff(v[2], y) - sp.diff(v[1], z), sp.diff(v[0], z) - sp.diff(v[2], x),
                      sp.diff(v[1], x) - sp.diff(v[0], y)])


def div(v):
    return sum(sp.diff(v[i], X[i]) for i in range(3))


def dd(v, f):
    return sum(v[i] * sp.diff(f, X[i]) for i in range(3))


def br(u, B):
    return sp.Matrix([dd(u, B[i]) - dd(B, u[i]) for i in range(3)])


R2 = x**2 + y**2
gphi = sp.Matrix([-y, x, 0]) / R2          # grad phi


def field(PsiRz, I0):
    """B = grad Psi x grad phi + I0 grad phi with Psi a polynomial in (R^2, z)."""
    Psi = PsiRz
    return grad(Psi).cross(gphi) + I0 * gphi, Psi


# ---------- (1) Lemma B, Lemma N on a non-vacuum axisymmetric field with a nondegenerate axis at R = 1, z = 0
e1, e2, e3, I0, c = sp.symbols('e1 e2 e3 I0 c', positive=True)
Psi = (R2 - 1)**2 * e1 + e2 * z**2 + e3 * R2 * z**2 + sp.Rational(1, 3) * (R2 - 1)**3 + (R2 - 1) * z**2
B, _ = field(Psi, I0)
u = c * sp.Matrix([-y, x, 0])
F = sp.simplify(B.dot(B))
G = sp.simplify(dd(B, F))
report('(1) setting: div B = 0, [u,B] = 0, u(F) = 0', [div(B), *br(u, B), dd(u, F)])
psi = c * Psi
report('(1) u x B = grad psi with psi = c Psi', list(u.cross(B) - grad(psi)))
P0 = {x: 1, y: 0, z: 0}
B0 = B.subs(P0)
F0 = F.subs(P0)
t = B0 / sp.sqrt(F0)
h = sp.simplify((u.subs(P0)).dot(B0) / F0)
report('(1) u = h B at the axis point, u x B = 0 there', list(u.subs(P0) - h * B0))
q = grad(F).subs(P0)
gG = grad(G).subs(P0)
Hpsi = sp.hessian(psi, X).subs(P0)
Jm = sp.Matrix(3, 3, lambda i, j: (t.cross(sp.eye(3)[:, j]))[i])      # J w = t x w
# Q acts on the normal plane; Hess(psi) t = 0 on the axis, so the full Hessian can be used on normal vectors
report('(1) Hess(psi) t = 0 on the axis', list(Hpsi * t))
report('(1) Lemma B: grad G = (h sqrt F0)^(-1) Q J grad F', list(gG - Hpsi * Jm * q / (h * sp.sqrt(F0))))
W0 = sp.Matrix.hstack(q, gG, B0).det()
Jq = Jm * q
report('(1) Lemma N: W = (1/h) (Jq).Q(Jq)', [W0 - (Jq.T * Hpsi * Jq)[0] / h])
print('    Q on the normal plane (e_R, e_z):', sp.simplify(Hpsi[0, 0]), sp.simplify(Hpsi[2, 2]), ' W =', sp.factor(W0))

# ---------- (2), (3): vacuum, axisymmetric: Psi with Delta^* Psi = 0
Rs, zs = sp.symbols('R z', positive=True)
PsiV_Rz = Rs**4 - 4 * Rs**2 * zs**2 + 3 * Rs**2 * zs + 2 * Rs**2      # Delta^* = 0 termwise
dstar = sp.diff(PsiV_Rz, Rs, 2) - sp.diff(PsiV_Rz, Rs) / Rs + sp.diff(PsiV_Rz, zs, 2)
report('(3) Delta^* Psi = 0 for the test Psi', [dstar])
PsiV = PsiV_Rz.subs({Rs**4: R2**2, Rs**2: R2, zs: z})
PsiV = (R2**2 - 4 * R2 * z**2 + 3 * R2 * z + 2 * R2)
Bv = grad(PsiV).cross(gphi) + I0 * gphi
report('(3) vacuum: curl B = 0, div B = 0', [*curl(Bv), div(Bv)])
uv = sp.Matrix([-y, x, 0]) / I0
Fv = sp.simplify(Bv.dot(Bv))
Gv = sp.simplify(dd(Bv, Fv))
report('(3) witness system E for u = R e_phi / I0', [div(uv), *br(uv, Bv), uv.dot(Bv) - 1])
n = grad(Fv).cross(grad(Gv))
Wv = sp.simplify(n.dot(Bv))
report('(3) uniqueness: grad F x grad G = W u', list(sp.simplify(n - Wv * uv)))
print('    W not identically zero:', sp.simplify(Wv.subs({x: 1, y: 0, z: sp.Rational(1, 3)})) != 0)
report('(3) u x B = grad(Psi)/I0   (psi = Psi/I0, so Delta^* psi = 0)', list(sp.simplify(uv.cross(Bv) - grad(PsiV) / I0)))
# (2) Lemma A on the purely toroidal vacuum field (closed field lines = circles, u = hB with h = R^2/I0 constant on each)
Bt = I0 * gphi
Ft = sp.simplify(Bt.dot(Bt))
kappa = -sp.Matrix([x, y, 0]) / R2            # curvature vector of the circle through (x,y,z)
report('(2) Lemma A: grad F = 2 F kappa on every circular field line of I0 grad phi', list(sp.simplify(grad(Ft) - 2 * Ft * kappa)))

print('ALL OK' if ok_all else 'SOME CHECK FAILED')
sys.exit(0 if ok_all else 1)
