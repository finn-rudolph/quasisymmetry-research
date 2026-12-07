"""Level-5 part of the linear test at random real helices, for EVERY eigenvector of dD (float).
Complex-linear version: rows 1,2,5 at the helix leave a complex 2-parameter family of level-5 constants; the
linearised rows along an eigenvector v are 3 complex equations in these 2 parameters; consistent iff the 3x3
matrix [dM K | dM c0 + dN] is singular.  Prints its normalised smallest singular value.
    python3 -u work/lindet.py SEED N"""
import sys; sys.path.insert(0, 'work')
import numpy as np, num, linper as LP, hopf_lib as H
from num import ALL
rng = np.random.default_rng(int(sys.argv[1])); n = int(sys.argv[2])
rows = (1, 2, 5); res = []
for it in range(n):
    z = np.array([rng.uniform(0.5, 2.5), rng.normal() * 0.6, rng.normal() * 0.6, *(rng.normal(size=4) * 1.5)])
    x, tau = H.stationary(z); x[LP.IH] = 0; x[LP.IH] = LP.R0(x)
    hF = x[ALL.index('hF')].real
    J = np.array([num.chartgrad(f, x) for f in num.FIELD]); ev, vec = np.linalg.eig(J)
    M0 = np.array([[m(x) for m in LP.SPL[i][1]] for i in rows]); N0 = np.array([LP.SPL[i][0](x) for i in rows])
    sc = np.linalg.norm(M0, axis=1)
    c0, _, rk, _ = np.linalg.lstsq(M0 / sc[:, None], -N0 / sc, rcond=1e-9)
    if rk != 3: continue
    _, _, Vh = np.linalg.svd(M0 / sc[:, None]); K = Vh[3:].conj().T
    g0n = np.linalg.norm(num.chartgrad(num.ROWS[0], x))
    for k in range(7):
        v = vec[:, k] / np.linalg.norm(vec[:, k])
        dM = np.array([[LP.dirder(m, x, v) for m in LP.SPL[i][1]] for i in rows]); dN = np.array([LP.dirder(LP.SPL[i][0], x, v) for i in rows])
        base = dM @ c0 + dN; cols = dM @ K
        s_row = abs(dN) + abs(dM) @ abs(c0)
        A = np.column_stack([cols, base]) / s_row[:, None]
        A = A / np.linalg.norm(A, axis=0)[None, :]
        sv = np.linalg.svd(A, compute_uv=False)
        al = abs(LP.dirder(LP.R0, x, v)) / g0n
        res.append((sv[-1], abs(ev[k].real), abs(ev[k].imag), hF, al))
res = np.array(res)
print("eigenvectors tested:", len(res))
for name, m in (("all", np.ones(len(res), bool)), ("complex eigenvalues", res[:, 2] > 1e-6), ("real eigenvalues", res[:, 2] <= 1e-6), ("hF<0", res[:, 3] < 0)):
    r = res[m]
    if len(r):
        q = np.quantile(r[:, 0], [0, 0.01, 0.1, 0.5, 0.9])
        print(f"{name:22s} n={len(r):5d}  normalised sigma_min of the 3x3 level-5 matrix: min {q[0]:.2e}, 1% {q[1]:.2e}, 10% {q[2]:.2e}, median {q[3]:.2e}, 90% {q[4]:.2e}")
i = np.argsort(res[:, 0])[:5]
print("smallest five (sigma_min, |Re lam|, |Im lam|, hF, |dR0.v| normalised):"); print(res[i])
