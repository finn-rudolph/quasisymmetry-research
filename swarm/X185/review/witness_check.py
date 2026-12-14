"""Referee check of the witness mathematics for companions 39 and 40 (X185).

Exact symbolic identities (sympy) for the explicit fields named in
QS/Statements/CircleRotation_witness.lean, ZeroHessianRotation_witness.lean and
ZeroHessianRotation_witness_quartic.lean.  It checks the pointwise calculus only:
not the solid torus, the leaf tori or the Boozer charts.

Run: swarm/sw run X185 swarm/X185/review/witness_check.py
Prints one line per identity and a final count; exit status 1 on any failure.
"""
import sys
import sympy as sp

x, y, z, t = sp.symbols("x y z t", real=True)
b = sp.symbols("b", positive=True)
p0, c = sp.symbols("p0 c", real=True)
X = sp.Matrix([x, y, z])
q = x**2 + y**2
s = (q - 1) ** 2 + q * z**2
north = sp.Matrix([0, 0, 1])
K = north.cross(X)  # cross north


def grad(f):
    return sp.Matrix([sp.diff(f, v) for v in (x, y, z)])


def div(F):
    return sum(sp.diff(F[i], v) for i, v in enumerate((x, y, z)))


def curl(F):
    return sp.Matrix([
        sp.diff(F[2], y) - sp.diff(F[1], z),
        sp.diff(F[0], z) - sp.diff(F[2], x),
        sp.diff(F[1], x) - sp.diff(F[0], y),
    ])


def jac(F):
    return F.jacobian([x, y, z])


def bracket(V, W):  # Mathlib's lieBracket V W = DW V - DV W
    return jac(W) * V - jac(V) * W


def zero(e):
    e = sp.Matrix([e]) if not isinstance(e, sp.MatrixBase) else e
    return all(sp.simplify(sp.together(v)) == 0 for v in e)


results = []


def check(name, ok):
    results.append((name, bool(ok)))
    print(("ok   " if ok else "FAIL ") + name, flush=True)


def on_axis(e, speed=1):
    return e.subs({x: sp.cos(speed * t), y: sp.sin(speed * t), z: 0})


def field_checks(tag, B, p, Psi, A, a, F0, A0, Psi0, speed):
    F = B.dot(B)
    check(f"{tag}: div B = 0", zero(div(B)))
    check(f"{tag}: curl B x B = grad p", zero(curl(B).cross(B) - grad(p)))
    check(f"{tag}: B . grad s = 0", zero(B.dot(grad(s))))
    check(f"{tag}: B . K = A", zero(B.dot(K) - A))
    check(f"{tag}: grad Psi = B x K", zero(grad(Psi) - B.cross(K)))
    check(f"{tag}: grad Psi = a grad s", zero(grad(Psi) - a * grad(s)))
    check(f"{tag}: F K = A B + a grad s x B", zero(F * K - A * B - a * grad(s).cross(B)))
    check(f"{tag}: div K = 0", zero(div(K)))
    check(f"{tag}: [K, B] = 0", zero(bracket(K, B)))
    check(f"{tag}: K s = 0 and K F = 0", zero(K.dot(grad(s))) and zero(K.dot(grad(F))))
    # axis: gamma(t) = (cos(speed t), sin(speed t), 0), gamma' = B(gamma)
    gam = sp.Matrix([sp.cos(speed * t), sp.sin(speed * t), 0])
    check(f"{tag}: gamma' = B(gamma)", zero(sp.diff(gam, t) - on_axis(B, speed)))
    check(f"{tag}: F = F0 on the circle", zero(on_axis(F, speed) - F0))
    T = B / sp.sqrt(F)
    kappa = jac(T) * T
    check(f"{tag}: curvature vector = -x on the circle",
          zero(on_axis(kappa, speed) + gam))
    check(f"{tag}: grad F = 2 F0 kappa on the circle",
          zero(on_axis(grad(F), speed) - 2 * F0 * on_axis(kappa, speed)))
    check(f"{tag}: grad p = 0 on the circle", zero(on_axis(grad(p), speed)))
    check(f"{tag}: B . K = A0 on the circle", zero(on_axis(B.dot(K), speed) - A0))
    check(f"{tag}: K = (A0/F0) B on the circle",
          zero(on_axis(K - (A0 / F0) * B, speed)))
    check(f"{tag}: Psi = Psi0, grad Psi = 0 on the circle",
          zero(on_axis(sp.sympify(Psi), speed) - Psi0) and zero(on_axis(grad(Psi), speed)))
    check(f"{tag}: A0 = r sqrt(F0) with r = 1", zero(A0 - sp.sqrt(F0)))
    return on_axis(sp.hessian(Psi, (x, y, z)), speed)


resonant = sp.Matrix([-y / q, x / q, 0])
varying = sp.Matrix([-2 * x * z - y / q, -2 * y * z + x / q, 4 * (q - 1) + 2 * z**2])

# 40, first example and 39, first witness at b = 1
H = field_checks("resonant", resonant, p0 + 0 * x, 0 * x, 1, 0, 1, 1, 0, 1)
check("resonant: Hessian of Psi is zero on the circle", H == sp.zeros(3, 3))
# 40, second example
H = field_checks("varying", varying, p0 - 10 * s, -s, 1, -1, 1, 1, 0, 1)
check("varying: Hessian of Psi has rank 2 on the circle (not a case of 39)",
      sp.simplify(H).rank() == 2)
# 39, first witness: b * resonant, Psi = c, A = b, a = 0, (F0, A0, Psi0) = (b^2, b, c)
H = field_checks("b*resonant", b * resonant, p0 + 0 * x, c + 0 * x, b, 0, b**2, b, c, b)
check("b*resonant: Hessian of Psi is zero on the circle", H == sp.zeros(3, 3))

# rotation field and the sign test of 40
check("cross north = rotationField 0 north", zero(K - north.cross(X - sp.zeros(3, 1))))
check("rotationField 0 (-north) = -K, and |K| = 1 on the circle",
      zero((-north).cross(X) + K) and zero(on_axis(K.dot(K)) - 1))
# Rodrigues rotation about north has velocity cross north
v = sp.symbols("v", real=True)
rot = sp.cos(v) * X + sp.sin(v) * north.cross(X) + (1 - sp.cos(v)) * X.dot(north) * north
check("d/dv rotatePoint 0 north v x = north x rotatePoint 0 north v x",
      zero(sp.diff(rot, v) - north.cross(rot)))

# 39, quartic witness.  v is a generic quadratic in (q - 1, z).  Each identity below is polynomial
# in the 2-jet of v, and at every point the 2-jet of a generic quadratic is arbitrary, so an
# identity that holds for it holds for every smooth axisymmetric v.
eps = sp.symbols("epsilon", real=True)
Q, Z = sp.symbols("Q Z", real=True)
coef = sp.symbols("c0:6", real=True)
mons = [Q**i * Z**j for i in range(3) for j in range(3 - i)]
vpoly = sum(ci * m for ci, m in zip(coef, mons))
vv = vpoly.subs({Q: q - 1, Z: z})
Psi = eps * vv**2
B = (K.cross(grad(Psi)) + K) / q  # rankOneField Psi
p = p0 - sp.Rational(32, 3) * vv**3


def pzero(e):  # polynomial identities: expand instead of simplify
    e = sp.Matrix([e]) if not isinstance(e, sp.MatrixBase) else e
    return all(sp.expand(sp.together(v * q**3)) == 0 for v in e)


check("quartic: rankOneField(-s) = varying", zero((K.cross(grad(-s)) + K) / q - varying))
check("quartic: div B = 0", pzero(div(B)))
check("quartic: B . K = 1", pzero(B.dot(K) - 1))
check("quartic: grad Psi = B x K", pzero(grad(Psi) - B.cross(K)))
check("quartic: grad Psi = 2 eps v grad v", pzero(grad(Psi) - 2 * eps * vv * grad(vv)))
check("quartic: F K = B + grad Psi x B",
      pzero(B.dot(B) * K - B - grad(Psi).cross(B)))
check("quartic: div K = 0 and [K, B] = 0", pzero(div(K)) and pzero(bracket(K, B)))
# force balance residual = -(2 eps v / q) (Delta* Psi - 16 eps q v) grad v, with eps^2 = 1
dstar = 4 * (Q + 1) * sp.diff(eps * vpoly**2, Q, 2) + sp.diff(eps * vpoly**2, Z, 2)
dstar = dstar.subs({Q: q - 1, Z: z})
res = curl(B).cross(B) - grad(p) + (2 * eps * vv / q) * (dstar - 16 * eps * q * vv) * grad(vv)
res = [sp.expand(sp.together(e * q**3)) for e in res]
res = [sp.expand(e.subs(eps**3, eps).subs(eps**2, 1)) for e in res]
check("quartic: force balance <=> 4 q (v^2)_qq + (v^2)_zz = 16 q v (for eps^2 = 1)",
      all(e == 0 for e in res))
# Leading quadratic form v2 of v at the circle, in xi = R - 1 and z.  There 4 q d_qq = d_RR - d_R / R,
# so the terms of order two of the equation are (v2^2)_xixi + (v2^2)_zz = 16 v2.
al, be, ga = sp.symbols("alpha beta gamma", real=True)
xi = sp.symbols("xi", real=True)
v2 = al * xi**2 + be * xi * Z + ga * Z**2
lead = sp.expand(sp.diff(v2**2, xi, 2) + sp.diff(v2**2, Z, 2) - 16 * v2)
sols = sp.solve(sp.Poly(lead, xi, Z).coeffs(), [al, be, ga], dict=True)
nondeg = []
for sol in sols:
    A_, B_, C_ = (sp.simplify(sol.get(k, k)) for k in (al, be, ga))
    if sp.simplify(4 * A_ * C_ - B_**2) != 0:  # drop the forms of rank <= 1
        nondeg.append((A_, B_, C_))
print("     solutions for (alpha, beta, gamma):", sols)
check("quartic: the only nondegenerate leading form is v2 = xi^2 + z^2", nondeg == [(1, 0, 1)])
# The shape this forces: v = (R - 1)^2 + z^2 + O(3), and (q - 1)^2 / 4 = (R - 1)^2 + O(3).
d = sp.symbols("d0:4", real=True)
vs = ((q - 1) ** 2 / 4 + z**2 + d[0] * (q - 1) ** 3 + d[1] * (q - 1) ** 2 * z
      + d[2] * (q - 1) * z**2 + d[3] * z**3)
Psis = eps * vs**2
Bs = (K.cross(grad(Psis)) + K) / q
check("quartic shape: Psi = 0, grad Psi = 0 and Hessian of Psi = 0 on the circle",
      zero(on_axis(Psis)) and zero(on_axis(grad(Psis)))
      and zero(on_axis(sp.hessian(Psis, (x, y, z)))))
check("quartic shape: B = K, |B|^2 = 1 and B . K = 1 on the circle",
      zero(on_axis(Bs - K)) and zero(on_axis(Bs.dot(Bs)) - 1) and zero(on_axis(Bs.dot(K)) - 1))
h, w1, w2, w3 = sp.symbols("h w1 w2 w3", real=True)
line = Psis.subs({x: 1 + h * w1, y: h * w2, z: h * w3}, simultaneous=True)
d4 = sp.diff(line, h, 4).subs(h, 0)
check("quartic shape: D^4 Psi[w,w,w,w] = 24 eps (w_R^2 + w_z^2)^2 at (1, 0, 0)",
      sp.expand(d4 - 24 * eps * (w1**2 + w3**2) ** 2) == 0)

bad = [n for n, ok in results if not ok]
print(f"\n{len(results)} identities, {len(bad)} failures")
sys.exit(1 if bad else 0)
