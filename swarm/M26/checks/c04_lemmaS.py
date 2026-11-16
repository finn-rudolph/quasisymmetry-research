"""M26 check c04: the dG = 0 branch (Lemmas H, S, ODE, the helicoid functions; M24 Sec. 3 in the document's form).

(1) Lemma S, leading part: chi_h ANY function (normal series with arbitrary coefficient functions, not even harmonic),
    xi = Re(C(x) w^m) + (generic higher terms), w = y + i z.  With G(chi) = grad chi . grad |grad chi|^2:
        G(chi_h + xi) - G(chi_h) = O(rho^(m-2)),  leading part 2 (beta.grad_perp)^2 xi_m = 2 m (m-1) Re(C beta_c^2 w^(m-2)),
    beta = normal part of grad chi_h on l, beta_c = beta_y + i beta_z.   m = 3, 4, 5.
(2) Lemma H: Lap(lambda^n) = n (n-1) |grad lambda|^2 lambda^(n-2) for a linear form lambda (so a harmonic homogeneous
    polynomial of degree n >= 2 that is constant along a real direction vanishes).
(3) Helicoid functions: harmonic, odd, G = 0, restriction of the gradient to l equals v1/(x - x0) + v2.
(4) Lemma ODE: B0 = v1/(x-x0) + v2, v1.v2 = 0, solves B0'' = 2 |B0'|^2 B0' / (B0.B0'); initial-value fit; normal form.
"""
import sys
import sympy as sp
from nser import NS, x, homog, grad, dot, lap

yy, zz = sp.symbols('y z', real=True)
ok_all = True


def report(name, good):
    global ok_all
    ok_all &= bool(good)
    print(('PASS' if good else 'FAIL'), name)


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


def Gof(chi):
    B = grad(chi)
    F = dot(B, B)
    return dot(B, grad(F))


def Re(e):
    """real part of a polynomial expression in real quantities and the imaginary unit"""
    e = sp.expand(e)
    return sp.expand((e + e.subs(sp.I, -sp.I)) / 2)


def ns_from_expr(e, N):
    p = sp.Poly(sp.expand(e), yy, zz)
    return NS({(i, j): c for (i, j), c in p.terms()}, N)


# ---------- (1)
for m in (3, 4, 5):
    N = m + 2
    chih = NS({}, N)
    for d in range(0, m + 1):                       # generic chi_h through normal degree m (higher terms do not matter)
        chih = chih + homog(d, 'h', N)
    Cr, Ci = sp.Function('Cr')(x), sp.Function('Ci')(x)
    xim = Re((Cr + sp.I * Ci) * (yy + sp.I * zz)**m)
    xi = ns_from_expr(xim, N) + homog(m + 1, 'xi', N) + homog(m + 2, 'xi', N)
    dG = Gof(chih + xi) - Gof(chih)
    by = chih.dy().part(0)
    bz = chih.dz().part(0)
    lead = 2 * (by**2 * sp.diff(xim, yy, 2) + 2 * by * bz * sp.diff(xim, yy, zz) + bz**2 * sp.diff(xim, zz, 2))
    lead_c = 2 * m * (m - 1) * Re((Cr + sp.I * Ci) * (by + sp.I * bz)**2 * (yy + sp.I * zz)**(m - 2))
    low = all(zero(dG.part(d)) for d in range(0, m - 2))
    report('m=%d: G(chi_h+xi) - G(chi_h) = O(rho^(m-2))' % m, low)
    report('m=%d: its leading part is 2 (beta.grad_perp)^2 xi_m' % m, zero(dG.part(m - 2) - lead))
    report('m=%d: 2 (beta.grad_perp)^2 xi_m = 2 m (m-1) Re(C beta_c^2 w^(m-2))' % m, zero(sp.expand(lead - lead_c)))
    # the leading part is harmonic in (y,z)
    report('m=%d: the leading part is a harmonic polynomial of degree m-2 in (y,z)' % m,
           zero(sp.diff(lead, yy, 2) + sp.diff(lead, zz, 2)))

# ---------- (2)
l1, l2 = sp.symbols('l1 l2', real=True)
lam = l1 * yy + l2 * zz
for n in (2, 3, 4, 5, 6):
    e = sp.diff(lam**n, yy, 2) + sp.diff(lam**n, zz, 2) - n * (n - 1) * (l1**2 + l2**2) * lam**(n - 2)
    report('Lemma H: Lap(lambda^%d) = %d (l1^2+l2^2) lambda^%d' % (n, n * (n - 1), n - 2), zero(e))

# ---------- (3) helicoid functions (x0 = 0 by translation); e1 = (cos th, sin th), e2 = J e1 = (-sin th, cos th)
X, th, d, c = sp.symbols('X theta d c', real=True)
e1 = sp.Matrix([sp.cos(th), sp.sin(th)])
e2 = sp.Matrix([-sp.sin(th), sp.cos(th)])
tt = e1[0] * yy + e1[1] * zz
chihel = d * sp.atan(tt / X) + c * (e2[0] * yy + e2[1] * zz)
V = (X, yy, zz)
gB = sp.Matrix([sp.diff(chihel, v) for v in V])
Fh = sp.simplify(gB.dot(gB))
Gh = sp.simplify(sum(gB[i] * sp.diff(Fh, V[i]) for i in range(3)))
report('helicoid: harmonic', zero(sum(sp.diff(chihel, v, 2) for v in V)))
report('helicoid: G = grad chi . grad |grad chi|^2 = 0', zero(Gh))
report('helicoid: odd under (y,z) -> -(y,z)', zero(chihel.subs({yy: -yy, zz: -zz}, simultaneous=True) + chihel))
onl = gB.subs({yy: 0, zz: 0})
report('helicoid: grad chi on l = d e1 / X + c e2   (v1 = d e1, v2 = c e2, v1.v2 = 0)',
       zero(onl[0]) and zero(onl[1] - d * e1[0] / X - c * e2[0]) and zero(onl[2] - d * e1[1] / X - c * e2[1]))
report('helicoid: |B|^2 = d^2/R^2 + c^2 with R^2 = X^2 + (e1.(y,z))^2', zero(Fh - d**2 / (X**2 + tt**2) - c**2))

# ---------- (4) Lemma ODE
v1 = d * e1
v2 = c * e2
B0 = v1 / X + v2
B0p = B0.diff(X)
B0pp = B0p.diff(X)
rhs = 2 * B0p.dot(B0p) * B0p / B0.dot(B0p)
report('Lemma ODE (=>): B0 = v1/X + v2 solves B0\'\' = 2|B0\'|^2 B0\'/(B0.B0\')', all(zero(e) for e in (B0pp - rhs)))
p1, p2, q1, q2 = sp.symbols('p1 p2 q1 q2', real=True)       # initial values b0 = (p1,p2), b1 = (q1,q2) at x1
b0 = sp.Matrix([p1, p2])
b1 = sp.Matrix([q1, q2])
X1 = -b0.dot(b1) / b1.dot(b1)
w1 = -b1 * X1**2
w2 = b0 + b1 * X1
report('Lemma ODE (<=): X1 = -b0.b1/|b1|^2, v1 = -b1 X1^2, v2 = b0 + b1 X1 fit the initial values, v1.v2 = 0',
       all(zero(e) for e in (w1 / X1 + w2 - b0)) and all(zero(e) for e in (-w1 / X1**2 - b1)) and zero(w1.dot(w2)))
h, k = sp.symbols('h k', real=True)
nf = 2 * (h**2 + k**2) * sp.Matrix([h, k]) / k           # B0 = (0,1), B0' = (h,k): B0'' = (chi_xxy, chi_xxz)
report('Lemma ODE in the normal form: chi_xxy = 2h(h^2+k^2)/k, chi_xxz = 2(h^2+k^2)',
       zero(nf[0] - 2 * h * (h**2 + k**2) / k) and zero(nf[1] - 2 * (h**2 + k**2)))

print('ALL OK' if ok_all else 'SOME CHECK FAILED')
sys.exit(0 if ok_all else 1)
