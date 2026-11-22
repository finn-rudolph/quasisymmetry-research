"""M65 s1: exact check (sympy) of the formulas behind the scope reduction to D_ell.

(1) From the normal form of an invariant axis-type second jet (M27 Sec. 3 (AX), M40 Sec. 0, M32 Sec. 2):
        chi = z + (1/2) x^T H x + O(3),  H = [[0,h,1],[h,0,0],[1,0,0]],
        u   = e_z + N x + O(2),          N = [[0,r,1],[t,0,0],[-1,0,0]],  r = h - g/2, t = 2s - h + g/2,
    compute the first-order part of B x u (B = grad chi), check that it is a gradient (symmetric Jacobian on the
    normal plane; the z-row/column must vanish), and read off Q = Hess_perp psi (grad psi = B x u).
(2) Compare with M32 Lemma 2 (d) at P = s1 = 0, T = -h, tau = g/2 - h, s2 = s, and with M24's "Q = diag(h - t, r - h)".
(3) Near-axis dictionary (M32 Sec. 2): nu eta^2 = -g/2, nu / eta^2 = 2h - 2s - g/2 (eta = etabar/kappa, kappa = 1):
    det Q = nu^2, eta^4 = g / v, s = -(tau + (nu/2)(e + 1/e)) with e = eta^2.
(4) M37 Lemma H at the crossing: z = -i g/2, z' = g s, d = det Q = g v/4, R_d(z) = z^2 + d = g (s - h);
    tau + s2 = (g + v)/4, and (tau + s2)^2 - d = (g - v)^2/16 = (h - s)^2 (Lemma H (vi): |tau + s2| >= omega).
(5) Level-2 consistency of the normal form: div u = 0, [u, B] = 0 at order 0, u.B = 1 at order 1.
"""
import sympy as sp
h, g, s, x, y, z = sp.symbols('h g s x y z', real=True)
r = h - g / 2
t = 2 * s - h + g / 2
H = sp.Matrix([[0, h, 1], [h, 0, 0], [1, 0, 0]])
N = sp.Matrix([[0, r, 1], [t, 0, 0], [-1, 0, 0]])
X = sp.Matrix([x, y, z])
ez = sp.Matrix([0, 0, 1])
B = ez + H * X
u = ez + N * X
ok = True
# (5) level-2 equations
divu = N.trace()
comm0 = N * ez - H * ez            # (B.grad)u - (u.grad)B at order 0 = N B0 - H u0
uB1 = sp.expand((u.dot(B) - 1)).subs({x: sp.Symbol('e') * x, y: sp.Symbol('e') * y, z: sp.Symbol('e') * z})
uB1 = sp.Poly(sp.expand(uB1), sp.Symbol('e')).coeff_monomial(sp.Symbol('e'))
print('(5) div u =', divu, '; [u,B] order 0 =', list(comm0), '; (u.B - 1) order 1 =', sp.simplify(uB1))
ok &= divu == 0 and all(c == 0 for c in comm0) and sp.simplify(uB1) == 0
# (1) grad psi = B x u to first order
BxU = B.cross(u)
lin = sp.Matrix([[sp.diff(sp.expand(BxU[i]), v).subs({x: 0, y: 0, z: 0}) for v in (x, y, z)] for i in range(3)])
print('(1) Jacobian of B x u at 0 =', lin.tolist())
Q = lin[:2, :2]
ok &= lin[0, 1] == lin[1, 0] and all(lin[2, j] == 0 and lin[j, 2] == 0 for j in range(3))
v = g - 4 * h + 4 * s
Qexp = sp.diag(-v / 2, -g / 2)
print('    Q = Hess_perp psi =', Q.tolist(), ' equals diag(-v/2, -g/2), v = g - 4h + 4s:', sp.simplify(Q - Qexp) == sp.zeros(2, 2))
ok &= sp.simplify(Q - Qexp) == sp.zeros(2, 2)
print('    det Q - g v/4 =', sp.simplify(Q.det() - g * v / 4))
ok &= sp.simplify(Q.det() - g * v / 4) == 0
# (2) M32 Lemma 2 (d) and M24
P, s1, T, tau, s2 = 0, 0, -h, g / 2 - h, s
Q32 = sp.Matrix([[-T - tau - 2 * s2, P + s1], [P + s1, T - tau]])
Q24 = sp.diag(h - t, r - h)
print('(2) M32 Lemma 2 (d):', sp.simplify(Q32 - Q) == sp.zeros(2, 2), '; M24 diag(h - t, r - h):', sp.simplify(Q24 - Q) == sp.zeros(2, 2))
ok &= sp.simplify(Q32 - Q) == sp.zeros(2, 2) and sp.simplify(Q24 - Q) == sp.zeros(2, 2)
# (3) near-axis dictionary
nu, e = sp.symbols('nu e')
sol = sp.solve([nu * e + g / 2, nu / e - (2 * h - 2 * s - g / 2)], [nu, e], dict=True)
print('(3) nu^2 - det Q =', [sp.simplify(S[nu] ** 2 - Q.det()) for S in sol], '; e^2 - g/v =', [sp.simplify(S[e] ** 2 - g / v) for S in sol])
ok &= all(sp.simplify(S[nu] ** 2 - Q.det()) == 0 and sp.simplify(S[e] ** 2 - g / v) == 0 for S in sol)
nu_, e_ = sp.symbols('nu_ e_', positive=True)
gg, vv = -2 * nu_ * e_, -2 * nu_ / e_
tau_ = sp.Symbol('tau_')
hh = gg / 2 - tau_
ss = hh + (vv - gg) / 4
print('    s + tau + (nu/2)(e + 1/e) =', sp.simplify(ss + tau_ + nu_ / 2 * (e_ + 1 / e_)))
ok &= sp.simplify(ss + tau_ + nu_ / 2 * (e_ + 1 / e_)) == 0
# (4) Lemma H
zc = -sp.I * g / 2
d = g * v / 4
print('(4) z^2 + d - g(s - h) =', sp.simplify(zc ** 2 + d - g * (s - h)), '; (tau + s)^2 - d - (h - s)^2 =',
      sp.simplify((tau + s) ** 2 - d - (h - s) ** 2), '; tau + s - (g + v)/4 =', sp.simplify(tau + s - (g + v) / 4))
ok &= sp.simplify(zc ** 2 + d - g * (s - h)) == 0 and sp.simplify((tau + s) ** 2 - d - (h - s) ** 2) == 0
print('ALL OK' if ok else 'FAILED')
