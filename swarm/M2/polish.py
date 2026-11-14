"""Gauss-Newton (min-norm lstsq steps) on the full stage-N chart system from a saved point; reports the Jacobian
rank against the net count (regular point => an exact solution of the truncated system lies within ~|F|/s_min).
Usage: polish.py N file.npy tag [gs] [es=..] [free] [its=..]"""
import sys, numpy as np, jax.numpy as jnp
from m2lib import Chart

N, f, tag = int(sys.argv[1]), sys.argv[2], sys.argv[3]
gauge = 's' if 'gs' in sys.argv else 'e'
fes = next((float(a[3:]) for a in sys.argv if a.startswith('es=')), None)
its = next((int(a[4:]) for a in sys.argv if a.startswith('its=')), 8)
free = 'free' in sys.argv
kw = dict(fix_Xe=None if free else 1.0, fix_C=None if free else 0.7, gauge=gauge, fix_es=fes)
S = Chart(N, **kw)
y = np.load(f)
for it in range(its):
    F = np.asarray(S.F(jnp.asarray(y)))
    J = np.asarray(S.Jf(jnp.asarray(y)))
    U, sv, Vt = np.linalg.svd(J, full_matrices=False)
    r = int(np.sum(sv > 1e-11 * sv[0]))
    step = -Vt[:r].T @ ((U[:, :r].T @ F) / sv[:r])
    c = S.counts()
    print(f"[{tag}] it {it}: |F|={np.linalg.norm(F):.2e} rank={r} (net {c['net']}, eqs {J.shape[0]}, unk {J.shape[1]}) "
          f"s_min={sv[r-1]:.1e} next={sv[r] if r < len(sv) else 0:.1e} |step|={np.linalg.norm(step):.1e}", flush=True)
    if np.linalg.norm(F) < 1e-14:
        break
    y = y + step
np.save(f"swarm/M2/pol_{tag}_N{N}.npy", y)
d = S.parts(jnp.asarray(y))
if gauge == 's':
    es = np.asarray(S.A.d(S.e_series(d), 2))
    print(f"[{tag}] e_s by degree: " + " ".join(f"{np.max(np.abs(es[S.A.deg[:len(es)] == k])):.1e}" for k in range(N - 1)))
print(f"[{tag}] |y|={np.linalg.norm(y):.2e} coef max by degree: " +
      " ".join(f"{np.max(np.abs(y[S.degy == k])):.1e}" for k in range(1, N + 1)))
