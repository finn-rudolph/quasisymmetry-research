"""M294 referee (own idea). Grad-Shafranov about an axis with iota(0) = 0, iota'(0) != 0: is the near-axis
expansion determined by the profiles alone?  Same equation as gs0.py, written independently:
    iota^2 Delta* psi + iota iota' |grad psi|^2 + R^2 p_psi + F F_psi = 0,   R = 1 - a, Z = c,
psi = psi_2 + psi_3 + psi_4 + psi_5 (general homogeneous), psi_2 = rho^2/2 (round, forced at degree 4),
iota = i1 psi + i2 psi^2 + i3 psi^3, p_psi = sum P_j q^j, F F_psi = sum f_j q^j (q = 2 psi).
At degree d the unknown psi_{d-2} enters linearly through an operator L_j (j = d-2); claim (hand computation):
on r^j e^{i m theta}, L_j = i1^2 r^(j+2) [ (j^2 - m^2)/4 + j - 1 ], never zero.  Checked here for j = 3, 4, 5:
the linear system for psi_j has full rank, so psi_3, psi_4, psi_5 are unique given the profiles.
"""
import sympy as sp

a, c = sp.symbols("a c")
i1, i2, i3 = sp.symbols("i1 i2 i3")
P = sp.symbols("P0:4")
f = sp.symbols("f0:4")
TOP = 7
coef = {j: sp.symbols(f"A{j}_0:{j+1}") for j in (3, 4, 5)}
psi = (a*a + c*c)/2 + sum(sum(coef[j][i]*a**(j - i)*c**i for i in range(j + 1)) for j in coef)


def trunc(e, top=TOP):
    Pp = sp.Poly(sp.expand(e), a, c)
    return sum((co*a**x*c**y for (x, y), co in zip(Pp.monoms(), Pp.coeffs()) if x + y <= top), sp.Integer(0))


def hom(e, d):
    Pp = sp.Poly(sp.expand(e), a, c)
    return sum((co*a**x*c**y for (x, y), co in zip(Pp.monoms(), Pp.coeffs()) if x + y == d), sp.Integer(0))


R = 1 - a
# Delta* = d_RR - (1/R) d_R + d_ZZ; d_R = -d_a; -(1/R) d_R = (1/R) d_a, 1/R = sum a^n
invR = sum(a**n for n in range(TOP + 1))
dstar = trunc(sp.diff(psi, a, 2) + sp.diff(psi, c, 2) + invR*sp.diff(psi, a), TOP - 4)
grad2 = trunc(sp.diff(psi, a)**2 + sp.diff(psi, c)**2, TOP - 2)
iota = trunc(i1*psi + i2*psi**2 + i3*psi**3, TOP)
iotap = trunc(i1 + 2*i2*psi + 3*i3*psi**2, TOP)
q = 2*psi
ppsi = trunc(sum(P[j]*q**j for j in range(4)), TOP)
ffp = trunc(sum(f[j]*q**j for j in range(4)), TOP)
gs = trunc(trunc(iota**2)*dstar + trunc(iota*iotap)*grad2 + trunc(R**2*ppsi) + ffp)
sol = {}
eqs = []
for d in range(0, 4):
    h = hom(gs, d)
    eqs += sp.Poly(h, a, c).coeffs() if h != 0 else []
sol.update(sp.solve(eqs, [P[0], f[0], P[1], f[1]], dict=True)[0])
print("degrees 0-3:", sol)
e4 = sp.Poly(sp.expand(hom(gs, 4).subs(sol)), a, c).coeffs()
s4 = sp.solve(e4, [f[2]], dict=True)
print("degree 4 (round psi_2):", s4)
sol.update(s4[0])
for j in (3, 4, 5):
    d = j + 2
    e = sp.expand(hom(gs, d).subs(sol))
    eqs = sp.Poly(e, a, c).coeffs()
    A, rhs = sp.linear_eq_to_matrix(eqs, list(coef[j]))
    rk = A.rank()
    print(f"degree {d}: {len(eqs)} equations in the {j+1} coefficients of psi_{j}: rank {rk}")
    assert rk == j + 1
    s_ = sp.solve(eqs, list(coef[j]), dict=True)
    assert len(s_) == 1
    sol.update({k_: sp.factor(v_) for k_, v_ in s_[0].items()})
    print(f"   psi_{j} =", sp.factor(sum(sol[coef[j][i]]*a**(j - i)*c**i for i in range(j + 1))))
    odd = [sol[coef[j][i]] for i in range(1, j + 1, 2)]
    print(f"   coefficients odd in c (up-down asymmetric): {odd}")
# indicial factor on r^j e^{i m theta} from the hand computation
for j in (3, 4, 5):
    print(f"j={j}: (j^2-m^2)/4 + j - 1 for m = j, j-2, ...:", [sp.Rational(j*j - m*m, 4) + j - 1 for m in range(j, -1, -2)])
print("PASS gs_free: psi_3, psi_4, psi_5 are determined by the profiles (no free shape data)")
