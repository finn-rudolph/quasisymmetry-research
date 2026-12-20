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
print("ALL OK")
