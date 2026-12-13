"""M183 brief, first test (exact, sympy): the sign step in the reflection lemma.

Lemma (brief writer's, see first_test.md section 3). Let sigma(x,y,z) = (x,-y,z) and suppose
sigma_* B = -B (the field-reversing reflection used by X141 and X72 section 5 to close all lines).
Then sigma_* curl B = +curl B. Hence if curl B = lam B with B(lam) = 0, then lam o sigma = -lam.
If moreover every field line is mapped to itself by sigma (true for the identity-return mechanism),
lam is constant on each line and takes opposite values at the two points x, sigma(x) of that line,
so lam = 0: a force-free field closed by this mechanism is a vacuum field.

The script checks the parity bookkeeping for a general smooth field with the required parities
(components written with arbitrary functions of x, y^2, z), and checks that the X141-type potential
chi = phi + eps*h(R,z)*sin(n*phi) has sigma_* grad chi = -grad chi.
"""
import sys

import sympy as sp

x, y, z, eps = sp.symbols("x y z epsilon", real=True)
f1, f2, f3, h = sp.Function("f1"), sp.Function("f2"), sp.Function("f3"), sp.Function("h")


def push(V):
    """(sigma_* V)(p) = D sigma . V(sigma^{-1} p), sigma = diag(1,-1,1), an involution."""
    Vs = [c.subs(y, -y) for c in V]
    return [Vs[0], -Vs[1], Vs[2]]


def curl(V):
    return [sp.diff(V[2], y) - sp.diff(V[1], z),
            sp.diff(V[0], z) - sp.diff(V[2], x),
            sp.diff(V[1], x) - sp.diff(V[0], y)]


def is_zero(expr_list):
    return all(sp.simplify(sp.expand(e)) == 0 for e in expr_list)


ok = True

# 1. General field with sigma_* B = -B: B_x odd in y, B_y even in y, B_z odd in y.
B = [y * f1(x, y**2, z), f2(x, y**2, z), y * f3(x, y**2, z)]
c1 = is_zero([a + b for a, b in zip(push(B), B)])
J = curl(B)
c2 = is_zero([a - b for a, b in zip(push(J), J)])
print("general field: sigma_* B = -B            :", c1)
print("general field: sigma_* curl B = +curl B  :", c2)
ok &= c1 and c2

# 2. X141-type potential chi = phi + eps*h(R,z)*sin(n phi), n = 2 and n = 3.
R = sp.sqrt(x**2 + y**2)
grad_phi = [-y / R**2, x / R**2, sp.Integer(0)]      # grad of the multivalued azimuth phi
for n in (2, 3, 4):
    s_n = sp.im(sp.expand((x + sp.I * y) ** n)) / R**n   # sin(n phi), written without atan2
    g = eps * h(R, z) * s_n                            # single-valued part of chi
    odd = sp.simplify(g.subs(y, -y) + g) == 0          # phi is odd in y, so chi o sigma = -chi
    gB = [grad_phi[i] + sp.diff(g, v) for i, v in enumerate((x, y, z))]
    vec = is_zero([a + b for a, b in zip(push(gB), gB)])
    print(f"X141-type potential, n={n}: single-valued part odd = {odd}, "
          f"sigma_* grad chi = -grad chi : {vec}")
    ok &= odd and vec

# 3. Consequence for lam: sigma_*(lam B) = (lam o sigma^{-1}) sigma_* B = -(lam o sigma) B must equal
#    sigma_* curl B = curl B = lam B, so lam o sigma = -lam. Checked symbolically on a sample lam.
lam = sp.Function("lam")(x, y, z)
lhs = [-(lam.subs(y, -y)) * b for b in B]          # sigma_*(lam B), using sigma_* B = -B
rhs = [lam * b for b in B]                          # curl B = lam B
diff_ = [sp.factor(a - b) for a, b in zip(lhs, rhs)]
print("sigma_*(lam B) - lam B =", diff_[1], "(zero iff lam(x,-y,z) = -lam(x,y,z))")

if not ok:
    print("CHECK FAILED")
    sys.exit(1)
print("ALL CHECKS PASSED")
