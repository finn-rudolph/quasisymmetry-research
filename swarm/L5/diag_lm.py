import sys, numpy as np, jax.numpy as jnp
from scipy.optimize import least_squares
sys.path.insert(0, 'swarm/L5')
from chart_jets import Chart, lm
N = int(sys.argv[1]) if len(sys.argv) > 1 else 3
fx = float(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[4] != 'none' else None
fc = float(sys.argv[5]) if len(sys.argv) > 5 else None
S = Chart(N, fix_Xe=fx, fix_C=fc)
for seed in range(int(sys.argv[2]) if len(sys.argv) > 2 else 3):
    rng = np.random.default_rng(seed)
    y0 = S.random_start(rng)
    r = least_squares(lambda y: np.asarray(S.F(jnp.asarray(y))), y0, jac=lambda y: np.asarray(S.Jf(jnp.asarray(y))),
                      method='trf', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=int(sys.argv[3]) if len(sys.argv) > 3 else 400)
    d = S.parts(jnp.asarray(r.x))
    Xe0 = [float(d['Xq'][2][k][0]) for k in range(3)]
    print(f"N={N} seed {seed}: |F|={np.linalg.norm(r.fun):.2e} nfev={r.nfev} |X_e(0)|={np.linalg.norm(Xe0):.3e} "
          f"mu0={float(d['mu'][0]):.3e} Delta0={float(d['Delta'][0]):.3e} beta0={float(d['beta'][0]):.3e} "
          f"C0={float(d['C'][0]):.3e} |y|={np.linalg.norm(r.x):.2e}", flush=True)
    J = np.asarray(S.Jf(jnp.asarray(r.x)))
    sv = np.linalg.svd(J, compute_uv=False)
    print("   sv tail:", np.array2string(sv[-5:], precision=2), " rank(1e-8):", int(np.sum(sv > 1e-8 * sv[0])), "of", J.shape)
