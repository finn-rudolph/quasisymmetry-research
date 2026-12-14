"""Exact sympy check of the pointwise formulas behind the three X172 witnesses.

Referee's own check ("internally checked" in the sense of rules/COMMON.md). It tests the pointwise identities of
IsEquilibrium, IsRegularLabel.tangent, IsRegularAngularAction and HasAngularIdentities for the stated data. It does
not test the chart, compactness or topological clauses.
Run: SW_CORES=8-11 swarm/sw run X172 swarm/X172/review/witness_check.py
"""
import sys
import sympy as sp

x0, x1, x2, v, t = sp.symbols("x0 x1 x2 v t", real=True)
X = sp.Matrix([x0, x1, x2])
q = x0**2 + x1**2
s = (q - 1) ** 2 + q * x2**2

resonant = sp.Matrix([-x1 / q, x0 / q, 0])
varying = sp.Matrix([-2 * x0 * x2 - x1 / q, -2 * x1 * x2 + x0 / q, 4 * (q - 1) + 2 * x2**2])
poloidal = varying - resonant
north = sp.Matrix([0, 0, 1])
K = north.cross(X)  # cross north


def grad(f):
    return sp.Matrix([sp.diff(f, c) for c in X])


def jac(F):
    return F.jacobian(X)  # J[i, j] = d_j F_i


def curl(F):
    # QS.curl: (d1 F2 - d2 F1, d2 F0 - d0 F2, d0 F1 - d1 F0)
    J = jac(F)
    return sp.Matrix([J[2, 1] - J[1, 2], J[0, 2] - J[2, 0], J[1, 0] - J[0, 1]])


def div(F):
    return sum(sp.diff(F[i], X[i]) for i in range(3))


def zero(e):
    if isinstance(e, sp.MatrixBase):
        return all(sp.simplify(c) == 0 for c in e)
    return sp.simplify(e) == 0


def rot(vv, y):
    # rotateVector north v y
    return sp.cos(vv) * y + sp.sin(vv) * north.cross(y) + (1 - sp.cos(vv)) * y.dot(north) * north


ok = True


def check(name, cond):
    global ok
    print(("ok   " if cond else "FAIL ") + name)
    ok = ok and bool(cond)


def action_checks(tag, B, p, Psi, A, a):
    F = B.dot(B)
    J = curl(B)
    check(f"{tag}: div B = 0", zero(div(B)))
    check(f"{tag}: (curl B) x B = grad p", zero(J.cross(B) - grad(p)))
    check(f"{tag}: B . grad s = 0", zero(B.dot(grad(s))))
    check(f"{tag}: B . K = A", zero(B.dot(K) - A))
    check(f"{tag}: grad Psi = B x K", zero(grad(Psi) - B.cross(K)))
    check(f"{tag}: grad Psi = a grad s", zero(grad(Psi) - a * grad(s)))
    check(f"{tag}: F K = A B + a grad s x B", zero(F * K - A * B - a * grad(s).cross(B)))
    check(f"{tag}: ds(K) = 0, dF(K) = 0", zero(grad(s).dot(K)) and zero(grad(F).dot(K)))
    check(f"{tag}: [K, B] = DB K - DK B = 0", zero(jac(B) * K - jac(K) * B))
    check(f"{tag}: div K = 0", zero(div(K)))
    Y = rot(v, X)
    sub = {x0: Y[0], x1: Y[1], x2: Y[2]}
    check(f"{tag}: Q_v B(x) = B(Q_v x)", zero(rot(v, B) - B.subs(sub, simultaneous=True)))
    check(f"{tag}: s(Q_v x) = s(x)", zero(s.subs(sub, simultaneous=True) - s))
    lie = jac(B) * K + jac(K).T * B  # the covector L_K B-flat
    lam = J.dot(B) / F
    check(f"{tag}: L_K B-flat = 0 (consistent with lie_eq at h = 0)", zero(lie))
    check(f"{tag}: K . grad lambda = 0 (so mean = lambda, h = r_h = 0)", zero(grad(lam).dot(K)))
    check(f"{tag}: d(B.K) + (B.K/F) dp + lambda dPsi = 0",
          zero(grad(B.dot(K)) + (B.dot(K) / F) * grad(p) + lam * grad(Psi)))
    return F, J, lam


p0 = sp.Symbol("p0", real=True)
tt = sp.Symbol("tt", positive=True)

# AngularDefect_witness, first field: Psi = 0, A = 1, a = 0, p = p0
action_checks("resonant", resonant, p0 + 0 * x0, sp.Integer(0) * x0, 1, 0)
check("resonant: curl = 0", zero(curl(resonant)))

# AngularDefect_witness, second field: Psi = -s, A = 1, a = -1, p = p0 - 10 s
F2, J2, lam2 = action_checks("varying", varying, p0 - 10 * s, -s, 1, -1)
check("varying: curl B = -10 K", zero(J2 + 10 * K))
check("varying: lambda = -10/F", zero(lam2 + 10 / F2))
on_axis = {x0: sp.cos(t), x1: sp.sin(t), x2: 0}
tangent = sp.Matrix([-sp.sin(t), sp.cos(t), 0])
check("varying on Gamma equals d/dt (cos t, sin t, 0)", zero(varying.subs(on_axis) - tangent))
check("resonant on Gamma equals d/dt (cos t, sin t, 0)", zero(resonant.subs(on_axis) - tangent))
for sign in (1, -1):
    pt = {x0: sp.sqrt(1 + sign * sp.sqrt(tt)), x1: 0, x2: 0}
    check(f"varying: at z=0, q=1{'+' if sign > 0 else '-'}sqrt(t): s = t and F = 16 t + 1/q",
          zero(s.subs(pt) - tt) and zero(F2.subs(pt) - 16 * tt - 1 / (1 + sign * sp.sqrt(tt))))

# RegularAngularAction_witness: poloidal field, Psi = -s, A = 0, a = -1, p = p0 - 10 s
F3, J3, lam3 = action_checks("poloidal", poloidal, p0 - 10 * s, -s, 0, -1)
check("poloidal: q |B|^2 = |grad s|^2", zero(F3 * q - grad(s).dot(grad(s))))
check("poloidal: F = 16 t at z=0, q=1+sqrt(t)",
      zero(F3.subs({x0: sp.sqrt(1 + sp.sqrt(tt)), x1: 0, x2: 0}) - 16 * tt))
pt1 = {x0: 1, x1: 0, x2: sp.sqrt(tt)}
check("poloidal: s = t and F = 4 t + 4 t^2 at q=1, z=sqrt(t)",
      zero(s.subs(pt1) - tt) and zero(F3.subs(pt1) - 4 * tt - 4 * tt**2))
check("16 t = 4 t + 4 t^2 only at t = 3 for t > 0 (outside I)", sp.solve(sp.Eq(16 * tt, 4 * tt + 4 * tt**2), tt) == [3])

c = 4 * (q - 1) + 2 * x2**2
check("grad s = (c x0, c x1, 2 q z), c = 4(q-1) + 2 z^2", zero(grad(s) - sp.Matrix([c * x0, c * x1, 2 * q * x2])))

# result.md's example for the covector mean: at (1,0,0), w = e_y, resonant field
Yb = rot(v, sp.Matrix([1, 0, 0]))
Bv = resonant.subs({x0: Yb[0], x1: Yb[1], x2: Yb[2]}, simultaneous=True)
ey = sp.Matrix([0, 1, 0])
check("pullback integrand B(Phi_v x) . DPhi_v e_y = 1 at (1,0,0)", zero(Bv.dot(rot(v, ey)) - 1))
check("untransformed B(Phi_v x) . e_y = cos v at (1,0,0)", zero(Bv.dot(ey) - sp.cos(v)))

print("ALL OK" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
