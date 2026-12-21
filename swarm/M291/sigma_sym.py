"""M291: exact (sympy) check of the first-order vacuum transform identity without quasisymmetry.

Vacuum Boozer coordinates (r, theta, phi), B = G0 grad(phi), psi = Bbar r^2/2. With v = d_phi x + iota d_theta x:
  (1) v . d_theta x = 0,  (2) v . d_r x = 0,  (3) |v| = G0/|B|,  (4) (d_r x  x  d_theta x) . d_phi x = Bbar r G0/|B|^2.
Position x = r0(phi) + r (X1 n + Y1 b) + r^2 (X2 n + Y2 b + Z2 t), Frenet frame with l' = |r0'|.
Ansatz X1 = g cos u, Y1 = (c/g)(sin u + sigma cos u), u = theta - N phi + chi(phi), c = Bbar/B0(phi).
Claim: theta-mean of (1) at O(r^2) = (c^2/(2 g^2)) [sigma' + (iota - N + chi')(g^4/c^2 + 1 + sigma^2) + 2 l' tau g^2/c],
(3) at O(r) gives |B|_1 = kappa B0 X1, (4) at O(r) gives X1 Y1_theta - Y1 X1_theta = c.
Run: SW_MEM_GB=1 swarm/sw run M291 swarm/M291/sigma_sym.py > swarm/M291/sigma_sym.txt"""
import sympy as sp

ph, th, r, io, N = sp.symbols("phi theta r iota N", real=True)
g, c, sig, chi, lp, kap, tau, B0 = [sp.Function(s, real=True)(ph) for s in ("g", "c", "sigma", "chi", "lp", "kappa", "tau", "B0")]
X2, Y2, Z2 = [sp.Function(s, real=True)(th, ph) for s in ("X2", "Y2", "Z2")]
u = th - N * ph + chi
X1 = g * sp.cos(u)
Y1 = (c / g) * (sp.sin(u) + sig * sp.cos(u))


def dphi(V):
    """phi-derivative of V = (V_t, V_n, V_b) in the Frenet frame, s-derivative scaled by l'."""
    Vt, Vn, Vb = V
    return (sp.diff(Vt, ph) - lp * kap * Vn,
            sp.diff(Vn, ph) + lp * kap * Vt - lp * tau * Vb,
            sp.diff(Vb, ph) + lp * tau * Vn)


def dot(A, Bv):
    return sum(a * b for a, b in zip(A, Bv))


# x - r0 in the frame; d_phi r0 = l' t
xrel = (r ** 2 * Z2, r * X1 + r ** 2 * X2, r * Y1 + r ** 2 * Y2)
dph = tuple(a + b for a, b in zip((lp, 0, 0), dphi(xrel)))
dth = tuple(sp.diff(a, th) for a in xrel)
drr = tuple(sp.diff(a, r) for a in xrel)
v = tuple(a + io * b for a, b in zip(dph, dth))

c1 = sp.expand(dot(v, dth))
c2 = sp.expand(dot(v, drr))
o1 = c1.coeff(r, 2)
o2 = c2.coeff(r, 1)
print("(1) at O(r):", sp.simplify(c1.coeff(r, 1)), "  (2) at O(1):", sp.simplify(c2.coeff(r, 0)))
mean1 = sp.integrate(sp.expand(o1), (th, 0, 2 * sp.pi)) / (2 * sp.pi)
mean1 = sp.simplify(mean1)
claim = c ** 2 / (2 * g ** 2) * (sp.diff(sig, ph) + (io - N + sp.diff(chi, ph)) * (g ** 4 / c ** 2 + 1 + sig ** 2)
                                 + 2 * lp * tau * g ** 2 / c)
print("theta-mean of (1) at O(r^2) minus claim:", sp.simplify(mean1 - claim))

# (3): |v|^2 = l'^2 (1 - 2 r kappa X1) + O(r^2) -> |B| = G0/|v| = B0 (1 + r kappa X1) with l' = G0/B0
vv = sp.expand(dot(v, v))
print("|v|^2 at O(1):", sp.simplify(vv.coeff(r, 0)), "  at O(r):", sp.simplify(vv.coeff(r, 1)),
      " -> |B|_1/B0 = kappa X1")
# (4): Jacobian at O(r): frame (t, n, b) right-handed, so (A x B) . C = det[A; B; C] in (t, n, b) components
J = sp.Matrix([drr, dth, dph]).det()
J1 = sp.simplify(sp.expand(J).coeff(r, 1))
print("Jacobian at O(r) / l':", sp.simplify(J1 / lp), " (claim: X1 Y1_th - Y1 X1_th = c)")
print("X1 Y1_th - Y1 X1_th =", sp.simplify(X1 * sp.diff(Y1, th) - Y1 * sp.diff(X1, th)))

# QS reduction: g = etabar/kappa, c = 1, chi = 0 -> Landreman-Sengupta (2019) sigma equation with I2 = 0
eb = sp.symbols("etabar", positive=True)
red = claim.subs({g: eb / kap, c: 1, chi: 0}).doit()
ls = (sp.diff(sig, ph) + (io - N) * (eb ** 4 / kap ** 4 + 1 + sig ** 2) + 2 * lp * tau * eb ** 2 / kap ** 2) / (2 * eb ** 2 / kap ** 2)
print("QS reduction minus LS sigma equation (I2 = 0):", sp.simplify(red - ls))

# phase-drift bound: gamma~ = (kappa g/B0) e^{i chi}: |gamma~'|^2 - chi'^2 (kappa g/B0)^2 = ((kappa g/B0)')^2 >= 0
A = kap * g / B0
gt = A * sp.exp(sp.I * chi)
d = sp.diff(gt, ph)
print("|gamma~'|^2 - chi'^2 |gamma~|^2 - (|gamma~|')^2 =",
      sp.simplify(sp.expand(d * sp.conjugate(d)) - sp.diff(chi, ph) ** 2 * A ** 2 - sp.diff(A, ph) ** 2))
