"""E4: the linear problem V(B) = {v : div v = 0, S_v B = 0} at a FIXED chi-jet (float64).
Unknown v-jet of degree <= d, equations through degree d-1.  Kernel dimension and its projection to the 1-jet
(v_0, grad v(0)) and 2-jet, (a) for X3's certified chi (non-symmetric witness exists), (b) for a random harmonic chi
with the same 2-jet, (c) for an exact axisymmetric seed.  Killing fields always contribute 6."""
import numpy as np
from lib21 import *

X = load_x3_center()
S9 = Stage(9)
R = S9.R
chi_x3, u_x3 = S9.fields(X)


def vb_dims(chi, d, label):
    B = grad(R, chi)
    nm = [i for i in range(R.n) if R.deg[i] <= d]
    cols = [(c, i) for c in range(3) for i in nm]
    M = []
    rows_deg = [i for i in range(R.n) if R.deg[i] <= d - 1]
    A = np.zeros((4 * len(rows_deg), len(cols)))
    for j, (c, i) in enumerate(cols):
        v = [R.zero() for _ in range(3)]
        v[c][i] = 1.0
        Sm, _ = strain(R, v)
        div = sum(R.d(v[k], k) for k in range(3))
        SB = [sum(R.mul(Sm[a_][b_], B[b_]) for b_ in range(3)) for a_ in range(3)]
        A[:, j] = np.concatenate([div[rows_deg]] + [SB[a_][rows_deg] for a_ in range(3)])
    sv = np.linalg.svd(A, compute_uv=False)
    U_, s, Vt = np.linalg.svd(A)
    tol = 1e-9 * s[0]
    rk = int((s > tol).sum())
    N = Vt[rk:].T
    out = []
    for dd in (1, 2, 3):
        sel = [j for j, (c, i) in enumerate(cols) if R.deg[i] <= dd]
        ss = np.linalg.svd(N[sel], compute_uv=False)
        out.append(int((ss > 1e-6).sum()))
    gap = (s[rk - 1] / s[0], (s[rk] / s[0] if rk < len(s) else 0.0))
    print('%-12s d=%d kernel %3d  proj to 1-,2-,3-jets of v: %s  gap %.1e | %.1e' % (label, d, N.shape[1], out, gap[0], gap[1]), flush=True)


rng = np.random.default_rng(1)
# (b) random harmonic chi with X3's 2-jet
H_, hdeg, free = R.harmonic_basis()
fidx = np.array([R.idx[m] for m in free])
fc = chi_x3[fidx].copy()
fc[hdeg >= 3] = rng.normal(size=int((hdeg >= 3).sum())) * 0.3
chi_rand = H_ @ fc
for d in (4, 5, 6, 7, 8):
    vb_dims(chi_x3, d, 'X3 chi')
for d in (4, 5, 6, 7, 8):
    vb_dims(chi_rand, d, 'random chi')
