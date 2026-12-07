"""Second-order (formal) test at a helix with q = i*qI != 0 on the curves found by work/q0/branch3.py (float).
Same computation as work/q0/order2.py, with the helix (t0, i*qI) as base point; the input is refined first.

    python3 -u work/q0/order2b.py QI T0 OMF LGG MFGG NU
"""
import sys; sys.path.insert(0, 'work/q0')
import numpy as np, branch2 as B, branch3
from scipy.optimize import least_squares
qform = B.qform
qI = float(sys.argv[1]); p0 = np.array([float(a) for a in sys.argv[2:7]])
sc0 = np.linalg.norm(B.Mmat(p0, qI)[0], axis=1)
p = least_squares(B.resid, p0, args=(qI, sc0), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=60, x_scale='jac').x
r, S, w, c, defect, base = B.kernel(p, qI, sc0)
t0, omF, lGG, mFGG, nu = p; T, Q, Qb = w
print(f"helix: q = {qI} i, t = {t0:.13f}, omF = {omF:.13f}, lGG = {lGG:.13f}, mFGG = {mFGG:.13f}, nu = {nu:.13f}, hF = {c['hF']:.10f}; sigma_min/sigma_max = {S[-1] / S[0]:.1e}")
NAMES = ["item1"] + list(qform.ROWS)
M = 48; PTS = list(range(0, M, 6)); npt = len(PTS)
s = np.arange(M) * (2 * np.pi / nu) / M; k = np.fft.fftfreq(M, d=1.0 / M) * nu
d = lambda f: np.fft.ifft(1j * k * np.fft.fft(f))
def rows(dt, dq):
    t = t0 + dt; q = 1j * qI + dq
    a, qs, qbs = B.jets(t, q, d)
    out = np.zeros((len(NAMES), npt), dtype=complex)
    out[0] = (d(a) - (c['hF'] - a * a - 2 * B.dl * t * q))[PTS]
    for n, i in enumerate(PTS):
        out[1:, n] = B.evalrows(c, t, a, qs, qbs, i, list(qform.ROWS))
    return out
e1 = np.exp(1j * nu * s); e2 = e1 * e1; one = np.ones(M)
w1t = (T * e1 + np.conj(T * e1)).real; w1q = Q * e1 + np.conj(Qb * e1)
scale = min(1.0, abs(qI)) if qI != 0 else 1.0
for eps in (1e-3 * scale, 3e-4 * scale):
    eta = 1e-4 * scale
    F0 = rows(0 * w1t, 0 * w1q); Fp = rows(eps * w1t, eps * w1q); Fm = rows(-eps * w1t, -eps * w1q)
    Qd = (Fp + Fm - 2 * F0) / (2 * eps**2); L1 = (Fp - Fm) / (2 * eps)
    basis = [(one, 0 * e2), (0 * one, one + 0j), (0 * one, 1j * one),
             ((e2 + np.conj(e2)).real, 0 * e2), ((1j * e2 + np.conj(1j * e2)).real, 0 * e2),
             (0 * one, e2), (0 * one, 1j * e2), (0 * one, np.conj(e2)), (0 * one, np.conj(1j * e2))]
    L = np.array([(rows(eta * bt, eta * bq) - rows(-eta * bt, -eta * bq)) / (2 * eta) for bt, bq in basis])
    print(f"eps = {eps:.1e}: first-order coefficient on the mode, max over rows |L1|/|Qd| = {max(np.linalg.norm(L1[r_]) / (np.linalg.norm(Qd[r_]) + 1e-300) for r_ in range(len(NAMES))):.1e}")
    for tag, sel in (("all eleven equations", list(range(len(NAMES)))),
                     ("item 1 and the rows of (S')", [NAMES.index(x) for x in ("item1", "C3", "W11", "R0_Xi", "R1_W12", "R2_W21", "R5_H22")])):
        scr = np.array([np.linalg.norm(Qd[r_]) + np.linalg.norm(L[:, r_]) + 1e-300 for r_ in sel])
        Am = np.concatenate([(L[:, r_] / scr[i]) for i, r_ in enumerate(sel)], axis=1).T
        bm = np.concatenate([Qd[r_] / scr[i] for i, r_ in enumerate(sel)])
        Ar = np.vstack([Am.real, Am.imag]); br = -np.concatenate([bm.real, bm.imag])
        x, *_ = np.linalg.lstsq(Ar, br, rcond=None); sv = np.linalg.svd(Ar, compute_uv=False)
        ph = np.exp(-2j * np.pi * 2 * np.arange(npt) / npt); parts = []
        for cols, proj in ((slice(0, 3), [np.ones(npt) / npt]), (slice(3, 9), [ph / npt, np.conj(ph) / npt])):
            Ah = np.concatenate([np.array([[(Am[i * npt:(i + 1) * npt, kk] * pr).sum() for kk in range(9)[cols]] for i in range(len(sel))]) for pr in proj])
            bh = np.concatenate([np.array([(bm[i * npt:(i + 1) * npt] * pr).sum() for i in range(len(sel))]) for pr in proj])
            Ahr = np.vstack([Ah.real, Ah.imag]); bhr = -np.concatenate([bh.real, bh.imag])
            xh, *_ = np.linalg.lstsq(Ahr, bhr, rcond=None)
            parts.append((np.linalg.norm(Ahr @ xh - bhr) / np.linalg.norm(bhr), np.linalg.svd(Ahr, compute_uv=False)))
        print(f"   {tag}: min_x |Qd + L x| / |Qd| = {np.linalg.norm(Ar @ x - br) / np.linalg.norm(br):.3e}; singular values of L from {sv[0]:.2e} down to {sv[-2]:.2e}, {sv[-1]:.2e};\n"
              f"      harmonic 0: residual {parts[0][0]:.3e}, singular values {np.array2string(parts[0][1], precision=2)};  harmonic 2: residual {parts[1][0]:.3e}, smallest singular value {parts[1][1].min():.2e}", flush=True)
