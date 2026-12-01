"""
Does the extra first-order symmetric deformation (code/sym_extra.py) integrate?  Constants fixed at their Killing
values; unknowns: the symmetric state (k, gamma, beta, rho).  For amplitude delta along the kernel direction v
(a state-only kernel vector, all slice constants fixed), minimise the scaled conditions Phi_2, ..., Phi_2M subject to
<y - yK, v> = delta, by Gauss-Newton.  Genuine curve of solutions: residual -> 0.  Obstructed: residual ~ delta^2.
Run: python3 code/r4_symcont2.py
"""
import numpy as np
from r4_test import load
from r4_fast import Phi_b
from r4_sym import to_x

polys = load()
yK = np.array([1.0, 7 / 5, 1 / 5, -2 / 5, -21 / 25, -6881 / 1250, 3 / 10, -43101 / 2500, 1 / 2])
v = np.array([179573968750 / 18420646813527, 1739825000 / 125310522541, -20596465625 / 36841293627054, 43803362500 / 18420646813527])
v = v / np.linalg.norm(v)
M, r = 7, 2.0


def F(S4, NN=2 * M):
    Y = np.repeat(yK[None, :], S4.shape[0], axis=0).astype(complex)
    Y[:, :4] = S4
    ph, _ = Phi_b(polys, to_x(Y), NN)
    s0 = np.abs(ph[:, :1])
    ks = np.arange(1, NN + 1)
    sc = (ph[:, 1:] * (r ** ks)[None, :] / s0).real
    return sc[:, 1::2]          # even orders 2, 4, ..., NN


def jac(s4, NN):
    h = 1e-6
    S4 = np.repeat(s4[None, :], 8, axis=0)
    for k in range(4):
        S4[2 * k, k] += h; S4[2 * k + 1, k] -= h
    Fb = F(S4, NN)
    return np.stack([(Fb[2 * k] - Fb[2 * k + 1]) / (2 * h) for k in range(4)], axis=1)


J0 = jac(yK[:4].copy(), 2 * M)
print("at the Killing jet: |Phi_even| max %.1e; |dPhi(v)| = %.1e (v is a kernel direction), singular values of dPhi/d(state): %s" % (
    np.abs(F(yK[None, :4].copy())).max(), np.linalg.norm(J0 @ v), np.array2string(np.linalg.svd(J0, compute_uv=False), precision=2)))
for delta in (0.0025, 0.005, 0.01, 0.02, 0.04, 0.08):
    s4 = yK[:4] + delta * v
    f_pred = F(s4[None, :])[0]
    for it in range(30):
        f = F(s4[None, :])[0]
        Jm = jac(s4, 2 * M)
        A = np.vstack([Jm, 1e3 * v[None, :]])              # amplitude constraint enforced as a heavily weighted row
        b = np.concatenate([-f, [1e3 * (delta - (s4 - yK[:4]) @ v)]])
        dx = np.linalg.lstsq(A, b, rcond=None)[0]
        t = 1.0
        while t > 1e-4 and np.linalg.norm(F((s4 + t * dx)[None, :])[0]) > np.linalg.norm(f):
            t *= 0.5
        s4 = s4 + t * dx
        if np.linalg.norm(t * dx) < 1e-13:
            break
    f = F(s4[None, :])[0]
    print("delta=%.4f: |Phi_2..%d| at the linear predictor %.3e  (ratio to delta^2: %.3g);  after minimisation %.3e (ratio to delta^2: %.3g); "
          "amplitude %.4f; transverse shift %.2e" % (delta, 2 * M, np.linalg.norm(f_pred), np.linalg.norm(f_pred) / delta ** 2,
                                                     np.linalg.norm(f), np.linalg.norm(f) / delta ** 2, (s4 - yK[:4]) @ v,
                                                     np.linalg.norm((s4 - yK[:4]) - ((s4 - yK[:4]) @ v) * v)))
