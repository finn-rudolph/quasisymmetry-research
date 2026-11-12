"""Formal rigidity counts for force-free and vacuum quasisymmetric fields (grad p = 0).

Run:  .venv/bin/python src/prigidity_ff.py [N]
"""
import sys
import time
import numpy as np
import jax.numpy as jnp
from pjets import SystemFF
from prigidity import counts

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    t0 = time.time()
    seeds = {
        "axisymmetric force-free (non-constant I)": ((1.05, 0.31, 0.17), 0.35, (0.7, -0.45, 0.11, 1.9)),
        "axisymmetric vacuum (I = const)":          ((1.05, 0.31, 0.17), 0.35, (0.0, -0.45, 0.11, 1.9)),
    }
    for name, (x0, rho, params) in seeds.items():
        S = SystemFF(N, rho)
        y0 = S.seed_axisym(x0, *params)
        kv0 = jnp.asarray([-x0[1], x0[0], 0.0, 0.0, 0.0, 1.0])
        print(f"\n== {name}: N={N}, unknowns {S.ny}, equations {6 * S.ne} ==")
        print("seed residuals: QS %.1e  force-free %.1e  Killing %.1e" % (
            float(jnp.max(jnp.abs(S.F_qs(y0)))), float(jnp.max(jnp.abs(S.F_mhs(y0)))),
            float(jnp.max(jnp.abs(S.F_kill(y0, kv0))))))
        print("   K : d_FF   d_QS  d_sym")
        counts(S, y0, kv0)
        print("   elapsed %.0f s" % (time.time() - t0), flush=True)
