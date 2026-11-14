"""Dimension of the projection of the tangent space of Z_N (at a saved solution) onto K-jets, K = 1..N-1.
Usage: projdim.py N file.npy [ray]"""
import sys, numpy as np, jax.numpy as jnp
sys.path.insert(0, 'swarm/L5')
from chart_jets import Chart
N, f = int(sys.argv[1]), sys.argv[2]
S = Chart(N, fix_Xe=1.0, fix_C=0.7, extra=tuple(sys.argv[3:]))
y = np.load(f)
J = np.asarray(S.Jf(jnp.asarray(y)))
U, sv, Vt = np.linalg.svd(J)
r = int(np.sum(sv > 1e-9 * sv[0]))
V = Vt[r:].T                         # tangent space basis (unknowns x dim)
out = []
for K in range(1, N):
    sub = V[S.degy <= K]
    s = np.linalg.svd(sub, compute_uv=False)
    out.append(int(np.sum(s > 1e-7 * max(s[0], 1e-300))) if len(s) else 0)
print(f"N={N}: |F|={np.linalg.norm(np.asarray(S.F(jnp.asarray(y)))):.1e} dimZ={V.shape[1]}  d_N(K), K=1..{N-1}: {out}")
