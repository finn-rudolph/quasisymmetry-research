"""M286 brief, first test: independent re-derivation of the identities behind M280's J2 shortcut
(B4.5_shear.md: Step B/(*), Step C and C_Phi, Step C' reduction, Lemma T step 1, D4 (i)/(ii), D5),
and a numerical check of D4 (i)/(ii) by finite differences of the family integrals along
theta0 + psi*theta1 at one closed shape. Written without reading M280's shear_algebra.py/shear_check.py."""
import sys
import sympy as sp
import mpmath as mp

ok = True
def check(name, expr):
    global ok
    e = sp.simplify(sp.together(sp.expand(expr)))
    good = (e == 0)
    ok &= good
    print(f"{'OK  ' if good else 'FAIL'} {name}" + ("" if good else f": {e}"))

rho, x, psi = sp.symbols('rho x psi', positive=True)
K0, P0, a0, K1, P1, a1, F0, F1 = sp.symbols('K0 P0 a0 K1 P1 a1 Phi0 Phi1', real=True)

# --- Step B polynomial (general strength) and (*) ---
polyB = (2*(K0 - P0*x/2)*(K0 - sp.Rational(3, 2)*P0*x) + 2*(K1 - P1*x/2)*(x*F0 - a0)
         - 2*F0 - (x*F1 - a1)*(K0 - P0*x/2))
coef = sp.Poly(sp.expand(polyB), x).all_coeffs()  # x^2, x^1, x^0
B2 = sp.Rational(3, 2)*P0**2 - P1*F0 + F1*P0/2
B1 = -4*K0*P0 + 2*K1*F0 + P1*a0 - F1*K0 - a1*P0/2
B0 = 2*K0**2 - 2*a0*K1 - 2*F0 + a1*K0
check("Step B x^2 coefficient", coef[0] - B2)
check("Step B x^1 coefficient", coef[1] - B1)
check("Step B x^0 coefficient", coef[2] - B0)
# derive polyB from d_rho Upsilon = 0 with the second derivatives of Step B
f = rho*(K0 - P0*rho**2/2)
psiz2 = rho**2*F0 - a0 - f**2
prr = K0 - sp.Rational(3, 2)*P0*rho**2 + rho*(K1 - P1*rho**2/2)*f
psiz_psirz = rho*(K1 - P1*rho**2/2)*psiz2            # psi_z * psi_{rho z}
dUps = 2*f*prr + 2*psiz_psirz - 2*rho*F0 - (rho**2*F1 - a1)*f
check("d_rho Upsilon / rho = Step B polynomial", dUps/rho - polyB.subs(x, rho**2))
# (*) in general strength: G^2 f_psi + f f_rho + (a1 - x Phi1) f/2 - rho Phi0 = rho/2 * polyB
Kp, Pp, ap, Fp = K0 + psi*K1, P0 + psi*P1, a0 + psi*a1, F0 + psi*F1
fpsi = rho*(Kp - Pp*rho**2/2)
G2 = rho**2*F0 - a0
star = G2*sp.diff(fpsi, psi).subs(psi, 0) + f*sp.diff(f, rho) + (a1 - rho**2*F1)*f/2 - rho*F0
check("(*) general strength = rho/2 * polyB", star - rho/2*polyB.subs(x, rho**2))

# --- unit strength objects ---
U = {F0: 1, F1: 0}
cfam = rho**2*Fp - ap - fpsi**2   # family cubic in rho (Phi frozen at 1 below)
c_u = (rho**2 - ap - fpsi**2)
G2u = rho**2 - a0
xi0 = f/G2u
c0 = c_u.subs(psi, 0)
# Lemma T step 1: d_psi c + xi0 d_rho c = -a1 c/G^2, using (*) to eliminate K1 (solve (*) coefficientwise)
sol = sp.solve([B2.subs(U), B1.subs(U), B0.subs(U)], [K1, P1, a1], dict=True)
print("solutions of (B) for (K1,P1,a1):", len(sol))
for s in sol:
    lhs = sp.diff(c_u, psi).subs(psi, 0) + xi0*sp.diff(c0, rho) + a1*c0/G2u
    check("Lemma T step 1 on (B)", lhs.subs(s))
    # D4(i): f_psi + d_rho(xi0 f) + a1 f/(2G^2) = sqrt(c) d_rho(-sqrt(c)/G^2)  (as c-rational identity)
    rhs = -sp.diff(c0, rho)/(2*G2u) + c0*sp.diff(G2u, rho)/G2u**2
    lhs = sp.diff(fpsi, psi).subs(psi, 0) + sp.diff(xi0*f, rho) + a1*f/(2*G2u)
    check("D4(i) integrand identity on (B)", (lhs - rhs).subs(s))
# D4(ii): g = A(psi)/rho, A = sqrt(a0 + psi a1): integrand = A' rho/G^2 + A rho (a0 P0 - 2K0)/G^4
A0 = sp.Symbol('A0', positive=True)
Apsi = sp.sqrt(A0**2 + psi*a1)
g = Apsi/rho
lhs = (sp.diff(g, psi) + sp.diff(xi0*g, rho) + a1/(2*G2u)*g).subs(psi, 0)
Ap = sp.diff(Apsi, psi).subs(psi, 0)
rhs = Ap*rho/G2u + A0*rho*(A0**2*P0 - 2*K0)/G2u**2
check("D4(ii) integrand identity (no (B) needed)", (lhs - rhs).subs(a0, A0**2))

# --- Step C: X log omega - l k on S0, general strength ---
# X x = 2 x U0/G^2, X(G^2) = Phi0 X x + x Phi1 - a1, l k = P0 x/G^2 + a U0/G^4 (normal balance, unit b^2=G^2/x)
# general strength: b^2(k - eta z) = P0 G with b^2 = G^2/x, eta = a/G^2, z = N log rho = U0/G -> l k = k/G
U0 = K0 - P0*x/2
G2x = x*F0 - a0
lk = P0*x/G2x + a0*U0/G2x**2
Xx = 2*x*U0/G2x
XG2 = F0*Xx + x*F1 - a1
Xlogw = Ap/A0 - Xx/(2*x) - XG2/(2*G2x)       # omega = A/(rho G)
integrand_C = (A0/(sp.sqrt(x)*sp.sqrt(G2x)))*(Xlogw - lk)*sp.sqrt(G2x)/sp.sqrt(x)   # omega(...)*dl/(dx/(2 sqrt c)) up to the 1/2 per arc
target_CPhi = ((Ap*F0 - F1*A0/2)*G2x + A0*(a0*P0 - 2*F0*K0))/G2x**2
check("Step C (C_Phi) integrand (two arcs, dx/sqrt c)", (integrand_C - target_CPhi).subs(a0, A0**2))

# --- Step C' reduction ---
l0 = 1/sp.sqrt(F0); r = F1/(2*F0)
tK0, tP0, ta0, tA0 = l0*K0, l0*P0, l0**2*a0, l0*A0
tK1, tP1, ta1, tA1 = K1 - r*K0, P1 - r*P0, l0*(a1 - 2*r*a0), Ap - r*A0
Fpos = {F0: sp.Symbol('F0p', positive=True)}
subsT = {K0: tK0, P0: tP0, a0: ta0, K1: tK1, P1: tP1, a1: ta1}
for nm, Bu, Bg in [("x^2", B2, B2), ("x^1", B1, B1), ("x^0", B0, B0)]:
    unit_t = Bu.subs(U).subs(subsT, simultaneous=True)
    check(f"C'(a) {nm}: Phi0*unit(tilde) = general", (F0*unit_t - Bg).subs(Fpos).subs(a0, A0**2))
c_gen = x*F0 - a0 - x*(K0 - P0*x/2)**2
c_t = x - ta0 - x*(tK0 - tP0*x/2)**2
check("C'(b) c~ = lambda0^2 c", (c_t - l0**2*c_gen).subs(Fpos))
# (c): integrand of (C) in tilde variables, with dx/sqrt(c~) = dx/(lambda0 sqrt c)
int_unit_t = (tA1*(x - ta0) + tA0*(ta0*tP0 - 2*tK0))/((x - ta0)**2)/l0   # /lambda0 from sqrt(c~)
check("C'(c) Theta'(C_Phi) = lambda0 * (C)[tilde]", (target_CPhi - l0*int_unit_t).subs(Fpos).subs(a0, A0**2))

# --- D5 algebra ---
s5 = sp.solve([B2.subs(U).subs({K1: 0, P1: sp.Rational(3, 2)*P0**2}),
               B1.subs(U).subs({K1: 0, P1: sp.Rational(3, 2)*P0**2, a1: -sp.Rational(3, 2)*a0*P0}),
               B0.subs(U).subs({K1: 0, a1: -sp.Rational(3, 2)*a0*P0})], [a0, K0], dict=True)
print("D5: real solutions with K1=0, (aP)_1=0:", [s for s in s5 if all(v.is_real for v in s.values())])

# --- numerical D4(i)/(ii) by finite differences along theta0 + psi theta1 (unit strength) ---
mp.mp.dps = 30
def shape(e):
    def C(v):
        w = lambda t: 1/mp.sqrt(1 + e*mp.cos(t) + v)
        return v + 2*e*mp.quad(lambda t: mp.cos(t)*w(t), [0, mp.pi])/mp.quad(w, [0, mp.pi])
    v = mp.findroot(C, e)
    m = mp.mpf(1); L = 1/mp.sqrt(e**2 + v + v**2/4)
    return dict(K=L*(1 - v/2), P=2*L/m, a=m*L**2*v*(1 - e**2), e=e, v=v)
def roots(K, P, a):
    rs = sorted([r.real for r in mp.polyroots([-P**2/4, K*P, 1 - K**2, -a], maxsteps=200, extraprec=60)])
    return rs[1], rs[2]
def fam_int(K, P, a, h):   # int_{x-}^{x+} h(x) dx / sqrt(c), via x = m(1+e cos t)
    xm, xp = roots(K, P, a); m = (xm + xp)/2; e = (xp - xm)/(2*m)
    x0 = -(4*a/P**2)/(xm*xp)   # third root: x0*xm*xp = -4a/P^2
    # x = m(1+e cos t):  dx/sqrt(c) = 2 dt/(P sqrt(x - x0))
    return mp.quad(lambda t: h(m*(1 + e*mp.cos(t)))*2/(P*mp.sqrt(m*(1 + e*mp.cos(t)) - x0)), [0, mp.pi])
for e in [mp.mpf('0.3'), mp.mpf('0.5'), mp.mpf('0.85')]:
    s = shape(e); K, P, a = s['K'], s['P'], s['a']
    S1 = sp.solve([B2.subs(U), B1.subs(U), B0.subs(U)], [K1, P1, a1], dict=True)[0]
    th1 = [mp.mpf(str(sp.N(S1[q].subs({K0: str(K), P0: str(P), a0: str(a)}), 40))) for q in (K1, P1, a1)]
    I = lambda d: fam_int(K + d*th1[0], P + d*th1[1], a + d*th1[2], lambda X: (K + d*th1[0]) - (P + d*th1[1])*X/2)
    Th = lambda d: mp.sqrt(a + d*th1[2])*fam_int(K + d*th1[0], P + d*th1[1], a + d*th1[2], lambda X: 1/X)
    hh = mp.mpf('1e-8')
    dI = (I(hh) - I(-hh))/(2*hh); dTh = (Th(hh) - Th(-hh))/(2*hh)
    A = mp.sqrt(a); Apr = th1[2]/(2*A)
    I1 = fam_int(K, P, a, lambda X: 1/(X - a)); I2 = fam_int(K, P, a, lambda X: 1/(X - a)**2)
    C = Apr*I1 + A*(a*P - 2*K)*I2
    print(f"e={mp.nstr(e,3)}: I(theta0)={mp.nstr(I(0),3)}  dI/dpsi={mp.nstr(dI,3)}  dTheta_fam/dpsi={mp.nstr(dTh,12)}  (C)={mp.nstr(C,12)}  rel.diff={mp.nstr(abs(dTh-C)/abs(C),3)}")
    ok &= abs(dI) < 1e-12 and abs(dTh - C) < 1e-10*abs(C)
print("ALL OK" if ok else "SOME FAILED")
sys.exit(0 if ok else 1)
