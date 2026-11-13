"""End-to-end check of the reduced coordinates on a genuine unit-speed Euler flow: the screw pinch
t = cos a(r) e_z + sin a(r) e_theta, phi'(r) = -sin^2 a / r.  Builds r(s, T, phi) explicitly and checks
r_T = r_s x r_ss, r_ss.r_phi = 1, alpha_s = 1, alpha_T = -Omega, h_s = (Omega - 2 tau)/kappa^2,
h_T + 2 tau h_s = 1  (kappa, tau constant on lines here). Exact (sympy)."""
import sympy as sp
r, s, T = sp.symbols('r s T', positive=True)
a = sp.Function('a')(r)
th0, z0 = sp.Function('theta0')(r), sp.Function('z0')(r)
kap = sp.sin(a)**2/r
tau = sp.sin(a)*sp.cos(a)/r
th = th0 + s*sp.sin(a)/r - T*kap*sp.cos(a)/r
z = z0 + s*sp.cos(a) + T*kap*sp.sin(a)
X = sp.Matrix([r*sp.cos(th), r*sp.sin(th), z])
Xs, XT = X.diff(s), X.diff(T)
Xss = Xs.diff(s)
phip = -sp.sin(a)**2/r
Xphi = X.diff(r)/phip
tv = Xs
nv = Xss/kap
bv = tv.cross(nv)
simp = lambda e: sp.simplify(sp.trigsimp(sp.simplify(e)))
print("LIE:", [simp(c) for c in (XT - Xs.cross(Xss))])
print("r_ss.r_phi - 1:", simp(Xss.dot(Xphi) - 1))
al, ga = Xphi.dot(tv), Xphi.dot(bv)
Om = sp.diff(a, r) + sp.sin(a)*sp.cos(a)/r          # t.curl t for the screw pinch
h = ga/kap
print("alpha_s - 1:", simp(al.diff(s) - 1), " alpha_T + Omega:", simp(al.diff(T) + Om))
print("h_s - (Omega-2tau)/kappa^2:", simp(h.diff(s) - (Om - 2*tau)/kap**2))
print("h_T + 2 tau h_s - 1:", simp(h.diff(T) + 2*tau*h.diff(s) - 1))
