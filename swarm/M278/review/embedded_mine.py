"""M278 referee: embeddedness of the closed Sigma example (own Frenet integration, scipy DOP853, rtol 1e-12).
Points within arclength pi/k_max cannot coincide (Schur: chord >= (2/k_max) sin(k_max s/2) for s <= pi/k_max).
For larger separations: sampled minimum distance minus the Lipschitz slack (sample spacing)."""
import numpy as np
from scipy.integrate import solve_ivp
A, v, om = 1.920607394135041561166478321688787, 0.4720172312968257813072123537077473, 0.8135776925337082721107413930689633
rt = np.sqrt(A*A - 1)
def F(s, y):
    K = A + rt*np.cos(2*om*s); k = np.sqrt(K); tau = om*(v - 1/K)
    T, N, B = y[0:3], y[3:6], y[6:9]
    return np.concatenate([k*N, -k*T + tau*B, -tau*N, T])
L = 3*np.pi/om
M = 30000
s = np.linspace(0, L, M + 1)
sol = solve_ivp(F, (0, L), np.array([1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0.]), method='DOP853', rtol=1e-12, atol=1e-13, t_eval=s)
P = sol.y[9:12].T
print("closure |gamma(L) - gamma(0)| =", np.linalg.norm(P[-1] - P[0]), " length", L)
P = P[:-1]; h = L/M
kmax = np.sqrt(A + rt); kmin = np.sqrt(A - rt)
gap = np.pi/kmax
sep = int(np.ceil(gap/h))
best = np.inf
for i in range(M):
    d = np.linalg.norm(P - P[i], axis=1)
    idx = np.abs(np.arange(M) - i); idx = np.minimum(idx, M - idx)
    d[idx < sep] = np.inf
    best = min(best, d.min())
print(f"k in [{kmin:.5f}, {kmax:.5f}]; separations < pi/k_max = {gap:.4f} excluded by Schur")
print(f"min distance at arclength separation >= {gap:.4f}: {best:.6f} (sample spacing {h:.2e}); lower bound {best - 2*h:.6f} > 0")
print("diameter", max(np.linalg.norm(P - P[i], axis=1).max() for i in range(0, M, 100)))
# nonplanarity: torsion range
K = A + rt*np.cos(2*om*s); print("torsion range", (om*(v - 1/K)).min(), (om*(v - 1/K)).max())
