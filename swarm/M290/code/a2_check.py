"""M290 (A2): check the force identity for B' = a(Psi) B + beta(Psi) u/|u|^2 on a QS pair with u(|u|^2) = 0.

Claims checked (result.md, section A2):
 (1) J = curl B = lam B + mu u for a QS pair (J tangent to flux surfaces);
 (2) w = u/|u|^2 has curl w = eps B + kap u, with eps = e/|u|^2 and h_u(u, .) = e dPsi;
 (3) J' x B' = Pi grad Psi with
     Pi = -a^2 mu - a a' |B|^2 - a beta kap + [a lam beta - a' beta C + eps beta^2 - beta' (a C + beta)] / |u|^2,
     primes d/dPsi, C = B.u;
 (4) for u = K Killing (helical, K = d_z + q d_th): mu_K = div(grad psi/|K|^2) + tau I + I I'/|K|^2,
     lam_K = -I', with curl(K/|K|^2) = tau K, tau = 2q/|K|^4 (generalized Grad-Shafranov / JOKF form).
Test field: helically symmetric B = (K x grad psi + I(psi) K)/|K|^2, non-circular psi, u = f(psi) K
(not Killing: f' != 0).  Exact sympy expressions evaluated at random points to 40 digits.
"""
import sympy as sp

x, y, z = sp.symbols('x y z', real=True)
q = sp.Rational(2, 3)
X = sp.Matrix([x, y, z])


def grad(f):
    return sp.Matrix([sp.diff(f, v) for v in (x, y, z)])


def curl(V):
    return sp.Matrix([sp.diff(V[2], y) - sp.diff(V[1], z), sp.diff(V[0], z) - sp.diff(V[2], x),
                      sp.diff(V[1], x) - sp.diff(V[0], y)])


def div(V):
    return sum(sp.diff(V[i], v) for i, v in enumerate((x, y, z)))


def cross(A, Bv):
    return A.cross(Bv)


xp = x * sp.cos(q * z) + y * sp.sin(q * z)
yp = -x * sp.sin(q * z) + y * sp.cos(q * z)
s = sp.Symbol('s')
psi_of = lambda e: e  # noqa
psi = xp ** 2 + 2 * yp ** 2 + xp ** 3 / 5
K = sp.Matrix([-q * y, q * x, 1])
k2 = (K.T * K)[0]
Ifun = lambda t: 1 + t / 3 + t ** 2 / 7
ffun = lambda t: 1 + t / 2 + t ** 2 / 5          # u = f(psi) K, f' != 0: u not Killing
afun = lambda t: sp.Rational(3, 2) + t / 4 + t ** 2 / 3
bfun = lambda t: sp.Rational(1, 2) - t / 5 + t ** 3 / 2
gp = grad(psi)
B = (cross(K, gp) + Ifun(psi) * K) / k2
u = ffun(psi) * K
# flux function of the pair (B, u): B x u = f(psi) grad psi = grad Psi, Psi' = f
Psi_prime = ffun(psi)          # dPsi/dpsi
gPsi = Psi_prime * gp
J = curl(B)
u2 = (u.T * u)[0]
Bsq = (B.T * B)[0]
C = (B.T * u)[0]
w = u / u2
curlw = curl(w)
# h_u(u, .) = L_u u^flat = (grad u + grad u^T) u
Du = sp.Matrix(3, 3, lambda i, j: sp.diff(u[j], [x, y, z][i]))   # Du[i,j] = d_i u_j
h = Du + Du.T
hu_u = h * u
aa = afun(psi)
bb = bfun(psi)
d_dPsi = lambda e: sp.diff(e.subs(s, s), s)  # noqa


def dPsi(fun):
    t = sp.Symbol('t')
    return (sp.diff(fun(t), t) / ffun(t)).subs(t, psi)


ap, bp = dPsi(afun), dPsi(bfun)
Bp = aa * B + bb * w
Jp = curl(Bp)

pts = [(sp.Rational(3, 10), sp.Rational(-1, 7), sp.Rational(2, 5)),
       (sp.Rational(-1, 3), sp.Rational(1, 4), sp.Rational(-6, 5)),
       (sp.Rational(1, 5), sp.Rational(2, 9), sp.Rational(7, 3))]


def ev(e, pt):
    return sp.N(e.subs({x: pt[0], y: pt[1], z: pt[2]}), 40)


def solve_span(V, A1, A2, pt):
    """coefficients (c1, c2) with V = c1 A1 + c2 A2 (least squares) and the residual."""
    M = sp.Matrix.hstack(A1, A2).subs({x: pt[0], y: pt[1], z: pt[2]}).evalf(40)
    v = V.subs({x: pt[0], y: pt[1], z: pt[2]}).evalf(40)
    sol = (M.T * M).inv() * (M.T * v)
    res = (M * sol - v).norm()
    return sol, res


for pt in pts:
    print('point', pt)
    # (1)
    (lam_, mu_), r1 = solve_span(J, B, u, pt)
    print('  (1) J in span(B,u): residual %.1e' % float(r1))
    # (2)
    (eps_, kap_), r2 = solve_span(curlw, B, u, pt)
    e_val = (hu_u.subs({x: pt[0], y: pt[1], z: pt[2]}).evalf(40).T * gPsi.subs({x: pt[0], y: pt[1], z: pt[2]}).evalf(40))[0] / \
        (gPsi.T * gPsi)[0].subs({x: pt[0], y: pt[1], z: pt[2]}).evalf(40)
    hu_perp = (hu_u - (hu_u.T * gPsi)[0] / (gPsi.T * gPsi)[0] * gPsi)
    print('  (2) curl w in span(B,u): residual %.1e; h_u(u,.) || dPsi: residual %.1e; eps - e/|u|^2 = %.1e' % (
        float(r2), float(ev(hu_perp.norm(), pt)), float(eps_ - e_val / ev(u2, pt))))
    # u(|u|^2) = 0, u(|B|^2) = 0, B.u flux function, div u, div B
    print('     u(|u|^2) = %.1e, u(|B|^2) = %.1e, div B = %.1e, div u = %.1e, B x u - grad Psi = %.1e' % (
        float(ev((u.T * grad(u2))[0], pt)), float(ev((u.T * grad(Bsq))[0], pt)), float(ev(div(B), pt)),
        float(ev(div(u), pt)), float(ev((cross(B, u) - gPsi).norm(), pt))))
    # (3)
    F = cross(Jp, Bp)
    Pi_num = ev((F.T * gPsi)[0] / (gPsi.T * gPsi)[0], pt)
    Fperp = F - (F.T * gPsi)[0] / (gPsi.T * gPsi)[0] * gPsi
    U2, BS, CC = ev(u2, pt), ev(Bsq, pt), ev(C, pt)
    A_, AP, BE, BEP = ev(aa, pt), ev(ap, pt), ev(bb, pt), ev(bp, pt)
    Pi_formula = (-A_ ** 2 * mu_ - A_ * AP * BS - A_ * BE * kap_
                  + (A_ * lam_ * BE - AP * BE * CC + eps_ * BE ** 2 - BEP * (A_ * CC + BE)) / U2)
    print('  (3) J\'xB\' || grad Psi: residual %.1e;  Pi(numeric) = %s, Pi(formula) - Pi = %.1e' % (
        float(ev(Fperp.norm(), pt)), sp.N(Pi_num, 12), float(Pi_formula - Pi_num)))
    # (4) Killing normalisation u = K, flux psi: B x K = grad psi
    (lamK, muK), r4 = solve_span(J, B, K, pt)
    tauK = sp.Matrix(curl(K / k2))
    t_ = sp.Symbol('t')
    Ip = sp.diff(Ifun(t_), t_).subs(t_, psi)
    tau_formula = 2 * q / k2 ** 2
    mu_formula = div(gp / k2) + tau_formula * Ifun(psi) + Ifun(psi) * Ip / k2
    print('  (4) B x K - grad psi = %.1e; curl(K/|K|^2) - tau K = %.1e; lam_K + I\' = %.1e; mu_K - formula = %.1e' % (
        float(ev((cross(B, K) - gp).norm(), pt)), float(ev((tauK - tau_formula * K).norm(), pt)),
        float(lamK + ev(Ip, pt)), float(muK - ev(mu_formula, pt))))
