"""For a jets3d solution: Killing defect of x_s = sum_a r^a (alpha_a + beta_a x X) restricted to monomials of total
degree <= m, for m = 0..n. If the defect is ~0 for low m and only the top degrees deviate, the non-Killing part is a
truncation artifact (free top-order coefficients)."""
import sys, numpy as np, jax.numpy as jnp
from jets3d import J3
f, K, n, cls = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
S = J3(K, n, False, cls); th = np.load(f)
co, X, Xw, Xr, Xv = [np.asarray(v) for v in S.fields(jnp.asarray(th))]
Xs = Xw if cls == 1 else Xv; n1 = n + 1; nmax = n if cls == 1 else n - 1
for m in range(0, nmax + 1):
    cols = []
    for a0 in range(m + 1):
        for q in range(6):
            e = np.zeros(3); e[q % 3] = 1.0
            if q < 3: V = np.zeros_like(X); V[:, q, 0, 0] = 1.0
            else: V = np.cross(e[None, :, None, None], X, axisa=1, axisb=1, axisc=1)
            Vs = np.zeros_like(V); Vs[:, :, a0:, :] = V[:, :, :n1 - a0, :]; cols.append(Vs)
    sel = np.broadcast_to(S.deg <= m, Xs.shape)
    A = np.stack([c[sel] for c in cols], axis=1); b = Xs[sel]
    sol, *_ = np.linalg.lstsq(A, b, rcond=None)
    print(f"degree <= {m}: Killing defect {np.linalg.norm(A @ sol - b) / (np.linalg.norm(b) + 1e-300):.2e}")
