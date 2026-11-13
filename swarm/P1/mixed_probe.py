"""Is a MIXED component (shear and in-plane field both non-zero) attached to the theta-pinch?  Float64 experiment.
Start: z-symmetric QS equilibrium B0 = eps grad A x e_z + B_z(A) e_z pushed forward by the twist map
(x, Y, Z) -> (x, R_{k x}(Y, Z)) (the map that turns a theta-pinch into the sheared pinch).  For eps k != 0 this is not
a solution (|F| ~ eps k) and has no Euclidean symmetry.  Free minimum-norm LM at degree N; report where it lands.
Run: swarm/sw run P1 swarm/P1/mixed_probe.py N eps k [iters]"""
import sys, time
import numpy as np
import jax
jax.config.update("jax_enable_x64", True)
import jax.numpy as jnp
from pjets import System
from psearch import lm_solve
from pscrew import isodynamic_defect
from pinch_deform import trig

N = int(sys.argv[1]); eps = float(sys.argv[2]); k = float(sys.argv[3]); iters = int(sys.argv[4]) if len(sys.argv) > 4 else 150
S = System(N, 0.3); A = S.A
x0 = (0.45, 0.3, 0.1)
X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
a0 = k * x0[0]
sd, cd = trig(A, k * (X - A.const(x0[0])), N)
sa = np.sin(a0) * cd + np.cos(a0) * sd
ca = np.cos(a0) * cd - np.sin(a0) * sd
w = A.mul(Y, ca) - A.mul(Z, sa)
l = A.mul(Y, sa) + A.mul(Z, ca)
al, ga, de, b0, be = 0.5, 0.9, 0.15, 1.3, 0.4
X2, w2 = A.mul(X, X), A.mul(w, w)
Af = al * X2 + ga * w2 + de * (A.mul(X2, X) - 3 * A.mul(X, w2))
B0x = eps * (2 * ga * w - 6 * de * A.mul(X, w))                 # eps dA/dY
B0Y = -eps * (2 * al * X + 3 * de * (X2 - w2))                  # -eps dA/dx
B0Z = A.sqrt(A.const(b0) + 2 * be * eps * Af)
Bw = B0Y + k * A.mul(l, B0x)
Bl = B0Z - k * A.mul(w, B0x)
B = [B0x, A.mul(Bw, ca) + A.mul(Bl, sa), -A.mul(Bw, sa) + A.mul(Bl, ca)]
psi = (-(2 * eps * (al + ga) + be) * eps * Af).at[0].set(0.0)
ys = np.array(S.fit_c(S.pack(B, psi, jnp.zeros(S.npf))))
kd = lambda y: " ".join(f"{S.killing_defect(jnp.asarray(y), K)[0]:.1e}" for K in (3, 5, N - 3))
F0 = float(np.linalg.norm(np.asarray(S.F_qs(jnp.asarray(ys)))))
divB = float(jnp.linalg.norm(A.div(B)[:S.ne]))
print(f"N={N} eps={eps} k={k}: start |F|={F0:.2e} (div B {divB:.0e}), Killing defect K=3,5,{N-3}: {kd(ys)}, isodyn {isodynamic_defect(S, ys, 4):.1e}")
t0 = time.time()
if len(sys.argv) > 6:                      # resume from a saved jet
    y = np.load(sys.argv[6]); hist = [float(np.linalg.norm(np.asarray(S.F_qs(jnp.asarray(y)))))]
else:
    y, hist = lm_solve(S, ys, iters=iters)
low = S.degy <= 3
print(f"   LM {len(hist)-1} its ({time.time()-t0:.0f} s): |F| -> {hist[-1]:.2e}; Killing defect: {kd(y)}; isodyn {isodynamic_defect(S, y, 4):.1e}; "
      f"moved(3-jet) {np.linalg.norm((y - ys)[low]):.2e}; last |F|: " + " ".join(f"{h:.1e}" for h in hist[-4:]))
# long run in chunks (argv[5] = number of extra chunks of `iters` iterations), to separate a floor from a slow valley
if len(sys.argv) > 5:
    for c in range(int(sys.argv[5])):
        y, hist = lm_solve(S, y, iters=iters, lam=1e-6)
        print(f"   chunk {c+1}: |F| {hist[-1]:.3e}; Killing defect {kd(y)}; isodyn {isodynamic_defect(S, y, 4):.2e}; moved(3-jet) {np.linalg.norm((y - ys)[low]):.3e}", flush=True)
        np.save(f"swarm/P1/mixed_N{N}.npy", y)
