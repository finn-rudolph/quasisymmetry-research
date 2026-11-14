"""Continuation in the jet degree N for the chart system: solve at N0, pad to N+1, re-solve (all coefficients free).
Usage: chart_cont.py seed Nmax [maxfev]   -> prints one line per N; saves swarm/L5/cont_s<seed>_N<N>.npy"""
import sys, time, numpy as np, jax.numpy as jnp
from scipy.optimize import least_squares
sys.path.insert(0, 'swarm/L5')
from chart_jets import Chart

seed, Nmax = int(sys.argv[1]), int(sys.argv[2])
maxfev = int(sys.argv[3]) if len(sys.argv) > 3 else 300
fx = float(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[4] != 'none' else None
fc = float(sys.argv[5]) if len(sys.argv) > 5 and sys.argv[5] != 'none' else None
N0 = int(sys.argv[6]) if len(sys.argv) > 6 else 3
tag = f's{seed}_x{fx}_c{fc}'
rng = np.random.default_rng(seed)
prev = None
for N in range(N0, Nmax + 1):
    t0 = time.time()
    S = Chart(N, fix_Xe=fx, fix_C=fc)
    y0 = S.random_start(rng) if prev is None else S.pad_from(*prev)
    fun = lambda y: np.asarray(S.F(jnp.asarray(y)))
    jac = lambda y: np.asarray(S.Jf(jnp.asarray(y)))
    r = least_squares(fun, y0, jac=jac, method='trf', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=maxfev)
    d = S.parts(jnp.asarray(r.x))
    Xe0 = np.array([float(d['Xq'][2][k][0]) for k in range(3)])
    J = jac(r.x)
    sv = np.linalg.svd(J, compute_uv=False)
    rank = int(np.sum(sv > 1e-9 * sv[0]))
    c = S.counts()
    print(f"N={N:2d} |F|={np.linalg.norm(r.fun):.2e} nfev={r.nfev:4d} |Xe0|={np.linalg.norm(Xe0):.3e} "
          f"mu0={float(d['mu'][0]):+.3e} Delta0={float(d['Delta'][0]):+.3e} beta0={float(d['beta'][0]):+.3f} "
          f"C0={float(d['C'][0]):+.3f} D0={float(d['D'][0]):+.3f} |y|={np.linalg.norm(r.x):.2e} "
          f"rank={rank}/{J.shape[0]}x{J.shape[1]} (net eqs {c['net']}) smin={sv[min(rank, len(sv)) - 1]:.1e} "
          f"t={time.time() - t0:.0f}s", flush=True)
    np.save(f'swarm/L5/cont_{tag}_N{N}.npy', r.x)
    prev = (S, r.x)
