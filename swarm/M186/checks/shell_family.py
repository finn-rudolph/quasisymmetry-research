"""M186 check 1: isodynamic rotational shells (shells.md, sections 1-2), from first principles.

Part A (exact, sympy): the compatibility 2 c f_psi - f c_psi - c_rho = 0 of
    psi_rho = f = rho (K - P x/2),  psi_Z^2 = c = x Phi - a - f^2,  x = rho^2,
as a polynomial in x gives three profile ODEs; with Phi = 1 they are
    P' = 3P^2/2,  2K' + a P' - a' P/2 = 4 K P,  a K' - a' K/2 = K^2 - 1.
Also: Delta^* psi = -x p' - a'/2 with P = p' + Phi'/2, the root parametrization (2),
and e' = 0 at a point contradicts the ODEs.
Part B (numerical, mpmath 30 digits): v(e), closure, return angle (3) against a direct
quadrature of the meridian, monotonicity of Theta(e), and d e/d psi != 0 along the ODE flow.
"""
import sympy as sp
import mpmath as mp

out = []
def say(*a):
    s = " ".join(str(x) for x in a)
    print(s); out.append(s)

# ---------------- Part A ----------------
x, psi = sp.symbols('x psi')
K = sp.Function('K')(psi); P = sp.Function('P')(psi); a = sp.Function('a')(psi); Phi = sp.Function('Phi')(psi)
rho = sp.sqrt(x)
f = rho*(K - P*x/2)
c = x*Phi - a - f**2
# d/d rho at fixed psi = 2 rho d/dx
comp = 2*c*sp.diff(f, psi) - f*sp.diff(c, psi) - 2*rho*sp.diff(c, x)
poly = sp.Poly(sp.expand(sp.simplify(comp/(2*rho))), x)
coeffs = poly.all_coeffs()[::-1]   # x^0, x^1, x^2
say("A1 degree in x of compatibility/(2 rho):", poly.degree())
E = [sp.simplify(cf) for cf in coeffs]
for i, e_ in enumerate(E):
    say("   coefficient of x^%d:" % i, e_)
# normalized Phi = 1
En = [sp.simplify(e_.subs(Phi, 1).doit()) for e_ in E]
Kp, Pp, ap = sp.symbols('Kp Pp ap')
sub = {sp.Derivative(K, psi): Kp, sp.Derivative(P, psi): Pp, sp.Derivative(a, psi): ap}
En = [sp.expand(e_.subs(sub)) for e_ in En]
Ks, Ps, as_ = sp.symbols('K P a')
En = [e_.subs({K: Ks, P: Ps, a: as_}) for e_ in En]
claimed = [as_*Kp - ap*Ks/2 - (Ks**2 - 1), 2*Kp + as_*Pp - ap*Ps/2 - 4*Ks*Ps, Pp - sp.Rational(3, 2)*Ps**2]
sol = sp.solve(En, [Kp, Pp, ap], dict=True)
solc = sp.solve(claimed, [Kp, Pp, ap], dict=True)
say("A2 normalized ODEs solved for (K',P',a') agree with shells.md:",
    all(sp.simplify(sol[0][v] - solc[0][v]) == 0 for v in (Kp, Pp, ap)), "| unique:", len(sol) == 1)
say("   K' =", sp.factor(sol[0][Kp]), "| a' =", sp.factor(sol[0][ap]))
det = sp.Matrix([[sp.diff(e_, v) for v in (Kp, ap)] for e_ in claimed[:2]]).det()
say("A3 determinant of (E0,E1) in (K',a'):", sp.factor(det), " (shells.md: -K + aP/2 up to a factor)")
# e' = 0 => K' = 0 and (aP)' = 0
eqs = [c_.subs({Kp: 0, ap: -as_*Pp/Ps}) for c_ in claimed]
s2 = sp.solve(eqs, [Pp, as_, Ks], dict=True)
say("A4 solutions with K'=0, (aP)'=0:", s2, " -> real?", [all(v.is_real for v in d.values()) for d in s2])
g = sp.groebner([sp.numer(sp.together(e_)) for e_ in eqs] + [Ps*sp.Symbol('t') - 1], Pp, as_, sp.Symbol('t'), Ks, Ps, order='lex')
say("   elimination ideal contains:", [sp.factor(p) for p in g.exprs if p.free_symbols <= {Ks}])
# Grad-Shafranov value
rr, Z = sp.symbols('rho Z', positive=True)
# on a monotone arc: Delta^* psi = f_rho + f f_psi ... use psi_rr = f_rho + f f_psi, psi_ZZ = (c_psi)/2
frho = rr*(K - P*rr**2/2); crho = rr**2*Phi - a - frho**2
dstar = sp.diff(frho, rr) + frho*sp.diff(frho, psi) - frho/rr + sp.diff(crho, psi)/2
say("A5 Delta^* psi + x p' + a'/2 with P = p'+Phi'/2:",
    sp.simplify(dstar - (rr**2*sp.diff(Phi, psi) - sp.diff(a, psi))/2), " =? f_rho - f/rho :",
    sp.simplify(sp.diff(frho, rr) - frho/rr + rr**2*P), "(so Delta^* psi = -x(P - Phi'/2) - a'/2)")
# root parametrization (2)
m, e, v = sp.symbols('m e v', positive=True)
L = 1/sp.sqrt(e**2 + v + v**2/4)
Pv = 2*L/m; Kv = L*(1 - v/2); av = m*L**2*v*(1 - e**2)
cub = x - av - x*(Kv - Pv*x/2)**2
target = -(Pv**2/4)*(x + m*v)*(x - m*(1 - e))*(x - m*(1 + e))
say("A6 cubic c(x) equals -(P^2/4)(x+mv)(x-m(1-e))(x-m(1+e)):", sp.simplify(sp.expand(cub - target)) == 0)

# ---------------- Part B ----------------
mp.mp.dps = 30
def avg(fun, e_, v_):
    w = lambda t: (1 + e_*mp.cos(t) + v_)**(-0.5)
    return mp.quad(lambda t: fun(t)*w(t), [0, mp.pi])/mp.quad(w, [0, mp.pi])
def vof(e_):
    g = lambda v_: v_ + 2*e_*avg(mp.cos, e_, v_)
    return mp.findroot(g, e_, tol=1e-28)
def theta(e_, v_=None):
    v_ = vof(e_) if v_ is None else v_
    return mp.sqrt(v_*(1 - e_**2))*mp.quad(lambda t: 1/((1 + e_*mp.cos(t))*mp.sqrt(1 + e_*mp.cos(t) + v_)), [0, mp.pi])
say("B1  e      v(e)            v/(2e)     Theta(e)        dTheta/de (central diff)")
prev = None; mono = True
for ee in [mp.mpf(k)/20 for k in range(1, 20)]:
    vv = vof(ee); th = theta(ee, vv)
    dth = (theta(ee + mp.mpf(10)**-8) - theta(ee - mp.mpf(10)**-8))/(2*mp.mpf(10)**-8)
    say("    %s  %s  %s  %s  %s" % (mp.nstr(ee, 3), mp.nstr(vv, 12), mp.nstr(vv/(2*ee), 6), mp.nstr(th, 12), mp.nstr(dth, 8)))
    mono = mono and 0 < vv < 2*ee and dth > 0 and (prev is None or th > prev); prev = th
say("B1 0 < v < 2e, Theta increasing, dTheta/de > 0 on the grid:", mono)
# direct meridian: integrate the two graphs and the toroidal advance; closure and return angle
def direct(e_, m_=mp.mpf(1)):
    v_ = vof(e_); L_ = (e_**2 + v_ + v_**2/4)**(-0.5)
    P_ = 2*L_/m_; K_ = L_*(1 - v_/2); a_ = m_*L_**2*v_*(1 - e_**2)
    cc = lambda X: X - a_ - X*(K_ - P_*X/2)**2
    xm, xp = m_*(1 - e_), m_*(1 + e_)
    # x = xm + (xp-xm) sin^2(s): removes the endpoint singularities
    X = lambda s: xm + (xp - xm)*mp.sin(s)**2
    dX = lambda s: 2*(xp - xm)*mp.sin(s)*mp.cos(s)
    # dZ/drho = -+ f/sqrt(c), drho = dx/(2 rho):  Delta Z on one arc = int (K - P x/2)/ (2 sqrt c) dx
    dZ = mp.quad(lambda s: (K_ - P_*X(s)/2)/(2*mp.sqrt(cc(X(s))))*dX(s), [0, mp.pi/2])
    adv = 2*mp.quad(lambda s: mp.sqrt(a_)/(2*X(s)*mp.sqrt(cc(X(s))))*dX(s), [0, mp.pi/2])
    reg = min(xm - a_, xp - a_)
    return dZ, adv, reg, (K_, P_, a_)
for ee in [mp.mpf(1)/5, mp.mpf(1)/2, mp.mpf(4)/5]:
    dZ, adv, reg, prof = direct(ee)
    say("B2 e=%s: half-circuit Delta Z = %s, advance(direct) - Theta(3) = %s, min(x_pm - a) = %s"
        % (mp.nstr(ee, 3), mp.nstr(dZ, 5), mp.nstr(adv - theta(ee), 5), mp.nstr(reg, 6)))
# ODE flow: e(psi) along the normalized profile equations, starting on the closed family
def rhs(psi_, y):
    K_, P_, a_ = y
    Kp_ = sol[0][Kp].subs({Ks: K_, Ps: P_, as_: a_}); ap_ = sol[0][ap].subs({Ks: K_, Ps: P_, as_: a_})
    return [mp.mpf(sp.N(Kp_, 30)), mp.mpf(3)/2*P_**2, mp.mpf(sp.N(ap_, 30))]
def e_of(K_, P_, a_):
    # roots of -(P^2/4) x^3 + K P x^2 + (1-K^2) x - a
    r = sorted(mp.polyroots([-(P_**2)/4, K_*P_, 1 - K_**2, -a_], maxsteps=200, extraprec=200), key=lambda z: mp.re(z))
    return (mp.re(r[2]) - mp.re(r[1]))/(mp.re(r[2]) + mp.re(r[1])), [mp.im(z) for z in r]
for ee in [mp.mpf(1)/5, mp.mpf(1)/2, mp.mpf(4)/5]:
    _, _, _, (K0, P0, a0) = direct(ee)
    hstep = mp.mpf(10)**-6
    sol_p = mp.odefun(lambda t, y: rhs(t, y), 0, [K0, P0, a0])
    y0 = [K0, P0, a0]; d0 = rhs(0, y0); hh = mp.mpf(10)**-12
    ep, _ = e_of(*[y0[i] + hh*d0[i] for i in range(3)]); em, _ = e_of(*[y0[i] - hh*d0[i] for i in range(3)])
    hstep_fd = hh
    # closure must persist: check v+2e<cos> along the flow
    Kq, Pq, aq = sol_p(hstep)
    r = sorted([mp.re(z) for z in mp.polyroots([-(Pq**2)/4, Kq*Pq, 1 - Kq**2, -aq], maxsteps=200, extraprec=200)])
    mq = (r[1] + r[2])/2; eq = (r[2] - r[1])/(r[2] + r[1]); vq = -r[0]/mq
    clos = vq + 2*eq*avg(mp.cos, eq, vq)
    say("B3 e=%s: de/dpsi = %s (normalized flux, m=1); closure defect after a flux step 1e-6: %s"
        % (mp.nstr(ee, 3), mp.nstr((ep - em)/(2*hstep_fd), 10), mp.nstr(clos, 3)))
open(__file__.replace('.py', '.txt'), 'w').write("\n".join(out) + "\n")
