"""Gauss-Newton (min-norm lstsq steps) on the full stage-N chart system from a saved point; reports the Jacobian
rank against the net count (regular point => an exact solution of the truncated system lies within ~|F|/s_min).
Usage: polish.py N file.npy tag gauge [free] [sfix] [es=..] [its=..]"""
import sys, numpy as np, jax.numpy as jnp
from m2lib import make_chart

N, f, tag, g = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
free, sfix = 'free' in sys.argv, 'sfix' in sys.argv
es = next((float(a[3:]) for a in sys.argv if a.startswith('es=')), None)
its = next((int(a[4:]) for a in sys.argv if a.startswith('its=')), 6)
S = make_chart(N, gauge=g, free=free, sfix=sfix, es=es)
y = np.load(f)
best = (np.inf, y)
for it in range(its):
    F = np.asarray(S.F(jnp.asarray(y)))
    if np.linalg.norm(F) < best[0]:
        best = (np.linalg.norm(F), y.copy())
    J = np.asarray(S.Jf(jnp.asarray(y)))
    U, sv, Vt = np.linalg.svd(J, full_matrices=False)
    r = int(np.sum(sv > 1e-11 * sv[0]))
    step = -Vt[:r].T @ ((U[:, :r].T @ F) / sv[:r])
    c = S.counts()
    print(f"[{tag}] it {it}: |F|={np.linalg.norm(F):.2e} rank={r} (net {c['net']} + {1 if es is not None else 0} es-row; eqs {J.shape[0]}, "
          f"unk {J.shape[1]}) s_min={sv[r-1]:.1e} next={sv[r] if r < len(sv) else 0:.1e} |step|={np.linalg.norm(step):.1e}", flush=True)
    if np.linalg.norm(F) < 1e-14:
        break
    y = y + step
y = best[1]
np.save(f"swarm/M2/pol_{tag}_N{N}.npy", y)
d = S.parts(jnp.asarray(y))
if g == 's':
    ess = np.asarray(S.A.d(S.e_series(d), 2))
    print(f"[{tag}] e_s by degree: " + " ".join(f"{np.max(np.abs(ess[S.A.deg[:len(ess)] == k])):.1e}" for k in range(N - 1)))
print(f"[{tag}] best |F|={best[0]:.2e} |y|={np.linalg.norm(y):.2e} coef max by degree: " +
      " ".join(f"{np.max(np.abs(y[S.degy == k])):.1e}" for k in range(1, N + 1)))
