"""Rank of the top-degree block (symbol) of the chart jet system at a random point: new unknowns of degree N
(X at N, beta/C/D at N-1) against new equations (R1, R2 at degree N-1; R3 at degree N-2).
cokernel = new equations - rank - identities(degree N-3) = integrability conditions on lower jets."""
import sys, numpy as np, jax.numpy as jnp
sys.path.insert(0, 'swarm/L5')
from chart_jets import Chart
use_R2 = 'noR2' not in sys.argv
extra = ('ray',) if 'ray' in sys.argv else ()
for N in range(3, 9):
    S = Chart(N, use_R2=use_R2, extra=extra)
    rng = np.random.default_rng(N)
    y = S.random_start(rng, scale=0.5)
    J = np.asarray(S.Jf(jnp.asarray(y)))
    A = S.A
    cols = np.where(S.degy == N)[0]
    nb = 2 if use_R2 else 1
    deg1, deg2 = A.deg[:S.n1], A.deg[:S.n2]
    rows = np.concatenate([np.where(deg1 == N - 1)[0] + k * S.n1 for k in range(nb)] +
                          [np.where(deg2 == N - 2)[0] + nb * S.n1 + k * S.n2 for k in range(3 + len(extra))])
    sub = J[np.ix_(rows, cols)]
    sv = np.linalg.svd(sub, compute_uv=False)
    r = int(np.sum(sv > 1e-10 * sv[0]))
    nid = int(np.sum(A.deg == N - 3))
    # full Jacobian rank at the random point too
    svf = np.linalg.svd(J, compute_uv=False)
    rf = int(np.sum(svf > 1e-10 * svf[0]))
    print(f"N={N}: new unknowns {len(cols)}, new eqs {len(rows)}, symbol rank {r}, kernel {len(cols) - r}, "
          f"cokernel {len(rows) - r} (identities {nid}) -> conditions {len(rows) - r - nid}; full J {J.shape} rank {rf}", flush=True)
