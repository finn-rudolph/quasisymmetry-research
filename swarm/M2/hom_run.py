"""Homotopy F_H(y) = (1 - tau) F_H(y0) from the padded lower-stage solution, manifold Newton corrector,
adaptive step in tau.  Usage: hom_run.py N K0 start.npy N_start tag gauge [free] [sfix] [es=..] [its=..] [dtau=..]"""
import sys, time, numpy as np, jax.numpy as jnp
from m2lib import make_chart, transfer, Elim, stage_conditions, manifold_newton
N, K0, f, N0, tag, g = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), sys.argv[5], sys.argv[6]
free, sfix = 'free' in sys.argv, 'sfix' in sys.argv
es = next((float(a[3:]) for a in sys.argv if a.startswith('es=')), None)
its = next((int(a[4:]) for a in sys.argv if a.startswith('its=')), 8)
dt = next((float(a[5:]) for a in sys.argv if a.startswith('dtau=')), 0.1)
So = make_chart(N0, gauge=g, free=free, sfix=sfix, es=es)
S = make_chart(N, gauge=g, free=free, sfix=sfix, es=es)
y0 = transfer(So, np.load(f), S)
E = Elim(S, K0)
c = stage_conditions(S, y0, K0)
ngen, rank = c['genuine'], c['rankM']
yL, w0 = E.split(y0)
if 'lsq0' in sys.argv:     # start from the least-squares high part: r0 = projected residual (only the conditions)
    from m2lib import proj_res
    _, w0, _, _ = proj_res(E, yL, rank)
r0 = np.asarray(E.FH(jnp.asarray(yL), jnp.asarray(w0)))
print(f"[{tag}] N={N} K0={K0}: genuine {ngen}, rank M {rank}, |F_H(y0)|={np.linalg.norm(r0):.2e}", flush=True)
t0, tau, w = time.time(), 0.0, w0
while tau < 1.0 and dt > 1e-5:
    tn = min(1.0, tau + dt)
    yt, wt, nr = manifold_newton(E, yL, ngen, rank, hoff=(1 - tn) * r0, its=its, verbose=False)
    if nr < 1e-9:
        tau, yL, w = tn, yt, wt
        print(f"[{tag}] tau={tau:.5f} ok: |yL|={np.linalg.norm(yL):.3e} |w|={np.linalg.norm(w):.3e} dt={dt:.1e} t={time.time()-t0:.0f}s", flush=True)
        dt *= 1.5
        np.save(f"swarm/M2/hom_{tag}_N{N}_cur.npy", np.asarray(E.embed(jnp.asarray(yL), jnp.asarray(w))))
    else:
        dt /= 3
        print(f"[{tag}]   reject tau={tn:.5f} (|r_H| {nr:.1e}), dt -> {dt:.1e}", flush=True)
yfull = np.asarray(E.embed(jnp.asarray(yL), jnp.asarray(w)))
F = np.linalg.norm(np.asarray(S.F(jnp.asarray(yfull))))
print(f"[{tag}] end tau={tau:.5f} |F_full(tau=1)|={F:.2e}; coef max by degree: " +
      " ".join(f"{np.max(np.abs(yfull[S.degy == k])):.1e}" for k in range(1, N + 1)), flush=True)
if F < 1e-9:
    np.save(f"swarm/M2/hom_{tag}_N{N}.npy", yfull)
