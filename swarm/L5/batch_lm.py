"""Batch LM statistics: chart jets at degree N with C(0) fixed (and optionally |X_e(0)| fixed).
Usage: batch_lm.py N fixXe(none|value) C1,C2,... nseeds maxfev [ray] -> one line per run."""
import sys, time, numpy as np, jax.numpy as jnp
from scipy.optimize import least_squares
sys.path.insert(0, 'swarm/L5')
from chart_jets import Chart
N = int(sys.argv[1]); fx = None if sys.argv[2] == 'none' else float(sys.argv[2])
cs = [None if c == 'free' else float(c) for c in sys.argv[3].split(',')]; ns = int(sys.argv[4]); maxfev = int(sys.argv[5])
extra = tuple(a for a in ('ray', 'com') if a in sys.argv)
gauge = 's' if 'gs' in sys.argv else 'e'
START = next(((int(a.split(':')[1]), a.split(':')[2]) for a in sys.argv if a.startswith('from:')), None)
BOX = next((float(a[4:]) for a in sys.argv if a.startswith('box=')), None)
fes = next((float(a[3:]) for a in sys.argv if a.startswith('es=')), None)
for c in cs:
    S = Chart(N, fix_Xe=fx, fix_C=c, extra=extra, gauge=gauge, fix_es=fes)
    fun = lambda y: np.asarray(S.F(jnp.asarray(y)))
    jac = lambda y: np.asarray(S.Jf(jnp.asarray(y)))
    for sd in range(ns):
        t0 = time.time()
        rng = np.random.default_rng(1000 + sd)
        y0 = S.random_start(rng, scale=0.3 + 0.1 * (sd % 4))
        if START is not None:      # continuation: pad a saved lower-degree solution
            import os
            if not os.path.exists(START[1].replace('SEED', str(sd)).replace('CVAL', str(c))):
                continue
            So = Chart(START[0], fix_Xe=fx, fix_C=c, extra=extra, gauge=gauge)
            y0 = S.pad_from(So, np.load(START[1].replace('SEED', str(sd)).replace('CVAL', str(c))))
        bounds = (-np.inf, np.inf)
        if BOX is not None:
            lo, hi = -BOX * np.ones(S.ny), BOX * np.ones(S.ny)
            ib = S.off[3]                      # beta(0)
            lo[ib], hi[ib] = 0.3, 3.0
            y0 = np.clip(y0, lo + 1e-9, hi - 1e-9)
            bounds = (lo, hi)
        r = least_squares(fun, y0, jac=jac, method='trf', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=maxfev,
                          bounds=bounds)
        d = S.parts(jnp.asarray(r.x))
        Xe0 = np.linalg.norm([float(d['Xq'][2][k][0]) for k in range(3)])
        print(f"N={N} C0={c} seed={sd}: |F|={np.linalg.norm(r.fun):.2e} nfev={r.nfev} |grad|={np.linalg.norm(r.grad):.1e} "
              f"|Xe0|={Xe0:.2e} mu0={float(d['mu'][0]):+.3e} beta0={float(d['beta'][0]):+.2e} C0={float(d['C'][0]):+.2e} D0={float(d['D'][0]):+.2e} "
              f"|y|={np.linalg.norm(r.x):.1e} t={time.time()-t0:.0f}s", flush=True)
        if np.linalg.norm(r.fun) < 1e-11:
            np.save(f"swarm/L5/sol_N{N}_g{gauge}_c{c}_s{sd}{'_ray' if 'ray' in extra else ''}{'' if fes is None else f'_es{fes}'}.npy", r.x)
        if gauge == 's':
            es = np.asarray(S.A.d(S.e_series(d), 2))
            print(f"     e_s jet by degree (max abs): " + " ".join(f"{np.max(np.abs(es[S.A.deg[:len(es)] == k])):.1e}" for k in range(N - 1)), flush=True)
