"""Claim 2 of the X72 Section 6 review: the stretched Solov'ev (integer iota) families.

Sources (formulas taken from the papers, not from X72):
  Landreman, refs/analytic_3d_equilibrium.tex: B l. 118-131, Q, H, psi, p l. 136-151, field-line map l. 236-253,
      energies and psi(u, v) l. 301-312.
  Issan et al., refs/equilibria_without_stellarator_symmetry.tex: F l. 113-116, B l. 119-122, Q l. 125-128,
      psi and p l. 132-135, Omega B = d x/d zeta l. 149-153, map l. 167-176, Jacobian l. 182-185,
      psi(u, v) = (u - u_a)^2 + v^2 l. 194-196.

Exact symbolic computation (sympy). Polynomial identities are checked by reducing numerators modulo
    sin^2 + cos^2 = 1,   u^2 + v^2 = L^2 - L^4 (definition of L),   tau0^2 = 1 - Omega^2,
a Groebner basis (pairwise coprime leading monomials s^2, v^2, tau0^2), so a zero normal form is a proof.
cos(gamma) = Omega and sin(gamma) = tau0 since gamma = arcsin(tau0) lies in (-pi/2, pi/2).
"""
import sys
import sympy as sp

u, c, s, t0, eps, w = sp.symbols('u c s tau0 epsilon w')
v = sp.Symbol('v')
L, Om = sp.symbols('L Omega', positive=True)
a = sp.sqrt(1 + eps)
b = sp.sqrt(1 - eps)
RULES = [(s, 1 - c**2), (v, L**2 - L**4 - u**2), (t0, 1 - Om**2)]
FAIL = []


def nf(expr):
    """Normal form of the numerator of expr modulo the relations."""
    num, _ = sp.fraction(sp.together(sp.expand(expr)))
    num = sp.expand(num)
    for var, rhs in RULES:
        num = sp.expand(sp.Poly(num, var).rem(sp.Poly(var**2 - rhs, var)).as_expr())
    return num


def check(name, expr):
    r = nf(expr)
    ok = (r == 0)
    print(f'[{"OK" if ok else "FAIL"}] {name}' + ('' if ok else f'   residual numerator = {sp.factor(r)}'))
    if not ok:
        FAIL.append(name)


# derivatives: zeta acts on c = cos zeta, s = sin zeta; L = L(u^2 + v^2) with L^4 - L^2 + u^2 + v^2 = 0
L_u = -u / (L * (2 * L**2 - 1))
L_v = -v / (L * (2 * L**2 - 1))


def d_zeta(f):
    return sp.diff(f, c) * (-s) + sp.diff(f, s) * c


def d_u(f):
    return sp.diff(f, u) + sp.diff(f, L) * L_u


def d_v(f):
    return sp.diff(f, v) + sp.diff(f, L) * L_v


def dot(p, q):
    return sum(pi * qi for pi, qi in zip(p, q))


def family(Om_, t0_):
    """Issan et al. map (l. 167-176); Landreman's is the case tau0 = 0, Omega = 1."""
    cg, sg = Om_, t0_
    c2, s2 = c**2 - s**2, 2 * s * c
    cos2g = c2 * cg - s2 * sg
    sin2g = s2 * cg + c2 * sg
    zc = -t0_ / (2 * Om_**2)
    x = a / Om_ * (L * c + (u * c + v * s) / L)
    y = b / Om_ * (L * s + (v * c - u * s) / L)
    z = zc + (v * cos2g - u * sin2g) / Om_**2
    return [x, y, z]


print('=== A. Issan et al. vertically asymmetric family (general tau0, Omega = sqrt(1 - tau0^2)) ===')
X = family(Om, t0)
x, y, z = X
Xz = [d_zeta(f) for f in X]
Xu = [d_u(f) for f in X]
Xv = [d_v(f) for f in X]
Bmap = [Om * f for f in Xz]                      # paper l. 149: Omega dx/dzeta = B
S = x**2 / a**2 + y**2 / b**2
Fcand = (2 * L**2 - 1) / Om                      # found by explore_F.py; positive since 2L^2 - 1 = sqrt(1 - 4q^2) > 0
check('A1 radicand 1-(1-s)^2-4z^2-4 tau0 s z equals F^2 with F = (2L^2-1)/Omega', 1 - (1 - S)**2 - 4 * z**2 - 4 * t0 * S * z - Fcand**2)
# Cartesian B of l. 119-122 evaluated on the map, multiplied by s
check('A2 s*B_x(map) = (2z + tau0 s) x - a F y / b  equals s * Omega x_zeta', S * Bmap[0] - ((2 * z + t0 * S) * x - a * Fcand * y / b))
check('A3 s*B_y(map) = (2z + tau0 s) y + b F x / a  equals s * Omega y_zeta', S * Bmap[1] - ((2 * z + t0 * S) * y + b * Fcand * x / a))
check('A4 B_z(map) = 1 - s - 2 tau0 z  equals Omega z_zeta', Bmap[2] - (1 - S - 2 * t0 * z))
Jac = sp.Matrix([Xu, Xv, Xz]).T.det()
check('A5 Jacobian det d(x,y,z)/d(u,v,zeta) = -ab/Omega^3 (zeta-independent, so div B = 0)', Jac + a * b / Om**3)
B2 = dot(Bmap, Bmap)
Q = Om**2 / 2 * (x**2 + y**2 + 4 * z**2) + 2 * t0 * z
psi_cart = Om**2 / 2 * (Q + B2 / 2 - 1 + t0**2 / (2 * Om**2) + Om**2 * eps**2 / 2)     # l. 132-133
u_a = -Om**2 * eps / 2
psi_lab = (u - u_a)**2 + v**2
check('A6 paper psi (l. 133) on the map = (u - u_a)^2 + v^2, u_a = -Omega^2 eps/2', psi_cart - psi_lab)
# independent force balance in field-line coordinates, p = p_a - 2 psi/Omega^2 (l. 133):
#   X_i . (J x B) = Omega^2 (d_zeta g_{i zeta} - d_i g_{zeta zeta}) must equal d_i p, i = u, v
p = -2 * psi_lab / Om**2
gzz = dot(Xz, Xz)
check('A7 force balance, u component', Om**2 * (d_zeta(dot(Xu, Xz)) - d_u(gzz)) - d_u(p))
check('A8 force balance, v component', Om**2 * (d_zeta(dot(Xv, Xz)) - d_v(gzz)) - d_v(p))

# Fourier coefficients of H = |B|^2 in zeta: c = (w + 1/w)/2, s = (w - 1/w)/(2i), hat H_j = coefficient of w^j
sub = {c: (w + 1 / w) / 2, s: (w - 1 / w) / (2 * sp.I)}


def modes(expr):
    e = sp.expand(sp.expand(expr).subs(sub, simultaneous=True) * w**8)
    P = sp.Poly(e, w)
    return {k - 8: sp.simplify(cf) for (k,), cf in P.terms()}


Hor2 = Bmap[0]**2 + Bmap[1]**2
Bz2 = Bmap[2]**2
mh = modes(Hor2)
mz = modes(Bz2)
print('   modes present in B_x^2 + B_y^2:', sorted(k for k, cf in mh.items() if cf != 0))
print('   modes present in B_z^2        :', sorted(k for k, cf in mz.items() if cf != 0))
if mh.get(4, 0) != 0 or mh.get(-4, 0) != 0:
    FAIL.append('horizontal part has mode 4')
    print('[FAIL] horizontal part contributes to mode 4')
else:
    print('[OK] A9 only B_z^2 contributes to mode +-4 (horizontal B has frequency one, so its square has modes 0, +-2)')
H4 = mz[4]
Hm4 = mz[-4]
print('   hat H_4  =', sp.factor(H4))
print('   hat H_-4 =', sp.factor(Hm4))
# |hat H_4|^2 = hat H_4 * hat H_-4 (H real); compare with ((u^2 + v^2)/Omega^2)^2
check('A10 |hat H_4|^2 = (u^2 + v^2)^2 / Omega^4', H4 * Hm4 - (u**2 + v**2)**2 / Om**4)
# closed form: e^{2 i gamma} (u - i v)^2 / Omega^2 with e^{i gamma} = Omega + i tau0
diffH4 = sp.expand(H4 - (Om + sp.I * t0)**2 * (u - sp.I * v)**2 / Om**2)
check('A11 hat H_4 = e^{2 i gamma} (u - i v)^2 / Omega^2', diffH4)

# nonconstancy on a pressure circle (u - u_a)^2 + v^2 = r^2
r, phi = sp.symbols('r phi', real=True)
mod4 = ((u**2 + v**2) / Om**2).subs({u: u_a + r * sp.cos(phi), v: r * sp.sin(phi)})
dmod = sp.simplify(sp.diff(mod4, phi))
print('   on the circle u = u_a + r cos(phi), v = r sin(phi):  |hat H_4| =', sp.simplify(sp.expand(mod4)))
print('   d|hat H_4|/dphi =', sp.factor(dmod), '  (vanishes identically in phi iff r * eps = 0)')
if sp.simplify(dmod - eps * r * sp.sin(phi)) != 0:
    FAIL.append('angular derivative of |H_4| not eps r sin(phi)')
    print('[FAIL] angular derivative not eps r sin(phi)')
else:
    print('[OK] A12 d|hat H_4|/dphi = eps r sin(phi): nonconstant on every circle with r > 0 when eps != 0')

print()
print("=== B. Landreman's own formulas (refs/analytic_3d_equilibrium.tex), substituted independently ===")
XL = family(sp.Integer(1), sp.Integer(0))
xL, yL, zL = XL
XLz = [d_zeta(f) for f in XL]
SL = xL**2 / a**2 + yL**2 / b**2
FL = 2 * L**2 - 1
check('B1 Landreman radicand 1-(1-s)^2-4z^2 = (2L^2-1)^2', 1 - (1 - SL)**2 - 4 * zL**2 - FL**2)
check('B2 Landreman s*B_x = 2zx - (a/b)F y equals s * x_zeta', SL * XLz[0] - (2 * zL * xL - a / b * FL * yL))
check('B3 Landreman s*B_y = 2zy + (b/a)F x equals s * y_zeta', SL * XLz[1] - (2 * zL * yL + b / a * FL * xL))
check('B4 Landreman B_z = 1 - s equals z_zeta', XLz[2] - (1 - SL))
B2L = dot(XLz, XLz)
psiL = (xL**2 + yL**2 + 4 * zL**2 + B2L - 2 + eps**2) / 4             # l. 145-146
check('B5 Landreman psi (l. 146) = (u + eps/2)^2 + v^2 (l. 309)', psiL - ((u + eps / 2)**2 + v**2))
print('   Landreman hat H_4 =', sp.factor(modes(XLz[2]**2)[4]), ' (Omega = 1, gamma = 0)')

print()
if FAIL:
    print('FAILED:', FAIL)
    sys.exit(1)
print('ALL CHECKS PASSED')
