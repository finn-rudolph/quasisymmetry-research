import sys, time, numpy as np, jax.numpy as jnp
from dp_solver import DP, lm_solve
modes = eval(sys.argv[1]); n = int(sys.argv[2]); nst = int(sys.argv[3]); seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
dp = DP(modes, n); rng = np.random.default_rng(seed)
print("modes", modes, "n", n, "unknowns", dp.nth, "grid", dp.Ns, dp.Nc, flush=True)
t0 = time.time()
for i in range(nst):
    th0 = rng.normal(size=dp.nth) * 0.7
    th, f = lm_solve(dp, th0, maxit=300)
    out = f"start {i}: |res|={f:.2e}"
    if f < 1e-9:
        J = np.asarray(dp.jac(th)); sv = np.linalg.svd(J, compute_uv=False)
        out += f" nullity={int(np.sum(sv < 1e-7 * sv[0]))} info={dp.info(th)}"
    print(out, f"t={time.time()-t0:.0f}s", flush=True)
