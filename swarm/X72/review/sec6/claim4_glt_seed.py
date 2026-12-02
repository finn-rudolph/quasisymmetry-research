"""Claim 4 of the X72 Section 6 review: the straight elliptical seed of Gomez-Serrano, Liehr and Taylor.

Source: refs/grad_conjecture_counterexamples.tex
  intro seed and C^2 estimate l. 600-664 (alpha_lambda l. 606-608, M_lambda l. 609-613, B = d_theta X and
  P = psi_a - |y|^2 l. 637-643, estimate (intro-Oeps) l. 659-664);
  flux coordinates and F_1, F_2, F_3 l. 978-1016 (B o X = X_theta, P o X = psi, J = det(X_psi, X_theta, X_zeta));
  y = r(cos theta, sin theta), psi = psi_a - r^2 l. 1070-1073; inclusion iota(q1, q2) = q1 e_x + q2 e_z l. 1196-1199;
  seed v_M = iota M y and its derivatives l. 1203-1250 (J_0 = (L/2) det M, l. 1236);
  family alpha_lambda, M_lambda l. 1268-1281; C^2 estimate (hamilton-Oeps-C2) l. 11364-11369.

Exact symbolic computation (sympy) with alpha(zeta) an arbitrary smooth function.
"""
import sys
import sympy as sp
sys.stdout.reconfigure(line_buffering=True)

r, L = sp.symbols('r L', positive=True)
th, ze, pa = sp.symbols('theta zeta p_a', real=True)
rs = sp.Symbol('rho_s', positive=True)              # the paper's rho_* (0 < rho_* < 1/4)
al = sp.Function('alpha')(ze)
ap = sp.diff(al, ze)
a = sp.sqrt(1 + rs)
b = sp.sqrt(1 - rs)
FAIL = []


def check(name, expr, simp=True):
    e = sp.simplify(sp.trigsimp(sp.expand(expr))) if simp else expr
    ok = (e == 0) or (hasattr(e, 'is_zero_matrix') and e.is_zero_matrix)
    print(f'[{"OK" if ok else "FAIL"}] {name}' + ('' if ok else f'   residual = {e}'))
    if not ok:
        FAIL.append(name)


def Rot(phi):
    return sp.Matrix([[sp.cos(phi), -sp.sin(phi)], [sp.sin(phi), sp.cos(phi)]])


def iota(q):
    return sp.Matrix([q[0], 0, q[1]])


ey = sp.Matrix([0, 1, 0])
Lam = sp.diag(a, b)
t = th - al
# X72's form of the seed
X72 = L * ze * ey + iota(Rot(al) * Lam * sp.Matrix([r * sp.cos(t), r * sp.sin(t)]))
# the paper's form X_{0,v_M} = L zeta e_y + iota M(zeta) y, M = R_alpha diag(a, b) R_{-alpha}, y = r(cos, sin)
M = Rot(al) * Lam * Rot(-al)
Xp = L * ze * ey + iota(M * sp.Matrix([r * sp.cos(th), r * sp.sin(th)]))
check('S1 X72 seed = paper seed L zeta e_y + iota M y', (X72 - Xp).applyfunc(lambda e: sp.simplify(sp.trigsimp(sp.expand(e)))).norm()**2)
check('S1b tr(M^T M) = 2 and det M = sqrt(1 - rho_*^2) = ab', sp.Matrix([(M.T * M).trace() - 2, M.det() - a * b]).norm()**2)

X = Xp
# coordinates (p, theta, zeta) with p = psi = p_a - r^2, so d/dp = -(1/(2r)) d/dr
def d_p(f):
    return -sp.diff(f, r) / (2 * r)


X_p, X_t, X_z = X.applyfunc(d_p), X.diff(th), X.diff(ze)
DX = sp.Matrix.hstack(X_p, X_t, X_z)
nu = DX.det()
check('S2 volume density nu = det(X_p, X_theta, X_zeta) = L a b / 2', nu - L * a * b / 2)
H = X_t.dot(X_t)
check('S3 H = |X_theta|^2 = r^2 (1 - rho_* cos 2t), t = theta - alpha', H - r**2 * (1 - rs * sp.cos(2 * t)))

# the seed is an exact equilibrium in the paper's flux-coordinate form (l. 997-1016), psi = p
F1 = X_p.dot(X.diff(th, 2)) - X_t.dot(X_p.diff(th)) - 1
F2 = X_t.dot(X_t.diff(ze)) - X_z.dot(X.diff(th, 2))
F3 = sp.diff(nu, th)
check('S4 F_1 = 0 (force along X_psi, with P = p_a - r^2)', F1)
check('S5 F_2 = 0 (force along X_zeta)', F2)
check('S6 F_3 = d_theta J = 0 (div B = 0)', F3)

# the generator u = (1/nu)(alpha' d_theta + d_zeta), u^p = 0
up, ut, uz = 0, ap / nu, 1 / nu
U = up * X_p + ut * X_t + uz * X_z
gradp = (DX.T).inv() * sp.Matrix([1, 0, 0])        # grad p in Cartesian components
check('S7 B x u = grad p (B = X_theta)', (X_t.cross(U) - gradp).applyfunc(lambda e: sp.simplify(sp.trigsimp(e))).norm()**2)
divu = (sp.diff(nu * ut, th) + sp.diff(nu * uz, ze)) / nu
check('S8 div u = nu^{-1}(d_theta(nu u^theta) + d_zeta(nu u^zeta)) = 0', divu)
check('S9 u.grad H = u^theta H_theta + u^zeta H_zeta = 0', ut * sp.diff(H, th) + uz * sp.diff(H, ze))

# uniqueness: B x u = grad p forces u^p = 0, u^zeta = 1/nu; then uH = 0 forces u^theta where H_theta != 0
# Linear algebra: grad p is defined by DX^T grad p = e_1, i.e. X_p . grad p = 1, X_theta . grad p = X_zeta . grad p = 0.
# For u = cp X_p + ct X_theta + cz X_zeta:  X_theta x u = cp X_theta x X_p + cz X_theta x X_zeta.
#   dot with X_zeta:  cp det(X_theta, X_p, X_zeta) = X_zeta . grad p = 0
#   dot with X_p:     cz det(X_theta, X_zeta, X_p) = X_p . grad p = 1
# so cp = 0 and cz = 1/det(X_theta, X_zeta, X_p) = 1/nu, provided these determinants are -nu and nu (nu != 0).
check('S10a det(X_theta, X_p, X_zeta) = -nu', sp.Matrix.hstack(X_t, X_p, X_z).det() + nu)
check('S10b det(X_theta, X_zeta, X_p) = nu', sp.Matrix.hstack(X_t, X_z, X_p).det() - nu)
print('   hence u^p = 0 and u^zeta = 1/nu are forced by B x u = grad p (nu = L a b / 2 != 0)')
Ht = sp.simplify(sp.diff(H, th))
print('   H_theta =', sp.factor(sp.trigsimp(Ht)), '  (nonzero off sin 2t = 0; then u^theta = -H_zeta/(nu H_theta) is forced)')
check('S11 -H_zeta/(nu H_theta) = alpha\'/nu', -sp.diff(H, ze) / (nu * Ht) - ap / nu)

# C = B . u
C = X_t.dot(U)
check('S12 X_theta . (X_zeta + alpha\' X_theta) = a b r^2 alpha\'', X_t.dot(X_z + ap * X_t) - a * b * r**2 * ap)
check('S13 B . u = 2 r^2 alpha\'(zeta) / L', C - 2 * r**2 * ap / L)
Creq = (X_t.dot(X_z) - H * sp.diff(H, ze) / Ht) / nu
check('S14 C_req = nu^{-1}(g_theta_zeta - H H_zeta / H_theta) equals B . u', Creq - C)
# X72's remark: X_zeta + alpha' X_theta is the zeta derivative at fixed t
tt = sp.Symbol('t', real=True)
Xt_fixed = (L * ze * ey + iota(Rot(al) * Lam * sp.Matrix([r * sp.cos(tt), r * sp.sin(tt)])))
check('S15 X_zeta + alpha\' X_theta = d_zeta X at fixed t', ((X_z + ap * X_t).subs(th, tt + al) - Xt_fixed.diff(ze)).applyfunc(lambda e: sp.simplify(sp.trigsimp(sp.expand(e)))).norm()**2)

# bent-branch numbers of X72 (straight limit): alpha = alpha0 + delta (cos zeta + lambda sin 2 zeta)
a0, dl, lam = sp.symbols('alpha0 delta lambda', real=True)
alam = a0 + dl * (sp.cos(ze) + lam * sp.sin(2 * ze))
Clam = (2 * r**2 * sp.diff(alam, ze) / L)
c1 = Clam.subs(ze, sp.pi / 2)
c2 = Clam.subs(ze, 3 * sp.pi / 2)
print('   straight-limit C at zeta = pi/2, 3pi/2:', sp.simplify(c1), ',', sp.simplify(c2), '; difference', sp.simplify(c1 - c2))
check('S16 |C(pi/2) - C(3pi/2)| = 4 r^2 |delta| / L (difference = -4 r^2 delta / L, independent of lambda)', c1 - c2 + 4 * r**2 * dl / L)
check('S17 H_theta = 2 r^2 rho_* at t = pi/4', Ht.subs(th, sp.pi / 4 + al) - 2 * r**2 * rs)

print()
if FAIL:
    print('FAILED:', FAIL)
    sys.exit(1)
print('ALL CHECKS PASSED')
