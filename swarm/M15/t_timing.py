"""Timing and sanity: M2's stage-10 point in the rho-scaled stage-11 layout; F10, J11, top-block cokernel, g."""
import sys, time, numpy as np, jax.numpy as jnp
from m15lib import mk, load_vec, rescale, Stage, top_split, coker_top, coef_by_deg
f = sys.argv[1] if len(sys.argv) > 1 else 'swarm/M2/fh_fs10_N10_mp.npy'
rho = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
z = load_vec(f)
S10_1 = mk(10, 1.0)
t0 = time.time()
S11 = mk(11, rho); S11.chunk = 64
y = rescale(S10_1, z, S11)
St = Stage(S11)
print(f"layout: ny={S11.ny} rows={St.keep.sum()} build {time.time()-t0:.1f}s", flush=True)
t0 = time.time(); F = St.F(y); print(f"F eval (incl. jit) {time.time()-t0:.1f}s", flush=True)
t0 = time.time(); F = St.F(y); print(f"F eval {time.time()-t0:.2f}s", flush=True)
rN, cN = top_split(St, y)
print(f"|F10 part| = {np.linalg.norm(F[~rN]):.3e}  |F11 new| = {np.linalg.norm(F[rN]):.3e}  rows new {rN.sum()} cols new {cN.sum()}")
t0 = time.time(); J = St.J(y); print(f"J eval (incl jit) {time.time()-t0:.1f}s", flush=True)
t0 = time.time(); J = St.J(y); print(f"J eval {time.time()-t0:.1f}s", flush=True)
Q, r, sv = coker_top(St, J)
print(f"top block rank {r}, coker {Q.shape[1]}; sv top: {sv[0]:.2e} .. {sv[r-1]:.2e} | {sv[r] if r < len(sv) else 0:.1e}")
g = Q.T @ F[rN]
print(f"|g| = {np.linalg.norm(g):.4e}; coef max by degree: " + " ".join(f"{c:.1e}" for c in coef_by_deg(S11, y)))
Jc = J[np.ix_(~rN, ~cN)]
sc = np.linalg.svd(Jc, compute_uv=False)
print(f"Jc {Jc.shape}: sv {sc[0]:.2e} .. {sc[-1]:.2e} (ratio {sc[-1]/sc[0]:.1e})")
