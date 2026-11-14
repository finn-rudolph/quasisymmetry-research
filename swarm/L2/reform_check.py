"""L2: symbolic checks of the closed-line reformulation (NOTES H1).

Closed-line coordinates (rho, th, z): B = lam(rho) X_th, E = |X_th|^2, g_ij = X_i.X_j, Jac = det(X_r, X_th, X_z).
 Q1 = d_z E,  Q2 = d_th(lam g_thz) - d_z(lam E),  Q3 = d_th(lam Jac),
 Q4 = -lam [d_r(lam E) - d_th(lam g_rth)] - p'.
Claim (Bianchi for d(B^flat)): d_z Q4 / lam = d_r Q2 + d_th F_zr,  F_zr = d_z(lam g_rth) - d_r(lam g_thz),
so given Q1 = Q2 = 0: d_z Q4 = lam^2 d_th d_z g_rth.  Check 1: this identity for a generic map X.
Check 2: the twisted elliptic pinch (exact (W) solution, C1 sk_weak_qs.py) satisfies (a) (b) (c) (d') (e).
"""
import sympy as sp

r, th, z = sp.symbols('rho theta zeta', real=True)
lam = sp.Function('lam')(r)
p = sp.Function('p')(r)


def quantities(X):
    Xr, Xt, Xz = [sp.Matrix([sp.diff(c, v) for c in X]) for v in (r, th, z)]
    E = Xt.dot(Xt)
    gtz = Xt.dot(Xz)
    grt = Xr.dot(Xt)
    Jac = Xr.dot(Xt.cross(Xz))
    return E, gtz, grt, Jac


# ---- check 1: generic map
X = sp.Matrix([sp.Function(f'X{i}')(r, th, z) for i in range(3)])
E, gtz, grt, Jac = quantities(X)
Q2 = sp.diff(lam * gtz, th) - sp.diff(lam * E, z)
Q4 = -lam * (sp.diff(lam * E, r) - sp.diff(lam * grt, th)) - sp.diff(p, r)
Fzr = sp.diff(lam * grt, z) - sp.diff(lam * gtz, r)
ident = sp.expand(sp.diff(Q4, z) / lam - sp.diff(Q2, r) - sp.diff(Fzr, th))
print('check 1 (Bianchi identity, generic X):', 'OK' if ident == 0 else ident)

# ---- check 2: twisted elliptic pinch, X = (R_alpha(z) (a rho cos th, b rho sin th), z)
a, b, l0 = sp.symbols('a b lambda0', positive=True)
al = sp.Function('alpha')(z)
x0, y0 = a * r * sp.cos(th), b * r * sp.sin(th)
X = sp.Matrix([sp.cos(al) * x0 - sp.sin(al) * y0, sp.sin(al) * x0 + sp.cos(al) * y0, z])
E, gtz, grt, Jac = quantities(X)
lamc = l0
# radial balance: -lam^2 [d_r E - d_th g_rth] = p'(rho)  ->  p' must be independent of th, z
P4 = sp.simplify(-lamc**2 * (sp.diff(E, r) - sp.diff(grt, th)))
res = {
    '(a) d_z E': sp.simplify(sp.diff(E, z)),
    '(b) d_th g_thz': sp.simplify(sp.diff(gtz, th)),
    '(c) d_th Jac': sp.simplify(sp.diff(Jac, th)),
    "(d') d_th d_z g_rth": sp.simplify(sp.diff(grt, th, z)),
    '(e) d_th,d_z of p\'': sp.simplify(sp.diff(P4, th)) + sp.simplify(sp.diff(P4, z)),
}
for k, v in res.items():
    print('check 2', k, ':', 'OK' if v == 0 else v)
print('   twisted pinch: g_thz =', sp.simplify(gtz), ', Jac =', sp.simplify(Jac), ", p' =", P4)
# |B| varies along lines and C = u.B ~ g_thz/Jac depends on the line (alpha'(z)): (W) but not (B)
print('   E =', sp.simplify(E))
