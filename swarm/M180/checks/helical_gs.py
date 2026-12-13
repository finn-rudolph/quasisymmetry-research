"""M180 check (exact): the helical Grad-Shafranov form used in smooth.md, Proposition X2.

Cylindrical components, fields depending on (r, u), u = m theta + k z. V = (0, k r, -m), K = m^2 + k^2 r^2,
W = V/K, B = grad(psi) x W + g W with arbitrary functions psi(r,u), g(r,u). The script checks identically:

  (1) div B = 0 and B.grad(psi) = 0, g = B.V, and F := m B_theta/r + k B_z = psi_r / r;
  (2) j := (curl B).V = -L psi - 2 m k g / K with L psi = (K/r) d_r(r psi_r / K) + (K/r^2) psi_uu;
  (3) (curl B) x B = (j grad(psi) - g grad(g))/K + tau V, tau = (psi_r g_u - psi_u g_r)/(r K).

So (curl B) x B = grad p forces grad g || grad psi (V-component, since V.grad p = 0) and then
  (1/r) d_r(r psi_r/K) + psi_uu/r^2 = -p'(psi) - g g'(psi)/K - 2 m k g/K^2.
Exit 0 iff all hold.
"""
import sys
import sympy as sp

r = sp.symbols("r", positive=True)
u = sp.symbols("u", real=True)
m, k = sp.symbols("m k", real=True)
psi = sp.Function("psi")(r, u)
g = sp.Function("g")(r, u)
K = m**2 + k**2 * r**2
V = sp.Matrix([0, k * r, -m])
W = V / K


def grad(f):
    return sp.Matrix([sp.diff(f, r), m * sp.diff(f, u) / r, k * sp.diff(f, u)])


def curl(A):
    return sp.Matrix([
        m * sp.diff(A[2], u) / r - k * sp.diff(A[1], u),
        k * sp.diff(A[0], u) - sp.diff(A[2], r),
        sp.diff(r * A[1], r) / r - m * sp.diff(A[0], u) / r,
    ])


def div(A):
    return sp.diff(r * A[0], r) / r + m * sp.diff(A[1], u) / r + k * sp.diff(A[2], u)


def z(e):
    return sp.simplify(sp.together(sp.expand(e))) == 0


B = grad(psi).cross(W) + g * W
J = curl(B)
ok = True
t1 = z(div(B)) and z(B.dot(grad(psi))) and z(B.dot(V) - g) and z(m * B[1] / r + k * B[2] - sp.diff(psi, r) / r)
print("(1) div B = 0, B.grad psi = 0, B.V = g, F = psi_r/r:", t1)
ok &= t1
L = K / r * sp.diff(r * sp.diff(psi, r) / K, r) + K / r**2 * sp.diff(psi, u, 2)
j = J.dot(V)
t2 = z(j + L + 2 * m * k * g / K)
print("(2) (curl B).V = -L psi - 2 m k g/K:", t2)
ok &= t2
tau = (sp.diff(psi, r) * sp.diff(g, u) - sp.diff(psi, u) * sp.diff(g, r)) / (r * K)
Q = J.cross(B) - (j * grad(psi) - g * grad(g)) / K - tau * V
t3 = all(z(q) for q in Q)
print("(3) (curl B) x B = (j grad psi - g grad g)/K + tau V:", t3)
if not t3:
    QV = sp.simplify((J.cross(B) - (j * grad(psi) - g * grad(g)) / K).dot(V) / K)
    print("    V-component / K of the remainder:", QV, "| tau =", tau)
ok &= t3
print("RESULT:", "helical Grad-Shafranov form confirmed" if ok else "MISMATCH")
sys.exit(0 if ok else 1)
