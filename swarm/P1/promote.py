"""Promotion test (C5's lesson): take a solution jet of the degree-N0 truncation and use it as the start at degree N1.
A truncation artefact slides to symmetry or stalls; a real solution keeps its low-order jet and converges.
Run: swarm/sw run P1 swarm/P1/promote.py N0 file.npy N1 iters chunks"""
import sys, time
import numpy as np
import jax
jax.config.update("jax_enable_x64", True)
import jax.numpy as jnp
from pjets import System
from psearch import lm_solve
from pscrew import isodynamic_defect

N0 = int(sys.argv[1]); y0 = np.load(sys.argv[2]); N1 = int(sys.argv[3]); iters = int(sys.argv[4]); chunks = int(sys.argv[5])
S0, S1 = System(N0, 0.3), System(N1, 0.3)
n0, n1 = S0.n, S1.n
assert np.array_equal(S1.A.monos[:n0], S0.A.monos)
y1 = np.zeros(S1.ny)
for i in range(3):
    y1[i * n1:i * n1 + n0] = y0[i * n0:(i + 1) * n0]
y1[3 * n1:3 * n1 + n0 - 1] = y0[3 * n0:4 * n0 - 1]
c0 = y0[S0.nyc:]; 
y1[S1.nyc:S1.nyc + N0 + 1] = c0[:N0 + 1]
y1[S1.nyc + N1 + 1:S1.nyc + N1 + 1 + N0 + 1] = c0[N0 + 1:]
kd = lambda y: " ".join(f"{S1.killing_defect(jnp.asarray(y), K)[0]:.1e}" for K in (3, 5, N1 - 3))
low = S1.degy <= 5
F = float(np.linalg.norm(np.asarray(S1.F_qs(jnp.asarray(y1)))))
print(f"promotion {N0} -> {N1}: start |F| = {F:.2e}; Killing defect K=3,5,{N1-3}: {kd(y1)}; isodyn {isodynamic_defect(S1, y1, 4):.2e}", flush=True)
y = y1.copy()
for c in range(chunks):
    t0 = time.time()
    y, hist = lm_solve(S1, y, iters=iters, lam=1e-4)
    print(f"   chunk {c+1} ({time.time()-t0:.0f} s): |F| {hist[-1]:.3e}; Killing defect {kd(y)}; isodyn {isodynamic_defect(S1, y, 4):.2e}; "
          f"moved(5-jet) {np.linalg.norm((y - y1)[low]):.3e}", flush=True)
    np.save(f"swarm/P1/promoted_N{N1}.npy", y)
