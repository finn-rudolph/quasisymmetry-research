"""S1: independent check of the dictionary on an explicit field (numerical, float64).

Field: a straight-helically symmetric vacuum field with stellarator symmetry about the x-axis,
  chi = z + (b1/k) I1(k rho) sin(th - k z) + (b2/(2k)) I2(2 k rho) sin(2(th - k z)),
harmonic; K = d_z + k d_th = (-k y, k x, 1) is a Killing field with K(chi) = 1, so u = K is a normalised witness
(Killing, s = 0). The magnetic axis is the helix through x0 = (rho0, 0, 0) where B is parallel to K.
Checks against `dictionary_check.py` (D1-D5 of result.md):
 (a) kappa from grad F = 2 F kappa (vacuum force balance on the axis) equals the helix curvature rho0 k^2/(1+rho0^2 k^2);
 (b) with h = Hess chi(n, b)/(|B| kappa), g = -2 Q_bb, v = -2 Q_nn, Q = Hess psi / kappa (grad psi = B x u):
     s = (v - g + 4h)/4 = 0, and g/2 - h equals the helix torsion k/(1 + rho0^2 k^2) divided by kappa (up to sign);
 (c) DYNAMICS: the Poincare map of the field lines over one helical period (z -> z + 2 pi/k) has
     tr P / 2 = cos(mu kappa L_period), mu^2 = g v / 4, L_period = (2 pi/k) sqrt(1 + rho0^2 k^2):
     the relative rotation of field lines around the axis per unit length is sqrt(g v)/2 in curvature units.
Run: .venv/bin/python swarm/S1/helical_check.py
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

x, y, z = sp.symbols('x y z', real=True)

def build(k, b1, b2):
    rho = sp.sqrt(x**2 + y**2)
    S1 = (y * sp.cos(k * z) - x * sp.sin(k * z)) / rho
    C1 = (x * sp.cos(k * z) + y * sp.sin(k * z)) / rho
    chi = z + b1 / k * sp.besseli(1, k * rho) * S1 + b2 / (2 * k) * sp.besseli(2, 2 * k * rho) * 2 * S1 * C1
    X = (x, y, z)
    B = [sp.diff(chi, v) for v in X]
    H = [[sp.diff(B[i], X[j]) for j in range(3)] for i in range(3)]
    fB = sp.lambdify(X, B, 'scipy')
    fH = sp.lambdify(X, H, 'scipy')
    return chi, fB, fH

def run(k, b1, b2):
    chi, fB, fH = build(k, b1, b2)
    # numerical Laplacian check at a sample point
    lap = sp.lambdify((x, y, z), sum(sp.diff(chi, v, 2) for v in (x, y, z)), 'scipy')
    # axis crossing: B(rho,0,0) parallel to K = (0, k rho, 1)
    f = lambda r: fB(r, 1e-300, 0.0)[1] - k * r * fB(r, 1e-300, 0.0)[2]
    rs = np.linspace(1e-3, 2.0, 2000)
    vals = [f(r) for r in rs]
    roots = [brentq(f, rs[i], rs[i + 1], xtol=1e-15) for i in range(len(rs) - 1) if vals[i] * vals[i + 1] < 0]
    print('k = %g, b1 = %g, b2 = %g: |Laplacian| at (0.3,0.2,0.1) = %.1e; axis radii found: %s'
          % (k, b1, b2, abs(lap(0.3, 0.2, 0.1)), ['%.6f' % r for r in roots]))
    for r0 in roots:
        p = (r0, 1e-300, 0.0)
        B = np.array(fB(*p), dtype=float)
        H = np.array(fH(*p), dtype=float)
        bnorm = np.linalg.norm(B)
        F = bnorm**2
        gradF = 2 * H @ B
        kappa = np.linalg.norm(gradF) / (2 * F)
        kap_helix = r0 * k**2 / (1 + r0**2 * k**2)
        tau_helix = k / (1 + r0**2 * k**2)
        t = B / bnorm
        n = gradF / np.linalg.norm(gradF)
        b = np.cross(t, n)
        h = n @ H @ b / (bnorm * kappa)
        # u = K = (-k y, k x, 1); grad u = k [[0,-1,0],[1,0,0],[0,0,0]] (rows: components)
        u = np.array([-k * p[1], k * p[0], 1.0])
        Du = k * np.array([[0, -1, 0], [1, 0, 0], [0, 0, 0]], dtype=float)
        print('  u.B at x0 = %.12f (should be 1)' % (u @ B))
        # Hess psi: d_j (B x u)_i = (d_j B x u)_i + (B x d_j u)_i
        Hpsi = np.zeros((3, 3))
        for j in range(3):
            Hpsi[:, j] = np.cross(H[:, j], u) + np.cross(B, Du[:, j])
        Q = Hpsi / kappa
        Qnn, Qbb, Qnb = n @ Q @ n, b @ Q @ b, n @ Q @ b
        g = -2 * Qbb
        v = -2 * Qnn
        s = (v - g + 4 * h) / 4
        tau_dict = g / 2 - h
        mu2 = g * v / 4
        print('  rho0 = %.6f: kappa(field) = %.10f, kappa(helix) = %.10f' % (r0, kappa, kap_helix))
        print('  (h, g, s) = (%+.8f, %+.8f, %+.2e), Q_nb = %.1e, Hess psi symmetric: %.1e'
              % (h, g, s, Qnb, np.abs(Hpsi - Hpsi.T).max()))
        print('  torsion: dictionary g/2 - h = %+.10f ; helix tau/kappa = %+.10f' % (tau_dict, tau_helix / kap_helix))
        print('  mu^2 = g v/4 = %+.10f ; tau^2 - h^2 = %+.10f ; A^2 = g/v = %.6f'
              % (mu2, tau_dict**2 - h**2, g / v))
        # Poincare map z: 0 -> 2 pi / k with variational equations
        def rhs(zz, Y):
            X0, Y0 = Y[0], Y[1]
            Bv = np.array(fB(X0, Y0, zz), dtype=float)
            Hv = np.array(fH(X0, Y0, zz), dtype=float)
            fx, fy = Bv[0] / Bv[2], Bv[1] / Bv[2]
            # Jacobian of (fx, fy) wrt (x, y)
            dfx = (Hv[0, :2] * Bv[2] - Bv[0] * Hv[2, :2]) / Bv[2]**2
            dfy = (Hv[1, :2] * Bv[2] - Bv[1] * Hv[2, :2]) / Bv[2]**2
            Mv = Y[2:].reshape(2, 2)
            dM = np.array([dfx, dfy]) @ Mv
            return np.concatenate([[fx, fy], dM.ravel()])
        Y0 = np.array([r0, 0.0, 1, 0, 0, 1])
        sol = solve_ivp(rhs, [0, 2 * np.pi / k], Y0, rtol=1e-12, atol=1e-13, method='DOP853')
        end = sol.y[:, -1]
        P = end[2:].reshape(2, 2)
        Lp = 2 * np.pi / k * np.sqrt(1 + r0**2 * k**2)
        print('  orbit closes: |end - start| = %.1e; det P = %.10f' % (np.hypot(end[0] - r0, end[1]), np.linalg.det(P)))
        if mu2 >= 0:
            pred = np.cos(np.sqrt(mu2) * kappa * Lp)
        else:
            pred = np.cosh(np.sqrt(-mu2) * kappa * Lp)
        print('  tr P / 2 = %+.10f ; predicted cos(mu kappa L) (cosh if mu^2 < 0) = %+.10f' % (np.trace(P) / 2, pred))

for params in ((1.0, 0.6, 0.0), (1.0, 0.6, 0.15), (1.0, 0.6, -0.3), (2.0, 1.5, 0.8)):
    run(*params)
