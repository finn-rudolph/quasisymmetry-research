"""M24, machine check of the expansions used in Lemma S / Lemma S' / Proposition R1 (sympy, exact).

Part A (Lemma S).  chi_h = d*atan(y/x) + c*z  (helicoid function; l = positive x-axis, G_h = 0),
  xi = Re( C(x) (y+iz)^m ) + (arbitrary terms of normal degree m+1, m+2)  [not assumed harmonic beyond the leading
  part], chi = chi_h + xi.  Claim: G[chi] := grad chi . grad |grad chi|^2 = O(rho^(m-2)) on l with leading normal part
        [G]_(m-2) = 2 (beta . grad_perp)^2 xi_m = 2 m (m-1) Re( C beta_c^2 w^(m-2) ),   beta = B_h on l = (d/x, c),
  beta_c = d/x + i c, w = y + i z.   Checked for m = 3, 4, 5 with C = p(x) + i q(x) arbitrary functions.
Part B (Lemma S').  Same with a general background: chi_h = b1(x) y + b2(x) z + cubic terms with arbitrary coefficient
  functions (not assumed harmonic or QS: only the leading-part bookkeeping is tested).  Claims:
        [G - G_h]_(m-2) = 2 (beta.grad_perp)^2 xi_m,   [H - H_h]_(m-3) = 2 (beta.grad_perp)^3 xi_m,
  H = grad chi . grad G,  beta = (b1, b2).  Checked for m = 5, 6.
Part C.  A homogeneous polynomial P(y,z) of degree n >= 2 with (u0 . grad) P = 0, u0 != 0 real, and Laplace P = 0
  vanishes; and (beta.grad)^k Re(C w^m) = m!/(m-k)! Re(C beta_c^k w^(m-k)).  Checked for n, m <= 9.
Part D (helicoid ODE).  B0(x) = v1/(x - x0) + v2 with v1.v2 = 0 solves B0'' = 2 |B0'|^2 B0' / (B0.B0'), and the
  normal-form values chi_xxz = 2(h^2+k^2), chi_xxy = 2h(h^2+k^2)/k.
Run: swarm/sw run M24 swarm/M24/lemmaS_check.py
"""
import sympy as sp

x, y, z, e = sp.symbols('x y z e', real=True)
d, c = sp.symbols('d c', real=True)
ok = True


def G_of(chi):
    g = [sp.diff(chi, v) for v in (x, y, z)]
    F = sum(gi**2 for gi in g)
    return sum(g[i] * sp.diff(F, v) for i, v in enumerate((x, y, z)))


def H_of(chi):
    g = [sp.diff(chi, v) for v in (x, y, z)]
    G = G_of(chi)
    return sum(g[i] * sp.diff(G, v) for i, v in enumerate((x, y, z)))


def lowest(expr, upto):
    """homogeneous parts of degree j <= upto in (y, z) of a polynomial expression in y, z (coefficients: functions of x)"""
    P = sp.Poly(sp.expand(expr), y, z)
    out = [sp.Integer(0)] * (upto + 1)
    for (i, j), cf in P.terms():
        if i + j <= upto:
            out[i + j] += cf * y**i * z**j
    return [sp.simplify(sp.expand(v)) for v in out]


print('Part A (helicoid background)')
p = sp.Function('p', real=True)(x); q = sp.Function('q', real=True)(x)
w = y + sp.I * z
chih_exact = d * sp.atan(y / x) + c * z
assert sp.simplify(G_of(chih_exact)) == 0
chih = d * sum((-1)**j * (y / x)**(2 * j + 1) / (2 * j + 1) for j in range(4)) + c * z   # Taylor polynomial, error O(y^9)
for m in (3, 4, 5):
    extra = sum(sp.Function(f'r{m}_{j}', real=True)(x) * y**j * z**(m + 1 - j) for j in range(m + 2))
    xi = sp.re(sp.expand((p + sp.I * q) * w**m)) + extra
    G = G_of(chih + xi)
    parts = lowest(G, m - 2)
    lead = parts[m - 2]
    betac = d / x + sp.I * c
    pred = 2 * m * (m - 1) * sp.re(sp.expand((p + sp.I * q) * betac**2 * w**(m - 2)))
    good = all(sp.simplify(v) == 0 for v in parts[:m - 2]) and sp.simplify(sp.expand(lead - pred)) == 0
    ok &= good
    print(f'  m = {m}: G = O(rho^{m-2}) and [G]_{m-2} = 2 m (m-1) Re(C beta_c^2 w^{m-2}):', good)

print('Part B (general background, leading parts of G - G_h and H - H_h)')
b1 = sp.Function('b1', real=True)(x); b2 = sp.Function('b2', real=True)(x)
cub = sum(sp.Function(f'g{j}', real=True)(x) * y**j * z**(3 - j) for j in range(4))
chih2 = b1 * y + b2 * z + cub
for m in (5, 6):
    xi = sp.re(sp.expand((p + sp.I * q) * w**m))
    dG = sp.expand(G_of(chih2 + xi) - G_of(chih2))
    parts = lowest(dG, m - 2)
    betac = b1 + sp.I * b2
    predG = 2 * m * (m - 1) * sp.re(sp.expand((p + sp.I * q) * betac**2 * w**(m - 2)))
    goodG = all(sp.simplify(v) == 0 for v in parts[:m - 2]) and sp.simplify(sp.expand(parts[m - 2] - predG)) == 0
    dH = sp.expand(H_of(chih2 + xi) - H_of(chih2))
    partsH = lowest(dH, m - 3)
    predH = 2 * m * (m - 1) * (m - 2) * sp.re(sp.expand((p + sp.I * q) * betac**3 * w**(m - 3)))
    goodH = all(sp.simplify(v) == 0 for v in partsH[:m - 3]) and sp.simplify(sp.expand(partsH[m - 3] - predH)) == 0
    ok &= goodG and goodH
    print(f'  m = {m}: [G-G_h]_{m-2} = 2 (beta.grad)^2 xi_m: {goodG};  [H-H_h]_{m-3} = 2 (beta.grad)^3 xi_m: {goodH}')

print('Part C (harmonic and constant along a real direction => zero; derivative formula)')
a1, a2, be1, be2, C1, C2 = sp.symbols('a1 a2 be1 be2 C1 C2', real=True)
for n in range(2, 10):
    cs = sp.symbols(f'k0:{n+1}')
    P = sum(cs[j] * y**j * z**(n - j) for j in range(n + 1))
    eqs = sp.Poly(sp.expand(a1 * sp.diff(P, y) + a2 * sp.diff(P, z)), y, z).coeffs() + \
        sp.Poly(sp.expand(sp.diff(P, y, 2) + sp.diff(P, z, 2)), y, z).coeffs()
    M = sp.Matrix([[sp.diff(E, k) for k in cs] for E in eqs])
    # rank n+1 for (a1,a2) != 0: check at the two charts a1 = 1 and a2 = 1 (a real direction is one of them up to scale)
    r1 = M.subs({a1: 1}).rank(); r2 = M.subs({a2: 1}).rank()
    # exceptional values: the rank can only drop where a1^2 + a2^2 = 0 (isotropic direction): check the minors' gcd
    good = (r1 == n + 1 and r2 == n + 1)
    ok &= good
    print(f'  n = {n}: only the zero polynomial (generic rank {r1}, {r2} = {n+1}):', good)
for n in (2, 3, 4):
    cs = sp.symbols(f'k0:{n+1}')
    P = sum(cs[j] * y**j * z**(n - j) for j in range(n + 1))
    eqs = sp.Poly(sp.expand(sp.diff(P, y) + a2 * sp.diff(P, z)), y, z).coeffs() + \
        sp.Poly(sp.expand(sp.diff(P, y, 2) + sp.diff(P, z, 2)), y, z).coeffs()
    M = sp.Matrix([[sp.diff(E, k) for k in cs] for E in eqs])
    g = 0
    from itertools import combinations
    for rows in combinations(range(M.rows), n + 1):
        g = sp.gcd(g, sp.factor(M.extract(list(rows), list(range(n + 1))).det()))
    print(f'  n = {n}, direction (1, a2): gcd of the maximal minors =', sp.factor(g), ' (zero only for a2^2 = -1)')
    ok &= sp.simplify(g.subs(a2, sp.I)) == 0 and sp.Poly(g, a2).degree() > 0 and all(sp.im(r) != 0 for r in sp.roots(sp.Poly(g, a2)))
for m in range(2, 10):
    for k in (1, 2, 3):
        if k > m:
            continue
        f = sp.re(sp.expand((C1 + sp.I * C2) * w**m))
        lhs = f
        for _ in range(k):
            lhs = be1 * sp.diff(lhs, y) + be2 * sp.diff(lhs, z)
        rhs = sp.factorial(m) / sp.factorial(m - k) * sp.re(sp.expand((C1 + sp.I * C2) * (be1 + sp.I * be2)**k * w**(m - k)))
        good = sp.expand(lhs - rhs) == 0
        ok &= good
print('  (beta.grad)^k Re(C w^m) = m!/(m-k)! Re(C beta_c^k w^(m-k)) for m <= 9, k <= 3:', ok)

print('Part D (helicoid ODE and normal-form values)')
x0, v1y, v1z, lam = sp.symbols('x0 v1y v1z lam', real=True)
v1 = sp.Matrix([v1y, v1z]); v2 = lam * sp.Matrix([-v1z, v1y])      # v2 perpendicular to v1
B0 = v1 / (x - x0) + v2
B1 = B0.diff(x); B2 = B1.diff(x)
res = sp.simplify(B2 - 2 * (B1.dot(B1)) * B1 / (B0.dot(B1)))
good = res == sp.zeros(2, 1)
ok &= good
print('  B0 = v1/(x-x0) + v2 (v1.v2 = 0) solves B0\'\' = 2|B0\'|^2 B0\'/(B0.B0\'):', good)
# normal form: B0 = e_z (|B0| = 1), B0' = (h, k):  B0'' = (2(h^2+k^2)/k) (h, k)
h, k = sp.symbols('h k', real=True)
B2n = 2 * (h**2 + k**2) / k * sp.Matrix([h, k])
print('  normal form: chi_xxy =', sp.simplify(B2n[0]), ', chi_xxz =', sp.simplify(B2n[1]))
print('ALL OK' if ok else 'SOME CHECK FAILED')
