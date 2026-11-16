"""Closed curves in the class G = 0: Bishop curvatures (k1, k2) = (alpha cos s, -beta sin s) (nu = 1 by scaling;
eta^2 = alpha*beta).  The curve has two families of 2-fold rotation axes: l1 through x(0) along e1(0), l2 through
x(pi/2) along e2(pi/2).  It closes after q half-periods iff l1 and l2 intersect and their angle is pi*p/q.
Finds (alpha, beta) for given p/q by Newton, prints curve data.
usage: g0_closed.py p q [alpha0 beta0]
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve

def frame(alpha, beta, s1, n_eval=None):
    def f(s, y):
        t, e1, e2 = y[3:6], y[6:9], y[9:12]
        k1, k2 = alpha * np.cos(s), -beta * np.sin(s)
        return np.concatenate([t, k1 * e1 + k2 * e2, -k1 * t, -k2 * t])
    y0 = np.concatenate([np.zeros(3), [0, 0, 1], [1, 0, 0], [0, 1, 0]])
    sol = solve_ivp(f, [0, s1], y0, rtol=1e-12, atol=1e-14, method='DOP853', t_eval=n_eval)
    return sol

def lines(alpha, beta):
    y = frame(alpha, beta, np.pi / 2).y[:, -1]
    x, e2 = y[0:3], y[9:12]
    e1_0 = np.array([1.0, 0, 0])
    cr = np.cross(e1_0, e2)
    dist = x @ cr / np.linalg.norm(cr)
    ang = np.arccos(np.clip(e1_0 @ e2, -1, 1))
    return dist, ang

if __name__ == '__main__':
    p, q = int(sys.argv[1]), int(sys.argv[2])
    target = np.pi * p / q
    if len(sys.argv) > 4:
        starts = [(float(sys.argv[3]), float(sys.argv[4]))]
    else:
        starts = [(a, b) for a in (0.5, 1.0, 1.5, 2.5, 4.0) for b in (0.3, 0.7, 1.2, 2.0, 3.5)]
    found = []
    for a0, b0 in starts:
        def F(z):
            d, ang = lines(abs(z[0]), abs(z[1]))
            return [d, ang - target]
        z, info, ier, msg = fsolve(F, [a0, b0], full_output=True, xtol=1e-13)
        if ier == 1 and np.linalg.norm(info['fvec']) < 1e-10:
            a, b = abs(z[0]), abs(z[1])
            if not any(abs(a - fa) + abs(b - fb) < 1e-7 for fa, fb in found) and abs(a - b) > 1e-6:
                found.append((a, b))
    print('p/q = %d/%d: %d distinct solutions (alpha, beta), alpha != beta' % (p, q, len(found)))
    for a, b in sorted(found):
        # closure check over q half-periods
        sol = frame(a, b, q * np.pi)
        xend = sol.y[0:3, -1]; tend = sol.y[3:6, -1]
        s = np.linspace(0, q * np.pi, 4001)
        y = frame(a, b, q * np.pi, n_eval=s).y
        kap = np.sqrt((a * np.cos(s)) ** 2 + (b * np.sin(s)) ** 2)
        tau = -a * b / kap ** 2
        print('  alpha=%.12f beta=%.12f eta^2=%.6f | closure |x(L)-x(0)|=%.1e |t(L)-t(0)|=%.1e | L=%.4f kappa in [%.3f, %.3f] '
              'int tau/2pi=%.4f' % (a, b, a * b, np.linalg.norm(xend), np.linalg.norm(tend - [0, 0, 1]), q * np.pi,
                                    kap.min(), kap.max(), np.trapezoid(tau, s) / (2 * np.pi)))
