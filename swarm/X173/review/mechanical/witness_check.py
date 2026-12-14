"""Referee check of the three X173 witnesses, exact symbolic arithmetic (sympy).

Each block re-derives, from the unfolded Lean definitions in swarm/X173/review/back_translation.md, the clauses
that the corresponding `*_witness : Prop` asserts. Nothing from the lane's code is imported.

Run: SW_CORES=4-7 swarm/sw run X173 swarm/X173/review/mechanical/witness_check.py
Exit 0 if every clause holds, 1 otherwise.
"""
import sys

import sympy as sp

ok = True


def check(name, cond):
    global ok
    good = bool(cond)
    ok = ok and good
    print(f"  {'ok  ' if good else 'FAIL'} {name}")


def zero(expr):
    return sp.simplify(expr) == 0


def zero_vec(v):
    return all(zero(c) for c in v)


def cross(a, b):
    # Mathlib crossProduct, LinearAlgebra/CrossProduct.lean:47
    return sp.Matrix([a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]])


def norm(v):
    return sp.sqrt(sum(c**2 for c in v))


# ---------------------------------------------------------------------------------------------------------------
print("ClosedFrenetCircle_witness")
s, v = sp.symbols("s v", real=True)
gam = sp.Matrix([2 * sp.cos(s / 2), 2 * sp.sin(s / 2), 0])
T = gam.diff(s)
g2 = gam.diff(s, 2)
kappa = sp.simplify(norm(g2))  # Frenet.curvature
N = g2 / kappa  # Frenet.normal
Bn = cross(T, N)  # Frenet.binormal
tau = sp.simplify(N.diff(s).dot(Bn))  # Frenet.torsion
check("unit speed", zero(norm(T) - 1))
check("curvature = 1/2", zero(kappa - sp.Rational(1, 2)))
check("torsion = 0", zero(tau))
for P in (4 * sp.pi, 8 * sp.pi):
    check(f"period {P}", zero_vec(gam.subs(s, s + P) - gam))
check("4 pi = 2 pi / kappa", zero(4 * sp.pi - 2 * sp.pi / kappa))
check("not injective on [0, 8 pi): gamma(0) = gamma(4 pi)", zero_vec(gam.subs(s, 0) - gam.subs(s, 4 * sp.pi)))
# injectivity on [0, 4 pi) is by hand: equal cos and sin of s/2, t/2 in [0, 2 pi) force s = t
check("centre gamma + N / kappa = 0", zero_vec(gam + N / kappa))
check("binormal = (0, 0, 1)", zero_vec(Bn - sp.Matrix([0, 0, 1])))
check("gamma in plane z = 0 and |gamma| = 2", zero(gam[2]) and zero(norm(gam) - 2))
eta = sp.Matrix([2 * sp.cos(v), -2 * sp.sin(v), 0])
K = lambda x: sp.Matrix([x[1], -x[0], 0])
check("eta has period 2 pi", zero_vec(eta.subs(v, v + 2 * sp.pi) - eta))
check("eta' = K(eta)", zero_vec(eta.diff(v) - K(eta)))
check("|eta'| = 2 (so c = r = 2, eta' never 0)", zero(norm(eta.diff(v)) - 2))
check("eta on the same circle", zero(eta[2]) and zero(norm(eta) - 2))
x0, x1 = sp.symbols("x0 x1", real=True)
X = sp.Matrix([x0, x1, 0])
e = sp.Matrix([0, 0, 1])
check("K x = (-e) x x on the plane", zero_vec(K(X) - cross(-e, X)))
check("K x != (+e) x x on the circle", not zero_vec((K(X) - cross(e, X)).subs({x0: 2, x1: 0})))

# ---------------------------------------------------------------------------------------------------------------
print("MagneticTimeAnalytic_witness")
x, y, z, t, u, p0 = sp.symbols("x y z t u p0", real=True)
f, g = sp.Function("f"), sp.Function("g")
co = (x, y, z)
B = sp.Matrix([f(y), 0, g(y)])
p = p0 - (f(y) ** 2 + g(y) ** 2) / 2
pd = lambda F, j, i: F[i].diff(co[j])  # partialDeriv F x j i = d_j F_i
curl = sp.Matrix([pd(B, 1, 2) - pd(B, 2, 1), pd(B, 2, 0) - pd(B, 0, 2), pd(B, 0, 1) - pd(B, 1, 0)])
div = sum(pd(B, i, i) for i in range(3))
grad_p = sp.Matrix([p.diff(c) for c in co])
check("div B = 0", zero(div))
check("curl B = (g', 0, -f')", zero_vec(curl - sp.Matrix([g(y).diff(y), 0, -f(y).diff(y)])))
check("(curl B) x B = grad p", zero_vec(cross(curl, B) - grad_p))
Phi = lambda tt, q: sp.Matrix([q[0] + tt * f(q[1]), q[1], q[2] + tt * g(q[1])])
q = sp.Matrix(co)
check("Phi_0 = id", zero_vec(Phi(0, q) - q))
check("d/dt Phi_t = B(Phi_t)", zero_vec(Phi(t, q).diff(t) - B.subs(y, Phi(t, q)[1])))
check("Phi_{t+u} = Phi_t o Phi_u", zero_vec(Phi(t + u, q) - Phi(t, Phi(u, q))))
J = Phi(t, q).jacobian(q)
check("D Phi_t (0,1,0) = (t f', 1, t g')",
      zero_vec(J * sp.Matrix([0, 1, 0]) - sp.Matrix([t * f(y).diff(y), 1, t * g(y).diff(y)])))
for name, (ff, gg) in {"(y, 1)": (y, sp.Integer(1)), "(cos y, sin y)": (sp.cos(y), sp.sin(y))}.items():
    pp = sp.simplify(p.subs({f(y): ff, g(y): gg}).doit())
    JJ = sp.simplify((J * sp.Matrix([0, 1, 0])).subs({f(y): ff, g(y): gg}).doit())
    print(f"       profile {name}: p = {pp}, first variation = {list(JJ)}")
    check(f"profile {name}: first variation depends on t", any(c.diff(t) != 0 for c in JJ))
check("profile (cos y, sin y): pressure constant",
      zero(sp.simplify(p.subs({f(y): sp.cos(y), g(y): sp.sin(y)}).doit()).diff(y)))
check("profile (y, 1): pressure not constant", not zero(p.subs({f(y): y, g(y): 1}).doit().diff(y)))

# ---------------------------------------------------------------------------------------------------------------
print("PeriodicMomentRigidity_witness")
E = sp.symbols("E", positive=True)
gc, lam, C, q0, q1, q2, q3, h = sp.symbols("g lam C p0 p1 p2 p3 h", real=True)
W = 4 * E
w, xx, yy, m = W + 0 * s, 0 * s, 0 * s, h + 0 * s
alpha = W * (q1 + 2 * q2 * h + q3 * (h**2 + W**-2))
beta = W * (q0 + 2 * q1 * h + q2 * (h**2 + W**-2))


def moments(w, xx, yy, m):
    r = xx**2 + yy**2
    S = xx * sp.diff(yy, s) - yy * sp.diff(xx, s) + (E + r) * yy
    G = gc + w**2 / 16 - (sp.diff(xx, s) - 2 * yy**2) ** 2 - (sp.diff(yy, s) + 2 * xx * yy) ** 2 - lam * S
    Tm = G / w - C * yy - m * sp.diff(S, s)
    return r, S, G, Tm


r, S, G, Tm = moments(w, xx, yy, m)
check("w > 0", sp.simplify(w).is_positive)
check("w' = 2 w x", zero(sp.diff(w, s) - 2 * w * xx))
check("m' = 2 y / w", zero(sp.diff(m, s) - 2 * yy / w))
check("x^2 + y^2 = E - w/4", zero(r - (E - w / 4)))
check("S'' = w (p1 + 2 p2 m + p3 (m^2 + w^-2)) - alpha",
      zero(sp.diff(S, s, 2) - (w * (q1 + 2 * q2 * m + q3 * (m**2 + w**-2)) - alpha)))
check("T' = w (p0 + 2 p1 m + p2 (m^2 + w^-2)) - beta",
      zero(sp.diff(Tm, s) - (w * (q0 + 2 * q1 * m + q2 * (m**2 + w**-2)) - beta)))
num = {E: sp.Rational(1, 4), h: 1, q0: -6, q1: 4, q2: -3, q3: 3}
check("example E=1/4, h=1, p=(-6,4,-3,3): (alpha, beta) = (4, -4)",
      (alpha.subs(num), beta.subs(num)) == (4, -4))

# Referee's own sensitivity check: without periodic m the conclusion fails (back_translation.md, 3.4).
y0 = sp.symbols("y0", positive=True)
w2 = 4 * (E - y0**2) + 0 * s
m2 = 2 * y0 * s / w2
r2, S2, G2, T2 = moments(w2, 0 * s, y0 + 0 * s, m2)
check("drifting m: w' = 2wx, m' = 2y/w, energy, S'' = 0, T' = 0 with y = y0 != 0",
      zero(sp.diff(m2, s) - 2 * y0 / w2) and zero(r2 - (E - w2 / 4)) and zero(sp.diff(S2, s, 2))
      and zero(sp.diff(T2, s)))

# Referee's identity from the blind phase, cf. X156/rigidity (2): r (G - g + lam S) = -S (S - w y / 2)
# under w' = 2 w x and r = E - w/4, for general functions.
X_, Y_ = sp.Function("X")(s), sp.Function("Y")(s)
rr = X_**2 + Y_**2
ww = 4 * (E - rr)
# w' = 2 w x reads X X' + Y Y' = -(E - r) X; eliminate Y' where Y != 0
Yp = (-(E - rr) * X_ - X_ * sp.diff(X_, s)) / Y_
rr_, S_, G_, _ = moments(ww, X_, Y_, 0 * s)
S_ = S_.subs(sp.diff(Y_, s), Yp)
G_ = G_.subs(sp.diff(Y_, s), Yp)
check("identity r (G - g + lam S) = -S (S - w y / 2)",
      zero(sp.together(rr * (G_ - gc + lam * S_) + S_ * (S_ - ww * Y_ / 2))))

print("ALL OK" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
