"""Referee check of X72 section 8, claim 2: the Sengupta et al. vacuum families (refs/vacuum_nested_surfaces.tex).

Paper formulas used: potential l. 116-121 (prl_potential), period condition l. 123-124, label l. 126-129
(prl_label), axis and strict minimum l. 150-152, explicit fields l. 250-261 (em_metric, em_field), paraboloidal map
and the iota = 1/sqrt5 member l. 263-270 (em_pmap), ellipsoidal map and reference member l. 272-283 (em_emap),
vacuum identities l. 285-302, label psi = V - U on tau_f = 0 l. 305-306, axis transform and the iota0 = sqrt2/7
member l. 312-324, domains l. 331-334.

Part A (sympy, exact):
  A1  F'(z) = sn(z|m) for F = k^{-1} log(dn - k cn), m = k^2  (so Phi_u = Im sn z1, Phi_v = Im sn z2, Phi_zeta = Re(sn z1 + sn z2))
  A2  |B|^2 = (b^2 - 2 h b e + e^2 + A^2)/D from em_metric/em_field; = A^2/D when b = e = 0
  A3  ellipsoidal D = P^2 - E^2 = (mu - nu)(lambda - mu)/4
  A4  mu = 1 - (1-m_g) sn^2(tau|1-m_g) = dn^2(tau|1-m_g), (d mu/d tau)^2 = 4 mu (1-mu)(mu - m_g)
  A5  Taylor: cd(x|m) = 1 - (1-m) x^2/2 + O(x^4), dc(y|m) = 1 + (1-m) y^2/2 + O(y^4)
  A6  paraboloidal D on the axis is a degree-2 polynomial in sin(2 zeta) with leading coefficient -1
Part B (mpmath, 40 digits), for five members (two from the paper, three nonplanar/shifted variants):
  metric identities, B = grad Phi, B.grad psi = 0 off axis, b = e = 0 and A = 1/dn + dn/k on the axis,
  |B|^2 along the axis from the Cartesian field (min/max), psi = 1/k - 1 on the axis, transverse Hessian of psi
  at two axis points, periods of A in complex zeta, and the complex zeros of D with the value of A^2 there.
"""
import sys
import sympy as sp
import mpmath as mp

ok = True


def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)


# ------------------------------------------------------------------ Part A
s, c, d, k, mg, t = sp.symbols('s c d k m_g t')
m = k**2


def Dz(expr, mm):
    """derivative of a polynomial/rational expression in s=sn, c=cn, d=dn (parameter mm) with respect to the argument"""
    return sp.diff(expr, s) * c * d + sp.diff(expr, c) * (-s * d) + sp.diff(expr, d) * (-mm * s * c)


# A1: F = k^{-1} log(d - k c): F' = k^{-1} (d - k c)'/(d - k c)
Fp = Dz(d - k * c, m) / (k * (d - k * c))
check("A1  F'(z) = sn(z|k^2)", sp.simplify(Fp - s) == 0)

# A2
P, E, b, e, A = sp.symbols('P E b e A', real=True)
Dm = P**2 - E**2
g = sp.Matrix([[P**2, P * E, 0], [P * E, P**2, 0], [0, 0, Dm]])
h = E / P
Bup = sp.Matrix([(b - h * e) / Dm, (e - h * b) / Dm, A / Dm])     # em_field: components along X_u, X_v, X_zeta
check("A2  g B^up = (b, e, A)  (B = grad Phi in these coordinates)", sp.simplify(g * Bup - sp.Matrix([b, e, A])) == sp.zeros(3, 1))
B2 = sp.simplify((Bup.T * g * Bup)[0])
check("A2  |B|^2 = (b^2 - 2 h b e + e^2 + A^2)/D", sp.simplify(B2 - (b**2 - 2 * h * b * e + e**2 + A**2) / Dm) == 0)
check("A2  |B|^2 = A^2/D on b = e = 0", sp.simplify(B2.subs({b: 0, e: 0}) - A**2 / Dm) == 0)

# A3
lam_, nu_, mu_ = sp.symbols('lambda nu mu')
Pe, Ee = (lam_ - nu_) / 4, (lam_ + nu_ - 2 * mu_) / 4
check("A3  P^2 - E^2 = (mu - nu)(lambda - mu)/4", sp.expand(Pe**2 - Ee**2 - (mu_ - nu_) * (lam_ - mu_) / 4) == 0)

# A4 (functions of tau with parameter 1 - m_g; identities c^2 = 1 - s^2, d^2 = 1 - (1-m_g) s^2)
mp_ = 1 - mg
mu_expr = 1 - mp_ * s**2
idmap = {c**2: 1 - s**2, d**2: 1 - mp_ * s**2}
check("A4  mu = dn^2(tau|1-m_g)", sp.expand(mu_expr - (1 - mp_ * s**2)) == 0)
dmu = Dz(mu_expr, mp_)
lhs = sp.expand(dmu**2).subs(idmap)
rhs = sp.expand(4 * mu_expr * (1 - mu_expr) * (mu_expr - mg))
check("A4  (d mu/d tau)^2 = 4 mu (1 - mu)(mu - m_g)", sp.expand(lhs - rhs) == 0)
print("     at mu = lambda0 > 1 (and 0 < m_g < 1) this is 4 lambda0 (1-lambda0)(lambda0-m_g) < 0, in particular != 0")

# A5: Taylor coefficients at 0 (s=0, c=1, d=1)
at0 = {s: 0, c: 1, d: 1}
for name, f, coef in [("cd", c / d, -(1 - m) / 2), ("dc", d / c, (1 - m) / 2)]:
    f1 = Dz(f, m)
    f2 = Dz(f1, m)
    f3 = Dz(f2, m)
    check("A5  %s(x|m) = 1 + 0 x + %s x^2 + 0 x^3 + O(x^4)" % (name, coef),
          sp.simplify(f.subs(at0) - 1) == 0 and sp.simplify(f1.subs(at0)) == 0
          and sp.simplify(f2.subs(at0) / 2 - coef) == 0 and sp.simplify(f3.subs(at0)) == 0)
print("     => on tau_f = 0: psi = V - U = 1/k - 1 + (1-m) x^2/2 + (1-m) y^2/(2k) + O(4), Hessian diag(1-m, (1-m)/k) > 0")

# A6
w, u0s, v0s = sp.symbols('w u0 v0', real=True)
Dpar = (sp.cosh(u0s) * sp.cosh(v0s))**2 - (sp.sinh(u0s) * sp.sinh(v0s) - w)**2
check("A6  paraboloidal D(axis) = -w^2 + ... in w = sin(2 zeta) (nonconstant entire in zeta)",
      sp.Poly(sp.expand(Dpar), w).degree() == 2 and sp.Poly(sp.expand(Dpar), w).LC() == -1)

# ------------------------------------------------------------------ Part B
mp.mp.dps = 40
TOL = mp.mpf(10)**-25


def sn(z, m): return mp.ellipfun('sn', z, m=m)
def cn(z, m): return mp.ellipfun('cn', z, m=m)
def dn(z, m): return mp.ellipfun('dn', z, m=m)


class Member:
    def __init__(self, name, geom, m, kappa, u0, v0, delta, mg=None):
        self.name, self.geom, self.m, self.kappa, self.u0, self.v0, self.delta, self.mg = name, geom, m, kappa, u0, v0, delta, mg
        self.k = mp.sqrt(m)
        self.K = mp.ellipk(m)
        self.Kp = mp.ellipk(1 - m)
        if geom == 'par':
            self.L = 2 * mp.pi
        else:
            self.Kt = mp.ellipk(1 - mg)
            self.L = 8 * self.Kt
        self.N = self.kappa * self.L / (4 * self.Kp)

    # profiles
    def z12(self, u, v, zt):
        x, y = self.kappa * (u - self.u0), self.kappa * (v - self.v0)
        tf = self.kappa * zt + self.delta
        return self.K + x + 1j * tf, self.K + y + 1j * (self.Kp + tf)

    def bea(self, u, v, zt):
        z1, z2 = self.z12(u, v, zt)
        s1, s2 = sn(z1, self.m), sn(z2, self.m)
        return mp.im(s1), mp.im(s2), mp.re(s1 + s2)

    def A_axis_complex(self, zt):
        """the meromorphic continuation of A on the axis: sn(z1) + sn(z2) at x = y = 0, complex zeta"""
        tf = self.kappa * zt + self.delta
        return sn(self.K + 1j * tf, self.m) + sn(self.K + 1j * (self.Kp + tf), self.m)

    def Phi(self, u, v, zt):
        z1, z2 = self.z12(u, v, zt)
        F = lambda z: mp.log(dn(z, self.m) - self.k * cn(z, self.m)) / self.k
        return mp.im(F(z1) + F(z2)) / self.kappa

    def psi(self, u, v, zt):
        x, y = self.kappa * (u - self.u0), self.kappa * (v - self.v0)
        tf = self.kappa * zt + self.delta
        U = cn(x, self.m) / dn(x, self.m)
        V = dn(y, self.m) / (self.k * cn(y, self.m))
        sf, cf, Lf = sn(tf, 1 - self.m), cn(tf, 1 - self.m), dn(tf, 1 - self.m)
        return Lf * abs(U - V) / mp.sqrt((cf**2 + self.m * U**2 * sf**2) * (cf**2 + self.m * V**2 * sf**2))

    # geometry
    def X(self, u, v, zt):
        if self.geom == 'par':
            return [mp.sinh(u) * mp.cos(zt) - mp.sinh(v) * mp.sin(zt),
                    mp.sinh(u) * mp.sin(zt) - mp.sinh(v) * mp.cos(zt),
                    mp.sinh(u) * mp.sinh(v) + mp.sin(2 * zt) / 2]
        R, S = (u + v) / 4, (u - v) / 4
        tg = zt / 2 + self.Kt / 2
        g, gp = self.mg, 1 - self.mg
        sR = sn(R, g)
        return [cn(R, g) * sn(tg, gp) * dn(S, g) / sR, dn(R, g) * cn(tg, gp) * cn(S, g) / sR, dn(tg, gp) * sn(S, g) / sR]

    def PE(self, u, v, zt):
        if self.geom == 'par':
            return mp.cosh(u) * mp.cosh(v), mp.sinh(u) * mp.sinh(v) - mp.sin(2 * zt)
        lam, nu, mu = self.lnm(u, v, zt)
        return (lam - nu) / 4, (lam + nu - 2 * mu) / 4

    def lnm(self, u, v, zt):
        R, S = (u + v) / 4, (u - v) / 4
        tg = zt / 2 + self.Kt / 2
        return 1 / sn(R, self.mg)**2, self.mg * sn(S, self.mg)**2, 1 - (1 - self.mg) * sn(tg, 1 - self.mg)**2

    def Dax(self, zt):
        """D on the axis as an analytic function of (complex) zeta"""
        P_, E_ = self.PE(self.u0, self.v0, zt)
        return P_**2 - E_**2


def dX(M, p):
    return [[mp.diff(lambda q: M.X(*[p[j] if j != i else q for j in range(3)])[a], p[i]) for a in range(3)] for i in range(3)]


def dot(a, b): return sum(a[i] * b[i] for i in range(3))


def grad3(f, p):
    return [mp.diff(lambda q: f(*[p[j] if j != i else q for j in range(3)]), p[i]) for i in range(3)]


def solve_m(ratio):
    mm = mp.mfrom(q=mp.exp(-mp.pi * ratio))      # nome q = exp(-pi K'/K)
    assert abs(mp.ellipk(1 - mm) / mp.ellipk(mm) - ratio) < mp.mpf(10)**-30
    return mm


members = []
# paper, l. 258-259: iota = 1/sqrt5 paraboloidal member
m_par = solve_m(mp.mpf(5) / 2)
Kp_par = mp.ellipk(1 - m_par)
u0_par = mp.acosh(mp.sqrt(5) * mp.sech(2 * mp.pi / 5))
members.append(Member("paraboloidal iota=1/sqrt5 (paper)", 'par', m_par, 2 * Kp_par / mp.pi, u0_par, mp.mpf(0), mp.mpf(0)))
members.append(Member("paraboloidal variant u0=1.5, v0=0.4, delta=0.2 (same m, kappa)", 'par', m_par, 2 * Kp_par / mp.pi,
                      mp.mpf('1.5'), mp.mpf('0.4'), mp.mpf('0.2')))
# paper, l. 274-276: ellipsoidal reference member k = m_g = 1/2
mref = mp.mpf(1) / 4
u0_ref = 2 * mp.ellipf(mp.pi / 4, mp.mpf(1) / 2)
kap_ref = mp.ellipk(mp.mpf(3) / 4) / (2 * mp.ellipk(mp.mpf(1) / 2))
members.append(Member("ellipsoidal reference k=m_g=1/2 (paper)", 'ell', mref, kap_ref, u0_ref, u0_ref, mp.mpf(0), mg=mp.mpf(1) / 2))
# paper, l. 318-322: iota0 = sqrt2/7 member, N=1, k = 3-2sqrt2, m_g = k^2, kappa = 1/2, v0 = u0, lambda0 = 21sqrt2-28
k7 = 3 - 2 * mp.sqrt(2)
lam0_7 = 21 * mp.sqrt(2) - 28
u0_7 = 2 * mp.ellipf(mp.asin(1 / mp.sqrt(lam0_7)), k7**2)
members.append(Member("ellipsoidal iota0=sqrt2/7 (paper)", 'ell', k7**2, mp.mpf(1) / 2, u0_7, u0_7, mp.mpf(0), mg=k7**2))
members.append(Member("ellipsoidal nonplanar variant of reference: v0 = u0 - 0.5, delta = 0.3", 'ell', mref, kap_ref,
                      u0_ref, u0_ref - mp.mpf('0.5'), mp.mpf('0.3'), mg=mp.mpf(1) / 2))

# sanity for the sqrt2/7 member: K'/K = 2 and kappa = K'/(2 K_t) (paper l. 309, 318-320)
M7 = members[3]
check("sqrt2/7 member: K'/K = 2 for m = (3-2sqrt2)^2 (dev %s)" % mp.nstr(M7.Kp / M7.K - 2, 3), abs(M7.Kp / M7.K - 2) < TOL)
check("sqrt2/7 member: kappa = N K'/(2 K_t) with N = 1", abs(M7.kappa - M7.Kp / (2 * M7.Kt)) < TOL)

for M in members:
    print("=== member:", M.name)
    print("     m = %s, k = %s, kappa = %s, u0 = %s, v0 = %s, delta = %s, L = %s, N = kappa L/(4K') = %s" % tuple(
        mp.nstr(q, 12) for q in (M.m, M.k, M.kappa, M.u0, M.v0, M.delta, M.L, M.N)))
    check("  period condition kappa L = 4 N K' with integer N", abs(M.N - mp.nint(M.N)) < TOL and mp.nint(M.N) >= 1)
    # metric identities and B = grad Phi at an off-axis point
    p = (M.u0 + mp.mpf('0.11'), M.v0 - mp.mpf('0.07'), mp.mpf('0.37'))
    J = dX(M, p)
    Pp, Ep = M.PE(*p)
    Dp = Pp**2 - Ep**2
    md = max(abs(dot(J[0], J[0]) - Pp**2), abs(dot(J[1], J[1]) - Pp**2), abs(dot(J[0], J[1]) - Pp * Ep),
             abs(dot(J[2], J[2]) - Dp), abs(dot(J[0], J[2])), abs(dot(J[1], J[2])))
    check("  metric em_metric at an off-axis point (max dev %s)" % mp.nstr(md, 3), md < TOL)
    bb, ee, AA = M.bea(*p)
    gP = grad3(M.Phi, p)
    check("  Phi_u = b, Phi_v = e, Phi_zeta = A (dev %s)" % mp.nstr(max(abs(gP[0] - bb), abs(gP[1] - ee), abs(gP[2] - AA)), 3),
          max(abs(gP[0] - bb), abs(gP[1] - ee), abs(gP[2] - AA)) < TOL)
    hh = Ep / Pp
    Bu = [(bb - hh * ee) / Dp, (ee - hh * bb) / Dp, AA / Dp]
    gpsi = grad3(M.psi, p)
    bgp = sum(Bu[i] * gpsi[i] for i in range(3))
    check("  B.grad psi = 0 off axis (%s; psi = %s, psi0 = %s)" % (mp.nstr(bgp, 3), mp.nstr(M.psi(*p), 8), mp.nstr(1 / M.k - 1, 8)),
          abs(bgp) < TOL)
    # on the axis
    Hs, worst_be, worst_A, worst_H, worst_psi = [], mp.mpf(0), mp.mpf(0), mp.mpf(0), mp.mpf(0)
    nS = 96
    for j in range(nS):
        zt = M.L * j / nS
        bb, ee, AA = M.bea(M.u0, M.v0, zt)
        tf = M.kappa * zt + M.delta
        Acl = 1 / dn(tf, 1 - M.m) + dn(tf, 1 - M.m) / M.k
        J = dX(M, (M.u0, M.v0, zt))
        Pa, Ea = M.PE(M.u0, M.v0, zt)
        Da = Pa**2 - Ea**2
        hh = Ea / Pa
        Bvec = [((bb - hh * ee) * J[0][a] + (ee - hh * bb) * J[1][a] + AA * J[2][a]) / Da for a in range(3)]
        H = dot(Bvec, Bvec)
        Hs.append(H)
        worst_be = max(worst_be, abs(bb), abs(ee))
        worst_A = max(worst_A, abs(AA - Acl))
        worst_H = max(worst_H, abs(H - AA**2 / Da))
        worst_psi = max(worst_psi, abs(M.psi(M.u0, M.v0, zt) - (1 / M.k - 1)))
        if M.geom == 'ell':
            lam, nu, mu = M.lnm(M.u0, M.v0, zt)
            worst_H = max(worst_H, abs(Da - (mu - nu) * (lam - mu) / 4))
    check("  axis: b = e = 0 (max %s)" % mp.nstr(worst_be, 3), worst_be < TOL)
    check("  axis: A = 1/dn(tau_f|1-m) + dn(tau_f|1-m)/k (max dev %s)" % mp.nstr(worst_A, 3), worst_A < TOL)
    check("  axis: Cartesian |B|^2 = A^2/D (and D = (mu-nu)(lambda-mu)/4 if ellipsoidal) (max dev %s)" % mp.nstr(worst_H, 3), worst_H < TOL)
    check("  axis: psi = 1/k - 1 (max dev %s)" % mp.nstr(worst_psi, 3), worst_psi < TOL)
    print("     |B|^2 on axis over one circuit (%d points): min %s, max %s, ratio max/min %s" % (
        nS, mp.nstr(min(Hs), 15), mp.nstr(max(Hs), 15), mp.nstr(max(Hs) / min(Hs), 10)))
    check("  |B|^2 nonconstant on the axis (relative variation > 1e-3)", (max(Hs) - min(Hs)) / max(Hs) > mp.mpf('1e-3'))
    check("  |B|^2 > 0 on the axis (regular axis)", min(Hs) > 0)
    # transverse Hessian of psi in (u,v) at the section tau_f = 0 and at another zeta
    for zt in (-M.delta / M.kappa, mp.mpf('0.9')):
        f = lambda uu, vv: M.psi(uu, vv, zt)
        huu = mp.diff(f, (M.u0, M.v0), (2, 0))
        hvv = mp.diff(f, (M.u0, M.v0), (0, 2))
        huv = mp.diff(f, (M.u0, M.v0), (1, 1))
        gu = mp.diff(f, (M.u0, M.v0), (1, 0))
        gv = mp.diff(f, (M.u0, M.v0), (0, 1))
        msg = "  psi Hessian in (u,v) at zeta=%s: [[%s,%s],[%s,%s]], grad (%s,%s)" % tuple(
            mp.nstr(q, 8) for q in (zt, huu, huv, huv, hvv, gu, gv))
        pd = huu > 0 and huu * hvv - huv**2 > 0 and abs(gu) < 1e-20 and abs(gv) < 1e-20
        if abs(M.kappa * zt + M.delta) < TOL:
            pred = (M.kappa**2 * (1 - M.m), M.kappa**2 * (1 - M.m) / M.k)
            msg += " (pred on tau_f=0: diag(%s,%s))" % (mp.nstr(pred[0], 8), mp.nstr(pred[1], 8))
            pd = pd and abs(huu - pred[0]) < 1e-20 and abs(hvv - pred[1]) < 1e-20 and abs(huv) < 1e-20
        check(msg + " positive definite", pd)
    # periods of A in complex zeta: 2K'/kappa and 4iK/kappa
    zc = mp.mpc('0.31', '0.17')
    a0 = M.A_axis_complex(zc)
    a1 = M.A_axis_complex(zc + 2 * M.Kp / M.kappa)
    a2 = M.A_axis_complex(zc + 4j * M.K / M.kappa)
    check("  A(zeta) has periods 2K'/kappa and 4iK/kappa in complex zeta (devs %s, %s)" % (mp.nstr(abs(a1 - a0), 3), mp.nstr(abs(a2 - a0), 3)),
          abs(a1 - a0) < TOL and abs(a2 - a0) < TOL)
    print("     real period of A in zeta: 2K'/kappa = %s = L/(2N) = %s" % (mp.nstr(2 * M.Kp / M.kappa, 12), mp.nstr(M.L / (2 * M.N), 12)))
    # a complex zero of D on the axis, and A^2 there
    if M.geom == 'par':
        Pa = mp.cosh(M.u0) * mp.cosh(M.v0)
        cc = mp.sinh(M.u0) * mp.sinh(M.v0)
        zs = mp.asin(cc + Pa) / 2           # sin(2 zeta) = c + P: E = -P, D = 0
    else:
        lam0 = 1 / sn((M.u0 + M.v0) / 4, M.mg)**2
        # dn(i t | 1-m_g) = dc(t | m_g); solve dc(t|m_g) = sqrt(lambda0) for real t in (0, K(m_g))
        ts = mp.findroot(lambda tt: dn(tt, M.mg) / cn(tt, M.mg) - mp.sqrt(lam0), mp.ellipk(M.mg) / 2)
        zs = 2 * (1j * ts) - M.Kt           # tau_g = zeta/2 + K_t/2 = i t*
        lam, nu, mu = M.lnm(M.u0, M.v0, zs)
        print("     lambda0 = %s, nu0 = %s, mu(zeta*) = %s" % (mp.nstr(lam0, 12), mp.nstr(nu, 12), mp.nstr(mu, 12)))
    Dz0 = M.Dax(zs)
    Dz1 = mp.diff(M.Dax, zs)
    Az = M.A_axis_complex(zs)
    print("     zeta* = %s: D(zeta*) = %s, D'(zeta*) = %s, A(zeta*)^2 = %s" % (mp.nstr(zs, 12), mp.nstr(Dz0, 3), mp.nstr(Dz1, 10), mp.nstr(Az**2, 12)))
    check("  D has a simple zero at zeta* where A^2 is finite and nonzero (so A^2 = c D fails at zeta*)",
          abs(Dz0) < TOL and abs(Dz1) > mp.mpf('1e-6') and abs(Az) > mp.mpf('1e-6'))

print("ALL PASS" if ok else "SOME CHECK FAILED: a check was false or could not be decided (see FAIL lines); no conclusion")
sys.exit(0 if ok else 3)
