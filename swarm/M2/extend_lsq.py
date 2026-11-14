"""Extend a stage-N0 point to stage N by solving the high levels (> K0) exactly in the least-squares sense with the
K0-jet fixed (valid when the stage-N conditions on the K0-jet hold).  Usage: extend_lsq.py N0 file N K0 out gauge [free] [sfix] [es=..]"""
import sys, numpy as np, jax.numpy as jnp
from m2lib import make_chart, transfer, Elim, stage_conditions, proj_res
N0, f, N, K0, out, g = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], sys.argv[6]
free, sfix = 'free' in sys.argv, 'sfix' in sys.argv
es = next((float(a[3:]) for a in sys.argv if a.startswith('es=')), None)
So = make_chart(N0, gauge=g, free=free, sfix=sfix, es=es)
S = make_chart(N, gauge=g, free=free, sfix=sfix, es=es)
y = transfer(So, np.load(f), S)
c = stage_conditions(S, y, K0)
E = c['E']
yL, _ = E.split(y)
rH, w, Ur, sv = proj_res(E, yL, c['rankM'])
yf = np.asarray(E.embed(jnp.asarray(yL), jnp.asarray(w)))
F = np.linalg.norm(np.asarray(S.F(jnp.asarray(yf))))
print(f"N={N} K0={K0}: conditions {c['genuine']}, |r_H|={np.linalg.norm(rH):.2e}, |F_full|={F:.2e}, |w|={np.linalg.norm(w):.2e}; "
      "coef max by degree: " + " ".join(f"{np.max(np.abs(yf[S.degy == k])):.1e}" for k in range(1, N + 1)))
np.save(out, yf)
