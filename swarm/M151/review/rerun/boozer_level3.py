"""M151 check (group 4): levels 2 and 3 for a vacuum field written in Boozer coordinates.

Independent of the project's rows: uses only the definitions of F, G, H, W and of the levels
(statements/N_proof_nodes.md Sec. 1 and 3) and the standard vacuum Boozer representation
  B.grad = (F/G0) (d_phi + iota d_theta),  Jacobian G0/B^2,  covariant B = G0 grad(phi)  (I = 0, beta = 0),
so that W = det(grad F, grad G, B) = F * (F_x G_y - F_y G_x) with x = r cos chi, y = r sin chi,
psi = r^2/2 (B0 = 1), chi = theta - N phi, lam = (iota0 - N)/G0.  (iota_2 enters only at orders not used.)
|B| = 1 + r(B1c cos chi + B1s sin chi) + r^2 (B20 + B2c cos 2chi + B2s sin 2chi) + generic cubic part,
all coefficients functions of phi; the cubic part must drop out of the conditions used.
"""
import sympy as sp

x, y, ph, eps = sp.symbols('x y phi eps')
G0, lam, eb = sp.symbols('G0 lam etabar', nonzero=True)
hF, hFF, omF, omG, w0 = sp.symbols('hF hFF omF omG w0')
B1c, B1s, B20, B2c, B2s = [sp.Function(n)(ph) for n in ('B1c', 'B1s', 'B20', 'B2c', 'B2s')]
b3 = [sp.Function('b3%d' % j)(ph) for j in range(4)]


def part(e, m):
    e = sp.expand(e.subs({x: eps * x, y: eps * y}, simultaneous=True))
    return sp.expand(e.coeff(eps, m))


def trunc(e, n):
    return sp.expand(sum(part(e, k) for k in range(n + 1)))


def L(f):
    """(B.grad f)/F = (1/G0) d_phi f + lam d_chi f,  d_chi = -y d_x + x d_y"""
    return sp.diff(f, ph) / G0 + lam * (-y * sp.diff(f, x) + x * sp.diff(f, y))


def fields(b1):
    b2 = B20 * (x**2 + y**2) + B2c * (x**2 - y**2) + 2 * B2s * x * y
    b3p = b3[0] * x**3 + b3[1] * x**2 * y + b3[2] * x * y**2 + b3[3] * y**3
    B = 1 + b1 + b2 + b3p
    N = 3
    F = trunc(B**2, N)
    G = trunc(F * L(F), N)
    H = trunc(F * L(G), N)
    W = trunc(F * (sp.diff(F, x) * sp.diff(G, y) - sp.diff(F, y) * sp.diff(G, x)), N - 1)
    f, g = F - 1, G
    # Taylor forms at (1,0): h_G = 0, h_GG = omF, h_FG = hF*omG (closedness identity of (F2)); log w = omF f + omG g + ...
    h2 = hF * part(f, 2) + sp.Rational(1, 2) * hFF * part(f, 1)**2 + hF * omG * part(f, 1) * part(g, 1) \
        + sp.Rational(1, 2) * omF * part(g, 1)**2
    h1 = hF * part(f, 1)
    w1 = w0 * (omF * part(f, 1) + omG * part(g, 1))
    return F, G, H, W, h1, h2, w1


def coeffs(e, mons):
    P = sp.Poly(e, x, y)
    return [sp.simplify(P.coeff_monomial(m)) for m in mons]


print("== level 2, general first order (B1c, B1s functions of phi) ==")
F, G, H, W, h1, h2, w1 = fields(B1c * x + B1s * y)
W0 = part(W, 0)
print("W_0 =", sp.factor(W0))
for name, c in zip(("x", "y"), coeffs(part(H, 1) - h1, [x, y])):
    print("(H-h)_1 [%s]:" % name, sp.collect(sp.expand(c * G0**2), [B1c, B1s]))
print("check: no cubic coefficient enters level 2:", not any(W0.has(b) for b in b3) and not part(H, 1).has(*b3))

print("\n== level 3 with first-order QS, B1 = etabar*x (B1c = etabar, B1s = 0) ==")
F, G, H, W, h1, h2, w1 = fields(eb * x)
W0 = sp.simplify(part(W, 0))
print("W_0 =", W0, "  (so w0 = W_0)")
print("(H-h)_1 =", sp.factor(part(H, 1) - h1), " -> hF = -lam^2")
sub = {w0: W0, hF: -lam**2}
E_w = [sp.expand(c.subs(sub)) for c in coeffs(part(W, 1) - w1, [x, y])]
E_h = [sp.expand(c.subs(sub)) for c in coeffs(part(H, 2) - h2, [x**2, x * y, y**2])]
print("cubic coefficients absent:", not any(e.has(*b3) for e in E_w + E_h))
names = ["(W-w)_1[x]", "(W-w)_1[y]", "(H-h)_2[x^2]", "(H-h)_2[xy]", "(H-h)_2[y^2]"]
for n_, e in zip(names, E_w + E_h):
    print(n_, "=", sp.collect(e, [B20, B2c, B2s], sp.factor))

# Solve: (W-w)_1[x] is algebraic in B20 + 3 B2c ...
print("\n== solving ==")
d = sp.Derivative
sol_x = sp.solve(E_w[0], B2c)
print("B2c from (W-w)_1[x]:", sol_x)

print("\n== reduce: solve (W-w)_1 for B20 and B2s, substitute into (H-h)_2 ==")
s20 = sp.solve(E_w[0], B20)[0]
s2s = sp.solve(E_w[1].subs(B20, s20).doit(), B2s)
print("(W-w)_1[x] solved for B20:", s20)
print("(W-w)_1[y] after that, solutions for B2s:", s2s)
# B2s appears with B2s' inside B20 -> (W-w)_1[y] becomes an ODE in B2s; keep it as relation R2
R1 = sp.expand(E_w[0])
R2 = sp.expand(E_w[1])
sub20 = {B20: s20}
def red(e):
    e = e.subs(sub20).doit()
    return sp.expand(e)
Exy, Ey2, Ex2 = red(E_h[1]), red(E_h[2]), red(E_h[0])
R2r = red(R2)
# R2r is an ODE: express B2s'' from it and reduce
dd = sp.Derivative(B2s, (ph, 2))
d3 = sp.Derivative(B2s, (ph, 3))
sol2 = sp.solve(R2r, dd)
print("R2 (after B20) solved for B2s'':", sol2)
rule = {dd: sol2[0]}
rule3 = {d3: sp.diff(sol2[0], ph)}
def red2(e):
    e = sp.expand(e.subs(rule3).doit())
    e = sp.expand(e.subs(rule).doit())
    return sp.simplify(e)
print("(H-h)_2[xy] mod (W-w)_1:", red2(Exy))
print("(H-h)_2[y^2] mod (W-w)_1:", red2(Ey2))
print("(H-h)_2[x^2] mod (W-w)_1:", sp.collect(red2(Ex2), [B2c, B2s], sp.factor))

print("\n== homogeneous modes of the level-3 system (deviations u,v,w from the constant solution) ==")
mu = sp.Symbol('mu')  # trial exponent: deviation ~ exp(mu*G0*lam*phi)
u0, v0, w0_ = sp.symbols('u0 v0 w0_')
tr = {B20: u0 * sp.exp(mu * G0 * lam * ph), B2c: v0 * sp.exp(mu * G0 * lam * ph), B2s: w0_ * sp.exp(mu * G0 * lam * ph)}
rows = []
for e in E_w + E_h:
    hom = e - e.subs({B20: 0, B2c: 0, B2s: 0}).doit()
    hom = sp.simplify(hom.subs(tr).doit() / sp.exp(mu * G0 * lam * ph))
    hom = sp.expand(hom)
    rows.append([hom.coeff(s) for s in (u0, v0, w0_)])
M = sp.Matrix(rows)
# rank drops iff all 3x3 minors vanish
import itertools
print("mode matrix rows (u0, v0, w0) per equation:")
sp.pprint(M)
minors = [sp.expand(M.extract(list(r), [0, 1, 2]).det()) for r in itertools.combinations(range(5), 3)]
minors = [m for m in minors if m != 0]
g = minors[0]
for m in minors[1:]:
    g = sp.gcd(g, m)
print("gcd of the nonzero 3x3 minors, as a polynomial in mu:", sp.factor(g))
print("so deviations ~ exp(mu*(iota0-N)*phi) with mu among the roots above")
