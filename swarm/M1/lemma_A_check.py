"""Exact (sympy) checks of Lemma A (swarm/M1/lemma_axis_strain.md): strain of the normalised QS symmetry field
u (u.B = 1, B x u = grad psi~) on a regular magnetic axis of a vacuum field:
    S|_perp = (G - B0 J P)/B0^2,   k' + B0 S k + (q0 + w) J k = 0,   q0 = tr Q / 2 = -(B0/2) t.curl u,
Frenet frame:  S = -(1/B0) [[kappa'/kappa, q0 + tau], [q0 + tau, -kappa'/kappa]].
(1) matrix algebra behind the formula (symbolic 2x2 S, P);
(2) agreement with the first-order near-axis QA theory of refs/near_axis_quasisymmetry.tex (eq. sigma, l. 253):
    S from the Boozer map x = r0 + r M(phi) (cos th, sin th) equals the Lemma A formula once sigma' is eliminated;
(3) helical vacuum fields: u Killing (screw), axis a helix R = Ra: tau = -q0 = k/(1+k^2 Ra^2).
Prints OK lines; any failure raises AssertionError.  usage: lemma_A_check.py"""
import sympy as sp

# ---------- (1) algebra ----------
s1, s2, a, c, q0, w, B0 = sp.symbols('s1 s2 a c q0 w B0', real=True)
J = sp.Matrix([[0, -1], [1, 0]])
S = sp.Matrix([[s1, s2], [s2, -s1]])
P = sp.Matrix([[a, c], [c, -a]])
Q = q0 * sp.eye(2) + P
G = B0**2 * S + B0 * J * P                       # inverse of S = (G - B0 J P)/B0^2
assert sp.simplify(G - G.T) == sp.zeros(2)       # G symmetric (vacuum: grad B = Hess chi)
assert sp.simplify(J * Q - (J * Q + (J * Q).T) / 2 - (J * Q - (J * Q).T) / 2) == sp.zeros(2)
assert sp.simplify((J * Q + (J * Q).T) / 2 - J * P) == sp.zeros(2)          # sym(JQ) = JP
A = G / B0 - w * J                                # transverse field-line flow, frame rotating at rate w
assert sp.simplify(A.T + Q * J - (B0 * S + (q0 + w) * J)) == sp.zeros(2)
# Q-ODE  Q' = -(A^T Q + Q A):  trace and traceless parts
rhs = -(A.T * Q + Q * A)
assert sp.simplify(rhs.trace() / 2 - (-B0 * (S * P).trace())) == 0             # q0' = -B0 <P,S>
assert sp.simplify(rhs - rhs.trace() / 2 * sp.eye(2) - (-2 * (q0 + w) * J * P - 2 * B0 * q0 * S)) == sp.zeros(2)
print('OK (1) algebra: A^T + QJ = B0 S + (q0+w) J;  q0\' = -B0<P,S>;  P\' = -2(q0+w)JP - 2 B0 q0 S')

# ---------- (2) first-order near-axis QA (Landreman-Sengupta-Plunk), vacuum, s_psi = s_G = 1 ----------
l = sp.symbols('l', real=True)
etab, G0, iota0, N = sp.symbols('etabar G0 iota0 N', positive=True)
kap, tau, sig = sp.Function('kappa')(l), sp.Function('tau')(l), sp.Function('sigma')(l)
# position r = rho * M * (cos th, sin th) in the Frenet frame (n, b); Boozer psi_B = B0 rho^2 / 2
M = sp.Matrix([[etab / kap, 0], [kap * sig / etab, kap / etab]])
# the angle in the reference's expansion is the helical angle th - N phi, so at fixed (psi, th - N phi)
# u~ = d_phi / G0 for every helicity N:  grad_perp u~_perp = (1/G0) [ M_phi M^{-1} + l_phi tau J ],  l_phi = G0/B0
Mphi = M.diff(l) * G0 / B0                        # d/dphi = (G0/B0) d/dl
gradu = (Mphi * M.inv() + (G0 / B0) * tau * J) / G0
Sboz = sp.simplify((gradu + gradu.T) / 2)
# psi~ = int (iota - N)/G0 dpsi_B: Q = ((iota0 - N)/G0) B0 M^{-T} M^{-1}
Qb = (iota0 - N) / G0 * B0 * (M.inv().T * M.inv())
q0b = sp.simplify(Qb.trace() / 2)
# sigma equation (vacuum, I2 = 0, s_psi = 1):  dsigma/dphi = -(iota0-N)[etab^4/kap^4+1+sig^2] - 2 G0 etab^2 tau/(B0 kap^2)
dsig_dphi = -(iota0 - N) * (etab**4 / kap**4 + 1 + sig**2) - 2 * G0 * etab**2 * tau / (B0 * kap**2)
Sboz = Sboz.subs(sig.diff(l), dsig_dphi * B0 / G0)
Slemma = -(1 / B0) * sp.Matrix([[kap.diff(l) / kap, q0b + tau], [q0b + tau, -kap.diff(l) / kap]])
assert sp.simplify(Sboz - Slemma) == sp.zeros(2), sp.simplify(Sboz - Slemma)
print('OK (2) first-order near-axis QS (any helicity N, vacuum): S from the Boozer map = Lemma A formula')

# ---------- (3) helical vacuum fields ----------
x, y, z, k, Ra, Bz0 = sp.symbols('x y z k R_a B0', positive=True)
# u = (k R e_theta + e_z)/B0 is the normalised screw Killing field of chi = B0 z + sum f_m(R) sin(m(theta - k z));
# on the axis (a helix R = Ra, B || u, u.B = 1): q0 = (1/2) div(B x u) = -(1/2) B.curl u (curl B = 0).
u = sp.Matrix([-k * y, k * x, 1]) / Bz0
curl_u = sp.Matrix([sp.diff(u[2], y) - sp.diff(u[1], z), sp.diff(u[0], z) - sp.diff(u[2], x),
                    sp.diff(u[1], x) - sp.diff(u[0], y)])
# at the axis point (Ra, 0, 0): B = u/|u|^2 (parallel to u, u.B = 1)
u_ax = u.subs({x: Ra, y: 0, z: 0})
B_ax = u_ax / (u_ax.dot(u_ax))
q0h = sp.simplify(-(B_ax.dot(curl_u.subs({x: Ra, y: 0, z: 0}))) / 2)
# torsion of the helix X(z) = (Ra cos kz, Ra sin kz, z)
X = sp.Matrix([Ra * sp.cos(k * z), Ra * sp.sin(k * z), z])
X1, X2, X3 = X.diff(z), X.diff(z, 2), X.diff(z, 3)
cr = X1.cross(X2)
tauh = sp.simplify(cr.dot(X3) / cr.dot(cr))
assert sp.simplify(tauh + q0h) == 0, (tauh, q0h)
print(f'OK (3) helical vacuum fields: tau = {tauh} = -q0 (S = 0 on the helical axis, as Lemma A requires)')
print('     (axisymmetric vacuum: tau = 0 => q0 = 0, i.e. Delta* Psi = 0 at a critical point: L4 Lemma 3 locally)')
