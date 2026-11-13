"""Full mode superset |j|<=J, |k|<=K for the toroidal strong-QS system without force balance (dp_strong.DPS).
usage: dp_full.py J K n nstarts seed variant amp"""
import sys, time, numpy as np, jax.numpy as jnp
from dp_strong import make, lm
J, K, n, nst, seed = (int(a) for a in sys.argv[1:6])
variant = sys.argv[6] if len(sys.argv) > 6 else "flux"
amp = float(sys.argv[7]) if len(sys.argv) > 7 else 0.5
sup = [(0, k) for k in range(1, K + 1)] + [(j, k) for j in range(1, J + 1) for k in range(-K, K + 1)]
dp = make(sup, n, variant)
nb = dp.nb[0]
act = np.concatenate([np.arange(3 * (n + 1) * nb), 3 * (n + 1) * nb + np.arange(n + 1)])
rng = np.random.default_rng(seed)
print("variant", variant, "modes", len(sup), "unknowns", act.size, "grid", dp.Ns, dp.Nc, flush=True)
t0 = time.time(); nconv = nonk = 0
for i in range(nst):
    th, f = lm(dp, act, rng.normal(size=act.size) * amp, maxit=300)
    line = f"start {i}: res {f:.1e}"
    if f < 1e-10:
        nconv += 1; inf = dp.info(jnp.asarray(th)); nonk += inf["kill"] > 1e-6
        line += f" kill={inf['kill']:.1e} Bvar={inf['Bvar']:.2e} tau={inf['tau']:.3f} chat={inf['chat']:.3f}"
    print(line, f"t={time.time()-t0:.0f}s", flush=True)
print(f"TOTAL starts {nst} converged {nconv} non-Killing {nonk}", flush=True)
