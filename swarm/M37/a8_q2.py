"""M37 a8: cross-check of M23's second-order near-axis equation (M23 theorem.md, Theorem 2) on a real stage-9 JET.
M23 (formal Boozer near-axis expansion, eta = 1, B0 = 1, arclength):  with w = kappa'/kappa, a = 1/kappa,
Theta = (P^2 + T^2)/2, nu = (T - tau) kappa^2:
  Q2 = (8/3) Theta'' + (4/3) w (Theta' + 2 P Theta) - (20/3) P Theta' - (8/3) P^2 Theta
       + [(16/3) nu^2 a^4 + (4/3) nu^2 - 8 nu a^2 T] Theta + (4/3) nu a^2 (P' T - P T') - 4 nu T
       + (2/3) kappa^2 [P' - 2 P^2 + w P + w^2] - (1/3) nu^2 kappa^2 + (2/3) nu^2 a^2
       + b20 [ -(4/3) nu^2 a^2 + (2/3) nu^2 kappa^2 - (4/3) kappa^2 (w - P)^2 + (16/3) nu T ]
       + b02 [  (2/3) nu^2 a^2 - (4/3) nu^2 kappa^2 + (2/3) kappa^2 (w - P)^2 - (8/3) nu T ]
       + b11 [ -4 nu a^2 P - 4 (w - P) T - 2 nu kappa^2 (w - P) ]  = 0     along the axis, b20, b02, b11 CONSTANTS.
On an elliptic jet (d = det Hess_perp psi > 0) the scaling eta = 1 is: lengths times eta, eta^4 = y^2 kappa^4 / d
(then d = nu^2 with nu = y kappa^2).  Test: the four equations D^k Q2 = 0, k = 0..3, for the three unknown constants.
usage: a8_q2.py [json jet]"""
import sys, json
sys.path.insert(0, 'swarm/M36')
import numpy as np
from jetsys import JetSys
from axis import series_from_jet, AxisData

fn = sys.argv[1] if len(sys.argv) > 1 else 'swarm/M36/runs/real_jet9_ell.json'
J = json.load(open(fn))
S = JetSys(J['L'])
X = S.zero()
for k, val in J['chi'].items():
    X[S.ic[tuple(int(a) for a in k.split(','))]] = float(val)
for c in range(3):
    for k, val in J['u'][c].items():
        X[S.iu[c][tuple(int(a) for a in k.split(','))]] = float(val)
R, chi, u = series_from_jet(S, X, 8)
A = AxisData(R, chi, u)
m = R.mul
y0 = A.T[0] - A.tau[0]; d0 = A.detQ[0]; k0 = A.kappa[0]
print('second jet: P %.5f T %.5f tau %.5f kappa %.5f s1 %.5f s2 %.5f | y %.5f det Q %.6f W %.5f' % (A.P[0], A.T[0], A.tau[0], k0, A.s1[0], A.s2[0], y0, d0, A.W[0]))
if d0 <= 0:
    raise SystemExit('hyperbolic jet (det Q <= 0): the scaling eta = 1 needs det Q > 0')
eta = (y0 ** 2 * k0 ** 4 / d0) ** 0.25
print('eta = %.6f; in eta = 1 units: kappa %.5f, nu = y kappa^2 = %.5f, sqrt(d) = %.5f' % (eta, k0 / eta, (y0 / eta) * (k0 / eta) ** 2, np.sqrt(d0) / eta))
kap = A.kappa / eta; P = A.P / eta; T = A.T / eta; tau = A.tau / eta
D = lambda f: A.D(f) / eta
nu = m(T - tau, m(kap, kap))                        # a series; constant along the axis
a = R.inv(kap); a2 = m(a, a); k2 = m(kap, kap)
w = m(D(kap), a)
Th = (m(P, P) + m(T, T)) * 0.5
Th1 = D(Th); Th2 = D(Th1); P1 = D(P); T1 = D(T)
nu2 = m(nu, nu)
wP = w - P
q0 = (8 / 3) * Th2 + (4 / 3) * m(w, Th1 + 2 * m(P, Th)) - (20 / 3) * m(P, Th1) - (8 / 3) * m(m(P, P), Th) \
    + m((16 / 3) * m(nu2, m(a2, a2)) + (4 / 3) * nu2 - 8 * m(nu, m(a2, T)), Th) + (4 / 3) * m(m(nu, a2), m(P1, T) - m(P, T1)) - 4 * m(nu, T) \
    + (2 / 3) * m(k2, P1 - 2 * m(P, P) + m(w, P) + m(w, w)) - (1 / 3) * m(nu2, k2) + (2 / 3) * m(nu2, a2)
q1 = -(4 / 3) * m(nu2, a2) + (2 / 3) * m(nu2, k2) - (4 / 3) * m(k2, m(wP, wP)) + (16 / 3) * m(nu, T)
q2 = (2 / 3) * m(nu2, a2) - (4 / 3) * m(nu2, k2) + (2 / 3) * m(k2, m(wP, wP)) - (8 / 3) * m(nu, T)
q3 = -4 * m(m(nu, a2), P) - 4 * m(wP, T) - 2 * m(m(nu, k2), wP)
print('nu along the axis: value %.6f, D nu = %.1e, D^2 nu = %.1e' % (nu[0], D(nu)[0], D(D(nu))[0]))
K = 4
rows = []; rhs = []
f = [q1, q2, q3, q0]
for k in range(K):
    rows.append([g[0] for g in f[:3]]); rhs.append(-f[3][0])
    f = [D(g) for g in f]
M = np.array(rows); r = np.array(rhs)
sol, res, rk, sv = np.linalg.lstsq(M[:3], r[:3], rcond=None)
print('constants from D^k Q2 = 0, k = 0, 1, 2:  b20 = %.8f, b02 = %.8f, b11 = %.8f' % tuple(sol))
print('prediction check, k = 3:  sum = %.3e   (size of the terms: %.3e)' % (M[3] @ sol - r[3], np.abs(M[3] * sol).max() + abs(r[3])))
sol4, *_ = np.linalg.lstsq(M, r, rcond=None)
print('least squares on k = 0..3: b = (%.8f, %.8f, %.8f), residual %.2e; singular values of the 4x3 matrix: %s' % (sol4[0], sol4[1], sol4[2], np.linalg.norm(M @ sol4 - r), ' '.join('%.2e' % s for s in np.linalg.svd(M, compute_uv=False))))
