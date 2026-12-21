"""M286 referee: independent checks of the two new lemmas of J2_leanready.md (not from the lane's scripts).

Part 1 (Lemma T in t-form, J2_leanready 6.4): at unit strength, for theta(s) = theta0 + s theta1 with theta1 the
  unique solution of unit (B), compare pointwise in t
      d/ds [g(rho(t,s),s) w(t,s)]_{s=0}   (finite differences through the numerically computed roots)
  with (T g) w - Q_g'(t), where Q_g is the lane's EXPLICIT boundary term
      Q_g = -kappa_eta sqrt(m) e sin t g / (P0 rho (x-a0) sqrt(u+v)),  kappa_eta = m1/m + e1/e + P0.
  Also: Q_g against the direct (xi - xi0) g c^{-1/2}; the integrated statement I_g'(0) = int (T g) w dt;
  D4(i) (I'(0) = 0 needs closure only for D1, not for T) and D4(ii) as consequences. Three test functions g,
  two shapes (one on the closure locus, one off it: Lemma T does not use closure).
Part 2 (Lemma FV, J2_leanready 7.4): a generic planar example.  psi(rho,z) an arbitrary non-symmetric
  polynomial with closed levels, Gamma(t,theta) on the level psi = lam(t) with a t-dependent non-uniform
  parametrization (so the tangential term beta of the proof is nonzero), omega_hat arbitrary.  Compare
      d/dt int omega_hat(Gamma) |d_theta Gamma| dtheta   (finite differences)
  with lam'(0) int (X omega_hat - l k omega_hat) |d_theta Gamma| dtheta, k = <DT T, N> computed from Lean's
  definitions (N = grad psi/|grad psi|, T = E x N, k = inner (fderiv T (T)) N), not from a curvature formula.
Part 3 (shape map, 6.1): det D(K,P,a)/D(m,e,v) equals the product of the three factors (sympy, exact).
Exit 0 if all pass, 3 otherwise.
"""
import sys
import mpmath as mp
import sympy as sp

FAIL = []


def ok(name, cond, extra=""):
    print(("OK   " if cond else "FAIL ") + name + (("  " + extra) if extra else ""))
    if not cond:
        FAIL.append(name)


mp.mp.dps = 40

# ------------------------------------------------------------------------------------------------
# Part 1
# ------------------------------------------------------------------------------------------------
print("== Part 1: Lemma T in t-form with the explicit boundary term")


def V(m, e, v):
    L = 1/mp.sqrt(e**2 + v + v**2/4)
    return L*(1 - v/2), 2*L/m, m*L**2*v*(1 - e**2)          # K, P, a


def shape_of(K, P, a):
    # roots of c = x - a - x (K - P x/2)^2 = -P^2/4 x^3 + K P x^2 + (1-K^2) x - a
    rts = sorted([mp.re(r) for r in mp.polyroots([-P**2/4, K*P, 1 - K**2, -a], maxsteps=400, extraprec=400)])
    x0, xm, xp = rts
    m = (xm + xp)/2
    return m, (xp - xm)/(2*m), -x0/m


def theta1_unit(K0, P0, a0):
    P1 = mp.mpf(3)/2*P0**2
    a1 = (4*K0**2 - 4 - 8*a0*K0*P0 + 3*a0**2*P0**2)/(a0*P0 - 2*K0)
    K1 = (2*K0**2 - 2 + a1*K0)/(2*a0)
    return K1, P1, a1


def closure_v(e):
    Ifun = lambda v: mp.quad(lambda t: (1 - v/2 - (1 + e*mp.cos(t)))/mp.sqrt(1 + e*mp.cos(t) + v), [0, mp.pi])
    return mp.findroot(Ifun, e/2)


def unitB_residual(K0, P0, a0, K1, P1, a1):
    q2 = mp.mpf(3)/2*P0**2 - P1
    q1 = -4*K0*P0 + 2*K1 + P1*a0 - a1*P0/2
    q0 = 2*K0**2 - 2*a0*K1 - 2 + a1*K0
    return max(abs(q0), abs(q1), abs(q2))


H = mp.mpf('1e-9')


def d_ds(F):
    return (-F(2*H) + 8*F(H) - 8*F(-H) + F(-2*H))/(12*H)


for (mm, ee, vv, label) in [(mp.mpf('1.3'), mp.mpf('0.45'), None, 'closure locus'),
                            (mp.mpf('0.8'), mp.mpf('0.6'), mp.mpf('0.25'), 'off closure')]:
    if vv is None:
        vv = closure_v(ee)
    K0, P0, a0 = V(mm, ee, vv)
    K1, P1, a1 = theta1_unit(K0, P0, a0)
    print(f"-- {label}: m={mm} e={ee} v={mp.nstr(vv, 12)}  K0={mp.nstr(K0, 10)} P0={mp.nstr(P0, 10)} "
          f"a0={mp.nstr(a0, 10)}  theta1=({mp.nstr(K1, 10)}, {mp.nstr(P1, 10)}, {mp.nstr(a1, 10)})")
    ok(f"[{label}] theta1 solves unit (B)", unitB_residual(K0, P0, a0, K1, P1, a1) < 1e-35)
    th = lambda s: (K0 + s*K1, P0 + s*P1, a0 + s*a1)
    sh = {}

    def shp(s):
        key = mp.nstr(s, 30)
        if key not in sh:
            sh[key] = shape_of(*th(s))
        return sh[key]
    m0, e0, v0 = shp(0)
    ok(f"[{label}] shape map inverts V at s=0", max(abs(m0 - mm), abs(e0 - ee), abs(v0 - vv)) < 1e-30)
    m1 = d_ds(lambda s: shp(s)[0]); e1 = d_ds(lambda s: shp(s)[1])
    kap_eta = m1/m0 + e1/e0 + P0

    def rho(t, s):
        m, e, v = shp(s)
        return mp.sqrt(m*(1 + e*mp.cos(t)))

    def w(t, s):
        m, e, v = shp(s)
        u = 1 + e*mp.cos(t)
        L = 1/mp.sqrt(e**2 + v + v**2/4)
        return mp.sqrt(m)/(2*L*mp.sqrt(m*u)*mp.sqrt(u + v))

    # check that L from the shape equals P m/2 (sign convention P>0)
    ok(f"[{label}] L = P m/2", abs(1/mp.sqrt(e0**2 + v0 + v0**2/4) - P0*m0/2) < 1e-30)

    gs = {
        'f': lambda r, s: r*(th(s)[0] - th(s)[1]*r**2/2),
        'sqrt(a)/rho': lambda r, s: mp.sqrt(th(s)[2])/r,
        'generic': lambda r, s: (1 + s)*r**3 + s*mp.sin(r) + r + s**2*r**5,
    }
    G2 = lambda r: r**2 - a0
    f0 = lambda r: r*(K0 - P0*r**2/2)
    xi0 = lambda r: f0(r)/G2(r)
    c0 = lambda r: G2(r) - f0(r)**2
    tts = [mp.mpf(k)*mp.pi/7 + mp.mpf('0.05') for k in range(7)]
    for gname, g in gs.items():
        Tg = lambda r: (mp.diff(lambda s: g(r, s), 0) + mp.diff(lambda rr: xi0(rr)*g(rr, 0), r)
                        + a1*g(r, 0)/(2*G2(r)))

        def Qg(t):
            m, e, v = m0, e0, v0
            u = 1 + e*mp.cos(t); x = m*u; r = mp.sqrt(x)
            return -kap_eta*mp.sqrt(m)*e*mp.sin(t)*g(r, 0)/(P0*r*(x - a0)*mp.sqrt(u + v))
        worst = mp.mpf(0); worstQ = mp.mpf(0)
        for t in tts:
            lhs = d_ds(lambda s: g(rho(t, s), s)*w(t, s))
            rhs = Tg(rho(t, 0))*w(t, 0) - mp.diff(Qg, t)
            worst = max(worst, abs(lhs - rhs)/max(1, abs(lhs)))
            xi = d_ds(lambda s: rho(t, s))
            r = rho(t, 0)
            Qdirect = (xi - xi0(r))*g(r, 0)/mp.sqrt(c0(r))
            worstQ = max(worstQ, abs(Qdirect - Qg(t)))
        ok(f"[{label}] g={gname}: pointwise d_s[g w] = (T g) w - Q_g'", worst < 1e-20, mp.nstr(worst, 3))
        ok(f"[{label}] g={gname}: explicit Q_g = (xi - xi0) g c^-1/2", worstQ < 1e-20, mp.nstr(worstQ, 3))
        Ig = lambda s: mp.quad(lambda t: g(rho(t, s), s)*w(t, s), [0, mp.pi])
        dIg = d_ds(Ig)
        intT = mp.quad(lambda t: Tg(rho(t, 0))*w(t, 0), [0, mp.pi])
        ok(f"[{label}] g={gname}: I_g'(0) = int (T g) w", abs(dIg - intT)/max(1, abs(intT)) < 1e-20,
           f"{mp.nstr(dIg, 15)} vs {mp.nstr(intT, 15)}")
        if gname == 'f':
            # D4(i): (T f) w = d_t [sqrt(c)/G^2](rho(t,0)), so I'(0) = 0 for every shape (no closure needed)
            ok(f"[{label}] D4(i): DI . theta1 = 2 I_f'(0) = 0", abs(2*dIg) < 1e-20, mp.nstr(2*dIg, 3))
        if gname == 'sqrt(a)/rho':
            A0 = mp.sqrt(a0); Ap = a1/(2*A0); L0 = P0*m0/2
            I1 = mp.quad(lambda t: mp.sqrt(m0)/L0/((m0*(1 + e0*mp.cos(t)) - a0)*mp.sqrt(1 + e0*mp.cos(t) + v0)), [0, mp.pi])
            I2 = mp.quad(lambda t: mp.sqrt(m0)/L0/((m0*(1 + e0*mp.cos(t)) - a0)**2*mp.sqrt(1 + e0*mp.cos(t) + v0)), [0, mp.pi])
            Cval = Ap*I1 + A0*(a0*P0 - 2*K0)*I2
            ok(f"[{label}] D4(ii): D Theta_fam . theta1 = A' I1 + A0 (a0 P0 - 2 K0) I2",
               abs(2*dIg - Cval)/abs(Cval) < 1e-20, f"{mp.nstr(2*dIg, 15)} vs {mp.nstr(Cval, 15)}")
            if label == 'closure locus':
                ok(f"[{label}] shear (C) nonzero", abs(Cval) > 1e-3, mp.nstr(Cval, 10))

# ------------------------------------------------------------------------------------------------
# Part 2
# ------------------------------------------------------------------------------------------------
print("== Part 2: Lemma FV on a generic planar family")
mp.mp.dps = 30
c_r, c_z = mp.mpf(2), mp.mpf(0)


def psi(r, z):
    X_, Z_ = r - c_r, z - c_z
    return X_**2 + mp.mpf('1.5')*Z_**2 + mp.mpf('0.3')*Z_**3 + mp.mpf('0.25')*X_*Z_ + mp.mpf('0.1')*X_**3


def grad(fun, r, z):
    return (mp.diff(lambda q: fun(q, z), r), mp.diff(lambda q: fun(r, q), z))


lam = lambda t: mp.mpf('0.3') + mp.mpf('0.5')*t + mp.mpf('0.7')*t**2
lam1 = mp.mpf('0.5')


def alpha(t, th):
    return th + mp.mpf('0.3')*mp.sin(th) + mp.mpf('0.4')*t*mp.sin(2*th + mp.mpf('0.5'))


def Gamma(t, th):
    al = alpha(t, th); ca, sa = mp.cos(al), mp.sin(al)
    rr = mp.findroot(lambda q: psi(c_r + q*ca, c_z + q*sa) - lam(t), mp.sqrt(lam(t)))
    return c_r + rr*ca, c_z + rr*sa


def dGamma_dth(t, th):
    return (mp.diff(lambda q: Gamma(t, q)[0], th), mp.diff(lambda q: Gamma(t, q)[1], th))


# frame in the half-plane (components (rho, z)); E x e_rho = -e_z, E x e_z = e_rho, so T = E x N = (N_z, -N_rho)
def Nf(r, z):
    g = grad(psi, r, z); G = mp.sqrt(g[0]**2 + g[1]**2)
    return g[0]/G, g[1]/G


def Tf(r, z):
    n = Nf(r, z)
    return n[1], -n[0]


def k_lean(r, z):
    T = Tf(r, z); N = Nf(r, z)
    dT = [mp.diff(lambda q: Tf(r + q*T[0], z + q*T[1])[i], 0) for i in range(2)]   # fderiv T x (T x)
    return dT[0]*N[0] + dT[1]*N[1]


omegas = {
    'A(psi)/(rho G)': lambda r, z: (1 + mp.mpf('0.6')*psi(r, z))/(r*mp.sqrt(sum(q**2 for q in grad(psi, r, z)))),
    'generic': lambda r, z: 1 + mp.mpf('0.3')*r + mp.mpf('0.2')*z**2*r + mp.mpf('0.1')*mp.sin(3*z),
}
NG = 96
ths = [mp.mpf(j)*2*mp.pi/NG for j in range(NG)]


def F(t, om):
    tot = mp.mpf(0)
    for th in ths:
        r, z = Gamma(t, th); d = dGamma_dth(t, th)
        tot += om(r, z)*mp.sqrt(d[0]**2 + d[1]**2)
    return tot*2*mp.pi/NG


hh = mp.mpf('1e-6')
for oname, om in omegas.items():
    lhs = (-F(2*hh, om) + 8*F(hh, om) - 8*F(-hh, om) + F(-2*hh, om))/(12*hh)
    tot = mp.mpf(0); betamax = mp.mpf(0)
    for th in ths:
        r, z = Gamma(0, th); d = dGamma_dth(0, th)
        g = grad(psi, r, z); G2 = g[0]**2 + g[1]**2; G = mp.sqrt(G2)
        go = grad(om, r, z)
        Xom = (g[0]*go[0] + g[1]*go[1])/G2
        tot += (Xom - k_lean(r, z)*om(r, z)/G)*mp.sqrt(d[0]**2 + d[1]**2)
        dt = (mp.diff(lambda q: Gamma(q, th)[0], 0), mp.diff(lambda q: Gamma(q, th)[1], 0))
        T = Tf(r, z); betamax = max(betamax, abs(dt[0]*T[0] + dt[1]*T[1]))
    rhs = lam1*tot*2*mp.pi/NG
    rel = abs(lhs - rhs)/abs(rhs)
    print(f"   omega={oname}: d/dt int = {mp.nstr(lhs, 15)}, lam' int (X om - l k om) dl = {mp.nstr(rhs, 15)}, "
          f"max |beta| = {mp.nstr(betamax, 4)}")
    ok(f"FV omega={oname}: first variation formula", rel < 1e-12, f"rel {mp.nstr(rel, 3)}")
    # the formula with the opposite sign of the curvature term must fail (the check discriminates)
    tot2 = mp.mpf(0)
    for th in ths:
        r, z = Gamma(0, th); d = dGamma_dth(0, th)
        g = grad(psi, r, z); G2 = g[0]**2 + g[1]**2; G = mp.sqrt(G2); go = grad(om, r, z)
        tot2 += ((g[0]*go[0] + g[1]*go[1])/G2 + k_lean(r, z)*om(r, z)/G)*mp.sqrt(d[0]**2 + d[1]**2)
    ok(f"FV omega={oname}: control with +l k fails", abs(lhs - lam1*tot2*2*mp.pi/NG)/abs(rhs) > 1e-3)

# ------------------------------------------------------------------------------------------------
# Part 3
# ------------------------------------------------------------------------------------------------
print("== Part 3: Jacobian of the shape map")
m, e, v = sp.symbols('m e v', positive=True)
L = (e**2 + v + v**2/4)**sp.Rational(-1, 2)
Kx, Px, ax = L*(1 - v/2), 2*L/m, m*L**2*v*(1 - e**2)
J = sp.Matrix([Kx, Px, ax]).jacobian([m, e, v]).det()
r1, r2, r3 = -m*v, m*(1 - e), m*(1 + e)
vand = (r1 - r2)*(r1 - r3)*(r2 - r3)
cand = (-Px**6/128)*(-2*m**2)
q = sp.simplify(J/(cand*vand))
ok("det DV = (-P^6/128)(-2m^2) * (+-Vandermonde)", q in (1, -1), f"ratio {q}")
# roots of c(.;V(m,e,v)) are -mv, m(1-e), m(1+e)
xs = sp.Symbol('x')
cc = xs - ax - xs*(Kx - Px*xs/2)**2
ok("c(.;V) vanishes at the three roots", all(sp.simplify(cc.subs(xs, rr)) == 0 for rr in (r1, r2, r3)))

if FAIL:
    print("FAILED:", FAIL)
    sys.exit(3)
print("ALL OK")
