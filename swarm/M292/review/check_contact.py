"""Referee check of M292 Theorem 7 (dTheta = (pi/4) J_s eta at a meeting) with the Frenet engine:
finite differences of the Frenet angle in (A, r, y = w^2) at meetings constructed in check_closed.py,
against (pi/4) J_s eta,  eta = -(1 - r A)/(A^2-1) dA - (r/y) dy  (no dr component)."""
import sys
import numpy as np
sys.path.insert(0, 'swarm/M292/review')
from engine import theta_fold_frenet, pqr, jacobi, exponent

pts = [(1.976757, 0.810025, 0.119105), (2.627690, 1.222235, -0.735661), (2.446931, 0.415038, 0.342034),
       (1.403911, 0.672691, 0.096033), (4.710249, 0.555321, 0.048064), (2.717543, 0.269897, 0.017044)]
for (A, w, al) in pts:
    # refine the meeting in alpha at fixed (A, w): pitch = pi J / w -> solve J = 0 by secant
    def Jof(a_):
        p, q, r = pqr(A, w, a_); sol, _ = jacobi(p, q, r); return sol.y[3, -1]
    a0, a1 = al, al + 1e-6
    for _ in range(30):
        j0, j1 = Jof(a0), Jof(a1)
        if j1 == j0: break
        a0, a1 = a1, a1 - j1*(a1 - a0)/(j1 - j0)
        if abs(a1 - a0) < 1e-15: break
    al = a1
    p, q, r = pqr(A, w, al)
    sol, r0 = jacobi(p, q, r)
    Js = sol.y[4, -1]
    th = np.pi/2*(1 + r0)
    sgn = 1 if th <= np.pi/2 else -1          # Frenet gives the folded angle: Theta or pi - Theta
    y = w*w

    def TH(A_, r_, y_):
        w_ = np.sqrt(y_)
        return sgn*theta_fold_frenet(A_, w_, r_*w_)[0]
    h = 1e-5
    g = np.array([(TH(A + h, r, y) - TH(A - h, r, y))/(2*h), (TH(A, r + h, y) - TH(A, r - h, y))/(2*h),
                  (TH(A, r, y + h) - TH(A, r, y - h))/(2*h)])
    pred = np.pi/4*Js*np.array([-(1 - r*A)/(A*A - 1), 0.0, -r/y])
    print(f'A={A:.6f} r={r:+.6f} y={y:.6f} r0={r0:+.6f} J_s={Js:+.6f} | grad Theta (Frenet) = '
          f'({g[0]:+.8f}, {g[1]:+.1e}, {g[2]:+.8f}) | pred = ({pred[0]:+.8f}, 0, {pred[2]:+.8f}) | '
          f'rel {np.linalg.norm(g - pred)/np.linalg.norm(pred):.1e}')
