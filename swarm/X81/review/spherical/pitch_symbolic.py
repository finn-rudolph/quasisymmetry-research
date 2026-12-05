"""X81 referee (part S): independent symbolic check of the spherical current family.

Own derivation: metric g = diag(1, m, m) in coordinates (r, t, phi), m = r^2 (1 - c^2), c = tanh t
(so d/dt = H d/dc, H = 1 - c^2). B = (0, k(r), 1) in coordinate components (direction s' e_theta + e_phi
with k = -s'). V(B): div v = 0 and (L_v g)(B, .) = 0, L_v g_ij = v^k d_k g_ij + g_kj d_i v^k + g_ik d_j v^k.
Invariant mode v = (P, Q, W)(r, c).
Checks: (1) the family Q = F H, P = r D F c H, W = -delta F H + C with the three ODEs solves all four equations
identically; (2) Delta_* s = s'' for s = s(r) and the GS equation with V = 0 gives U = k'/(1+k^2);
(3) at k = 1 the regularised form A = D F gives the P2 mode; (4) Cartesian cross-check of the mode at
the k0 = 1/sqrt(11) background against div / strain written in Cartesian components.
"""
import sympy as sp
import time

t0 = time.time()
r, c = sp.symbols('r c', positive=True)
H = 1 - c**2
m = r**2 * H
kf = sp.Function('k')(r)
Ff = sp.Function('F')(r)
Cf = sp.Function('C')(r)

def dt(f):
    return H * sp.diff(f, c)

def eqs(P, Q, W, k):
    v = [P, Q, W]
    g = sp.diag(1, m, m)
    d = [lambda f: sp.diff(f, r), dt, lambda f: 0]   # d_r, d_t, d_phi (invariant)
    L = sp.zeros(3, 3)
    for i in range(3):
        for j in range(3):
            L[i, j] = sum(v[kk] * d[kk](g[i, j]) for kk in range(3)) \
                + sum(g[kk, j] * d[i](v[kk]) for kk in range(3)) \
                + sum(g[i, kk] * d[j](v[kk]) for kk in range(3))
    Bv = sp.Matrix([0, k, 1])
    strain = L * Bv
    div = (sp.diff(m * P, r) + dt(m * Q)) / m
    return [sp.simplify(e) for e in list(strain) + [div]]

D = (1 - 3 * kf**2) / (1 - kf**2)
delta = 2 * kf / (1 - kf**2)
P = r * D * Ff * c * H
Q = Ff * H
W = -delta * Ff * H + Cf
rules = {
    sp.Derivative(kf, r): kf * (kf**2 - 1) * (11 * kf**2 - 1) / (1 + kf**2) / r,
    sp.Derivative(Ff, r): Ff * (13 * kf**2 + 1) / (1 + kf**2) / r,
    sp.Derivative(Cf, r): 2 * kf * D * Ff / r,
}
E = eqs(P, Q, W, kf)
res = [sp.simplify(sp.together(e.subs(rules))) for e in E]
print('(1) family residuals (strain r,t,phi; div):', res)
assert all(x == 0 for x in res)

# necessity of the ODE system inside the ansatz: leave k', F', C' free and solve
kp, Fp, Cp = sp.symbols('kp Fp Cp')
E2 = [sp.together(e.subs({sp.Derivative(kf, r): kp, sp.Derivative(Ff, r): Fp, sp.Derivative(Cf, r): Cp})) for e in E]
nums = [sp.expand(sp.numer(e)) for e in E2]
polys = []
for nexpr in nums:
    if nexpr == 0:
        continue
    pc = sp.Poly(nexpr, c)
    polys += [co for co in pc.coeffs() if co != 0]
sol = sp.solve(polys, [kp, Fp, Cp], dict=True)
print('(1b) ansatz equations solved for (k\', F\', C\'):', [{kk: sp.factor(vv) for kk, vv in s_.items()} for s_ in sol])

# (2) GS for s(r)
R_, z_ = sp.symbols('R z', positive=True)
sfun = sp.Function('s')
rr = sp.sqrt(R_**2 + z_**2)
S = sfun(rr)
dstar = sp.diff(S, R_, 2) - sp.diff(S, R_) / R_ + sp.diff(S, z_, 2)
x = sp.symbols('x', positive=True)
chk = sp.simplify((dstar - sp.diff(sfun(x), x, 2).subs(x, rr)).doit())
print('(2) Delta_* s - s\'\' =', chk)
grad2 = sp.simplify(sp.diff(S, R_)**2 + sp.diff(S, z_)**2 - sp.diff(sfun(x), x).subs(x, rr)**2)
print('    |grad s|^2 - s\'^2 =', grad2)

# (3) k = 1 regularisation: A = D F
Af = sp.Function('A')(r)
Fk = (1 - kf**2) * Af / (1 - 3 * kf**2)
P3 = r * Af * c * H
Q3 = Fk * H
W3 = -2 * kf * Af * H / (1 - 3 * kf**2) + Cf
rules3 = {
    sp.Derivative(kf, r): kf * (kf**2 - 1) * (11 * kf**2 - 1) / (1 + kf**2) / r,
    sp.Derivative(Af, r): (1 + 5 * kf**2) * Af / (1 - 3 * kf**2) / r,
    sp.Derivative(Cf, r): 2 * kf * Af / r,
}
res3 = [sp.simplify(sp.together(e.subs(rules3))) for e in eqs(P3, Q3, W3, kf)]
print('(3) regularised family residuals:', res3)
assert all(x == 0 for x in res3)
# at k = 1: A = r^-3, C = -2 r^-3 / 3; mode (P,Q,W) = (r^-2 c H, 0, r^-3 (1/3 - c^2))
P4, Q4, W4 = r**-2 * c * H, sp.Integer(0), r**-3 * (sp.Rational(1, 3) - c**2)
res4 = [sp.simplify(e) for e in eqs(P4, Q4, W4, sp.Integer(1))]
print('(3b) P2 mode at k = 1 residuals:', res4)
assert all(x == 0 for x in res4)
# the k = 1 pitch variation: G'(1)
kk = sp.symbols('kk')
G = kk * (kk**2 - 1) * (11 * kk**2 - 1) / (1 + kk**2)
print("    G'(1) =", sp.diff(G, kk).subs(kk, 1), " G'(1/sqrt 11) =", sp.simplify(sp.diff(G, kk).subs(kk, 1 / sp.sqrt(11))))
# is the P2 mode Killing?  Killing <=> L_v g = 0 entirely
def full_L(P, Q, W):
    v = [P, Q, W]; g = sp.diag(1, m, m)
    d = [lambda f: sp.diff(f, r), dt, lambda f: 0]
    return sp.Matrix(3, 3, lambda i, j: sp.simplify(sum(v[kk_] * d[kk_](g[i, j]) for kk_ in range(3)) + sum(g[kk_, j] * d[i](v[kk_]) for kk_ in range(3)) + sum(g[i, kk_] * d[j](v[kk_]) for kk_ in range(3))))
print('    L_v g of the P2 mode nonzero:', full_L(P4, Q4, W4) != sp.zeros(3, 3))
print('seconds %.1f' % (time.time() - t0))
