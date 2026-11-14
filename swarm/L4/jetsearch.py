"""Nonlinear harmonic-jet search for {Laplace chi = 0, T(chi) = 0} far from symmetric seeds (brief step 3).

Unknown: harmonic jet of chi of degree N at 0 (C7's VQS parametrisation, gauge grad chi(0) = e_z).  Extra gauge
rows (rotation about z, dilation): chi_yz(0) = 0 and |grad F x grad G|^2 (0) = 1 (keeps the jet off the degenerate
branch dF^dG = 0 at the base point, where the first run (G(0) = 1 gauge) always ended).  Equations: Taylor coefficients of T to degree N-4 (+ the 2 gauge rows).
Levenberg-Marquardt from random starts.  Diagnostics of each converged jet: residual, sin of the angle between
grad F and grad G at 0 (junk branch dF^dG = 0), Killing defect on K-jets for K <= N-3 (truncation freedom sits in
the top 3 degrees, count3d.py), Jacobian nullity.
usage: jetsearch.py N nstarts gamma [seed0]"""
import sys, os, json, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'C7'))
import numpy as np
import jax, jax.numpy as jnp
from scipy.optimize import least_squares
from vqs_jets import VQS
jax.config.update("jax_enable_x64", True)

N = int(sys.argv[1]); NST = int(sys.argv[2]); GAMMA = float(sys.argv[3]); SEED0 = int(sys.argv[4]) if len(sys.argv) > 4 else 0
S = VQS(N); A = S.A
i_yz = A.index[(0, 1, 1)]


def resid(y):
    chi = S.chi(y)
    B, F, G, H = S.fgh(y)
    gF = jnp.array([c[0] for c in A.grad(F)]); gG = jnp.array([c[0] for c in A.grad(G)])
    return jnp.concatenate([S.residual(y), jnp.array([jnp.sum(jnp.cross(gF, gG) ** 2) - 1.0, chi[i_yz]])])


fun_j = jax.jit(resid); jac_j = jax.jit(jax.jacfwd(resid))


def angle(y):
    B, F, G, H = S.fgh(y)
    gF = np.array([float(c[0]) for c in A.grad(F)]); gG = np.array([float(c[0]) for c in A.grad(G)])
    return float(np.linalg.norm(np.cross(gF, gG)) / (np.linalg.norm(gF) * np.linalg.norm(gG) + 1e-300))


if __name__ == "__main__":
    xs = GAMMA ** S.free_deg
    print(f"N={N}: unknowns {S.ny}, equations {S.neq}+2; gamma={GAMMA}", flush=True)
    out = []
    Ks = list(range(4, N - 2))
    for i in range(NST):
        rng = np.random.default_rng(SEED0 + i)
        y0 = S.random_start(rng, GAMMA, 1.0)
        t0 = time.time()
        f = lambda y: np.asarray(fun_j(jnp.asarray(y))); J = lambda y: np.asarray(jac_j(jnp.asarray(y)))
        sol = least_squares(f, np.asarray(y0), jac=J, method="lm" if S.neq + 2 >= S.ny else "trf", x_scale=xs,
                            max_nfev=600, xtol=1e-15, ftol=1e-15, gtol=1e-15)
        y = jnp.asarray(sol.x)
        res = float(np.linalg.norm(sol.fun))
        kd = [S.killing_defect(y, K) for K in Ks]
        sv = np.linalg.svd(J(sol.x) * xs[None, :], compute_uv=False)
        nullity = int(np.sum(sv < 1e-9 * sv[0])) + max(0, S.ny - S.neq - 2)
        G0 = float(S.fgh(y)[2][0])
        rec = dict(start=SEED0 + i, G0=G0, res=res, nfev=int(sol.nfev), angle=angle(y), killing=dict(zip(Ks, kd)),
                   nullity=nullity, size=float(np.linalg.norm(sol.x / xs)), time=time.time() - t0, y=[float(v) for v in sol.x])
        out.append(rec)
        print(f"start {SEED0 + i}: res {res:.1e} ({sol.nfev} ev, {rec['time']:.0f}s) sin(gF,gG)={rec['angle']:.2f} G0={rec['G0']:.2f} "
              f"Killing defect by K: " + " ".join(f"{K}:{v:.0e}" for K, v in zip(Ks, kd)) +
              f" nullity {nullity} |y|={rec['size']:.1f}", flush=True)
    json.dump(out, open(os.path.join(os.path.dirname(__file__), f"jetsearch_N{N}_g{GAMMA}_s{SEED0}.json"), "w"))
