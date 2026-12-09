"""Exact (sympy) check of the three witness fields of lean/statements/N.md.

Run: swarm/sw run M168 swarm/M168/check_witnesses.py
Conventions: [V, W] = DW.V - DV.W; beta_p(v, w) = <D_v(B x u)(p), w>; the curve is the unit circle
gamma(t) = (cos t, sin t, 0), the neighbourhood is N = {x^2 + y^2 > 0}.
"""
import sys
import sympy as sp

x, y, z, t, a, b = sp.symbols("x y z t a b", real=True)
X = sp.Matrix([x, y, z])
s = x**2 + y**2
K = sp.Matrix([-y, x, 0])


def jac(V):
    return V.jacobian(X)


def div(V):
    return sp.simplify(jac(V).trace())


def curl(V):
    J = jac(V)
    return sp.simplify(sp.Matrix([J[2, 1] - J[1, 2], J[0, 2] - J[2, 0], J[1, 0] - J[0, 1]]))


def bracket(V, W):
    return sp.simplify(jac(W) * V - jac(V) * W)


def on_curve(e):
    return sp.simplify(e.subs({x: sp.cos(t), y: sp.sin(t), z: 0}))


gamma = sp.Matrix([sp.cos(t), sp.sin(t), 0])
dgamma = gamma.diff(t)
ok = True


def check(name, cond):
    global ok
    print(("ok   " if cond else "FAIL ") + name)
    ok = ok and bool(cond)


def zero(V):
    return sp.simplify(V) == sp.zeros(*V.shape)


def common(tag, B, u):
    """The conditions shared by all three witnesses."""
    check(f"{tag}: div B = 0", div(B) == 0)
    check(f"{tag}: div u = 0", div(u) == 0)
    check(f"{tag}: u.B = 1", sp.simplify(u.dot(B) - 1) == 0)
    Bc, uc = on_curve(B), on_curve(u)
    check(f"{tag}: B = gamma' on the curve (nonzero, tangent)", zero(Bc - dgamma))
    check(f"{tag}: u = B on the curve (parallel)", zero(uc - Bc))


def beta_on_normal(B, u):
    """beta at gamma(t) on the normal vector a (cos t, sin t, 0) + b (0, 0, 1)."""
    J = on_curve(jac(B.cross(u)))
    v = a * sp.Matrix([sp.cos(t), sp.sin(t), 0]) + b * sp.Matrix([0, 0, 1])
    return sp.simplify((J * v).dot(v)), J


# 1. N_witness_pair: B = K/s, u = K
B1, u1 = K / s, K
common("pair", B1, u1)
check("pair: curl B = 0", zero(curl(B1)))
check("pair: [u, B] = 0", zero(bracket(u1, B1)))
q1, _ = beta_on_normal(B1, u1)
check("pair: beta = 0 on the normal planes (not elliptic)", q1 == 0)
check("pair: B x u = 0", zero(B1.cross(u1)))

# 2. N_witness_elliptic: u = K, B = (-y - x z, x - y z, s (s - 1))/s  (drops curl B = 0)
B2 = sp.Matrix([(-y - x * z) / s, (x - y * z) / s, s - 1])
u2 = K
common("elliptic", B2, u2)
check("elliptic: [u, B] = 0", zero(bracket(u2, B2)))
c2 = curl(B2)
print("     elliptic: curl B =", list(c2), "; at (0, 1, 0):", list(c2.subs({x: 0, y: 1, z: 0})))
check("elliptic: curl B != 0 at (0, 1, 0)", not zero(c2.subs({x: 0, y: 1, z: 0})))
print("     elliptic: B x u =", list(sp.simplify(B2.cross(u2))))
psi = sp.Rational(1, 4) * (s - 1) ** 2 + sp.Rational(1, 2) * z**2
check("elliptic: B x u = -grad psi, psi = (s - 1)^2/4 + z^2/2",
      zero(B2.cross(u2) + sp.Matrix([psi.diff(v) for v in (x, y, z)])))
check("elliptic: curl B = (2 + 1/s) (y, -x, 0)", zero(c2 - (2 + 1 / s) * sp.Matrix([y, -x, 0])))
q2, J2 = beta_on_normal(B2, u2)
print("     elliptic: beta(v, v) at gamma(t), v = a (cos t, sin t, 0) + b e_z:", q2)
check("elliptic: beta(v, v) = -2 a^2 - b^2 at every point of the curve", sp.simplify(q2 + 2 * a**2 + b**2) == 0)

# 3. N_witness_elliptic_vacuum: B = K/s, u = K + w, w = (x z, y z, 1 - s - z^2)  (drops [u, B] = 0)
w = sp.Matrix([x * z, y * z, 1 - s - z**2])
B3, u3 = K / s, K + w
common("vacuum", B3, u3)
check("vacuum: curl B = 0", zero(curl(B3)))
br = bracket(u3, B3)
print("     vacuum: [u, B] =", list(br), "; at (1, 0, 1):", list(br.subs({x: 1, y: 0, z: 1})))
check("vacuum: [u, B] != 0 at (1, 0, 1)", not zero(br.subs({x: 1, y: 0, z: 1})))
check("vacuum: [u, B] = (2 y z/s, -2 x z/s, 0)", zero(br - sp.Matrix([2 * y * z / s, -2 * x * z / s, 0])))
print("     vacuum: B x u =", list(sp.simplify(B3.cross(u3))))
q3, J3 = beta_on_normal(B3, u3)
print("     vacuum: beta(v, v) at gamma(t), v = a (cos t, sin t, 0) + b e_z:", q3)
check("vacuum: beta(v, v) = -2 a^2 - b^2 at every point of the curve", sp.simplify(q3 + 2 * a**2 + b**2) == 0)
print("     vacuum: Jacobian of B x u at (1, 0, 0):", J3.subs(t, 0).tolist())

print("ALL OK" if ok else "FAILED")
sys.exit(0 if ok else 1)
