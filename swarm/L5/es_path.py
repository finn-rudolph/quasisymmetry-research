"""Continuation in the first-order asymmetry es = e_s(0) (s-gauge: third coordinate = u-flow parameter, mu = 1,
which contains the symmetric solutions es = 0) at fixed jet degree N, C(0) and |X_s(0)| fixed.
Start: LM solution at es0; then es += step while the LM (from the previous solution) converges to |F| < tol.
Usage: es_path.py N es0 step esmax seed [ray]  -> one line per es value; saves swarm/L5/espath_N<N>_s<seed>.npz"""
import sys, numpy as np, jax.numpy as jnp
from scipy.optimize import least_squares
sys.path.insert(0, 'swarm/L5')
from chart_jets import Chart

N, es0, step, esmax, seed = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
extra = ('ray',) if 'ray' in sys.argv else ()
tol = 1e-11


def solve(es, y0, nfev):
    S = Chart(N, fix_Xe=1.0, fix_C=0.7, gauge='s', fix_es=es, extra=extra)
    fun = lambda y: np.asarray(S.F(jnp.asarray(y)))
    jac = lambda y: np.asarray(S.Jf(jnp.asarray(y)))
    if y0 is None:
        y0 = S.random_start(np.random.default_rng(2000 + seed), scale=0.3)
    r = least_squares(fun, y0, jac=jac, method='trf', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=nfev)
    d = S.parts(jnp.asarray(r.x))
    esj = np.asarray(S.A.d(S.e_series(d), 2))
    bydeg = [np.max(np.abs(esj[S.A.deg[:len(esj)] == k])) for k in range(N - 1)]
    return r, d, bydeg


y, hist, es = None, [], es0
while es <= esmax + 1e-12:
    r, d, bydeg = solve(es, y, 1500 if y is None else 600)
    F = np.linalg.norm(r.fun)
    print(f"N={N} es={es:.3f}: |F|={F:.2e} nfev={r.nfev} beta0={float(d['beta'][0]):+.3f} D0={float(d['D'][0]):+.3f} "
          f"|y|={np.linalg.norm(r.x):.2e} e_s by degree: " + " ".join(f"{v:.1e}" for v in bydeg), flush=True)
    hist.append((es, F, np.linalg.norm(r.x)))
    if F > tol:
        break
    y = r.x
    es += step
np.savez(f'swarm/L5/espath_N{N}_s{seed}{"_ray" if extra else ""}.npz', hist=np.array(hist), y=y if y is not None else r.x)
