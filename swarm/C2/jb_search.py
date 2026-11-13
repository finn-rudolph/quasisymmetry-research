"""Nonlinear local search for non-symmetric equilibria with zero parallel current (jets of degree N).

System: div B = 0, J x B = grad psi, J.B = 0 (all with their derivatives to degree N-1), psi = p - p(x0).
Start: purely poloidal Solov'ev seed (J.B = 0) plus (a) a random perturbation of its 3-jet, or
(b) amp * (the extra secular tangent direction found in src/ppoloidal_extra.py).
Levenberg-Marquardt (minimum norm steps).  For each converged jet: Killing defect (0 <=> symmetric),
and the local dimension of the J.B=0 solution set at that jet.

Run: swarm/sw run C2 swarm/C2/jb_search.py [N] [amp ...]
"""
import sys
import time
import numpy as np
import jax
import jax.numpy as jnp
from pjets import System
from prigidity import equilibrate, kernel, proj_rank

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
amps = [float(a) for a in sys.argv[2:]] or [0.05, 0.2]
x0, rho = (1.05, 0.31, 0.17), 0.35
S = System(N, rho)
A = S.A
nyc = S.nyc


def res(yc):
    y = jnp.concatenate([yc, jnp.zeros(S.npf)])
    B, psi, c = S.unpack(y)
    return jnp.concatenate([S.residual_mhs(y), A.dot(A.curl(B), B)[: S.ne]])


F = jax.jit(res)
Jf = jax.jit(jax.jacfwd(res))


def lm(y, iters=120, lam=1e-2, tol=1e-13):
    y = np.asarray(y, float)
    f = np.asarray(F(jnp.asarray(y)))
    _, dc = equilibrate(np.asarray(Jf(jnp.asarray(y))))
    hist = [np.linalg.norm(f)]
    for it in range(iters):
        J = np.asarray(Jf(jnp.asarray(y))) * dc[None, :]
        JJt = J @ J.T
        sc = np.trace(JJt) / len(f)
        for _ in range(12):
            step = -dc * (J.T @ np.linalg.solve(JJt + lam * sc * np.eye(len(f)), f))
            fn = np.asarray(F(jnp.asarray(y + step)))
            if np.linalg.norm(fn) < hist[-1]:
                y, f, lam = y + step, fn, max(lam / 4, 1e-14)
                break
            lam *= 6
        else:
            break
        hist.append(np.linalg.norm(f))
        if hist[-1] < tol:
            break
    return y, hist


def defects(yc):
    y = jnp.concatenate([jnp.asarray(yc), jnp.zeros(S.npf)])
    return [S.killing_defect(y, K)[0] for K in range(3, N - 1)]


def dims(yc):
    """d(K): dimension of K-jets of first-order J.B=0 deformations at yc; and the Killing-symmetric ones."""
    Jj = np.asarray(Jf(jnp.asarray(yc)))
    Z = kernel(Jj)[0]
    return [proj_rank(Z, S.jet_mask(K)[:nyc])[0] for K in range(2, N - 2)]


y0 = np.asarray(S.seed_axisym(x0, 1.3, 0.0, -0.45, 0.11, 0.0))[:nyc]
print(f"N={N}; seed residual {np.linalg.norm(F(jnp.asarray(y0))):.1e}; seed Killing defect "
      + " ".join(f"{d:.0e}" for d in defects(y0)))
d0 = dims(y0)
print("d_JB(K) at seed, K=2..:", d0)

# extra (secular) tangent direction: kernel of J.B=0 system minus Killing-symmetric tangent space
kv0 = jnp.asarray([-x0[1], x0[0], 0.0, 0.0, 0.0, 1.0])
yfull0 = jnp.concatenate([jnp.asarray(y0), jnp.zeros(S.npf)])
Ky, Kk = (np.asarray(a) for a in S.J_kill(yfull0, kv0))
Jj = np.asarray(Jf(jnp.asarray(y0)))
Zj, _, _, dj = kernel(Jj)
Zs = kernel(np.block([[Jj, np.zeros((Jj.shape[0], 6))], [Ky[:, :nyc], Kk]]))[0][:nyc]
m = S.jet_mask(5)[:nyc]
Qs, _ = np.linalg.qr(Zs[m])
Rm = Zj[m] - Qs @ (Qs.T @ Zj[m])
U, sv, Vt = np.linalg.svd(Rm, full_matrices=False)
print("complement singular values (K=5):", np.round(sv[:3], 6))
vextra = (Zj @ Vt[0]) * dj                      # physical tangent vector
low = S.degy[:nyc] <= 3
vextra = vextra / np.linalg.norm(vextra[low]) * np.linalg.norm(y0[low])

rng = np.random.default_rng(1)
starts = []
for amp in amps:
    starts.append((f"secular x {amp}", y0 + amp * vextra))
    pert = np.zeros(nyc)
    pert[low] = amp * rng.standard_normal(int(low.sum())) * np.abs(y0[low]).mean()
    starts.append((f"random 3-jet x {amp}", y0 + pert))

for tag, ys in starts:
    t0 = time.time()
    y, hist = lm(ys)
    dk = defects(y)
    print(f"\n{tag}: |F| {hist[0]:.2e} -> {hist[-1]:.2e} in {len(hist)-1} its ({time.time()-t0:.0f}s)")
    print("   Killing defect start:", " ".join(f"{d:.1e}" for d in defects(ys)))
    print("   Killing defect end  :", " ".join(f"{d:.1e}" for d in dk))
    if hist[-1] < 1e-10:
        print("   d_JB(K) at converged jet:", dims(y), "  (seed:", d0, ")")
        B, psi, c = S.unpack(jnp.concatenate([jnp.asarray(y), jnp.zeros(S.npf)]))
        print("   |B(x0)| = %.3f, |grad psi(x0)| ~ %.3f" % (
            float(np.sqrt(sum(float(B[i][0])**2 for i in range(3)))),
            float(np.linalg.norm(np.asarray(psi[1:4])) / rho)))
