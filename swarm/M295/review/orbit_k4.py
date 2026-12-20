"""Referee: numerical test of the X170 orbit lemma (resonant.md section 1 algebra, no shear used) at K = 4.

Lemma: if X_tau is a nonplanar closed constant-speed trigonometric curve of degree m and W (degree <= m) satisfies
(i) W.X_tau const and (ii) W_tau.X_tau const, then |W|^2 is constant in tau.
At K = 4 the lane's k4_survey.py found (numerically) one curve with a second solution W2 of (i),(ii).  This script
reruns that search with the same seed (functions taken from k4_survey.py), extracts the near-kernel, and prints the
nonzero harmonics of |W|^2 for the kernel vector orthogonal to X_tau.  Numerical (float64) evidence only.
"""
import sys
import numpy as np
src = open(__file__.replace("review/orbit_k4.py", "k4_survey.py")).read()
src = src[:src.index('print("(1) random points')]
ns = {"__file__": __file__}
exec(compile(src, "k4_survey_head", "exec"), ns)
K, rng, unpack, resid, kernel_matrix, sing = (ns[k] for k in ("K", "rng", "unpack", "resid", "kernel_matrix", "sing"))
least_squares = ns["least_squares"]

pts = []
for trial in range(20):
    v0 = rng.normal(size=6 * (K - 1)) * rng.uniform(0.2, 2)
    r = least_squares(resid, v0, xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=2000)
    if np.linalg.norm(resid(r.x)) < 1e-11:
        pts.append(r.x)


def coeffs_to_W(w, tau):
    W = np.zeros((3, len(tau)), dtype=complex)
    for k in range(-K, K + 1):
        W += np.outer(w[3 * (k + K):3 * (k + K) + 3], np.exp(1j * k * tau))
    return W


tau = np.linspace(0, 2 * np.pi, 256, endpoint=False)
done = 0
for trial in range(10):
    v0 = pts[trial % len(pts)] + 0.3 * rng.normal(size=6 * (K - 1))

    def obj(v):
        d = unpack(v)
        sv = sing(d)
        scale = np.linalg.norm(np.concatenate([d[k] for k in range(1, K + 1)]))
        return np.concatenate([30 * resid(v), [sv[-2] / scale]])

    r = least_squares(obj, v0, xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=1500)
    d = unpack(r.x)
    M = kernel_matrix(d)
    U, s, Vh = np.linalg.svd(M)
    if np.linalg.norm(resid(r.x)) < 1e-9 and s[-2] < 1e-7:
        Xt = np.zeros((3, len(tau)), dtype=complex)
        for k in range(-K, K + 1):
            if k != 0:
                Xt += np.outer(d[k], np.exp(1j * k * tau))
        Xt = Xt.real
        best = None
        for j in (-1, -2):
            w = Vh[j].conj()
            for W in (coeffs_to_W(w, tau).real, coeffs_to_W(w, tau).imag):
                # remove the X_tau component (least squares over tau) and normalise
                c = np.sum(W * Xt) / np.sum(Xt * Xt)
                W2 = W - c * Xt
                nrm = np.sqrt(np.mean(np.sum(W2 * W2, axis=0)))
                if nrm > 1e-6 and (best is None or nrm > best[1]):
                    best = (W2 / nrm, nrm)
        W2 = best[0]
        n2 = np.sum(W2 * W2, axis=0)
        h = np.fft.fft(n2) / len(tau)
        planar = np.linalg.svd(Xt, compute_uv=False)
        print(f"trial {trial}: speed residual {np.linalg.norm(resid(r.x)):.1e}, 2nd singular value {s[-2]:.1e}; "
              f"curve nonplanar (singular values of the tangent indicatrix {np.round(planar, 3)})")
        print(f"   |W2|^2: mean {h[0].real:.6f}, largest nonzero harmonic {np.max(np.abs(h[1:20])):.2e}; "
              f"for comparison |X_tau|^2 harmonic residual {np.max(np.abs(np.fft.fft(np.sum(Xt*Xt,axis=0))[1:20]/len(tau))):.1e}")
        done += 1
print("DONE" if done else "no special curve found")
sys.exit(0 if done else 3)
