"""Continuation chain in the jet degree for the chart system (C(0), |X_e(0)| fixed): from a saved solution at
degree N0, pad and re-solve at N0+1, ..., Nmax. Prints |F|, Jacobian rank (local dim of Z_N = unknowns - rank),
expected rank (equations - closure identities [- R2/ray relations]), base invariants. Saves each stage.
Usage: chain.py N0 file.npy Nmax tag [ray]"""
import sys, time, numpy as np, jax.numpy as jnp
from scipy.optimize import least_squares
sys.path.insert(0, 'swarm/L5')
from chart_jets import Chart

N0, f, Nmax, tag = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), sys.argv[4]
extra = ('ray',) if 'ray' in sys.argv else ()
kw = dict(fix_Xe=1.0, fix_C=0.7, extra=extra)
So, y = Chart(N0, **kw), np.load(f)
for N in range(N0 + 1, Nmax + 1):
    t0 = time.time()
    S = Chart(N, **kw)
    y0 = S.pad_from(So, y)
    fun = lambda v: np.asarray(S.F(jnp.asarray(v)))
    jac = lambda v: np.asarray(S.Jf(jnp.asarray(v)))
    r = least_squares(fun, y0, jac=jac, method='trf', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=1500)
    J = jac(r.x)
    sv = np.linalg.svd(J, compute_uv=False)
    rank = int(np.sum(sv > 1e-9 * sv[0]))
    d = S.parts(jnp.asarray(r.x))
    c = S.counts()
    print(f"[{tag}] N={N}: |F|={np.linalg.norm(r.fun):.2e} nfev={r.nfev} rank={rank} (eqs {J.shape[0]}, net {c['net']}) "
          f"unknowns {J.shape[1]} dimZ={J.shape[1] - rank} gap={sv[rank-1]:.1e}/{(sv[rank] if rank < len(sv) else 0):.1e} "
          f"mu0={float(d['mu'][0]):+.3f} beta0={float(d['beta'][0]):+.3f} D0={float(d['D'][0]):+.3f} |y|={np.linalg.norm(r.x):.2e} "
          f"|dy|={np.linalg.norm(r.x - y0):.1e} t={time.time() - t0:.0f}s", flush=True)
    np.save(f'swarm/L5/chain_{tag}_N{N}.npy', r.x)
    if np.linalg.norm(r.fun) > 1e-10:
        print(f"[{tag}] stopped at N={N}", flush=True)
        break
    So, y = S, r.x
