"""Referee check of X72 section 8, claim 1: |B|^2 along the magnetic axis of the sheared Landreman family
(refs/analytic_3d_equilibrium.tex l. 466-695) and of its complex-phase generalization by Issan et al.
(refs/equilibria_without_stellarator_symmetry.tex l. 373-451).  tau1 = 0 is Landreman's family.

Part A (sympy, exact): from the papers' Cartesian definitions (Issan eq. f2_w_K_W_Xi_def, f2_B_cartesian,
f2_Q_pressure_psi; Landreman eq. sheared_auxiliary, sheared_B, sheared_pressure) and the elliptic coordinates
x = a_c cos(zeta), y = b_c sin(zeta) (Landreman eq. confocal_functions), we
  1. verify K = b_c cos(zeta) - i a_c sin(zeta) is the paper's branch and omega K = sigma + i (eps/2) sin(2 zeta);
  2. derive X = lambda B_z, Y = -sin(lambda z), psi = (X^2+Y^2)/2 and the axis X = Y = 0 <=> sigma = S, z = 0;
  3. compute the Jacobians of (sigma,zeta,z) -> (x,y,z) and (sigma,z) -> (X,Y) on the axis (transverse Hessian);
  4. compute B on the axis: tangent to the ellipse, |B|^2 = cosh^2(nu~)/(4|K|^2), and its values at zeta = 0, pi/2.
Exact parametrization: alpha = a_c(S) > 0, beta = b_c(S) > 0; then eps = beta^2 - alpha^2, S = alpha beta,
h(S) = alpha^2 + beta^2.  Every (eps > 0, S > 0) gives exactly one pair beta > alpha > 0, and conversely.

Part B (mpmath, 30 digits): for the papers' example members, evaluate the raw Cartesian formulas (principal sqrt)
at axis points, compare |B|^2 with the closed form, and check div B, B.grad psi, force balance and grad psi = 0
on the axis by numerical differentiation (mp.diff) to confirm the transcription.
"""
import sys
import sympy as sp
import mpmath as mp

ok = True


def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)


# ---------------------------------------------------------------- Part A: exact
al, be, lam = sp.symbols('alpha beta lambda', positive=True)
zeta, tau1, z, xi, nut = sp.symbols('zeta tau1 z xi nutilde', real=True)
sig = sp.symbols('sigma', positive=True)
I = sp.I

eps_ab = be**2 - al**2
S_ab = al * be
h_ab = sp.sqrt(4 * S_ab**2 + eps_ab**2)
# h = sqrt(.) >= 0 and h^2 = (alpha^2+beta^2)^2, so h = alpha^2 + beta^2
check("h(S) = alpha^2 + beta^2", sp.expand(h_ab**2 - (al**2 + be**2)**2) == 0)
hh_ab = al**2 + be**2
check("a_c(S)^2 = alpha^2, b_c(S)^2 = beta^2 (both positive roots)",
      sp.expand((hh_ab - eps_ab) / 2 - al**2) == 0 and sp.expand((hh_ab + eps_ab) / 2 - be**2) == 0)

# general sigma: confocal ellipses, symbolic a_c(sigma), b_c(sigma) with eps fixed
eps = sp.symbols('epsilon', positive=True)
hs = sp.sqrt(4 * sig**2 + eps**2)
acs = sp.sqrt((hs - eps) / 2)
bcs = sp.sqrt((hs + eps) / 2)
check("a_c b_c = sigma", sp.simplify(sp.expand(acs**2 * bcs**2) - sig**2) == 0)
check("b_c^2 - a_c^2 = eps", sp.simplify(bcs**2 - acs**2 - eps) == 0)

omega = acs * sp.cos(zeta) + I * bcs * sp.sin(zeta)
omegab = acs * sp.cos(zeta) - I * bcs * sp.sin(zeta)
Kc = bcs * sp.cos(zeta) - I * acs * sp.sin(zeta)
check("K^2 = conj(omega)^2 + eps", sp.simplify(sp.expand(Kc**2 - omegab**2 - eps)) == 0)
# omega K with a_c = alpha, b_c = beta (positive), sigma = alpha beta, eps = beta^2 - alpha^2
wK = sp.expand((al * sp.cos(zeta) + I * be * sp.sin(zeta)) * (be * sp.cos(zeta) - I * al * sp.sin(zeta)))
wK_re, wK_im = sp.re(wK), sp.im(wK)
check("Re(omega K) = sigma", sp.simplify(wK_re - S_ab) == 0)
check("Im(omega K) = (eps/2) sin(2 zeta)", sp.simplify(sp.expand(sp.expand_trig(wK_im - eps_ab / 2 * sp.sin(2 * zeta)))) == 0)
# branch: sqrt(1+eps/omegabar^2) = K/omegabar must have positive real part: K/omegabar = K omega/|omega|^2
print("     Re(K/conj(omega)) = Re(omega K)/|omega|^2 = sigma/|omega|^2 > 0, so K is the paper's branch")

# X = lambda B_z = Re(e^{-i lambda z} cos Xi), Xi = omega K + pi/2 - S + i tau1 = xi + pi/2 + i nutilde,
# xi = sigma - S, nutilde = nu + tau1 (nu = (eps/2) sin 2 zeta)
Xi = xi + sp.pi / 2 + I * nut
Xexpr = sp.re(sp.expand_complex(sp.exp(-I * lam * z) * sp.cos(Xi)))
X_issan = -sp.sin(xi) * sp.cosh(nut) * sp.cos(lam * z) - sp.cos(xi) * sp.sinh(nut) * sp.sin(lam * z)
check("X = lambda B_z matches Issan eq. f2_X_def", sp.simplify(Xexpr - X_issan) == 0)
Y = -sp.sin(lam * z)
# psi(Cartesian) = [sin^2(lambda z) + (lambda B_z)^2]/2 = (X^2 + Y^2)/2
# Axis: Y = 0 with |lambda z| < pi/2 gives z = 0; then X = -sin(xi) cosh(nutilde) = 0 with |xi| < pi/2 gives xi = 0.
print("     psi = (X^2+Y^2)/2; on |lambda z|<pi/2, |sigma-S|<pi/2: psi = 0 <=> z = 0, sigma = S (cosh > 0)")

Jxy = sp.Matrix([[sp.diff(X_issan, xi), sp.diff(X_issan, z)], [sp.diff(Y, xi), sp.diff(Y, z)]])
Jaxis = sp.simplify(Jxy.subs({xi: 0, z: 0}))
detJ = sp.simplify(Jaxis.det())
print("     d(X,Y)/d(sigma,z) on axis =", Jaxis.tolist(), " det =", detJ)
check("det d(X,Y)/d(sigma,z) on axis = lambda cosh(nutilde) != 0", sp.simplify(detJ - lam * sp.cosh(nut)) == 0)
Hess = sp.simplify(Jaxis.T * Jaxis)   # Hessian of (X^2+Y^2)/2 at X=Y=0 in (sigma,z)
print("     Hessian of psi in (sigma,z) on axis =", Hess.tolist(), " det =", sp.simplify(Hess.det()))
check("transverse Hessian positive definite (trace>0, det = lambda^2 cosh^2 > 0)",
      sp.simplify(Hess.det() - lam**2 * sp.cosh(nut)**2) == 0)
xs, ys = acs * sp.cos(zeta), bcs * sp.sin(zeta)
Jh = sp.Matrix([[sp.diff(xs, sig), sp.diff(xs, zeta)], [sp.diff(ys, sig), sp.diff(ys, zeta)]]).det()
G = (hs + eps * sp.cos(2 * zeta)) / 2
check("det d(x,y)/d(sigma,zeta) = G/h > 0", sp.simplify(sp.expand_trig(Jh - G / hs)) == 0)

# On the axis (sigma = S, z = 0): use the alpha/beta parametrization
Kax = be * sp.cos(zeta) - I * al * sp.sin(zeta)
nu_ax = eps_ab / 2 * sp.sin(2 * zeta)
nt = nu_ax + tau1
Xi_ax = sp.pi / 2 + I * nt                       # omega K + pi/2 - S + i tau1 with omega K = S + i nu
sinXi = sp.expand_complex(sp.sin(Xi_ax))
cosXi = sp.expand_complex(sp.cos(Xi_ax))
check("sin Xi = cosh(nu + tau1) on axis", sp.simplify(sinXi - sp.cosh(nt)) == 0)
check("B_z = Re(cos Xi)/lambda = 0 on axis", sp.simplify(sp.re(cosXi)) == 0)
W = I * sinXi / (2 * Kax)
Bh = sp.expand_complex(W)                          # B_x + i B_y at z = 0
Bx, By = sp.simplify(sp.re(Bh)), sp.simplify(sp.im(Bh))
modK2 = be**2 * sp.cos(zeta)**2 + al**2 * sp.sin(zeta)**2
c_t = sp.cosh(nt) / (2 * modK2)
check("B = cosh(nu~)/(2|K|^2) * gamma'(zeta) on axis (tangent, positive factor)",
      sp.simplify(Bx - c_t * (-al * sp.sin(zeta))) == 0 and sp.simplify(By - c_t * (be * sp.cos(zeta))) == 0)
B2 = sp.simplify(Bx**2 + By**2)
check("|B|^2 on axis = cosh^2(nu~)/(4|K|^2)", sp.simplify(B2 - sp.cosh(nt)**2 / (4 * modK2)) == 0)
H0 = sp.simplify(B2.subs(zeta, 0))
H1 = sp.simplify(B2.subs(zeta, sp.pi / 2))
print("     |B|^2(zeta=0) =", H0, "   |B|^2(zeta=pi/2) =", H1)
check("|B|^2(0) = cosh^2(tau1)/(4 b_c^2)", sp.simplify(H0 - sp.cosh(tau1)**2 / (4 * be**2)) == 0)
check("|B|^2(pi/2) = cosh^2(tau1)/(4 a_c^2)", sp.simplify(H1 - sp.cosh(tau1)**2 / (4 * al**2)) == 0)
diff = sp.simplify(H1 - H0)
check("|B|^2(pi/2) - |B|^2(0) = eps cosh^2(tau1)/(4 S^2) (> 0 iff eps > 0)",
      sp.simplify(diff - eps_ab * sp.cosh(tau1)**2 / (4 * S_ab**2)) == 0)
# closed form along the whole axis
B2_closed = sp.cosh(eps_ab / 2 * sp.sin(2 * zeta) + tau1)**2 / (2 * (hh_ab + eps_ab * sp.cos(2 * zeta)))
check("|B|^2(zeta) = cosh^2(eps sin(2zeta)/2 + tau1) / (2 (h0 + eps cos 2zeta))",
      sp.simplify(sp.expand_trig(B2 - B2_closed)) == 0)

# ---------------------------------------------------------------- Part B: numerical, 30 digits
mp.mp.dps = 30


def fields(params):
    e, S, l, t1 = params

    def B(x, y, zz):
        w = mp.mpc(x, y)
        wb = mp.conj(w)
        K = wb * mp.sqrt(1 + e / wb**2)          # principal branch: Re >= 0
        Xi = w * K + mp.pi / 2 - S + 1j * t1
        Wv = 1j * mp.sin(Xi) / (2 * K)
        bh = mp.exp(-1j * l * zz) * Wv
        bz = mp.re(mp.exp(-1j * l * zz) * mp.cos(Xi)) / l
        return [mp.re(bh), mp.im(bh), bz]

    def psi(x, y, zz):
        bz = B(x, y, zz)[2]
        return (mp.sin(l * zz)**2 + (l * bz)**2) / 2

    return B, psi


def grad(f, p):
    return [mp.diff(lambda t: f(*[p[j] if j != i else t for j in range(3)]), p[i]) for i in range(3)]


members = [("Landreman example eq. sheared_example (eps=2,S=1), lambda=2, tau1=0", (mp.mpf(2), mp.mpf(1), mp.mpf(2), mp.mpf(0))),
           ("Issan fig. family2 (eps=1.2,S=1.4,lambda=1.6), tau1=0.4", (mp.mpf('1.2'), mp.mpf('1.4'), mp.mpf('1.6'), mp.mpf('0.4'))),
           ("Issan, tau1=-0.4", (mp.mpf('1.2'), mp.mpf('1.4'), mp.mpf('1.6'), mp.mpf('-0.4')))]
for name, prm in members:
    e, S, l, t1 = prm
    B, psi = fields(prm)
    h0 = mp.sqrt(4 * S**2 + e**2)
    a_c, b_c = mp.sqrt((h0 - e) / 2), mp.sqrt((h0 + e) / 2)
    print("member:", name, " a_c =", mp.nstr(a_c, 12), " b_c =", mp.nstr(b_c, 12))
    worst = mp.mpf(0)
    vals = []
    for j in range(64):
        zt = 2 * mp.pi * j / 64
        P = (a_c * mp.cos(zt), b_c * mp.sin(zt), mp.mpf(0))
        b = B(*P)
        b2 = b[0]**2 + b[1]**2 + b[2]**2
        closed = mp.cosh(e / 2 * mp.sin(2 * zt) + t1)**2 / (2 * (h0 + e * mp.cos(2 * zt)))
        worst = max(worst, abs(b2 - closed))
        vals.append(b2)
    check("  raw-formula |B|^2 on axis = closed form at 64 points (max dev %s)" % mp.nstr(worst, 3), worst < mp.mpf(10)**-25)
    print("     |B|^2 on axis: min %s max %s; zeta=0: %s (pred %s); zeta=pi/2: %s (pred %s)" % (
        mp.nstr(min(vals), 15), mp.nstr(max(vals), 15), mp.nstr(vals[0], 15),
        mp.nstr(mp.cosh(t1)**2 / (4 * b_c**2), 15), mp.nstr(vals[16], 15), mp.nstr(mp.cosh(t1)**2 / (4 * a_c**2), 15)))
    check("  |B|^2 varies on axis (max-min > 1e-3)", max(vals) - min(vals) > mp.mpf('1e-3'))
    # grad psi = 0 on axis, B . grad psi = 0 and div B = 0 off axis, force balance
    Pax = (a_c * mp.cos(0.7), b_c * mp.sin(0.7), mp.mpf(0))
    gp = grad(psi, Pax)
    check("  grad psi = 0 at an axis point (|grad| = %s)" % mp.nstr(mp.norm(gp), 3), mp.norm(gp) < mp.mpf(10)**-20)
    sig_off = S + mp.mpf('0.05')
    hh = mp.sqrt(4 * sig_off**2 + e**2)
    Poff = (mp.sqrt((hh - e) / 2) * mp.cos(1.1), mp.sqrt((hh + e) / 2) * mp.sin(1.1), mp.mpf('0.03'))
    b = B(*Poff)
    gp = grad(psi, Poff)
    bgp = sum(b[i] * gp[i] for i in range(3))
    dB = [grad(lambda x, y, zz, i=i: B(x, y, zz)[i], Poff) for i in range(3)]
    div = dB[0][0] + dB[1][1] + dB[2][2]
    curl = [dB[2][1] - dB[1][2], dB[0][2] - dB[2][0], dB[1][0] - dB[0][1]]
    jxb = [curl[1] * b[2] - curl[2] * b[1], curl[2] * b[0] - curl[0] * b[2], curl[0] * b[1] - curl[1] * b[0]]
    fres = max(abs(jxb[i] + gp[i] / l**2) for i in range(3))     # grad p = -grad psi / lambda^2
    print("     off-axis point: psi = %s, |B.grad psi| = %s, |div B| = %s, |JxB - grad p| = %s" % (
        mp.nstr(psi(*Poff), 6), mp.nstr(abs(bgp), 3), mp.nstr(abs(div), 3), mp.nstr(fres, 3)))
    check("  off-axis: B.grad psi, div B, force residual < 1e-20", abs(bgp) < 1e-20 and abs(div) < 1e-20 and fres < 1e-20)

print("ALL PASS" if ok else "SOME CHECK FAILED: a check was false or could not be decided (see FAIL lines); no conclusion")
sys.exit(0 if ok else 3)
