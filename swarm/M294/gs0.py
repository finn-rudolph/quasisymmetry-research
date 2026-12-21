"""M294 Task 2, Grad-Shafranov check (independent of the disk equations from the start).

Axisymmetric field B = F grad(phi) + grad(phi) x grad(chi), chi = X(psi) with X' = iota, psi = toroidal flux / 2 pi.
GS:  Delta* chi = -R^2 dp/dchi - F dF/dchi.  In the label psi (multiply by iota):
     iota^2 Delta* psi + iota iota' |grad psi|^2 = -(R^2 p_psi + F F_psi),   Delta* = d_RR - (1/R) d_R + d_ZZ.
Axis at R = R0 = 1, Z = 0; poloidal coordinates a = R0 - R (along the Frenet normal N, towards the centre of the
circle), c = Z (binormal).  iota = i1 psi + i2 psi^2 (iota(0) = 0), p_psi = pp + pp2 q + P4 q^2, F F_psi =
ff0 + ff1 q + ff2 q^2 (q = 2 psi), F(0) = 1.  psi = psi_2 + psi_3 + psi_4 with general polynomials.
1. GS degrees 0..5: pp = pp2 = 0, ff0 = ff1 = 0; i1 != 0 forces psi_2 round (|grad psi_2|^2 proportional to psi_2 with
   psi_2 definite); then P4 + ff2 = -i1^2 and psi_3 = C rho^2 a with C = P4/(2 i1^2) - 1/16 (no triangularity).
2. Boozer disk to second order, polynomially: (u_d, v_d) = (a, c) + quadratic with (u_d^2 + v_d^2)/2 = psi and
   det d(u_d, v_d)/d(a, c) = B_phi = F/R + O(rho^3) (the toroidal part of B = grad psi x grad theta_B + iota (...);
   the iota part is O(rho^3)); b = |B| = F/R + O(rho^6).  Then b in (u_d, v_d) through degree 2, the binormal
   displacement's u_d^2 coefficient f_2, and k (= 1/R0 = 1 iff the linear strength coefficient is 1), sigma.
3. Compare with the strict circle fibre at n = 0 (circle_fibre.py, j2 != 0): k = 1, sigma = 0, b11 = 0, f_2 = 0,
   3 b20 - b02 = 2, pp4 = -j2 cc/2 with cc = j2 (2 b02 + 10 b20 - 13); iota = g omega = g j2 q, g = R0 = 1, so
   i1 = 2 j2.  And M278's 2 I4 = j2 (k^-2 + k^2 (1 + sigma^2)) at k = 1, sigma = 0: I4 = j2, with
   I(psi) = (1/2 pi) (poloidal circulation of B) at leading order.
"""
import sympy as sp

a, c = sp.symbols("a c", real=True)
i1, i2, pp, pp2, P4, ff0, ff1, ff2 = sp.symbols("i1 i2 pp pp2 P4 ff0 ff1 ff2")
A2 = sp.symbols("A20 A11 A02")
A3 = sp.symbols("A30 A21 A12 A03")
A4 = sp.symbols("A40 A31 A22 A13 A04")
psi2 = A2[0]*a**2 + A2[1]*a*c + A2[2]*c**2
psi3 = sum(A3[i]*a**(3 - i)*c**i for i in range(4))


def deg(f, d):
    f = sp.expand(f)
    P = sp.Poly(f, a, c)
    return sum((co*a**i*c**j for (i, j), co in zip(P.monoms(), P.coeffs()) if i + j == d), sp.Integer(0))


def trunc(f, top):
    return sum((deg(f, d) for d in range(top + 1)), sp.Integer(0))


TOP = 5
# homogeneous pieces; psi_4 and iota'' (i2) do not reach GS degree <= 5: iota^2 starts at degree 4 and Delta* psi
# is needed through degree 1, iota iota' |grad psi|^2 through (i1^2 psi)(|grad psi|^2) at degrees 4, 5.
def mul(A, B, top=TOP):
    out = {}
    for i, x in A.items():
        for j, y in B.items():
            if i + j <= top:
                out[i + j] = sp.expand(out.get(i + j, 0) + x*y)
    return out


def add(*Ds):
    out = {}
    for Dd in Ds:
        for i, x in Dd.items():
            out[i] = sp.expand(out.get(i, 0) + x)
    return out


lap = lambda f: sp.diff(f, a, 2) + sp.diff(f, c, 2)
# Delta* = d_RR - (1/R) d_R + d_ZZ with R = 1 - a: -(1/R) d_R = (1/(1-a)) d_a
dstarD = {0: lap(psi2), 1: sp.expand(lap(psi3) + sp.diff(psi2, a))}
grad2D = {2: sp.expand(sp.diff(psi2, a)**2 + sp.diff(psi2, c)**2),
          3: sp.expand(2*(sp.diff(psi2, a)*sp.diff(psi3, a) + sp.diff(psi2, c)*sp.diff(psi3, c)))}
iotaD = {2: i1*psi2, 3: i1*psi3}
qD = {2: 2*psi2, 3: 2*psi3}
q2D = mul(qD, qD)
R2D = {0: sp.Integer(1), 1: -2*a, 2: a**2}
lhsD = add(mul(mul(iotaD, iotaD), dstarD), mul(mul(iotaD, {0: i1}), grad2D))
profD = add({0: pp}, {d: pp2*x for d, x in qD.items()}, {d: P4*x for d, x in q2D.items()})
rhsD = add(mul(R2D, profD), {0: ff0}, {d: ff1*x for d, x in qD.items()}, {d: ff2*x for d, x in q2D.items()})
gs = sp.expand(sum(lhsD.get(d, 0) + rhsD.get(d, 0) for d in range(TOP + 1)))   # lhs - (-(...)) = lhs + (...)
eq = {d: sp.Poly(deg(gs, d), a, c).coeffs() if deg(gs, d) != 0 else [] for d in range(TOP + 1)}
sol = {}
s01 = sp.solve(eq[0] + eq[1], [pp, ff0], dict=True)
print("GS degrees 0, 1:", s01)
sol.update(s01[0])
e2 = [sp.expand(e.subs(sol)) for e in eq[2]]
e3 = [sp.expand(e.subs(sol)) for e in eq[3]]
s23 = sp.solve(e2 + e3, [pp2, ff1], dict=True)
print("GS degrees 2, 3:", s23)
sol.update(s23[0])
# degree 4: i1^2 [psi_2^2 Delta psi_2 + psi_2 |grad psi_2|^2] = -(P4 + ff2) (2 psi_2)^2
e4 = [sp.factor(sp.expand(e.subs(sol))) for e in eq[4]]
print("GS degree 4 (5 coefficients):")
for e in e4:
    print("   ", e)
# definite psi_2 normalised to have trace 1 (psi_2 = rho^2/2 if round): eliminate P4 + ff2 and look at the rest
lam = P4 + ff2
g2 = sp.expand(sp.diff(psi2, a)**2 + sp.diff(psi2, c)**2)
mu = -(4*lam/i1**2 + lap(psi2))
d4 = sp.expand(deg(gs, 4).subs(sol))
assert sp.expand(d4 - i1**2*psi2*(g2 - mu*psi2)) == 0
print("   identity: [GS]_4 = i1^2 psi_2 (|grad psi_2|^2 - mu psi_2), mu = -(4(P4+ff2)/i1^2 + Delta psi_2)  CHECKED")
print("   so |grad psi_2|^2 = mu psi_2, i.e. 4 M^2 = mu M for the Hessian matrix M of psi_2; M definite => M = (mu/4) I:")
print("   psi_2 ROUND.  Toroidal flux normalisation (B_phi(0) = 1): psi_2 = (a^2 + c^2)/2; then P4 + ff2 = -i1^2.")
round_ = {A2[0]: sp.Rational(1, 2), A2[1]: 0, A2[2]: sp.Rational(1, 2)}
sol.update(round_)
sol[ff2] = -i1**2 - P4
e5 = [sp.expand(e.subs(sol)) for e in eq[5]]
s5 = sp.solve(e5, list(A3), dict=True)
print("GS degree 5:", s5)
assert len(s5) == 1
sol.update(s5[0])
Cc = sp.simplify(sol[A3[0]])
assert all(sp.simplify(sol[A3[i]] - v) == 0 for i, v in zip(range(4), [Cc, 0, Cc, 0]))
print("   => psi_3 = C rho^2 a, C =", Cc, "  (=P4/(2 i1^2) - 1/16:",
      sp.simplify(Cc - (P4/(2*i1**2) - sp.Rational(1, 16))) == 0, ")")

# ---- Boozer disk in the poloidal plane, polynomially.  (u_d, v_d) = (a, c) + quadratic: the two conditions are
#   (u_d^2 + v_d^2)/2 = psi  (r^2 = 2 psi)   and   det d(u_d, v_d)/d(a, c) = d(psi, theta_B)/d(a, c) = B_phi = F/R
# (the second because d(psi, theta)/d(u, v) = 1 for polar (r^2/2, theta), and B = grad psi x grad theta_B + O(rho^3)
# in the toroidal direction).  F = 1 + O(rho^6), R = 1 - a.
Cs = sp.Symbol("C")
al = sp.symbols("al0:3")
ga = sp.symbols("ga0:3")
ud = a + al[0]*a**2 + al[1]*a*c + al[2]*c**2
vd = c + ga[0]*a**2 + ga[1]*a*c + ga[2]*c**2
conds = []
conds += sp.Poly(deg(sp.expand((ud**2 + vd**2)/2), 3) - Cs*(a**2 + c**2)*a, a, c).coeffs()
detm = sp.expand(sp.diff(ud, a)*sp.diff(vd, c) - sp.diff(ud, c)*sp.diff(vd, a))
conds += sp.Poly(deg(detm, 1) - a, a, c).coeffs()
bz = sp.solve(conds, list(al) + list(ga), dict=True)
print("Boozer disk, quadratic part:", bz)
assert len(bz) == 1
ud, vd = sp.expand(ud.subs(bz[0])), sp.expand(vd.subs(bz[0]))
U, V = sp.symbols("U V")
pa = sp.symbols("pa0:3")
pc = sp.symbols("pc0:3")
a_of = U + pa[0]*U**2 + pa[1]*U*V + pa[2]*V**2
c_of = V + pc[0]*U**2 + pc[1]*U*V + pc[2]*V**2
inv_eq = []
for f, t in ((ud, U), (vd, V)):
    e = sp.expand(f.subs({a: a_of, c: c_of}, simultaneous=True) - t)
    Pe = sp.Poly(e, U, V)
    inv_eq += [co for (i, j), co in zip(Pe.monoms(), Pe.coeffs()) if i + j == 2]
iv = sp.solve(inv_eq, list(pa) + list(pc), dict=True)[0]
a_of, c_of = sp.expand(a_of.subs(iv)), sp.expand(c_of.subs(iv))
print("a(U,V) =", a_of, ";  c(U,V) =", c_of)
bpoly = sp.expand(1 + a_of + a_of**2)                     # b = F/R = 1/(1 - a) through degree 2
Pb = sp.Poly(bpoly, U, V)
b10, b20, b11, b02 = (Pb.coeff_monomial(U), Pb.coeff_monomial(U**2), Pb.coeff_monomial(U*V), Pb.coeff_monomial(V**2))
f2v = sp.Poly(c_of, U, V).coeff_monomial(U**2)
print("b = 1 + U + ...: linear coefficient", b10, "=> k = 1/R0 = 1 in these units; X_1 = (U, V) => sigma = 0")
print("b20 =", b20, "  b11 =", b11, "  b02 =", b02, "  f_2 (U^2 coefficient of the binormal c) =", f2v)
j2 = i1/2                                                   # iota = g omega = g j2 q, g = R0 = 1, q = 2 psi
cc = j2*(2*b02 + 10*b20 - 13)
pp4_pred = sp.expand(-j2*cc/2)
P4_gs = sp.solve(sp.Eq(Cs, P4/(2*i1**2) - sp.Rational(1, 16)), P4)[0]
checks = {"k = 1": b10 == 1, "b11 = 0": b11 == 0, "f_2 = 0": f2v == 0,
          "3 b20 - b02 = 2": sp.simplify(3*b20 - b02 - 2) == 0,
          "pp4 of the strict fibre = P4 of GS": sp.simplify(pp4_pred - P4_gs) == 0}
for name, okk in checks.items():
    print(f"   {name}: {okk}")
# I4: I(psi) = (1/2 pi) * poloidal circulation = (1/2 pi) iota |grad psi| (2 pi rho) / R at leading order
rho = sp.Symbol("rho", positive=True)
I_lead = (i1*rho**2/2)*rho*rho                              # iota = i1 psi, |grad psi| = rho, R0 = 1
print("I at leading order =", I_lead, "; = j2 q^2 (q = rho^2):", sp.simplify(I_lead - j2*rho**4) == 0,
      "; M278 at k = 1, sigma = 0 gives 2 I4 = 2 j2")
assert all(checks.values()) and sp.simplify(I_lead - j2*rho**4) == 0
print("PASS gs0")
