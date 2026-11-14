"""Projected Gauss-Newton (tsvd_newton) for the stage-N extension, conditions on the K0-jet.
Usage: tsvd_run.py N K0 start.npy N_start tag gauge [free] [sfix] [es=..] [its=..] [ngen=..] [maxstep=..]"""
import sys, time, numpy as np, jax.numpy as jnp
from m2lib import make_chart, transfer, Elim, stage_conditions, tsvd_newton
N, K0, f, N0, tag, g = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), sys.argv[5], sys.argv[6]
free, sfix = 'free' in sys.argv, 'sfix' in sys.argv
es = next((float(a[3:]) for a in sys.argv if a.startswith('es=')), None)
its = next((int(a[4:]) for a in sys.argv if a.startswith('its=')), 20)
ngen = next((int(a[5:]) for a in sys.argv if a.startswith('ngen=')), None)
mxs = next((float(a[8:]) for a in sys.argv if a.startswith('maxstep=')), None)
So = make_chart(N0, gauge=g, free=free, sfix=sfix, es=es)
S = make_chart(N, gauge=g, free=free, sfix=sfix, es=es)
y = transfer(So, np.load(f), S)
E = Elim(S, K0)
c = stage_conditions(S, y, K0)
if ngen is None:
    ngen = c['genuine']
print(f"[{tag}] N={N} K0={K0}: genuine conditions {c['genuine']} (using {ngen}), dimT={c['dimT']}, rank M={c['rankM']}", flush=True)
yL, _ = E.split(y)
t0 = time.time()
yL, w, nr, hist = tsvd_newton(E, yL, ngen, its=its, rank=c['rankM'], tag=tag, maxstep=mxs)
yfull = np.asarray(E.embed(jnp.asarray(yL), jnp.asarray(w)))
F = np.linalg.norm(np.asarray(S.F(jnp.asarray(yfull))))
print(f"[{tag}] end |F_full|={F:.2e} t={time.time()-t0:.0f}s; coef max by degree: " +
      " ".join(f"{np.max(np.abs(yfull[S.degy == k])):.1e}" for k in range(1, N + 1)), flush=True)
np.save(f"swarm/M2/ts_{tag}_N{N}.npy", yfull)
