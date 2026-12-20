"""M286: independent checks of M280's shear route (B4.5_shear.md).

Written from M286's own derivations (J2_leanready.md), not from M280's or the brief's scripts.

Part A (sympy, exact): the identities of Steps A, B, C, C', Lemma T, D4, D5, derived here from the
  definitions (not copied from the displayed formulas), then compared with M280's displayed formulas.
Part B (numerical, mpmath 40 digits): an axisymmetric Grad-Shafranov 3-jet on the family meridian,
  in normal coordinates (n,t) around S_0.  No first integral kappa, no (N), no (F1)-(F3) used to build it.
  B1: X F = F_1/psi_1 is constant (= Phi_1) on S_0 for every a_1 (order-two consistency).
  B2: the order-three condition (F_2 - Phi_1 psi_2)/psi_1^2 = const holds iff a_1 = a_1* of (B),
      and then Phi_2 matches the x^2 equation of (B); X kappa is constant = K_1 of (B) (Step A).
Part C (numerical): Theta(s) = closed-curve integral of A/(rho|grad psi|) dl computed DIRECTLY on the level
  curves {psi = s} of the jet polynomial, central differences in s, against (C_Phi) in general strength
  (Phi_0 != 1, Phi_1 != 0), for several a_1; and, at a_1 = a_1*, against lambda_0 * D Theta_fam . theta_1
  (family return angle with numerically computed roots).  Tests Step C, C' and D4(ii) without the
  transport formula X dl = -l k dl.
Exit status 0 if all pass, 3 if a check fails.
"""
import sys
import sympy as sp
import mpmath as mp

FAIL = []


def ok(name, cond, extra=""):
    print(("OK   " if cond else "FAIL ") + name + (("  " + extra) if extra else ""))
    if not cond:
        FAIL.append(name)


# ----------------------------------------------------------------------------------------------
# Part A: exact identities
# ----------------------------------------------------------------------------------------------
print("== Part A: exact identities")
rho, z, x = sp.symbols('rho z x', positive=True)
Phi0, Phi1, Phi2 = sp.symbols('Phi0 Phi1 Phi2', real=True)
K0, K1, P0, P1, a0, a1, A0, A1 = sp.symbols('K0 K1 P0 P1 a0 a1 A0 A1', real=True)

# A1: vertical force balance gives B.grad kappa = -r_z/2 - E_z, E = grad_B B - grad(p+F/2)
psi = sp.Function('psi')(rho, z)
pc = sp.symbols('p1:4'); Ac = sp.symbols('Ac0:3')
pfun = lambda q: pc[0]*q + pc[1]*q**2/2 + pc[2]*q**3/6          # generic cubic pressure profile
Afun = lambda q: Ac[0] + Ac[1]*q + Ac[2]*q**2/2                 # generic quadratic A
PhiPoly = lambda q: Phi0 + Phi1 * q + Phi2 * q**2 / 2
Bv = (sp.diff(psi, z) / rho, Afun(psi) / rho, -sp.diff(psi, rho) / rho)   # (B_rho, B_phi, B_z)
F = Bv[0]**2 + Bv[1]**2 + Bv[2]**2
r = F - PhiPoly(psi)
Bgrad = lambda f: Bv[0] * sp.diff(f, rho) + Bv[2] * sp.diff(f, z)          # B.grad on invariant f
Ez = Bgrad(Bv[2]) - sp.diff(pfun(psi) + F / 2, z)                          # (grad_B B)_z - d_z(p+F/2)
qq = sp.Symbol('qq')
Ppsi = (sp.diff(pfun(qq), qq) + sp.diff(PhiPoly(qq), qq) / 2).subs(qq, psi)
kappa = sp.diff(psi, rho) / rho + Ppsi * rho**2 / 2
lhs = Bgrad(kappa) + sp.diff(r, z) / 2 + Ez
ok("(A1): B.grad kappa = -d_z r/2 - E_z identically", sp.simplify(sp.expand(lhs)) == 0)

# [X,B] psi = 0 (so [X,B] is tangent to the levels): X = grad psi/G^2 acting on invariant functions
G2 = sp.diff(psi, rho)**2 + sp.diff(psi, z)**2
Xop = lambda f: (sp.diff(psi, rho) * sp.diff(f, rho) + sp.diff(psi, z) * sp.diff(f, z)) / G2
comm_psi = Xop(Bgrad(psi)) - Bgrad(Xop(psi))
ok("[X,B]psi = 0", sp.simplify(comm_psi) == 0)

# Step B: Upsilon_rho on S_0 with psi_rho = rho U0, psi_z^2 = c, and psi_rhorho, psi_rhoz from (A2)
U0 = K0 - P0 * x / 2
# jets at a point of S_0: psi=0, psi_rho=f, psi_z=w, psi_rr, psi_rz unknown -> from Xi zero 1-jet
f0, w0, prr, prz = sp.symbols('f0 w0 prr prz', real=True)
# Xi = psi_rho - rho*(K0 + K1 psi - (P0 + P1 psi) rho^2/2); differentiate symbolically
Xi = sp.diff(psi, rho) - rho * (K0 + K1 * psi - (P0 + P1 * psi) * rho**2 / 2)
jet = {sp.Derivative(psi, (rho, 2)): prr, sp.Derivative(psi, rho, z): prz, sp.Derivative(psi, z, rho): prz,
       sp.Derivative(psi, rho): f0, sp.Derivative(psi, z): w0}
def onS0(ex):
    return ex.xreplace(jet).xreplace({psi: 0})
Xi_r = onS0(sp.diff(Xi, rho))
Xi_z = onS0(sp.diff(Xi, z))
sol = sp.solve([Xi_r, Xi_z], [prr, prz], dict=True)[0]
a2s = sp.Symbol('a2s')
afun = lambda q: a0 + a1*q + a2s*q**2/2
Ups = sp.diff(psi, rho)**2 + sp.diff(psi, z)**2 - rho**2 * (Phi0 + Phi1 * psi) + afun(psi)
Ups_r = onS0(sp.diff(Ups, rho)).subs(sol)
cpoly = rho**2 * Phi0 - a0 - rho**2 * (K0 - P0 * rho**2 / 2)**2
Ups_r = sp.expand(Ups_r.subs(f0, rho * (K0 - P0 * rho**2 / 2)))
Ups_r = sp.expand(Ups_r.subs(w0**2, cpoly))
ok("Step B: Upsilon_rho has no odd power of psi_z left", not Ups_r.has(w0))
polyB = sp.expand(sp.cancel(Ups_r / rho))
polyB = sp.expand(polyB.subs(rho, sp.sqrt(x)))
ok("Step B: Upsilon_rho/rho is a polynomial in x", sp.Poly(polyB, x).degree() == 2)
coef = sp.Poly(polyB, x).all_coeffs()[::-1]          # c0, c1, c2
M280_B = [2*K0**2 - 2*a0*K1 - 2*Phi0 + a1*K0,
          -4*K0*P0 + 2*K1*Phi0 + P1*a0 - Phi1*K0 - sp.Rational(1, 2)*a1*P0,
          sp.Rational(3, 2)*P0**2 - P1*Phi0 + sp.Rational(1, 2)*Phi1*P0]
# M280 writes the polynomial as 2U0(K0-3P0x/2)+2(K1-P1x/2)(xPhi0-a0)-2Phi0-(xPhi1-a1)U0; its x^2
# coefficient is -(3/2P0^2 - P1Phi0 + Phi1P0/2)... compare up to the sign M280 uses for each line
for i, name in enumerate(["x^0", "x^1", "x^2"]):
    d1 = sp.simplify(coef[i] - M280_B[i]); d2 = sp.simplify(coef[i] + M280_B[i])
    ok(f"Step B coefficient {name} = +-M280 (B)", d1 == 0 or d2 == 0,
       "sign +" if d1 == 0 else "sign -")
# M280's displayed polynomial (unit or general) equals mine
polyM = sp.expand(2*U0*(K0 - sp.Rational(3, 2)*P0*x) + 2*(K1 - P1*x/2)*(x*Phi0 - a0) - 2*Phi0
                  - (x*Phi1 - a1)*U0)
ok("Step B polynomial = M280's displayed polynomial", sp.expand(polyB - polyM) == 0)

# unit strength (B) vs M181 profile ODEs: P'=3P^2/2, 2K'+aP'-a'P/2=4KP, aK'-a'K/2=K^2-1
unit = {Phi0: 1, Phi1: 0}
cu = [sp.expand(c.subs(unit)) for c in coef]
M181 = [a0*K1 - a1*K0/2 - (K0**2 - 1), 2*K1 + a0*P1 - a1*P0/2 - 4*K0*P0, P1 - sp.Rational(3, 2)*P0**2]
for i in range(3):
    q = sp.simplify(cu[i] / M181[i])
    ok(f"unit (B) x^{i} is a constant multiple of the M181 ODE", q.is_number, f"factor {q}")

# (B'): eliminate K1, P1 (unit)
solK1P1 = sp.solve([cu[0], cu[2]], [K1, P1], dict=True)[0]
Bp = sp.expand(cu[1].subs(solK1P1) * a0)
a1star_unit = sp.solve(Bp, a1)[0]
Bprime = a1 * (a0*P0 - 2*K0) - (4*K0**2 - 4 - 8*a0*K0*P0 + 3*a0**2*P0**2)
ok("(B') = M280's (B')", sp.simplify(Bprime.subs(a1, a1star_unit)) == 0)

# Step C: from (F1)-(F3) in general strength
G2s = x * Phi0 - a0
Xx = 2 * x * U0 / G2s                                   # F1
XG2 = Phi0 * Xx + x * Phi1 - a1                         # F2
lk = P0 * x / G2s + a0 * U0 / G2s**2                     # F3 from (N)
A1s = a1 / (2 * A0)                                      # A'(0), a = A^2
Xlogomega = A1s / A0 - Xx / (2 * x) - XG2 / (2 * G2s)   # omega = A/(rho G)
# (X omega - l k omega) dl over two arcs: omega dl = A/(rho G) * G dx/(2 rho sqrt c) = A dx/(2x sqrt c); two arcs
# => Theta' = int (Xlog omega - lk) * A/x dx/sqrt c ;  M280's (C_Phi) integrand times sqrt c:
CPhi = ((A1s*Phi0 - Phi1*A0/2)*(x*Phi0 - a0) + A0*(a0*P0 - 2*Phi0*K0)) / (x*Phi0 - a0)**2
mine = sp.simplify((Xlogomega - lk) * A0 / x)
ok("Step C: (X log omega - l k) A/x = M280's (C_Phi) integrand", sp.simplify((mine - CPhi).subs(a0, A0**2)) == 0)
Cunit = sp.simplify(CPhi.subs({Phi0: 1, Phi1: 0}))
ok("(C) unit: integrand = A' /(x-a) + A(aP-2K)/(x-a)^2",
   sp.simplify((Cunit - (A1s/(x - a0) + A0*(a0*P0 - 2*K0)/(x - a0)**2)).subs(a0, A0**2)) == 0)

# C': reduction to unit strength by algebra
l0 = 1 / sp.sqrt(Phi0); rr = Phi1 / (2 * Phi0)
Phi0p = sp.Symbol('Phi0p', positive=True)
tl = {K0: l0*K0, P0: l0*P0, a0: l0**2*a0, A0: l0*A0, K1: K1 - rr*K0, P1: P1 - rr*P0,
      a1: l0*(a1 - 2*rr*a0)}
for i in range(3):
    gen = coef[i]; un = cu[i].subs(tl, simultaneous=True)
    ok(f"C'(a) x^{i}: Phi0 * unit(tilde) = general", sp.simplify((Phi0*un - gen).subs(Phi0, Phi0p)) == 0)
c_gen = x*Phi0 - a0 - x*U0**2
c_unit_tl = (x - a0 - x*(K0 - P0*x/2)**2).subs(tl, simultaneous=True)
ok("C'(b) c~ = lambda0^2 c", sp.simplify((c_unit_tl - l0**2 * c_gen).subs(Phi0, Phi0p)) == 0)
# C'(c): integrand of (C_Phi) dx/sqrt(c)  vs  lambda0 * integrand of (C)[tilde] dx/sqrt(c~)
#   sqrt(c~) = lambda0 sqrt(c)  =>  need  CPhi = lambda0 * Cunit[tilde] / lambda0 = Cunit[tilde]
A1tl = A1 - rr*A0     # tilde A' ; check consistency with a1 tilde
ok("C'(c) tilde A' = (tilde a1)/(2 tilde A0) when a1 = 2 A0 A'",
   sp.simplify((l0*(2*A0*A1 - 2*rr*A0**2) / (2*l0*A0) - A1tl)) == 0)
Kt_, Pt_, at_, At_ = l0*K0, l0*P0, l0**2*a0, l0*A0
Cun_tl = A1tl/(x - at_) + At_*(at_*Pt_ - 2*Kt_)/(x - at_)**2
CPhiA = CPhi.subs(a1, 2*A0*A1)
ok("C'(c) (C_Phi) dx/sqrt c = lambda0 (C)[tilde] dx/sqrt c~",
   sp.simplify((CPhiA - Cun_tl).subs(a0, A0**2).subs(Phi0, Phi0p)) == 0)

# Lemma T step 1 and D4 (unit strength, rho variable)
rh, ps = sp.symbols('rh ps', positive=True)
Kp = K0 + ps*K1; Pp = P0 + ps*P1; ap = a0 + ps*a1
f = rh*(Kp - Pp*rh**2/2); G2r = rh**2 - ap; cr = G2r - f**2
fz = f.subs(ps, 0); G2z = G2r.subs(ps, 0); cz = cr.subs(ps, 0)
star = (G2z*sp.diff(f, ps) + f*sp.diff(f, rh) + a1*f/2 - rh).subs(ps, 0)
ok("Lemma T (*) = rho/2 * unit polynomial of Step B",
   sp.expand(star - rh/2*polyB.subs(unit).subs(x, rh**2)) == 0)
xi0 = fz / G2z
redK1 = solK1P1  # (B) unit: K1,P1 as functions of (K0,P0,a0,a1); a1 free; plus (B') on a1
def onB(ex):
    return sp.simplify(sp.expand(ex.subs(redK1)).subs(a1, a1star_unit))
s1 = (sp.diff(cr, ps)).subs(ps, 0) + xi0*sp.diff(cz, rh) + a1*cz/G2z
ok("Lemma T step 1: d_psi c + xi0 d_rho c = -a1 c/G^2 on (B)", onB(s1) == 0)
d4i = sp.diff(f, ps).subs(ps, 0) + sp.diff(xi0*fz, rh) + a1*fz/(2*G2z) - sp.sqrt(cz)*sp.diff(-sp.sqrt(cz)/G2z, rh)
ok("D4(i) integrand identity on (B)", onB(d4i) == 0)
A0p = sp.Symbol('A0p', positive=True)
apA = A0p**2 + ps*a1
g = sp.sqrt(apA)/rh
xi0A = xi0.subs(a0, A0p**2); G2rA = G2r.subs(a0, A0p**2); G2zA = G2z.subs(a0, A0p**2)
d4ii = (sp.diff(g, ps) + sp.diff(xi0A*g, rh) + a1*g/(2*G2rA)).subs(ps, 0) \
       - (a1/(2*A0p)*rh/G2zA + A0p*rh*(A0p**2*P0 - 2*K0)/G2zA**2)
ok("D4(ii) integrand identity (no (B) needed)", sp.simplify(d4ii) == 0)

# D5
e1v1 = sp.solve([cu[0].subs({K1: 0, a1: -a0*P1/P0}), cu[1].subs({K1: 0, a1: -a0*P1/P0}),
                 cu[2].subs({K1: 0, a1: -a0*P1/P0})], [P1, a0, K0], dict=True)
ok("D5: K1=0, (aP)_1=0 and unit (B) have no real solution with P0 != 0",
   all(any(sp.im(sp.N(v.subs(P0, 1))) != 0 for v in s.values()) for s in e1v1), f"{e1v1}")

# ----------------------------------------------------------------------------------------------
# Part B, C: numerics on the family meridian
# ----------------------------------------------------------------------------------------------
mp.mp.dps = 40
print("== Parts B, C: GS jets on the family meridian; direct return angle on level curves")

t, n = sp.symbols('t n', real=True)
e_, m_, v_, F0_, F1_, a1_, p2_, a2_, c3_, P1_ = sp.symbols('e m v F0 F1 a1n p2 a2 c3 P1n', real=True)
Ls = (e_**2 + v_ + v_**2/4)**sp.Rational(-1, 2)
Kt = Ls*(1 - v_/2); Pt = 2*Ls/m_; at = m_*Ls**2*v_*(1 - e_**2)
sq = sp.sqrt(F0_)
K0g, P0g, a0g = Kt*sq, Pt*sq, at*F0_               # general-strength data with the same cubic up to scale
u = 1 + e_*sp.cos(t)
rho0 = sp.sqrt(m_*u); x0 = m_*u
rt = sp.diff(rho0, t)
zt = sp.sqrt(m_)/2*(1 - v_/2 - u)/sp.sqrt(u + v_)
h = sp.sqrt(rt**2 + zt**2)
Tr, Tz = rt/h, zt/h
Nr, Nz = zt/h, -rt/h
kap = (sp.diff(Tr, t)*Nr + sp.diff(Tz, t)*Nz)/h        # dT/dl = kap N  (k of J1: grad_T T = k N)
psi1 = sp.sqrt(F0_*x0 - a0g)
p1 = P0g - F1_/2
# GS: Delta* psi = -x p'(psi) - a'(psi)/2, Delta* = Lap_2 - (1/rho) d_rho ; normal coords metric dn^2 + H^2 dt^2
Hh = h*(1 - kap*n)
psi2 = (kap*psi1 + psi1*Nr/rho0 - x0*p1 - a1_/2)/2
PSI = psi1*n + psi2*n**2 + c3_*n**3
psin = sp.diff(PSI, n); psit = sp.diff(PSI, t)
lap = (sp.diff(Hh*psin, n) + sp.diff(psit/Hh, t))/Hh
psirho = psin*Nr + psit/Hh*Tr
rhon = rho0 + n*Nr
gs = lap - psirho/rhon + rhon**2*(p1 + p2_*PSI) + (a1_ + a2_*PSI)/2
gs0 = gs.subs(n, 0)
gs1 = sp.diff(gs, n).subs(n, 0)
c3sol = -gs1.subs(c3_, 0) / sp.diff(gs1, c3_)

par_syms = (e_, m_, v_, F0_, F1_, a1_, p2_, a2_)
lam = lambda ex: sp.lambdify((t,) + par_syms, ex, modules='mpmath', cse=True)
f_gs0 = lam(gs0)
f_c3 = lam(c3sol)
# F to second order in n
gradpsi2 = psin**2 + psit**2/Hh**2
aofpsi = a0g + a1_*PSI + a2_*PSI**2/2
Fexpr = (gradpsi2 + aofpsi)/rhon**2
F0c = Fexpr.subs(n, 0); F1c = sp.diff(Fexpr, n).subs(n, 0); F2c = sp.diff(Fexpr, n, 2).subs(n, 0) / 2
f_F0 = lam(F0c); f_F1 = lam(F1c / psi1)
F2c_c3 = F2c   # contains c3
f_F2 = sp.lambdify((t,) + par_syms + (c3_,), (F2c - F1_*psi2)/psi1**2, modules='mpmath', cse=True)
# X kappa on S_0: kappa = psi_rho/rho + P(psi) x/2 with P = P0 + P1 psi; X kappa = kappa_n/psi_1 at n=0
kapf = psirho/rhon + (P0g + P1_*PSI)*rhon**2/2
kap_n = sp.diff(kapf, n).subs(n, 0)
f_Xk = sp.lambdify((t,) + par_syms + (P1_,), kap_n/psi1, modules='mpmath', cse=True)
f_Nrchk = lam(Nr - rho0*(K0g - P0g*x0/2)/psi1)
# level-curve quantities
f_rho0, f_Nr, f_h, f_kap, f_psi1, f_psi2 = [lam(q) for q in (rho0, Nr, h, kap, psi1, psi2)]


def closure_v(e):
    Ifun = lambda v: mp.quad(lambda tt: (1 - v/2 - (1 + e*mp.cos(tt)))/mp.sqrt(1 + e*mp.cos(tt) + v), [0, mp.pi])
    return mp.findroot(Ifun, 0.5*e)


def shape(e, m, v, F0):
    L = (e**2 + v + v**2/4)**(-0.5)
    Ku, Pu, au = L*(1 - v/2), 2*L/m, m*L**2*v*(1 - e**2)
    return dict(Ku=Ku, Pu=Pu, au=au, K0=Ku*mp.sqrt(F0), P0=Pu*mp.sqrt(F0), a0=au*F0)


# (B) is linear in (K1, P1, a1): M (K1,P1,a1)^T = rhs, entries polynomial in (K0,P0,a0,Phi0,Phi1).
# Run 1 solved it with sp.solve on sympy Floats; sp.solve recasts Floats as rationals by default, which
# kept only ~16 digits (all a1* failures of j2_check.txt).  Solve in mpmath at the working precision.
_Bmat, _Brhs = sp.linear_eq_to_matrix(coef, [K1, P1, a1])
_Bargs = (K0, P0, a0, Phi0, Phi1)
assert set().union(*[c.free_symbols for c in coef]) <= set(_Bargs) | {K1, P1, a1}, "unexpected symbol in (B)"
_fBmat = [[sp.lambdify(_Bargs, _Bmat[i, j], modules='mpmath') for j in range(3)] for i in range(3)]
_fBrhs = [sp.lambdify(_Bargs, _Brhs[i], modules='mpmath') for i in range(3)]
_fBres = [sp.lambdify(_Bargs + (K1, P1, a1), c, modules='mpmath') for c in coef]


def a1star_general(d, F0, F1):
    # solve general (B) for (K1, P1, a1) in mpmath
    args = (d['K0'], d['P0'], d['a0'], F0, F1)
    M = mp.matrix([[_fBmat[i][j](*args) for j in range(3)] for i in range(3)])
    b = mp.matrix([_fBrhs[i](*args) for i in range(3)])
    sol = mp.lu_solve(M, b)
    out = {K1: sol[0], P1: sol[1], a1: sol[2]}
    res = max(abs(f(*args, sol[0], sol[1], sol[2])) for f in _fBres)
    print(f"   (B) solved in mpmath: max |q_i| = {mp.nstr(res, 3)}")
    ok("(B) residual at (K1,P1,a1*) below 1e-35", res < 1e-35, mp.nstr(res, 3))
    return out


def CPhi_value(d, F0, F1, a1n, e, m, v):
    A0n = mp.sqrt(d['a0']); A1n = a1n/(2*A0n)
    K0n, P0n, a0n = d['K0'], d['P0'], d['a0']
    lam0 = 1/mp.sqrt(F0); L = (e**2 + v + v**2/4)**(-0.5)
    def integ(tt):
        xx = m*(1 + e*mp.cos(tt))
        num = (A1n*F0 - F1*A0n/2)*(xx*F0 - a0n) + A0n*(a0n*P0n - 2*F0*K0n)
        dxsc = lam0*mp.sqrt(m)/L/mp.sqrt(1 + e*mp.cos(tt) + v)       # dx/sqrt(c) in t, both arcs = 1 traversal
        return num/(xx*F0 - a0n)**2*dxsc
    return mp.quad(integ, [0, mp.pi])


def theta_direct(s, pars, c3vals, grid, A_of_s):
    # Theta(s) = int A(s) H/(rho psi_n) dt over t in [0,2pi), trapezoid on the periodic grid
    tot = mp.mpf(0)
    for (tt, r0, Nr_, hh, kk, q1, q2), q3 in zip(grid, c3vals):
        nn = s/q1
        for _ in range(60):
            fval = q1*nn + q2*nn**2 + q3*nn**3 - s
            dval = q1 + 2*q2*nn + 3*q3*nn**2
            step = fval/dval; nn -= step
            if abs(step) < mp.mpf(10)**(-mp.mp.dps + 3):
                break
        pn = q1 + 2*q2*nn + 3*q3*nn**2
        H = hh*(1 - kk*nn); rr_ = r0 + nn*Nr_
        tot += A_of_s*H/(rr_*pn)
    return tot*2*mp.pi/len(grid)


def theta_fam(Kv, Pv, av):
    # family return angle sqrt(a) int_{x-}^{x+} dx/(x sqrt c), c = x - a - x (K - P x/2)^2 (unit strength)
    co = [-Pv**2/4, Kv*Pv, 1 - Kv**2, -av]
    rts = sorted([mp.re(q) for q in mp.polyroots(co, maxsteps=200, extraprec=200)])
    x0r, xm, xp = rts
    mm = (xm + xp)/2; ee = (xp - xm)/(2*mm); vv = -x0r/mm
    return mp.sqrt(vv*(1 - ee**2))*mp.quad(lambda tt: 1/((1 + ee*mp.cos(tt))*mp.sqrt(1 + ee*mp.cos(tt) + vv)),
                                           [0, mp.pi])


worst = mp.mpf(0)
NGRID = 192
cases = [(mp.mpf('0.3'), mp.mpf(1), mp.mpf('1.7'), mp.mpf('0.6')),
         (mp.mpf('0.5'), mp.mpf('2.5'), mp.mpf('0.8'), mp.mpf('-1.3')),
         (mp.mpf('0.85'), mp.mpf('1.2'), mp.mpf(1), mp.mpf(0))]
for (e, m, F0, F1) in cases:
    v = closure_v(e)
    d = shape(e, m, v, F0)
    st = a1star_general(d, F0, F1)
    a1s, K1s, P1s = st[a1], st[K1], st[P1]
    print(f"-- e={e} m={m} Phi0={F0} Phi1={F1}: v={mp.nstr(v, 12)} K0={mp.nstr(d['K0'], 10)} "
          f"P0={mp.nstr(d['P0'], 10)} a0={mp.nstr(d['a0'], 10)}  a1*={mp.nstr(a1s, 12)}")
    tsamp = [mp.mpf(k)*2*mp.pi/37 + mp.mpf('0.013') for k in range(37)]
    # on_B: a1 satisfies (B') (expect order 3); otherwise a control off (B') (expect order 3 to fail)
    for a1n, p2n, a2n, tag, on_B in [(a1s, mp.mpf('0.7'), mp.mpf('-0.4'), 'a1*', True),
                                     (a1s, mp.mpf('-2.1'), mp.mpf('1.9'), 'a1* (other p,a)', True),
                                     (a1s + mp.mpf('0.25'), mp.mpf('0.7'), mp.mpf('-0.4'), 'a1*+0.25', False),
                                     (mp.mpf(0), mp.mpf('0.3'), mp.mpf('0.2'), 'a1=0', False)]:
        P = (e, m, v, F0, F1, a1n, p2n, a2n)
        res0 = max(abs(f_gs0(tt, *P)) for tt in tsamp)
        nrc = max(abs(f_Nrchk(tt, *P)) for tt in tsamp)
        Fsp = max(abs(f_F0(tt, *P) - F0) for tt in tsamp)
        XF = [f_F1(tt, *P) for tt in tsamp]
        XFsp = max(abs(q - F1) for q in XF)
        Q = [f_F2(tt, *P, f_c3(tt, *P)) for tt in tsamp]
        Qsp = max(Q) - min(Q)
        line = (f"   [{tag}] GS n^0 residual {mp.nstr(res0, 3)}, |N_rho - rho U0/G| {mp.nstr(nrc, 3)}, "
                f"F-Phi0 {mp.nstr(Fsp, 3)}, max|XF-Phi1| {mp.nstr(XFsp, 3)}, spread of (F2-Phi1 psi2)/psi1^2 {mp.nstr(Qsp, 3)}")
        print(line)
        ok(f"B1 e={e} [{tag}] GS 2-jet: F=Phi0 and XF=Phi1 on S0", res0 < 1e-30 and nrc < 1e-30 and Fsp < 1e-30 and XFsp < 1e-28)
        if on_B:     # run 1 tested tag.startswith('a1*'), which also caught the control a1*+0.25
            Phi2 = 2*Q[0]
            P1_pred = P1s
            P1_from = p2n + Phi2/2
            Xk = [f_Xk(tt, *P, P1_from) for tt in tsamp]
            Xksp = max(Xk) - min(Xk)
            ok(f"B2 e={e} [{tag}] order 3 at a1*: (F2-Phi1psi2)/psi1^2 constant", Qsp < 1e-26, mp.nstr(Qsp, 3))
            ok(f"B2 e={e} [{tag}] p''+Phi2/2 = P1 of (B)", abs(P1_from - P1_pred) < 1e-25,
               f"{mp.nstr(P1_from, 15)} vs {mp.nstr(P1_pred, 15)}")
            ok(f"B2 e={e} [{tag}] X kappa constant on S0 and = K1 of (B) (Step A)",
               Xksp < 1e-25 and abs(Xk[0] - K1s) < 1e-25, f"spread {mp.nstr(Xksp, 3)}, {mp.nstr(Xk[0], 15)} vs {mp.nstr(K1s, 15)}")
        else:
            ok(f"B2 e={e} [{tag}] off (B'): order-3 condition fails", Qsp > 1e-6, mp.nstr(Qsp, 5))
        # Part C: direct Theta on level curves
        grid = []
        for k in range(NGRID):
            tt = mp.mpf(k)*2*mp.pi/NGRID
            grid.append((tt, f_rho0(tt, *P), f_Nr(tt, *P), f_h(tt, *P), f_kap(tt, *P), f_psi1(tt, *P), f_psi2(tt, *P)))
        c3vals = [f_c3(g_[0], *P) for g_ in grid]
        a0n = d['a0']
        Aof = lambda s: mp.sqrt(a0n + a1n*s + a2n*s**2/2)
        dl = mp.mpf('1e-7')
        th = {k: theta_direct(k*dl, P, c3vals, grid, Aof(k*dl)) for k in (-2, -1, 1, 2)}
        dTh = (-th[2] + 8*th[1] - 8*th[-1] + th[-2])/(12*dl)
        # insensitivity to the cubic coefficient (only the 2-jet matters)
        c3alt = [q + mp.mpf('5.0') for q in c3vals]
        th2 = {k: theta_direct(k*dl, P, c3alt, grid, Aof(k*dl)) for k in (-2, -1, 1, 2)}
        dTh2 = (-th2[2] + 8*th2[1] - 8*th2[-1] + th2[-2])/(12*dl)
        cphi = CPhi_value(d, F0, F1, a1n, e, m, v)
        rel = abs(dTh - cphi)/max(1, abs(cphi))
        worst = max(worst, rel)
        print(f"   [{tag}] direct dTheta/dpsi = {mp.nstr(dTh, 16)}  (C_Phi) = {mp.nstr(cphi, 16)}  rel {mp.nstr(rel, 3)}"
              f"  (cubic term changed: {mp.nstr(abs(dTh2 - dTh), 3)})")
        ok(f"C e={e} [{tag}] direct Theta'(0) = (C_Phi)", rel < 1e-18 and abs(dTh2 - dTh) < 1e-18)
        if tag == 'a1*':
            # D4(ii) + C'(c): lambda0 * d/dpsi Theta_fam(theta0~ + psi theta1~)
            l0n = 1/mp.sqrt(F0); rn = F1/(2*F0)
            Kt0, Pt0, at0 = l0n*d['K0'], l0n*d['P0'], l0n**2*d['a0']
            Kt1, Pt1, at1 = K1s - rn*d['K0'], P1s - rn*d['P0'], l0n*(a1s - 2*rn*d['a0'])
            hh_ = mp.mpf('1e-8')
            fam = lambda s: theta_fam(Kt0 + s*Kt1, Pt0 + s*Pt1, at0 + s*at1)
            dfam = (-fam(2*hh_) + 8*fam(hh_) - 8*fam(-hh_) + fam(-2*hh_))/(12*hh_)
            relf = abs(l0n*dfam - dTh)/abs(dTh)
            print(f"   [a1*] lambda0 * D Theta_fam . theta1~ = {mp.nstr(l0n*dfam, 16)}  rel {mp.nstr(relf, 3)};"
                  f"  Theta'(0) != 0: {mp.nstr(dTh, 8)}")
            ok(f"C e={e} D4(ii)+C'(c): direct Theta'(0) = lambda0 D Theta_fam theta1~", relf < 1e-18)
            ok(f"C e={e} shear nonzero at a1*", abs(dTh) > 1e-3)

print(f"largest relative difference direct vs (C_Phi): {mp.nstr(worst, 3)}")
if FAIL:
    print("FAILED:", FAIL)
    sys.exit(3)
print("ALL OK")
