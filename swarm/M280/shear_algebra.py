"""M280: symbolic checks for proofs/B4.5_shear.md (Steps B, C, D).

Exact identities only (sympy, rational functions and polynomials). Each block
prints one line; any failure raises AssertionError.
"""
import sympy as sp


def zero(expr, what):
    value = sp.simplify(sp.together(sp.expand(expr)))
    if value != 0:
        raise AssertionError((what, value))
    print("ok:", what)


rho, psi = sp.symbols("rho psi", positive=True)
K0, K1, P0, P1, a0, a1 = sp.symbols("K0 K1 P0 P1 a0 a1", real=True)
x = rho**2

# --- unit strength, parameters affine in psi ---------------------------------
K, P, a = K0 + K1*psi, P0 + P1*psi, a0 + a1*psi
f = rho*(K - P*x/2)
G2 = x - a
c = G2 - f**2
at0 = {psi: 0}

star = (G2*sp.diff(f, psi) + f*sp.diff(f, rho) + sp.diff(a, psi)*f/2 - rho).subs(at0)
E = (2*c*sp.diff(f, psi) - f*sp.diff(c, psi) - sp.diff(c, rho)).subs(at0)
zero(E - 2*star, "commutator identity E = 2*(star)")

# star, divided by rho, as a polynomial in X = rho^2: its coefficients are (B)
X = sp.Symbol("X")
poly = sp.Poly(sp.expand(2*star/rho).subs(rho, sp.sqrt(X)), X)
B2 = sp.Rational(3, 2)*P0**2 - P1
B1 = -4*K0*P0 + 2*K1 + P1*a0 - a1*P0/2
B0 = 2*K0**2 - 2*a0*K1 - 2 + a1*K0
zero(poly.coeff_monomial(X**2) - B2, "x^2 coefficient is (B), first line")
zero(poly.coeff_monomial(X) - B1, "x^1 coefficient is (B), second line")
zero(poly.coeff_monomial(1) - B0, "x^0 coefficient is (B), third line")
assert poly.degree() == 2

# (B'): eliminate K1, P1
sol = sp.solve([B2, B1, B0], [P1, K1, a1], dict=True)[0]
zero(sol[a1]*(a0*P0 - 2*K0) - (4*K0**2 - 4 - 8*a0*K0*P0 + 3*a0**2*P0**2), "(B')")

# --- the transport formula along xi0 = f/G^2 ---------------------------------
xi0 = (f/G2).subs(at0)
c0, f0, G20 = c.subs(at0), f.subs(at0), G2.subs(at0)
cpsi, crho = sp.diff(c, psi).subs(at0), sp.diff(c, rho).subs(at0)
zero((cpsi + xi0*crho + a1*c0/G20)*G20 + 2*f0*star,
     "c_psi + xi0 c_rho = -a' c/G^2 modulo (star)")


def bracket(g):
    """Integrand of d/dpsi int g c^{-1/2} drho, times c^{1/2}, modulo (star)."""
    g0 = g.subs(at0)
    return sp.diff(g, psi).subs(at0) + sp.diff(xi0*g0, rho) + a1*g0/(2*G20)


# D4(i): g = f, primitive -sqrt(c)/G^2
sq = sp.sqrt(c0)
prim = -sq/G20
zero(sp.simplify((bracket(f) - sq*sp.diff(prim, rho))*G20 - star),
     "D4(i): bracket(f) = sqrt(c) d/drho(-sqrt(c)/G^2) + (star)/G^2")

# D4(ii): g = A/rho with A = A0 + A1 psi, a = A^2
A0, A1 = sp.symbols("A0 A1", real=True)
gA = (A0 + A1*psi)/rho
br = bracket(gA).subs({a0: A0**2, a1: 2*A0*A1})
target = (A1*rho/G20 + A0*rho*(a0*P0 - 2*K0)/G20**2).subs({a0: A0**2})
zero(br - target, "D4(ii): bracket(A/rho) = A' rho/G^2 + A rho (aP-2K)/G^4, no (star) needed")

# --- D5: e' = 0 is impossible -------------------------------------------------
eqs = [B2, B1, B0]
sub = {K1: 0, P1: sp.Rational(3, 2)*P0**2, a1: -sp.Rational(3, 2)*a0*P0}
zero(B2.subs(sub), "D5: first line with P1 = 3 P0^2/2")
zero((a1*P0 + a0*P1).subs(sub), "D5: (aP)' = 0")
aP = sp.solve(B1.subs(sub), a0)[0]*P0
zero(aP - sp.Rational(16, 9)*K0, "D5: a0 P0 = 16 K0/9")
zero(B0.subs(sub).subs(a0, sp.Rational(16, 9)*K0/P0) + (sp.Rational(2, 3)*K0**2 + 2),
     "D5: third line becomes -(2 K0^2/3 + 2) = 0, impossible over the reals")

# --- reduction to unit strength ------------------------------------------------
Ph0, Ph1 = sp.symbols("Phi0 Phi1", positive=True)
k0, k1, p0, p1, b0, b1 = sp.symbols("k0 k1 p0 p1 b0 b1", real=True)  # general K, P, a
gB2 = sp.Rational(3, 2)*p0**2 - p1*Ph0 + Ph1*p0/2
gB1 = -4*k0*p0 + 2*k1*Ph0 + p1*b0 - Ph1*k0 - b1*p0/2
gB0 = 2*k0**2 - 2*b0*k1 - 2*Ph0 + b1*k0
lam = 1/sp.sqrt(Ph0)
r = Ph1/(2*Ph0)
tilde = {K0: lam*k0, P0: lam*p0, a0: lam**2*b0,
         K1: k1 - r*k0, P1: p1 - r*p0, a1: lam*(b1 - 2*r*b0)}
zero(B2.subs(tilde)*Ph0 - gB2, "Phi0 * unit (B) line 1 in scaled variables = general (B) line 1")
zero(B1.subs(tilde)*Ph0 - gB1, "Phi0 * unit (B) line 2 in scaled variables = general (B) line 2")
zero(B0.subs(tilde)*Ph0 - gB0, "Phi0 * unit (B) line 3 in scaled variables = general (B) line 3")

# general shear integrand against the unit one in tilde variables
Agen, A1gen = sp.symbols("A A1gen", real=True)
unit_int = (A1*rho/G20 + A0*rho*(a0*P0 - 2*K0)/G20**2)
tildeA = {A0: lam*Agen, A1: A1gen - r*Agen, K0: lam*k0, P0: lam*p0, a0: lam**2*Agen**2}
gen_int = ((A1gen*Ph0 - Ph1*Agen/2)*rho/(x*Ph0 - Agen**2)
           + Agen*rho*(Agen**2*p0 - 2*Ph0*k0)/(x*Ph0 - Agen**2)**2)
# Theta'_psi = lam * Theta'_psitilde, and sqrt(c~) = lam sqrt(c): the factors cancel
zero(unit_int.subs(tildeA) - gen_int, "general-Phi form of (C) = unit (C) in scaled variables")

# --- (star) in the shape parameters --------------------------------------------
e, v, m = sp.symbols("e v m", positive=True)
Lq = 1/sp.sqrt(e**2 + v + v**2/4)
shape = {K0: Lq*(1 - v/2), P0: 2*Lq/m, a0: m*Lq**2*v*(1 - e**2)}
nu = Lq**2*v*(1 - e**2)
coef1 = (4*K0**2 - 4 - 8*a0*K0*P0 + 3*a0**2*P0**2).subs(shape)
coef2 = (2*a0*(a0*P0 - 2*K0)**2).subs(shape)
kap1 = e**2 - 1 + 2*v + 4*nu*(1 - v/2) - 3*nu**2
zero(coef1 + 4*Lq**2*kap1, "(star star): coefficient of J1")
zero(coef2 - 8*m*Lq**2*nu*(1 - v/2 - nu)**2, "(star star): coefficient of J2")
# roots of the cubic
Xc = sp.Symbol("Xc")
cub = (Xc - a0 - Xc*(K0 - P0*Xc/2)**2).subs(shape)
zero(cub + (P0**2/4).subs(shape)*(Xc + m*v)*(Xc - m*(1 - e))*(Xc - m*(1 + e)),
     "cubic has roots -mv, m(1-e), m(1+e)")

# --- (22) of sources.md: the phase geometry on the join, unit strength --------
xx, Aq, Ap, zeta, zetap, Kq, Pq = sp.symbols("x A Aprime zeta zetaprime K0q P0q", real=True)
G2q = xx - Aq**2
U0q = Kq - xx*Pq/2
# omega + C = (A + zeta x) * s, s = (x G0^2)^(-1/2); work with rational quantities only
num = Aq + zeta*xx
Xx = 2*xx*U0q/G2q                              # X x
XG2 = Xx - 2*Aq*Ap                             # X (G0^2)
ellk = Pq*xx/G2q + Aq**2*U0q/G2q**2            # ell k
Xlogs = -(Xx/xx + XG2/G2q)/2
Jc_over_s = Ap + zetap*xx + zeta*Xx + num*(Xlogs - ellk)   # J_c / s, J_c = (X - ell k)(omega + C)
lhs = G2q**2/xx*Jc_over_s                      # rho G0^5/x * s = G0^4/x
rhs = (zetap - Pq*zeta)*G2q**2 + (1 + Aq*zeta)*(Ap*G2q + Aq*(Aq**2*Pq - 2*Kq))
zero(lhs - rhs, "(22): rho G0^5/x * J_c")
gc = (1/xx + num**2/(xx*G2q))/G2q               # c^2 (rho^-2 + (omega+C)^2), c^2 = 1/G0^2
zero(gc - zeta**2/G2q - (1 + Aq*zeta)**2/G2q**2, "(22): g_c")
# X log(rho G0) + ell k, check section 6
zero(-Xlogs + ellk - 2*xx*U0q/G2q**2 - (xx*Pq - Aq*Ap)/G2q, "X log(rho G0) + ell k")

# --- (22) in general strength: G^2 = x Phi0 - A^2, X(G^2) = Phi0 Xx + x Phi1 - 2 A A' ----
F0, F1, zh, zhp = sp.symbols("Phi0g Phi1g zetahat zetahatprime", real=True)
G2g = xx*F0 - Aq**2
Xxg = 2*xx*U0q/G2g
XG2g = F0*Xxg + xx*F1 - 2*Aq*Ap
ellkg = Pq*xx/G2g + Aq**2*U0q/G2g**2
numg = Aq + zh*xx                                # omega + C = (A + zetahat x)/(rho G)
Jg = Ap + zhp*xx + zh*Xxg + numg*(-(Xxg/xx + XG2g/G2g)/2 - ellkg)
lhsg = G2g**2/xx*Jg
rhsg = ((zhp - (Pq + F1/2)*zh/F0)*G2g**2
        + (F0 + Aq*zh)*((Ap - F1*Aq/(2*F0))*G2g + Aq*(Aq**2*Pq - 2*Kq*F0)/F0))
zero(lhsg - rhsg, "(22) in general strength: rho G^5/x * J_c")
gcg = (1/xx + numg**2/(xx*G2g))/G2g
zero(gcg - (zh**2/G2g + (F0 + Aq*zh)**2/G2g**2)/F0, "(22) in general strength: g_c")

# --- j_u = X L + ell k L = (A' F + A p')/b^3, with p' = P - XF/2 (X155 (22)) ----
Fq, XF, u0, Pg = sp.symbols("F XF u0 Pgen", real=True)   # u0 = psi_rho/rho, Pgen = p' + XF/2
G2j = xx*Fq - Aq**2
Xxj = 2*xx*u0/G2j
XG2j = Fq*Xxj + xx*XF - 2*Aq*Ap
ellkj = Pg*xx/G2j + Aq**2*u0/G2j**2
Xlogb = XG2j/(2*G2j) - Xxj/(2*xx)
ju_over_L = Ap/Aq - Xlogb + ellkj                 # (X L + ell k L)/L, L = A/b
zero(ju_over_L - (xx/G2j)*(Ap*Fq/Aq + Pg - XF/2), "j_u/L = (x/G^2)(A' F/A + p'), b^2 = G^2/x")
print("ALL OK")
