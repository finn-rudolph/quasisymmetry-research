"""Far-from-seed nonlinear search for non-symmetric LOCAL solutions of MHS + J.B = 0 (jets of degree N).

Same system as jb_search.py; starts = poloidal Solov'ev seed + LARGE random perturbation of its 3-jet.
grad psi(x0) is frozen (not an unknown) so that the search cannot fall into vacuum / grad p = 0 junk.
For each converged jet: Killing defect, and at x0 the isodynamic indicators
  iso = |(B x grad psi).grad B^2| / (|B||grad psi||grad B^2|),  par = |B.grad B^2| / (|B||grad B^2|).
A genuine counterexample to local rigidity: |F| ~ 1e-13, Killing defect O(1e-2..1), iso and par not small.

Run: swarm/sw run C2 swarm/C2/jb_far.py N amp nstarts seed
"""
import sys, time
import numpy as np
import jax, jax.numpy as jnp
from pjets import System
from prigidity import equilibrate

N = int(sys.argv[1]); amp = float(sys.argv[2]); nst = int(sys.argv[3]); rs = int(sys.argv[4])
x0, rho = (1.05, 0.31, 0.17), 0.35
S = System(N, rho); A = S.A; nyc = S.nyc; n = S.n
free = np.ones(nyc, bool); free[3 * n: 3 * n + 3] = False      # grad psi(x0) frozen
idx = np.where(free)[0]


def res(yc):
    y = jnp.concatenate([yc, jnp.zeros(S.npf)])
    B, psi, c = S.unpack(y)
    return jnp.concatenate([S.residual_mhs(y), A.dot(A.curl(B), B)[: S.ne]])


F = jax.jit(res); Jf = jax.jit(jax.jacfwd(res))


def lm(y, iters=250, lam=1e-2, tol=1e-13):
    y = np.asarray(y, float)
    f = np.asarray(F(jnp.asarray(y)))
    _, dc = equilibrate(np.asarray(Jf(jnp.asarray(y)))[:, idx])
    hist = [np.linalg.norm(f)]
    for it in range(iters):
        J = np.asarray(Jf(jnp.asarray(y)))[:, idx] * dc[None, :]
        JJt = J @ J.T
        sc = np.trace(JJt) / len(f)
        for _ in range(14):
            step = np.zeros(nyc)
            step[idx] = -dc * (J.T @ np.linalg.solve(JJt + lam * sc * np.eye(len(f)), f))
            fn = np.asarray(F(jnp.asarray(y + step)))
            if np.isfinite(fn).all() and np.linalg.norm(fn) < hist[-1]:
                y, f, lam = y + step, fn, max(lam / 4, 1e-14)
                break
            lam *= 6
        else:
            break
        hist.append(np.linalg.norm(f))
        if hist[-1] < tol:
            break
    return y, hist


def diag(yc):
    y = jnp.concatenate([jnp.asarray(yc), jnp.zeros(S.npf)])
    B, psi, c = S.unpack(y)
    b2 = A.dot(B, B)
    gb = np.array([float(a[0]) for a in A.grad(b2)])
    g = np.array([float(a[0]) for a in A.grad(psi)])
    B0 = np.array([float(B[i][0]) for i in range(3)])
    iso = abs(np.dot(np.cross(B0, g), gb)) / (np.linalg.norm(B0) * np.linalg.norm(g) * np.linalg.norm(gb))
    par = abs(np.dot(B0, gb)) / (np.linalg.norm(B0) * np.linalg.norm(gb))
    kd = [S.killing_defect(y, K)[0] for K in (3, N - 2)]
    return kd, iso, par, np.linalg.norm(B0), np.linalg.norm(g)


y0 = np.asarray(S.seed_axisym(x0, 1.3, 0.0, -0.45, 0.11, 0.0))[:nyc]
low = (S.degy[:nyc] <= 3) & free
rng = np.random.default_rng(rs)
print(f"N={N} amp={amp} seed diag (kd, iso, par, |B|, |grad psi|):", diag(y0))
for t in range(nst):
    pert = np.zeros(nyc)
    pert[low] = amp * rng.standard_normal(int(low.sum())) * np.abs(y0[low]).mean()
    ys = y0 + pert
    t0 = time.time()
    y, hist = lm(ys)
    kd, iso, par, b0, g0 = diag(y)
    kds = diag(ys)[0]
    print(f"start {t}: |F| {hist[0]:.1e} -> {hist[-1]:.1e} ({len(hist)-1} its, {time.time()-t0:.0f}s) | "
          f"Killing defect {kds[0]:.1e} -> {kd[0]:.1e} (K=3), {kd[1]:.1e} (K={N-2}) | iso {iso:.2e} par {par:.2e} "
          f"|B| {b0:.2f} |gp| {g0:.2f}", flush=True)
