"""Exploration (lane M274), exact. The axisymmetric equilibria B = grad psi x grad phi + F grad phi with
psi = a q^2 + c q + d q w + g w   (q = R^2, w = z^2; the family of the varying example of 41: a = d = 1, c = -2, g = 0)
solve Grad-Shafranov with p' = -(8a + 2d), (F^2)' = -4g. A level psi = psi1 has constant strength kappa^(1/2) iff
P = 4 q psi_q^2 + psi_z^2 + F1^2 - kappa q vanishes on it. On the level w = n(q)/(d q + g), n = psi1 - a q^2 - c q.
The script expands P (d q + g)^2 on the level and solves for the coefficients."""
import sympy as sp
q, w, a, c, d, g, psi1, F1sq, kappa = sp.symbols("q w a c d g psi1 F1sq kappa")
psi = a*q**2 + c*q + d*q*w + g*w
# Grad-Shafranov operator in (q, z): 4 q psi_qq + psi_zz, with psi_zz = 2 psi_w + 4 w psi_ww
gs = sp.expand(4*q*sp.diff(psi, q, 2) + 2*sp.diff(psi, w) + 4*w*sp.diff(psi, w, 2))
print("Delta* psi =", sp.collect(gs, q), "  (= -q p' - (F^2)'/2)")
P = 4*q*sp.diff(psi, q)**2 + 4*w*sp.diff(psi, w)**2 + F1sq - kappa*q      # psi_z^2 = 4 w psi_w^2
n = psi1 - a*q**2 - c*q
num = sp.expand(sp.cancel(P.subs(w, n/(d*q + g)) * (d*q + g)**2))
co = sp.Poly(num, q).all_coeffs()
print("degree in q:", len(co) - 1)
print("leading coefficient:", sp.factor(co[0]))
for name, sub in (("a = d = 1", {a: 1, d: 1}), ("d = 0", {d: 0}), ("a = 0", {a: 0})):
    cs = [sp.factor(e) for e in sp.Poly(sp.expand(num.subs(sub)), q).all_coeffs()]
    sol = sp.solve(cs, [x for x in (a, c, d, g, psi1, F1sq, kappa) if x not in sub], dict=True)
    print("branch", name, ": coefficients", cs)
    print("   solutions:", sol)
