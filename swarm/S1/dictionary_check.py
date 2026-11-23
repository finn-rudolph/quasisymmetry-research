"""S1: exact check of the near-axis dictionary for the (AX) parameters (h, g, s), k0 = 1.

Inputs are the project's own normal form at an axis-type point (a0 = 0) of the symmetry line l = x-axis:
- the 3-jet of chi from M71 Lemma 3 (swarm/M71/theorem.md Sec. 3):
    chi = Re[w + lam0 x w + (nu/2) x^2 w - (nu/8)|w|^2 w + c3 w^3],  w = y + i z,
    lam0 = k0 + i h0, nu = (k1 + k0^2 - h0^2) + i (h1 + 2 k0 h0),
    24 c3 = (-5k0^2 - 3h0^2 + 3k1 - 2 g a0) + i (2g - 6 k0 h0 + h1)   (a0 = 0 here);
- the transverse 1-jet of u from M71 Lemma 3 (c): r = -d_z u_x = h - g/2, t = -d_x u_z = 2s - r
  (e_perp' = e_par x e_x = -e_z), d_x u_x = d_z u_z = 0 by parity.
Checks (sympy, exact, all of h, g, s, k1, h1 symbolic):
 (1) chi harmonic to the order kept, B(0) = e_y, grad F(0) = (2, 0, 0): curvature of the field line through 0 is 1
     along e_x;
 (2) torsion of the field line through 0 (= the magnetic axis) at 0: expected tau = +-(g/2 - h), free of k1, h1;
 (3) Hess_perp psi from grad psi = B x u: diag(2h - 2s - g/2, -g/2) (guide Statement AX);
 (4) the Frenet-frame transverse linearisations M_B (of B), M_u (of u) and D = M_u - M_B; D preserves Hess_perp psi
     and det D = g v / 4 with v = g - 4h + 4s;
 (5) the Landreman-Sengupta sigma equation (refs/near_axis_quasisymmetry.tex l. 253, vacuum I2 = 0) at sigma = 0 with
     A = etabar^2/kappa^2 = a_n/a_b, mu = (iota0 - N)/(G0/B0): sigma'/(G0/B0) = -2 A s (with the torsion sign fixed by (2)).
Run: .venv/bin/python swarm/S1/dictionary_check.py
"""
import sympy as sp

x, y, z = sp.symbols('x y z', real=True)
h, g, s, k1, h1 = sp.symbols('h g s k1 h1', real=True)
k0 = sp.Integer(1)
w = y + sp.I * z
lam0 = k0 + sp.I * h
nu = (k1 + k0**2 - h**2) + sp.I * (h1 + 2 * k0 * h)
c3 = ((-5 * k0**2 - 3 * h**2 + 3 * k1) + sp.I * (2 * g - 6 * k0 * h + h1)) / 24
absw2 = y**2 + z**2
chi_c = w + lam0 * x * w + nu / 2 * x**2 * w - nu / 8 * absw2 * w + c3 * w**3
chi = sp.expand(sp.re(sp.expand(chi_c)))

X = (x, y, z)
B = [sp.diff(chi, v) for v in X]
at0 = {x: 0, y: 0, z: 0}

def trunc(expr, deg):
    """keep total degree <= deg in x, y, z"""
    p = sp.Poly(sp.expand(expr), x, y, z)
    return sum((c * x**i * y**j * z**l for (i, j, l), c in p.terms() if i + j + l <= deg), sp.Integer(0))

lap = sp.expand(sum(sp.diff(chi, v, 2) for v in X))
print('(1) Laplacian of chi up to degree 0 (exact to the order kept):', trunc(lap, 0))
print('    B(0) =', [sp.simplify(b.subs(at0)) for b in B])
F = sp.expand(sum(b**2 for b in B))
print('    grad F(0) =', [sp.simplify(sp.diff(F, v).subs(at0)) for v in X])

# field line through 0, parametrised by arclength: r' = T, r'' = (T.grad)T, r''' = (T.grad)^2 T
# 1/|B| as a truncated series (F(0) = 1): only derivatives of order <= 2 of T at 0 are needed
delta = sp.expand(F - 1)
invnorm = trunc(1 - delta / 2 + sp.Rational(3, 8) * delta**2, 2)
T = [trunc(b * invnorm, 2) for b in B]
def dirderiv(vec):
    return [trunc(sum(T[j] * sp.diff(vec[i], X[j]) for j in range(3)), 1) for i in range(3)]
r1 = [sp.simplify(c.subs(at0)) for c in T]
d1 = dirderiv(T)
r2 = [sp.simplify(c.subs(at0)) for c in d1]
d2 = dirderiv(d1)
r3 = [sp.simplify(c.subs(at0)) for c in d2]
r1v, r2v, r3v = sp.Matrix(r1), sp.Matrix(r2), sp.Matrix(r3)
cr = r1v.cross(r2v)
kappa = sp.simplify(cr.norm() / r1v.norm()**3)
tau = sp.simplify(cr.dot(r3v) / cr.dot(cr))
print("    r'(0) =", r1, " r''(0) =", r2, " curvature =", kappa)
print('(2) torsion of the field line through 0:', sp.factor(tau), '  ; tau - (g/2 - h) =', sp.simplify(tau - (g / 2 - h)))
nvec = r2v / kappa
bvec = r1v.cross(nvec)
print('    Frenet frame at 0: t =', list(r1v), ' n =', list(nvec), ' b = t x n =', list(bvec))

# transverse 1-jet of u (M71 Lemma 3 (c)), Cartesian (x, z) block, Jacobian J[i][j] = d_j u_i
r_ = h - g / 2
t_ = 2 * s - r_
Ju = sp.Matrix([[0, -r_], [-t_, 0]])          # rows u_x, u_z; columns d_x, d_z
JB = sp.Matrix([[sp.diff(B[0], x), sp.diff(B[0], z)], [sp.diff(B[2], x), sp.diff(B[2], z)]]).subs(at0)
# grad(B/|B|^2) transverse block at 0 equals Hess_perp chi there (b = 1, B.d_x B and B.d_z B enter only the y-row)
print('    Hess_perp chi(0) (x,z) =', JB.tolist())
S_xz = sp.simplify((Ju[0, 1] + Ju[1, 0]) / 2)
print('    strain check: s = -S_xz ?', sp.simplify(-S_xz - s) == 0)

# (3) Hess_perp psi from grad psi = B x u, at 0: psi_xx = h + d_x u_z, psi_zz = -h - d_z u_x (B = e_y, u = e_y)
psi_xx = h + Ju[1, 0]
psi_zz = -h - Ju[0, 1]
print('(3) Hess_perp psi = diag(', sp.simplify(psi_xx), ',', sp.simplify(psi_zz), ')',
      ' expected (2h - 2s - g/2, -g/2):', sp.simplify(psi_xx - (2*h - 2*s - g/2)) == 0, sp.simplify(psi_zz + g/2) == 0)

# (4) Frenet-frame (n, b) components: n = e_x, b = t x n; P maps (x,z)-coords to (n,b)-coords
# b = (0,0,bz): xi_n = xi_x, xi_b = bz * xi_z
bz = bvec[2]
P = sp.diag(1, bz)
# transverse flow of a vector field V along t, written in the Frenet frame: (xi)' = P J P^-1 xi + Rot xi,
# Rot from dn/dl = tau b, db/dl = -tau n: components of a fixed vector obey xi_n' = tau xi_b, xi_b' = -tau xi_n
Rot = sp.Matrix([[0, tau], [-tau, 0]])
M_B = sp.simplify(P * JB * P.inv() + Rot)
M_u = sp.simplify(P * Ju * P.inv() + Rot)
D = sp.simplify(M_u - M_B)
Q = sp.simplify(P * sp.diag(psi_xx, psi_zz) * P.inv())
print('(4) M_B =', M_B.tolist())
print('    M_u =', M_u.tolist())
print('    D = M_u - M_B =', D.tolist(), ' ; Q D + D^T Q =', sp.simplify(Q * D + D.T * Q).tolist())
v = g - 4*h + 4*s
print('    det D - g v/4 =', sp.simplify(D.det() - g * v / 4))

# (5) sigma equation of LS19 at sigma = 0, vacuum: sigma' + mu_phi (A^2 + 1) - 2 Gb A (I2 - s_psi tau_LS) = 0,
# per unit arclength (divide by Gb = G0/B0): sigma'_l = -mu (A^2 + 1) - 2 s_psi A tau_LS.
# Our quantities: A = a_n/a_b = sqrt(psi_zz/psi_xx)  (A^2 = g/v), mu^2 = det D = g v / 4, sign chosen so that g = 2 mu A.
A, mu, spsi = sp.symbols('A mu s_psi', positive=True)
sub = {s: sp.solve(sp.Eq(v, 2 * mu / A), s)[0].subs(g, 2 * mu * A), g: 2 * mu * A}
s_mu = sp.simplify(sub[s])
tau_mu = sp.simplify(tau.subs(g, 2 * mu * A))
print('    with g = 2 mu A, v = 2 mu / A:  s =', s_mu, ' ; tau =', tau_mu)
for sign in (+1, -1):
    tau_LS = sign * tau_mu
    sigma_l = -mu * (A**2 + 1) - 2 * A * tau_LS   # s_psi = +1 representative
    print('(5) tau_LS = %+d * tau_ours: sigma\'_l + 2 A s =' % sign, sp.simplify(sigma_l + 2 * A * s_mu))
h_s0 = sp.solve(sp.Eq(s_mu, 0), h)[0]
print('    on s = 0: h =', sp.factor(h_s0), ', tau =', sp.factor(tau_mu.subs(h, h_s0)),
      ', tau^2 - h^2 - mu^2 =', sp.simplify(tau_mu.subs(h, h_s0)**2 - h_s0**2 - mu**2))
print('    on s = 0: g (g - 4h) - 4 (tau^2 - h^2) =', sp.simplify((g * (g - 4*h) - 4 * ((g/2 - h)**2 - h**2))))

# (6) Bridge to M23's near-axis variables (swarm/M23/theorem.md Sec. 0-1, Lemma 1, exact there):
#   Hess Phi on the axis = [[-P, -T, kappa], [-T, P, 0], [kappa, 0, 0]] in (n, b, t), P = kappa'/kappa - nu sigma,
#   T = tau + nu a^2 (a^2 = etabar^2/kappa^2 = A), Riccati sigma' + nu (1 + sigma^2 + a^4) + 2 tau a^2 = 0,
#   nu = (iota0 - N) 2 pi / L.  At the crossing (kappa = 1, kappa' = 0, sigma = 0) compare with the (AX) normal form
#   (M40 Sec. 0: Hess chi = [[-P, -T, 1], [-T, P, 0], [1, 0, 0]], invariant jets P = 0, T = -h) and with M40 Lemma 1
#   (P'(0) = q + 4 h s, kappa''/kappa = q - (g - 4h) s).
nu, kpp = sp.symbols('nu kpp')       # kpp = kappa''/kappa at the crossing
tau_s = sp.symbols('tau_s')
T_M23 = tau_s + nu * A
sol_nu = sp.solve(sp.Eq(T_M23.subs(tau_s, tau_mu), -h), nu)
print('(6) M23 bridge: T = tau + nu A = -h  <=>  nu =', sol_nu, ' (so nu = -mu: same quantity, opposite orientation)')
sig_p = sp.simplify((-nu * (1 + A**2) - 2 * tau_s * A).subs({nu: -mu, tau_s: tau_mu}))
print("    M23 Riccati at sigma = 0: sigma'_M23 =", sp.factor(sig_p), ' ; minus 2 A s:', sp.simplify(sig_p - 2 * A * s_mu))
q = sp.symbols('q')
P_prime_M23 = kpp - nu * sig_p
P_prime_M40 = q + 4 * h * s_mu
kpp_M40 = q - (2 * mu * A - 4 * h) * s_mu
print("    P'(0): M23 (kappa''/kappa - nu sigma') minus M40 (q + 4 h s), with kappa''/kappa from M40 Remark 1.2:",
      sp.simplify(P_prime_M23.subs({nu: -mu, kpp: kpp_M40}) - P_prime_M40))
