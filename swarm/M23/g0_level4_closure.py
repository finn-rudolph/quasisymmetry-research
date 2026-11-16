"""Closure along the fourth-order locus F4 = D4 = 0 of the class G = 0 (pressure/current).

Bishop curvature K(s) = e^{i I2 s}(alpha cos(nu s) - (i/alpha) sin(nu s)), alpha^2 = A + sqrt(A^2 - 1) (eta = 1).
2-fold axes: l1 through x(0) along e1(0); l2 through x(s1), s1 = pi/(2 nu), along -sin(c) e1 + cos(c) e2, c = I2 s1.
Closed after q half-periods iff dist(l1, l2) = 0 and angle(l1, l2) = pi p/q.
Follows both real branches of F4 = D4 = 0 in A and prints dist and angle/pi.
"""
import sympy as sp, numpy as np, pickle, sys
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve, brentq

cr = pickle.load(open('swarm/M23/runs/g0_level4_curve.pkl', 'rb'))
nu, A, I2 = sp.symbols('nu A I2')
F4 = sp.lambdify((nu, A, I2), sp.sympify(cr['F4'])); D4 = sp.lambdify((nu, A, I2), sp.sympify(cr['D4']))

def lines(Av, i2, n):
    al = np.sqrt(Av + np.sqrt(Av * Av - 1.0))
    def f(s, y):
        t, e1, e2 = y[3:6], y[6:9], y[9:12]
        K = np.exp(1j * i2 * s) * (al * np.cos(n * s) - 1j / al * np.sin(n * s))
        k1, k2 = K.real, K.imag
        return np.concatenate([t, k1 * e1 + k2 * e2, -k1 * t, -k2 * t])
    y0 = np.concatenate([np.zeros(3), [0, 0, 1], [1, 0, 0], [0, 1, 0]])
    s1 = np.pi / (2 * abs(n))
    y = solve_ivp(f, [0, s1], y0, rtol=1e-12, atol=1e-14, method='DOP853').y[:, -1]
    x, e1, e2 = y[0:3], y[6:9], y[9:12]
    c = i2 * s1 * np.sign(n) if False else i2 * np.pi / (2 * n)
    d1 = -np.sin(c) * e1 + np.cos(c) * e2
    e10 = np.array([1.0, 0, 0])
    cr_ = np.cross(e10, d1)
    nrm = np.linalg.norm(cr_)
    dist = x @ cr_ / nrm if nrm > 1e-12 else np.linalg.norm(np.cross(x, e10))
    ang = np.arccos(np.clip(e10 @ d1, -1, 1))
    return dist, ang

def branch(start, As):
    """continuation in A with guarded Newton (fsolve) steps."""
    out = []
    z = np.array(start[1:], dtype=float)
    Aprev = start[0]
    for Av in As:
        ok = False
        for nsub in (1, 4, 16):
            zz = z.copy(); good = True
            for Ai in np.linspace(Aprev, Av, nsub + 1)[1:]:
                z2, info, ier, msg = fsolve(lambda w: [F4(w[1], Ai, w[0]), D4(w[1], Ai, w[0])], zz, full_output=True, xtol=1e-14)
                if ier != 1 or abs(z2[1]) < 1e-2 or np.linalg.norm(z2 - zz) > 0.5 * (1 + np.linalg.norm(zz)):
                    good = False; break
                zz = z2
            if good:
                ok = True; break
        if not ok:
            out.append((Av, np.nan, np.nan, np.nan, np.nan)); break
        z = zz; Aprev = Av
        d, ang = lines(Av, z[0], z[1])
        out.append((Av, z[0], z[1], d, ang / np.pi))
    return out

if __name__ == '__main__':
    As_up = np.concatenate([np.arange(1.5, 3.0, 0.05), np.arange(3.0, 12.01, 0.25)])
    As_dn = np.arange(1.5, 1.0, -0.01)
    for name, start in (('branch 1', (1.5, 0.3721432131, 0.7597458817)), ('branch 2', (1.5, 0.6163276825, 3.6476538398))):
        res = branch(start, As_dn)[::-1] + branch(start, As_up)[1:]
        print(name, ': A, I2, nu, dist, angle/pi  (every 4th point)')
        prev = None
        for i, row in enumerate(res):
            if i % 4 == 0:
                print('   %.3f  %.6f  %.6f  % .6f  %.6f' % row)
            if prev is not None and np.isfinite(prev[3]) and np.isfinite(row[3]) and prev[3] * row[3] < 0:
                print('   >>> sign change of dist between A = %.3f and %.3f' % (prev[0], row[0]))
            prev = row
