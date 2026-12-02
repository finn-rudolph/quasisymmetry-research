"""Referee check of formula (1) of mean_and_endpoint.md (Hessians of J1 = |log R|^2/2, J2 = log R . D at the helix).

Pure Frenet geometry: kappa = tau = 1 (also a second helix k = 1.3, tau = 0.7), one full turn P = 2 pi / sigma,
perturbations (dkappa, dtau) = e v + h w with first harmonics v, w; mixed derivative d^2/de dh by a 4-point
stencil of the actual endpoint (solve_ivp, rtol 1e-13)."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial.transform import Rotation


def endpoint(kap, tau, P):
    def rhs(s, y):
        T, n, b = y[3:6], y[6:9], y[9:12]
        k, t = kap(s), tau(s)
        return np.concatenate([T, k * n, -k * T + t * b, -t * n])
    y0 = np.concatenate([np.zeros(3), np.eye(3).ravel()])
    sol = solve_ivp(rhs, (0, P), y0, rtol=1e-13, atol=1e-14, method="DOP853")
    y = sol.y[:, -1]
    R = np.column_stack([y[3:6], y[6:9], y[9:12]])
    return R, y[:3]


def J(kap, tau, P):
    R, D = endpoint(kap, tau, P)
    om = Rotation.from_matrix(R).as_rotvec()
    return 0.5 * om @ om, om @ D


def harmonic(c, s_, sig):
    return lambda s: c * np.cos(sig * s) + s_ * np.sin(sig * s)


def check(k, t, v, w, h=2e-3):
    sig = np.hypot(k, t)
    P = 2 * np.pi / sig
    vk, vt = harmonic(*v[0], sig), harmonic(*v[1], sig)
    wk, wt = harmonic(*w[0], sig), harmonic(*w[1], sig)
    def Jat(e, f):
        return np.array(J(lambda s: k + e * vk(s) + f * wk(s), lambda s: t + e * vt(s) + f * wt(s), P))
    mixed = (Jat(h, h) - Jat(h, -h) - Jat(-h, h) + Jat(-h, -h)) / (4 * h * h)
    # formula (1)
    vec = lambda c: np.array(c)
    Av = (t * vec(v[1]) + k * vec(v[0])) / sig; Bv = (k * vec(v[1]) - t * vec(v[0])) / sig
    Aw = (t * vec(w[1]) + k * vec(w[0])) / sig; Bw = (k * vec(w[1]) - t * vec(w[0])) / sig
    t0, n0 = t / sig, k / sig
    f1 = P ** 2 / 4 * Bv @ Bw
    f2 = P ** 2 / (8 * sig) * (t0 * Bv @ Bw - 2 * n0 * (Av @ Bw + Aw @ Bv))
    return mixed, np.array([f1, f2])


rng = np.random.default_rng(1)
for k, t in [(1.0, 1.0), (1.3, 0.7)]:
    for trial in range(4):
        v = [tuple(rng.normal(size=2)), tuple(rng.normal(size=2))]
        w = [tuple(rng.normal(size=2)), tuple(rng.normal(size=2))]
        num, form = check(k, t, v, w)
        print(f"k={k} tau={t}: numerical {num}, formula {form}, diff {np.abs(num - form).max():.2e}")
