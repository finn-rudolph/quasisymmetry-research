"""M302 NOTES section 4 (exploratory, numerical): single-torus linear volume test, base data with l1_0 crossing zero.

shapevol3.txt: with l1_0 kept away from zero on the line, the Nelder-Mead minima sit on the guard, so the small
residuals are approached only as l1_0 gets a zero on the line. That is not by itself degenerate: h_s =
(h_tau m_0 - Om h u0)/l1_0 stays smooth if the numerator vanishes at the zeros of l1_0. Here l1_0 vanishes at two
grid points Y_i, Y_j (l1_0(Y) = (Y - Y_i) x (Y_j - Y_i)), m_0 is constrained so that the numerator vanishes there
(two linear conditions on (b0, b1)), and h_s at Y_i, Y_j is the quotient of tau-derivatives. Free: the chord (i, j)
(on a grid of 12 points), Om and the one remaining parameter of m_0 (Nelder-Mead, 2 starts per chord, maxiter 300).
(A first version, 32-point grid, 3 starts, maxiter 600, was stopped by the 580 s limit before the first mode.)
Reports, per closed and N-resolved mode, the best relative residual, its chord, max|h_s|/max|h_tau| and the
Fourier tail of h_s (fraction of l1 mass above N/4; large means h_s is not resolved).
Numerical probe only (float64): not a result.
"""
import numpy as np
import os
from scipy.optimize import minimize

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "shapevol2.py")).read().split("rng = np.random.default_rng(3021)")[0]
ns = {}
exec(compile(src, "shapevol2_defs", "exec"), ns)
setup, cumint = ns['setup'], ns['cumint']


def base(i, j, Om, t, S):
    Y, h, u0, h_t, D = S['Y'], S['h'], S['u0'], S['h_t'], S['D']
    d = Y[:, j] - Y[:, i]
    av = np.array([d[1], -d[0]])
    a0 = -(Y[0, i]*d[1] - Y[1, i]*d[0])
    l1 = a0 + av @ Y
    # m0 = b0 + b1 x + b2 y with h_t m0 = Om h u0 at i and j
    M = np.array([[h_t[i], h_t[i]*Y[0, i], h_t[i]*Y[1, i]], [h_t[j], h_t[j]*Y[0, j], h_t[j]*Y[1, j]]])
    rhs = np.array([Om*h[i]*u0[i], Om*h[j]*u0[j]])
    part, *_ = np.linalg.lstsq(M, rhs, rcond=None)
    null = np.linalg.svd(M)[2][-1]
    bb = part + t*null
    m0 = bb[0] + bb[1:] @ Y
    num = h_t*m0 - Om*h*u0
    with np.errstate(divide='ignore', invalid='ignore'):
        h_s = num/l1
    dnum, dl1 = D @ num, D @ l1
    h_s[i], h_s[j] = dnum[i]/dl1[i], dnum[j]/dl1[j]
    return av, bb[1:], h_s, l1


def residual(x, i, j, phi, S, pre):
    Om, t = x
    if abs(Om) < 1e-6:
        return 1.0
    Y, h, h_t = S['Y'], S['h'], S['h_t']
    av, bv, h_s, l1 = base(i, j, Om, t, S)
    d1, d2, hDphi = pre
    lhs = Om*hDphi + (h_s*av[0] - h_t*bv[0])*d1 + (h_s*av[1] - h_t*bv[1])*d2
    cols = [-h_s, -h_s*Y[0], -h_s*Y[1], h_t, h_t*Y[0], h_t*Y[1], -h_s*av[0] + h_t*bv[0], -h_s*av[1] + h_t*bv[1]]
    A = np.stack(cols, axis=1).astype(complex)
    Q, _ = np.linalg.qr(A)
    r = lhs - Q @ (Q.conj().T @ lhs)
    return np.linalg.norm(r)/np.linalg.norm(lhs)


rng = np.random.default_rng(3024)
N = 160
modes_wanted = {0.8: [2.226851, 3.764779, 5.634249], 0.6: [2.842435]}   # closed and N-resolved (shapevol2.txt)
for B_, nus in modes_wanted.items():
    A_ = 1.0
    S = setup(A_, B_, N)
    w, V = S['w'], S['V']
    h_t = S['h_t']
    pts = [p for p in range(0, N, N//12) if abs(h_t[p]) > 0.05*np.max(np.abs(h_t))]
    for nu in nus:
        idx = int(np.argmin(np.abs(w - 1j*nu)))
        phi = V[:, idx]
        pre = (cumint(S['h']*S['n'][0]*phi, S['k'])[0], cumint(S['h']*S['n'][1]*phi, S['k'])[0], S['h']*(S['D'] @ phi))
        results = []
        for a in range(len(pts)):
            for b in range(a + 1, len(pts)):
                i, j = pts[a], pts[b]
                best = (2.0, None)
                for start in range(2):
                    x0 = np.array([rng.choice([-1, 1])*np.exp(rng.normal()), rng.normal()])
                    r = minimize(residual, x0, args=(i, j, phi, S, pre), method='Nelder-Mead',
                                 options={'maxiter': 300, 'xatol': 1e-10, 'fatol': 1e-12})
                    if r.fun < best[0]:
                        best = (r.fun, r.x)
                results.append((best[0], i, j, best[1]))
        results.sort(key=lambda z: z[0])
        val, i, j, x = results[0]
        av, bv, h_s, l1 = base(i, j, x[0], x[1], S)
        hs_hat = np.abs(np.fft.fft(h_s))
        kk = np.abs(np.fft.fftfreq(N, d=1.0/N))
        tail = hs_hat[kk > N/4].sum()/hs_hat.sum()
        print("ellipse 1 x %.1f mode nu = %.6f: %d chords; best residual %.3e (chord %d-%d, Om %.4g, t %.4g),"
              " median %.3e; max|h_s|/max|h_tau| = %.3g, Fourier tail of h_s %.1e"
              % (B_, w[idx].imag, len(results), val, i, j, x[0], x[1], np.median([z[0] for z in results]),
                 np.max(np.abs(h_s))/np.max(np.abs(h_t)), tail), flush=True)
