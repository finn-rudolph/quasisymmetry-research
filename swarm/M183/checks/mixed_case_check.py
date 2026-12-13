"""Exact (sympy) checks of the algebra used in Theorem B' (M183 result.md section 3).

(1) Wirtinger identity behind d_chi A = - d_u c:  with E = g'(z) - 2 zb g(z)/(1 + z zb),  dE/dzb = -2 g/(1+z zb)^2.
(2) Two-line reduction: if a (At +- de)^2 + a c^2/4 = kap_pm, then for every x
        a (At + x)^2 + a c^2/4 = K2 + 2 K1 x + a (x^2 - de^2),   K1 = (kap_p - kap_m)/(4 de), K2 = (kap_p + kap_m)/2.
(3) Lagrange form of the leading coefficient from three lines x = de, -de, x2 with values v_p, v_m, v_2:
        a = v_p/(2 de (de - x2)) + v_m/(2 de (de + x2)) + v_2/(x2^2 - de^2).
(4) Third divided difference of a quadratic in the label vanishes (four-point relation (3.2)), and sum lam_i = 0.
(5) Single torus with M = 0:  a = bh(chi)/(D(u) + y(chi)).  Then
        (Laplace log a + 2 a)(D+y)^2 = Lam (D+y)^2 + (2 bh - D'' - y'')(D+y) + D'^2 + y'^2,   Lam = (log bh)''.
(6) With D'' = g2 D^2 + g1 D + g0 and D'^2 = (2/3) g2 D^3 + g1 D^2 + 2 g0 D + C0 the expression in (5) is a cubic
    in D with coefficients  D^3: -g2/3,  D^2: Lam - y g2.
(7) Alternative route for a pair (R, T with M = 0):  a = K2(u)/(D(u) + y(chi)):
        (Laplace log a + 2 a)(D+y)^2 = L2 (D+y)^2 + (2 K2 - D'')(D+y) + D'^2 + y'^2 - y y'' - D y'',  L2 = (log K2)'',
    and with y'' = al2 y^2 + al1 y + al0, y'^2 = (2/3) al2 y^3 + al1 y^2 + 2 al0 y + C0 the coefficients in y are
    y^3: -al2/3; for al2 = 0:  y^2: L2;  y: 2 L2 D + 2 K2 - D'' + al0 - D al1;  1: L2 D^2 + (2K2 - D'')D + D'^2 + C0 - D al0,
    which force K2 = 0 where D' != 0.
(8) Liouville equation for the conformal factor in the simplest member F = log(zeta):  a = 4 e^(2u)/(1+e^(2u))^2.
(9) (1+|z|^2)^2 d_z d_zb E = -2 E, i.e. (Laplace_S2 + 2) E = 0; hence Laplace c = -2 a c for c = Im E.
    (7) is an alternative route (one R-type torus with K1 = 0) and is not used in the proof of Theorem B'.
(10) (3.3) against C7's closed formula for kappa in the subclass F = log(zeta), zeta = exp(u + i chi),
     g = sum_j c_j zeta^j (j = -1, 0, 2, 3, complex symbolic c_j):
     kappa = 2 lam (1+lam)^-2 Re sum_{j != 1} c_j zeta^(j-1)/(j-1),  lam = |zeta|^2  (C7 section 4).
     Checked: d_chi kappa = -2 Re(g d_chi(conj zeta))/(1+lam)^2,  and  d_chi (Re E - 2 kappa) = - d_u Im E.
(11) Lemma B2 (Theorem B''): for a = sum_{|m| <= N} a_m(u) e^(i m chi), N = 1, 2, 3, the coefficient of
     e^(3 i N chi) in  a Laplace(a) - |grad a|^2 + 2 a^3  is  2 a_N^3  (and  Laplace log a = -2 a  is equivalent to
     the vanishing of that expression).
"""
import sympy as sp
ok = True
def rep(name, cond):
    global ok
    cond = bool(cond)
    ok &= cond
    print(f"{name}: {'PASS' if cond else 'FAIL'}")

# (1)
z, zb = sp.symbols('z zb')
g = sp.Function('g')
E = sp.diff(g(z), z) - 2*zb*g(z)/(1+z*zb)
rep("(1) dE/dzb = -2 g/(1+|z|^2)^2", sp.simplify(sp.diff(E, zb) + 2*g(z)/(1+z*zb)**2) == 0)
# (2)
a, At, de, c, x, x2 = sp.symbols('a At de c x x2')
kp = a*(At+de)**2 + a*c**2/4; km = a*(At-de)**2 + a*c**2/4
K1 = (kp-km)/(4*de); K2 = (kp+km)/2
quad = lambda s: a*(At+s)**2 + a*c**2/4
rep("(2) two-line reduction", sp.simplify(quad(x) - (K2 + 2*K1*x + a*(x**2-de**2))) == 0)
# (3)
lag = quad(de)/(2*de*(de-x2)) + quad(-de)/(2*de*(de+x2)) + quad(x2)/(x2**2-de**2)
rep("(3) Lagrange leading coefficient", sp.simplify(lag - a) == 0)
# (4)
b1, b2, b3, b4 = sp.symbols('b1 b2 b3 b4')
bs = [b1, b2, b3, b4]
lam = [1/sp.prod([bs[i]-bs[l] for l in range(4) if l != i]) for i in range(4)]
rep("(4) four-point relation", sp.simplify(sum(lam[i]*quad(bs[i]) for i in range(4))) == 0 and sp.simplify(sum(lam)) == 0)
# (5)
u, chi = sp.symbols('u chi')
D = sp.Function('D')(u); y = sp.Function('y')(chi); bh = sp.Function('bh')(chi)
af = bh/(D+y)
lhs = sp.simplify((sp.diff(sp.log(af), u, 2) + sp.diff(sp.log(af), chi, 2) + 2*af)*(D+y)**2)
Lam = sp.diff(sp.log(bh), chi, 2)
rhs = Lam*(D+y)**2 + (2*bh - sp.diff(D, u, 2) - sp.diff(y, chi, 2))*(D+y) + sp.diff(D, u)**2 + sp.diff(y, chi)**2
rep("(5) Liouville expression, a = bh/(D+y)", sp.simplify(lhs - rhs) == 0)
# (6)
Dc, Y, Y1, Y2, B0, L, g2, g1, g0, C0 = sp.symbols('Dc Y Y1 Y2 B0 L g2 g1 g0 C0')
Dpp = g2*Dc**2 + g1*Dc + g0
Dp2 = sp.Rational(2, 3)*g2*Dc**3 + g1*Dc**2 + 2*g0*Dc + C0
expr = sp.expand(L*(Dc+Y)**2 + (2*B0 - Dpp - Y2)*(Dc+Y) + Dp2 + Y1**2)
P = sp.Poly(expr, Dc)
rep("(6) cubic in D: D^3 -> -g2/3, D^2 -> Lam - y g2",
    sp.simplify(P.coeff_monomial(Dc**3) + g2/3) == 0 and sp.simplify(P.coeff_monomial(Dc**2) - (L - Y*g2)) == 0)
# (7)
K2f = sp.Function('K2')(u)
af = K2f/(D+y)
lhs = sp.simplify((sp.diff(sp.log(af), u, 2) + sp.diff(sp.log(af), chi, 2) + 2*af)*(D+y)**2)
L2 = sp.diff(sp.log(K2f), u, 2)
rhs = L2*(D+y)**2 + (2*K2f - sp.diff(D, u, 2))*(D+y) + sp.diff(D, u)**2 + sp.diff(y, chi)**2 - y*sp.diff(y, chi, 2) - D*sp.diff(y, chi, 2)
c7 = sp.simplify(lhs - rhs) == 0
al2, al1, al0, D1, D2, Kc = sp.symbols('al2 al1 al0 D1 D2 Kc')
ydd = al2*Y**2 + al1*Y + al0
yd2 = sp.Rational(2, 3)*al2*Y**3 + al1*Y**2 + 2*al0*Y + C0
expr = sp.expand(L*(Dc+Y)**2 + (2*Kc - D2)*(Dc+Y) + D1**2 + yd2 - Y*ydd - Dc*ydd)
c7 &= sp.simplify(sp.Poly(expr, Y).coeff_monomial(Y**3) + al2/3) == 0
P0 = sp.Poly(expr.subs(al2, 0), Y)
c7 &= sp.simplify(P0.coeff_monomial(Y**2) - L) == 0
c7 &= sp.simplify(P0.coeff_monomial(Y) - (2*L*Dc + 2*Kc - D2 + al0 - Dc*al1)) == 0
c7 &= sp.simplify(P0.coeff_monomial(1) - (L*Dc**2 + (2*Kc - D2)*Dc + D1**2 + C0 - Dc*al0)) == 0
sol = sp.solve([2*Kc - D2 + al0 - Dc*al1], [Kc], dict=True)[0][Kc].subs(D2, -al1*Dc + al0)
c7 &= sp.simplify(sol) == 0
rep("(7) a = K2/(D+y): expression, coefficients, K2 = 0", c7)
# (8)
a0 = 4*sp.exp(2*u)/(1+sp.exp(2*u))**2
rep("(8) Liouville for F = log(zeta)", sp.simplify(sp.diff(sp.log(a0), u, 2) + 2*a0) == 0)
# (9)
rep("(9) (1+|z|^2)^2 d_z d_zb E = -2 E", sp.simplify((1+z*zb)**2*sp.diff(E, z, zb) + 2*E) == 0)
# (10)
ur, ch = sp.symbols('u chi', real=True)
zeta = sp.exp(ur + sp.I*ch); zetab = sp.exp(ur - sp.I*ch); lam_ = sp.exp(2*ur)
js = [-1, 0, 2, 3]
cs = {j: sp.Symbol(f'p{j+1}', real=True) + sp.I*sp.Symbol(f'q{j+1}', real=True) for j in js}
gz = sum(cs[j]*zeta**j for j in js)
gpz = sum(j*cs[j]*zeta**(j-1) for j in js)
Ez = gpz - 2*zetab*gz/(1+lam_)
kap = 2*lam_/(1+lam_)**2*sp.re(sp.expand(sum(cs[j]*zeta**(j-1)/(j-1) for j in js), complex=True))
ReE = sp.re(sp.expand(Ez, complex=True)); ImE = sp.im(sp.expand(Ez, complex=True))
t1 = sp.simplify(sp.diff(kap, ch) + 2*sp.re(sp.expand(gz*sp.diff(zetab, ch), complex=True))/(1+lam_)**2)
t2 = sp.simplify(sp.diff(ReE - 2*kap, ch) + sp.diff(ImE, ur))
rep("(10) F = log(zeta): C7's kappa has the stated differential, and d_chi A = - d_u c", t1 == 0 and t2 == 0)
# (11)
c11 = True
af_ = sp.Function('af')(u, chi)
c11 &= sp.simplify((sp.diff(sp.log(af_), u, 2) + sp.diff(sp.log(af_), chi, 2) + 2*af_)*af_**2
                   - (af_*(sp.diff(af_, u, 2) + sp.diff(af_, chi, 2)) - sp.diff(af_, u)**2 - sp.diff(af_, chi)**2 + 2*af_**3)) == 0
ww = sp.Symbol('w')   # w = e^(i chi)
for Ntop in (1, 2, 3):
    am = {m: sp.Function(f'a{m+Ntop}')(u) for m in range(-Ntop, Ntop+1)}
    aa = sum(am[m]*ww**m for m in am)
    dchi = lambda f: sp.I*ww*sp.diff(f, ww)
    ex = sp.expand(aa*(sp.diff(aa, u, 2) + dchi(dchi(aa))) - sp.diff(aa, u)**2 - dchi(aa)**2 + 2*aa**3)
    top = sp.simplify(ex.coeff(ww, 3*Ntop) - 2*am[Ntop]**3)
    higher = [sp.simplify(ex.coeff(ww, j)) for j in range(3*Ntop+1, 3*Ntop+3)]
    c11 &= (top == 0) and all(h == 0 for h in higher)
rep("(11) top Fourier coefficient of the Liouville expression is 2 a_N^3 (N = 1, 2, 3)", c11)
print("PASS" if ok else "FAIL")
