import sys; sys.path.insert(0, 'work')
import numpy as np, num
from num import ALL, CONST
np.set_printoptions(linewidth=200, precision=4, suppress=False)
rng = np.random.default_rng(5)
idx5 = [ALL.index(k) for k in ("hFFFF", "mFFF", "mFFG", "mFGG", "mGGG")]
def Phi(x, rows5):
    x = x.copy(); x[idx5] = 0
    N = num.rows(x)[1:]                       # affine parts
    M = num.rowgrads(x)[1:, idx5]             # 7x5
    sel = [r - 1 for r in rows5]
    return np.linalg.solve(M[sel], -N[sel]), M, N
for trial in range(2):
    x = rng.normal(size=21) + 1j * rng.normal(size=21)
    x[idx5] = 0
    for rows5 in ([1, 2, 3, 4, 5], [1, 2, 5, 6, 7], [3, 4, 5, 6, 7]):
        ph, M, N = Phi(x, rows5)
        J = np.zeros((5, 7), dtype=complex); h = 1e-6
        for j in range(7):
            xp = x.copy(); xp[j] += h; xm = x.copy(); xm[j] -= h
            J[:, j] = (Phi(xp, rows5)[0] - Phi(xm, rows5)[0]) / (2 * h)
        s = np.linalg.svd(J, compute_uv=False)
        print("rows", rows5, "sv of dPhi/dP:", s / s[0], " sv of M:", np.linalg.svd(M, compute_uv=False))
