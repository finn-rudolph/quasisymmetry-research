"""M26 check c03: the propagation lemma (Lemma 1 of M22 in the document's notation) and Proposition 2, by an
independent normal-series computation with arbitrary coefficient functions of x (sympy, exact).

Setting: chi = b1(x) y + b2(x) z + chi_3 + chi_4 + ... harmonic with vanishing normal Hessian on l (hypothesis (L)),
B = grad chi, B0 = (b1, b2), b = |B0|, e_par = B0/b, e_perp = e_par x e_x = (b2, -b1)/b, eta, zeta the coordinates
along e_perp, e_par.  For n = 2, 3, 4:
 (i)   the solutions w_(n+1) of [S_w B]_n = 0, [div w]_n = 0 (w = O(rho^(n+1))) are exactly c(x) eta^(n+1) e_x;
 (ii)  for w = c eta^(n+1) e_x + w_(n+2) + ... (generic), f = w.B:
         f = O(rho^(n+2)),   [w(F) - 2 B(f)]_(n+1) = -2 b^2 d_zeta W,   W := e_par . w_(n+2);
 (iii) with W = d(x) eta^(n+2):  [Lap f]_n = (n+2)(n+1) (c h' + b d) eta^n + (n+1) n c k' eta^(n-1) zeta,
       h' = e_perp.B0', k' = e_par.B0' = b'  (so the coefficient of eta^(n-1) zeta is (n+1) n c F'/(2b)).
Proposition 2: quadratic part of an anti-invariant v in V(B) with zero strain on l.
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


b1 = sp.Function('b1')(x)
b2 = sp.Function('b2')(x)
bb = sp.sqrt(b1**2 + b2**2)


def chi_series(N):
    """harmonic chi with (L): linear part b1 y + b2 z, no quadratic part, generic higher parts made harmonic"""
    Y, Z = NS.Y(N), NS.Z(N)
    chi = Y * b1 + Z * b2
    # degree 3: generic harmonic cubic + particular solution of Lap_perp chi_3 = -(b1'' y + b2'' z)
    A3, B3 = sp.Function('A3')(x), sp.Function('B3')(x)
    r2 = Y * Y + Z * Z
    chi = chi + (Y * Y * Y - 3 * Y * Z * Z) * A3 + (3 * Y * Y * Z - Z * Z * Z) * B3 \
        - (Y * sp.diff(b1, x, 2) + Z * sp.diff(b2, x, 2)) * r2 * sp.Rational(1, 8)
    # degree 4: generic harmonic quartic (Lap_perp chi_4 = -d_x^2 chi_2 = 0)
    A4, B4 = sp.Function('A4')(x), sp.Function('B4')(x)
    chi = chi + (Y * Y * Y * Y - 6 * Y * Y * Z * Z + Z * Z * Z * Z) * A4 + (Y * Y * Y * Z - Y * Z * Z * Z) * B4
    return chi


N = 8
chi = chi_series(N)
L = lap(chi)
report('chi harmonic through normal degree 2 (enough below), order of Lap chi = %s' % L.order(),
       all(zero(L.part(d)) for d in range(0, 3)))
B = grad(chi)
F = dot(B, B)
# hypothesis (L) consequences
report('grad F = F\' e_x on l', zero(F.dx().part(0) - sp.diff(b1**2 + b2**2, x)) and zero(F.dy().part(0)) and zero(F.dz().part(0)))

eta = (b2 * yy - b1 * zz) / bb
zeta = (b1 * yy + b2 * zz) / bb
hp = (b2 * sp.diff(b1, x) - b1 * sp.diff(b2, x)) / bb       # h' = e_perp . B0'
kp = (b1 * sp.diff(b1, x) + b2 * sp.diff(b2, x)) / bb       # k' = e_par . B0' = b'


def d_eta(e):
    return (b2 * sp.diff(e, yy) - b1 * sp.diff(e, zz)) / bb


def d_zeta(e):
    return (b1 * sp.diff(e, yy) + b2 * sp.diff(e, zz)) / bb


def ns_from_expr(e, N):
    p = sp.Poly(sp.expand(e), yy, zz)
    return NS({(i, j): c for (i, j), c in p.terms()}, N)


for n in (2, 3, 4):
    # ---- (i) solve for w_(n+1)
    w = [homog(n + 1, 'w%d' % a, N) for a in range(3)]
    unknowns = [v for a in range(3) for v in w[a].c.values()]
    Dw = [[w[i].d(j) for j in range(3)] for i in range(3)]
    S = [[(Dw[i][j] + Dw[j][i]) * sp.Rational(1, 2) for j in range(3)] for i in range(3)]
    eqs = []
    for i in range(3):
        SB = S[i][0] * B[0] + S[i][1] * B[1] + S[i][2] * B[2]
        eqs += sp.Poly(SB.part(n), yy, zz).coeffs() if SB.part(n) != 0 else []
    dv = Dw[0][0] + Dw[1][1] + Dw[2][2]
    eqs += sp.Poly(dv.part(n), yy, zz).coeffs() if dv.part(n) != 0 else []
    # the x-derivatives of the unknown functions do not occur at this degree: the system is algebraic and linear
    has_der = any(e.has(sp.Derivative(v, x)) for e in eqs for v in unknowns)
    sol = sp.solve(eqs, unknowns, dict=True)
    free = [v for v in unknowns if v not in sol[0]]
    wsol = [sp.expand(w[a].part(n + 1).subs(sol[0])) for a in range(3)]
    cfun = sp.Function('c')(x)
    # compare with c eta^(n+1) e_x: one free function, w_y = w_z = 0, w_x proportional to eta^(n+1)
    ratio = sp.simplify(wsol[0] / (eta**(n + 1)))
    report('n=%d (i): solution space of [S_w B]_n = [div w]_n = 0 is c(x) eta^(n+1) e_x (free functions: %d, no x-derivatives: %s)'
           % (n, len(free), not has_der),
           len(free) == 1 and not has_der and zero(wsol[1]) and zero(wsol[2]) and not ratio.has(yy) and not ratio.has(zz))
    # ---- (ii)
    w1 = ns_from_expr(cfun * eta**(n + 1), N)
    wg = [homog(n + 2, 'v%d' % a, N) + homog(n + 3, 'v%d' % a, N) for a in range(3)]
    wv = [w1 + wg[0], wg[1], wg[2]]
    f = dot(wv, B)
    report('n=%d (ii): f = w.B = O(rho^(n+2))' % n, f.order() == n + 2)
    Wexpr = (b1 * wg[1].part(n + 2) + b2 * wg[2].part(n + 2)) / bb          # e_par . w_(n+2)
    f_claim = cfun * eta**(n + 1) * (hp * eta + kp * zeta) + bb * Wexpr
    report('n=%d (ii): f_(n+2) = c eta^(n+1)(h\' eta + k\' zeta) + b W' % n, zero(f.part(n + 2) - f_claim))
    lhs = dot(wv, grad(F)) - dot(B, grad(f)) * 2
    report('n=%d (ii): [w(F) - 2B(f)]_(n+1) = -2 b^2 d_zeta W  (lower parts vanish: %s)'
           % (n, all(zero(lhs.part(d)) for d in range(0, n + 1))),
           zero(lhs.part(n + 1) + 2 * bb**2 * d_zeta(Wexpr)))
    # ---- (iii) impose d_zeta W = 0: W = d eta^(n+2); take w_(n+2) = d eta^(n+2) e_par + (anything orthogonal)
    dfun = sp.Function('d')(x)
    g2 = homog(n + 2, 'g', N)                                               # component along e_perp, arbitrary
    wpar = dfun * eta**(n + 2)
    wy = ns_from_expr(wpar * b1 / bb, N) + ns_from_expr(sp.expand(g2.part(n + 2) * b2 / bb), N)
    wz = ns_from_expr(wpar * b2 / bb, N) - ns_from_expr(sp.expand(g2.part(n + 2) * b1 / bb), N)
    wv = [w1 + homog(n + 2, 'q', N), wy, wz]
    f = dot(wv, B)
    Lf = lap(f)
    claim = (n + 2) * (n + 1) * (cfun * hp + bb * dfun) * eta**n + (n + 1) * n * cfun * kp * eta**(n - 1) * zeta
    report('n=%d (iii): [Lap f]_n = (n+2)(n+1)(c h\' + b d) eta^n + (n+1) n c k\' eta^(n-1) zeta' % n,
           all(zero(Lf.part(d)) for d in range(0, n)) and zero(Lf.part(n) - claim))

# ---- Proposition 2: anti-invariant v, zero strain on l, S_v B = 0 and div v = 0 to first normal order
# normal form at the point: B0 = e_z b, chi odd; work with general functions: v_x = p1 y + p2 z, v_y = q0 + quad, v_z = r0 + quad
N2 = 4
Y, Z = NS.Y(N2), NS.Z(N2)
q0, r0 = sp.Function('q0')(x), sp.Function('r0')(x)
p1, p2 = -sp.diff(q0, x), -sp.diff(r0, x)          # zero strain on l
vy2 = homog(2, 'vy', N2)
vz2 = homog(2, 'vz', N2)
vx3 = homog(3, 'vx', N2)
v = [Y * p1 + Z * p2 + vx3, NS.const(q0, N2) + vy2, NS.const(r0, N2) + vz2]
chiP = chi_series(N2)       # same structure; odd chi is the special case without the quartic part
BP = grad(chiP)
Dv = [[v[i].d(j) for j in range(3)] for i in range(3)]
Sv = [[(Dv[i][j] + Dv[j][i]) * sp.Rational(1, 2) for j in range(3)] for i in range(3)]
report('Prop 2: S_v = 0 on l', all(zero(Sv[i][j].part(0)) for i in range(3) for j in range(3)))
eqs = []
for i in range(3):
    SB = Sv[i][0] * BP[0] + Sv[i][1] * BP[1] + Sv[i][2] * BP[2]
    if SB.part(1) != 0:
        eqs += sp.Poly(SB.part(1), yy, zz).coeffs()
dv = Dv[0][0] + Dv[1][1] + Dv[2][2]
if dv.part(1) != 0:
    eqs += sp.Poly(dv.part(1), yy, zz).coeffs()
unk = list(vy2.c.values()) + list(vz2.c.values())
sol = sp.solve(eqs, unk, dict=True)[0]
report('Prop 2: the quadratic normal parts of v_y, v_z are determined (all %d unknowns solved)' % len(unk), len(sol) == len(unk))
S1 = [[sp.simplify(Sv[i][j].part(1).subs(sol)) for j in range(3)] for i in range(3)]
alpha = -(sp.diff(q0, x, 2) * yy + sp.diff(r0, x, 2) * zz)
eperp = sp.Matrix([0, b2, -b1]) / bb
target = alpha * (sp.Matrix([1, 0, 0]) * sp.Matrix([[1, 0, 0]]) - eperp * eperp.T)
report('Prop 2: first normal part of S_v = alpha (e_x e_x - e_perp e_perp), alpha = -v0\'\'.(y,z)',
       all(zero(S1[i][j] - target[i, j]) for i in range(3) for j in range(3)))
# quadratic part of v at a point in the frame (e_x, e_perp, e_par): the stated v_2 has the right strain and divergence
Xs, et, ze, ay, az = sp.symbols('X eta zeta alpha_y alpha_z')
v2 = sp.Matrix([Xs * (ay * et + az * ze), -ay * (Xs**2 + et**2) / 2 - az * et * ze, az * (et**2 - Xs**2) / 2])
D2 = v2.jacobian([Xs, et, ze])
S2 = (D2 + D2.T) / 2
al = ay * et + az * ze
report('Prop 2: v_2 has div 0 and strain alpha (e_x e_x - e_perp e_perp); v_2 on l = -(alpha_y e_perp + alpha_z e_par) X^2/2',
       zero(D2.trace()) and all(zero(e) for e in (S2 - al * sp.diag(1, -1, 0)))
       and list(v2.subs({et: 0, ze: 0})) == [0, -ay * Xs**2 / 2, -az * Xs**2 / 2])

print('ALL OK' if ok_all else 'SOME CHECK FAILED')
sys.exit(0 if ok_all else 1)
