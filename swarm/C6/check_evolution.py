"""(a) 40-digit check on a random polynomial map x(p,s,t) of the evolution identity for the second fundamental form
       d_p II_ij = (L_shift II)_ij + D_i D_j N0 - N0 (II h^-1 II)_ij ,   x_p = N0 n + shift^k x_k,  II_ij = n.x_ij.
(b) symbolic: branch A with C = D = 0 (h = diag(U(t), b(t)), shift = (alpha(s,t), w(t)/b(t)), N0 = (U b)^(-1/2),
       II = (sqrt(Ub)/2)(l, m, n), l = 2U alpha_s - U1 + (w/b)U', m = U alpha_t, n = n(t)):
       d_s [RHS_tt] = (3/4) sqrt(Ub) U d_s(alpha_t^2), while the left side d_p II_tt is s-independent.
"""
import sympy as sp, random
random.seed(5)
p, s, t = sp.symbols('p s t')
# ---------- (a)
mons = [p**i * s**j * t**k for i in range(3) for j in range(3) for k in range(3) if i + j + k <= 3]
x = sp.Matrix([sum(sp.Rational(random.randint(-4, 4), random.randint(1, 3)) * m for m in mons) for _ in range(3)]) + sp.Matrix([p, 2 * s, 3 * t])
Y = [s, t]
xi = [x.diff(v) for v in Y]; xp = x.diff(p)
h = sp.Matrix(2, 2, lambda i, j: xi[i].dot(xi[j])); hi = h.inv()
cr = xi[0].cross(xi[1]); nrm = sp.sqrt(cr.dot(cr)); n = cr / nrm
N0 = xp.dot(n)
cov = sp.Matrix([xp.dot(xi[0]), xp.dot(xi[1])]); sh = hi * cov
II = sp.Matrix(2, 2, lambda i, j: x.diff(Y[i], Y[j]).dot(n))
Gam = lambda k, i, j: sum(hi[k, a] * (sp.diff(h[a, i], Y[j]) + sp.diff(h[a, j], Y[i]) - sp.diff(h[i, j], Y[a])) for a in range(2)) / 2
pt = {p: sp.Rational(1, 4), s: sp.Rational(-1, 3), t: sp.Rational(2, 5)}
worst = 0
for i in range(2):
    for j in range(i, 2):
        lhs = sp.diff(II[i, j], p)
        lie = sum(sh[k] * sp.diff(II[i, j], Y[k]) + II[k, j] * sp.diff(sh[k], Y[i]) + II[i, k] * sp.diff(sh[k], Y[j]) for k in range(2))
        hess = sp.diff(N0, Y[i], Y[j]) - sum(Gam(k, i, j) * sp.diff(N0, Y[k]) for k in range(2))
        quad = N0 * sum(II[i, k] * hi[k, l] * II[l, j] for k in range(2) for l in range(2))
        worst = max(worst, abs(sp.N((lhs - lie - hess + quad).subs(pt), 40)))
print('(a) evolution identity, max |residual| over ij at a rational point (40 digits):', sp.N(worst, 3))
# ---------- (b)
U = sp.Function('U')(t); b = sp.Function('b')(t); U1 = sp.Function('U1')(t); w = sp.Function('w')(t); nn = sp.Function('n')(t)
al = sp.Function('alpha')(s, t)
be = w / b; Dl = U * b; sq = sp.sqrt(Dl)
l = 2 * U * sp.diff(al, s) - U1 + be * sp.diff(U, t); m = U * sp.diff(al, t)
II = sq / 2 * sp.Matrix([[l, m], [m, nn]]); h = sp.diag(U, b); hi = h.inv(); sh = [al, be]; N0 = 1 / sq
Gam = lambda k, i, j: sum(hi[k, a] * (sp.diff(h[a, i], Y[j]) + sp.diff(h[a, j], Y[i]) - sp.diff(h[i, j], Y[a])) for a in range(2)) / 2
i = j = 1
lie = sum(sh[k] * sp.diff(II[i, j], Y[k]) + II[k, j] * sp.diff(sh[k], Y[i]) + II[i, k] * sp.diff(sh[k], Y[j]) for k in range(2))
hess = sp.diff(N0, Y[i], Y[j]) - sum(Gam(k, i, j) * sp.diff(N0, Y[k]) for k in range(2))
quad = N0 * sum(II[i, k] * hi[k, l2] * II[l2, j] for k in range(2) for l2 in range(2))
rhs_tt = lie + hess - quad
print('(b) d_s RHS_tt - (3/4) sqrt(Ub) U d_s(alpha_t^2) =', sp.simplify(sp.diff(rhs_tt, s) - sp.Rational(3, 4) * sq * U * sp.diff(sp.diff(al, t)**2, s)))
