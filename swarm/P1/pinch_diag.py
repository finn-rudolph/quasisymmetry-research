"""Diagnostic for pinch_deform.py output: is the stalled point a local minimum of |F| (floor) or a slow valley?
Prints |F|, the part of F outside range(J_free) (floor indicator), the Gauss-Newton step norm, and the smallest
singular values of J_free.  Run: swarm/sw run P1 swarm/P1/pinch_diag.py N file.npy"""
import sys
import numpy as np
import jax
jax.config.update("jax_enable_x64", True)
import jax.numpy as jnp
from pjets import System
from prigidity import equilibrate

N = int(sys.argv[1]); y = np.load(sys.argv[2])
S = System(N, 0.3)
free = ~(S.degy <= 1)
F = np.asarray(S.F_qs(jnp.asarray(y)))
J = np.asarray(S.J_qs(jnp.asarray(y)))[:, free]
dr, dc = equilibrate(J)
Js = J * dc[None, :]
U, s, Vt = np.linalg.svd(Js, full_matrices=False)
co = U.T @ F
print(f"|F|={np.linalg.norm(F):.3e}  rows {J.shape[0]} free cols {J.shape[1]}  sv max {s[0]:.2e}, smallest 6: " + " ".join(f"{v:.1e}" for v in s[-6:]))
for tol in (1e-6, 1e-8, 1e-10, 1e-12):
    r = int(np.sum(s > tol * s[0]))
    res = np.sqrt(max(np.linalg.norm(F) ** 2 - np.sum(co[:r] ** 2), 0.0))
    step = np.linalg.norm(co[:r] / s[:r])
    print(f"  rank tol {tol:.0e}: rank {r}, |F outside range| = {res:.2e}, GN step (scaled) = {step:.2e}")
# degree profile of the residual
ne = S.ne; A = S.A
deg = A.deg[:ne]
Fb = F.reshape(5, ne)
print("  |F| by degree:", " ".join(f"{np.linalg.norm(Fb[:, deg == d]):.1e}" for d in range(N)))
