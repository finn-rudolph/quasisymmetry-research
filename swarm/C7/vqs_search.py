"""Nonlinear jet search for non-symmetric vacuum fields with weak quasisymmetry (see vqs_jets.py).
Levenberg-Marquardt on the Taylor coefficients of T3 = det(grad F, grad G, grad H) up to degree N-4, unknown = harmonic
jet of chi of degree N (gauge grad chi(0) = e_z), from random non-symmetric starts.
For each converged jet: residual, Killing defect on the K-jets (0 = Euclidean symmetry), rank defect (junk branch
grad F x grad G = 0), |G|/|F| (resonant branch).

Run: SW_MEM_GB=5 swarm/sw run C7 swarm/C7/vqs_search.py N nstarts gamma amp [seed0]
"""
import sys
import json
import time
import numpy as np
import jax.numpy as jnp
from scipy.optimize import least_squares
from vqs_jets import VQS

N = int(sys.argv[1]) if len(sys.argv) > 1 else 13
NST = int(sys.argv[2]) if len(sys.argv) > 2 else 8
GAMMA = float(sys.argv[3]) if len(sys.argv) > 3 else 0.5
AMP = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
SEED0 = int(sys.argv[5]) if len(sys.argv) > 5 else 0

if __name__ == "__main__":
    S = VQS(N)
    print(f"N={N}: unknowns {S.ny}, equations {S.neq}; gamma={GAMMA}, amp={AMP}", flush=True)
    xs = GAMMA ** S.free_deg
    fun = lambda y: np.asarray(S.F(jnp.asarray(y)))
    jac = lambda y: np.asarray(S.J(jnp.asarray(y)))
    out = []
    for i in range(NST):
        rng = np.random.default_rng(SEED0 + i)
        y0 = np.asarray(S.random_start(rng, GAMMA, AMP))
        t0 = time.time()
        r0 = np.linalg.norm(fun(y0))
        kd0 = S.killing_defect(jnp.asarray(y0), N - 4)
        sol = least_squares(fun, y0, jac=jac, method="lm" if S.neq >= S.ny else "trf", x_scale=xs, max_nfev=400,
                            xtol=1e-15, ftol=1e-15, gtol=1e-15)
        y = jnp.asarray(sol.x)
        res = float(np.linalg.norm(sol.fun))
        kd = [S.killing_defect(y, K) for K in (4, 6, N - 4)]
        rd = S.rank_defect(y, N - 3)
        sv = np.linalg.svd(jac(sol.x) * xs[None, :], compute_uv=False)
        nullity = int(np.sum(sv < 1e-9 * sv[0])) + max(0, S.ny - S.neq)
        rec = dict(start=SEED0 + i, res0=r0, kd0=kd0, res=res, nfev=int(sol.nfev), killing=kd, rank_defect=rd[0], GoverF=rd[1],
                   nullity=nullity, size=float(np.linalg.norm(sol.x / xs)), time=time.time() - t0)
        out.append(rec)
        print(f"start {SEED0 + i}: |T3| {r0:.1e} -> {res:.2e} ({sol.nfev} ev, {rec['time']:.0f}s)  Killing defect "
              f"{kd0:.2f} -> K=4:{kd[0]:.1e} K=6:{kd[1]:.1e} K={N - 4}:{kd[2]:.1e}  |dFxdG|={rd[0]:.1e} |G|/|F|={rd[1]:.1e} "
              f"nullity={nullity} |y|={rec['size']:.2f}", flush=True)
    json.dump(out, open(f"swarm/C7/vqs_search_N{N}_g{GAMMA}_a{AMP}_s{SEED0}.json", "w"), indent=1)
