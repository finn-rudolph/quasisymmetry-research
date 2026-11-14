"""Calibration on the symmetric locus: s-gauge (sfix) jets with u = d_s Killing, i.e. d_s G_ij = 0 (G = X_q.X_q) to
degree N-2, built by LM from L5's chain_gs0.0 solution (e_s(0) = 0, C0 = .7, |u0| = 1) and extended to Nmax.
Saves swarm/M2/sym_N<N>.npy (sfix layout, es=0).  Usage: symcal.py Nmax"""
import sys, numpy as np, jax, jax.numpy as jnp
from scipy.optimize import least_squares
from m2lib import Chart, sfix_chart, s_gauge_fix, transfer

Nmax = int(sys.argv[1])
kw = dict(fix_Xe=1.0, fix_C=0.7, fix_es=0.0)
S0 = Chart(7, gauge='s', **kw)
S = sfix_chart(7, **kw)
y, _ = s_gauge_fix(S0, np.load('swarm/L5/chain_gs0.0_N7.npy'), S)


def sym_res(S):
    A = S.A
    def f(v):
        d = S.parts(v)
        Xq = d['Xq']
        G = [A.dot(Xq[i], Xq[j]) for i in range(3) for j in range(i, 3)]
        extra = jnp.concatenate([A.d(g, 2)[:S.n2] for g in G])
        return jnp.concatenate([S.residual(v), extra])
    return jax.jit(f), jax.jit(jax.jacfwd(f))


for N in range(7, Nmax + 1):
    if N > 7:
        Sn = sfix_chart(N, **kw)
        y = transfer(S, y, Sn)
        S = Sn
    f, jf = sym_res(S)
    r = least_squares(lambda v: np.asarray(f(jnp.asarray(v))), y, jac=lambda v: np.asarray(jf(jnp.asarray(v))),
                      method='trf', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=200)
    y = r.x
    Fp = np.linalg.norm(np.asarray(S.F(jnp.asarray(y))))
    d = S.parts(jnp.asarray(y))
    ess = np.asarray(S.A.d(S.e_series(d), 2))
    print(f"N={N}: |F_sym|={np.linalg.norm(r.fun):.2e} |F_plain|={Fp:.2e} nfev={r.nfev} max|e_s|={np.max(np.abs(ess[S.A.deg[:len(ess)] <= N - 2])):.1e} "
          f"beta0={float(d['beta'][0]):.3f} D0={float(d['D'][0]):.3f} coef max by degree: "
          + " ".join(f"{np.max(np.abs(y[S.degy == k])):.1e}" for k in range(1, N + 1)), flush=True)
    np.save(f"swarm/M2/sym_N{N}.npy", y)
