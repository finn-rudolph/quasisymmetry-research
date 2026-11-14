"""Continuation chain in the jet degree for the chart system (C(0), |X_e(0)| fixed): from a saved solution at
degree N0, pad and re-solve at N0+1, ..., Nmax. Prints |F|, Jacobian rank (local dim of Z_N = unknowns - rank),
expected rank (equations - closure identities [- R2/ray relations]), base invariants. Saves each stage.
Usage: chain.py N0 file.npy Nmax tag [ray] [gs] [es=..] [fev=..] [homo=K]
homo=K: Newton homotopy F(y) - (1 - tau) F(y_pad) = 0, tau = 1/K..1, LM from the previous tau."""
import sys, time, numpy as np, jax.numpy as jnp
from scipy.optimize import least_squares
sys.path.insert(0, 'swarm/L5')
from chart_jets import Chart

N0, f, Nmax, tag = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), sys.argv[4]
extra = ('ray',) if 'ray' in sys.argv else ()
gauge = 's' if 'gs' in sys.argv else 'e'
fes = next((float(a[3:]) for a in sys.argv if a.startswith('es=')), None)
fev = next((int(a[4:]) for a in sys.argv if a.startswith('fev=')), 1500)
HOMO = next((int(a[5:]) for a in sys.argv if a.startswith('homo=')), 0)
kw = dict(fix_Xe=1.0, fix_C=0.7, extra=extra, gauge=gauge, fix_es=fes)
So, y = Chart(N0, **kw), np.load(f)
for N in range(N0 + 1, Nmax + 1):
    t0 = time.time()
    S = Chart(N, **kw)
    y0 = S.pad_from(So, y)
    fun = lambda v: np.asarray(S.F(jnp.asarray(v)))
    jac = lambda v: np.asarray(S.Jf(jnp.asarray(v)))
    if HOMO:
        r0 = fun(y0)
        yc = y0
        for k in range(1, HOMO + 1):
            tau = k / HOMO
            fh = lambda v, tau=tau: fun(v) - (1 - tau) * r0
            r = least_squares(fh, yc, jac=jac, method='trf', xtol=1e-15, ftol=1e-15, gtol=1e-15,
                              max_nfev=fev if k == HOMO else max(60, fev // HOMO))
            yc = r.x
        r.fun = fun(r.x)
    else:
        r = least_squares(fun, y0, jac=jac, method='trf', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=fev)
    J = jac(r.x)
    sv = np.linalg.svd(J, compute_uv=False)
    rank = int(np.sum(sv > 1e-9 * sv[0]))
    d = S.parts(jnp.asarray(r.x))
    c = S.counts()
    print(f"[{tag}] N={N}: |F|={np.linalg.norm(r.fun):.2e} nfev={r.nfev} rank={rank} (eqs {J.shape[0]}, net {c['net']}) "
          f"unknowns {J.shape[1]} dimZ={J.shape[1] - rank} gap={sv[rank-1]:.1e}/{(sv[rank] if rank < len(sv) else 0):.1e} "
          f"mu0={float(d['mu'][0]):+.3f} beta0={float(d['beta'][0]):+.3f} D0={float(d['D'][0]):+.3f} |y|={np.linalg.norm(r.x):.2e} "
          f"|dy|={np.linalg.norm(r.x - y0):.1e} |g|={np.linalg.norm(r.grad):.1e} t={time.time() - t0:.0f}s", flush=True)
    if gauge == 's':
        es = np.asarray(S.A.d(S.e_series(d), 2))
        print(f"[{tag}]    e_s by degree: " + " ".join(f"{np.max(np.abs(es[S.A.deg[:len(es)] == k])):.1e}" for k in range(N - 1)), flush=True)
    np.save(f'swarm/L5/chain_{tag}_N{N}.npy', r.x)
    if np.linalg.norm(r.fun) > 1e-10:
        print(f"[{tag}] stopped at N={N}", flush=True)
        break
    So, y = S, r.x
