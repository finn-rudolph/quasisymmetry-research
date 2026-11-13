"""Nonlinear jet search on the STRONG quasisymmetry system without force balance (Burby et al.):

    div B = 0, div u = 0, [u,B] = 0, S_u B = 0        (Taylor jets of degree N at x0 = 0, imposed to degree N-1)

from random non-symmetric starts, with normalisation B(0) = e_z, u(0) = (u1, 0, u3).  Every converged jet is
classified:  sigma = |S_u(0)| (0 iff u Killing at 0),  Killing defect of B (0 iff B invariant under a Euclidean
Killing field, K-jets),  kappa = |b.grad b|(0),  Omega = b.curl b (0),  bgB = b.grad|B|(0),  C1 = |grad(u.B) x grad psi|.
Question (conjecture T): is every solution with Omega != 0 (twisted) and kappa != 0 (curved) Killing?

Run: swarm/sw run C4 swarm/C4/burby_search.py N nstarts seed [amp]
"""
import sys, time
import numpy as np
import jax
import jax.numpy as jnp
from pjets import PAlg
from lin_strongqs import residual_nl

jax.config.update("jax_enable_x64", True)


class Burby:
    def __init__(self, N, rho=1.0):
        self.A = A = PAlg(N, rho)
        self.N, self.n = N, A.n
        self.ne = A.nd[N - 1]
        self.res = jax.jit(self._res)
        self.jac = jax.jit(jax.jacfwd(self._res))
        self.kres = jax.jit(jax.jacfwd(self._kill, argnums=1))

    def split(self, y):
        n = self.n
        return [y[i * n:(i + 1) * n] for i in range(3)], [y[(3 + i) * n:(4 + i) * n] for i in range(3)]

    def _res(self, y, norm):
        B, u = self.split(y)
        r = residual_nl(self.A, B, u, self.ne)
        nrm = jnp.array([B[0][0], B[1][0], B[2][0] - 1.0, u[0][0] - norm[0], u[1][0], u[2][0] - norm[1]])
        return jnp.concatenate([r, nrm])

    def _kill(self, y, kv):
        """[k, B] for k = a + w x r (jets to degree N-1)."""
        A = self.A
        B, u = self.split(y)
        a, w = kv[:3], kv[3:]
        r = [A.var(ax, 0.0) for ax in range(3)]
        wr = [w[1] * r[2] - w[2] * r[1], w[2] * r[0] - w[0] * r[2], w[0] * r[1] - w[1] * r[0]]
        k = [A.const(a[i]) + wr[i] for i in range(3)]
        kgB = [sum(A.mul(k[j], A.d(B[i], j)) for j in range(3)) for i in range(3)]
        wxB = [w[1] * B[2] - w[2] * B[1], w[2] * B[0] - w[0] * B[2], w[0] * B[1] - w[1] * B[0]]
        return jnp.concatenate([(kgB[i] - wxB[i]) for i in range(3)])

    def killing_defect_B(self, y, K):
        A = self.A
        M = np.asarray(self.kres(y, jnp.zeros(6)))
        rows = np.concatenate([np.arange(A.nd[K - 1]) + i * self.n for i in range(3)])
        s = np.linalg.svd(M[rows], compute_uv=False)
        return s[-1] / s[0]

    def diagnostics(self, y):
        A = self.A
        B, u = self.split(y)
        i1 = [A.index[(1, 0, 0)], A.index[(0, 1, 0)], A.index[(0, 0, 1)]]
        rho = A.rho
        gu = np.array([[float(u[j][i1[i]]) / rho for j in range(3)] for i in range(3)])     # gu[i,j] = d_i u_j
        gB = np.array([[float(B[j][i1[i]]) / rho for j in range(3)] for i in range(3)])
        S = 0.5 * (gu + gu.T)
        B0 = np.array([float(B[j][0]) for j in range(3)])
        u0 = np.array([float(u[j][0]) for j in range(3)])
        Bn = np.linalg.norm(B0)
        b = B0 / Bn
        gradBn = gB @ B0 / Bn                      # grad |B|
        bgB = b @ gradBn
        # b = B/|B|: d_i b_j = d_i B_j/|B| - B_j d_i|B|/|B|^2
        gb = gB / Bn - np.outer(gradBn, B0) / Bn**2
        kappa = b @ gb
        curlb = np.array([gb[1, 2] - gb[2, 1], gb[2, 0] - gb[0, 2], gb[0, 1] - gb[1, 0]])
        Om = b @ curlb
        gpsi = np.cross(B0, u0)
        gC = gu @ B0 + gB @ u0
        # degree-2 strain: jets of S to degree K
        return dict(sigma=float(np.linalg.norm(S)), kappa=float(np.linalg.norm(kappa)), Omega=float(Om),
                    bgB=float(bgB), C=float(u0 @ B0), gCxgpsi=float(np.linalg.norm(np.cross(gC, gpsi))),
                    ugB=float(u0 @ gradBn))

    def strain_jet(self, y, K):
        """max |S_u| over jets of degree <= K-1 (0 iff u is Killing to order K)."""
        A = self.A
        B, u = self.split(y)
        m = 0.0
        nk = A.nd[K - 1]
        for i in range(3):
            for j in range(i, 3):
                sij = 0.5 * (A.d(u[i], j) + A.d(u[j], i))
                m = max(m, float(jnp.max(jnp.abs(sij[:nk]))))
        return m


def lm(sys_, y0, norm, maxit=400, tol=1e-13, verbose=False):
    y = jnp.asarray(y0); mu = 1e-2
    r = sys_.res(y, norm); f = float(jnp.linalg.norm(r))
    for it in range(maxit):
        J = np.asarray(sys_.jac(y, norm)); rn = np.asarray(r)
        g = J.T @ rn; H = J.T @ J; ok = False
        dH = np.diag(H) + 1e-12
        for _ in range(12):
            try:
                d = np.linalg.solve(H + mu * np.diag(dH), -g)
            except np.linalg.LinAlgError:
                mu *= 8; continue
            y2 = y + jnp.asarray(d); r2 = sys_.res(y2, norm); f2 = float(jnp.linalg.norm(r2))
            if np.isfinite(f2) and f2 < f:
                y, r, f, ok = y2, r2, f2, True; mu = max(mu / 5, 1e-14); break
            mu *= 8
        if verbose and it % 20 == 0:
            print("   it", it, "res", f, "mu", mu, flush=True)
        if not ok or f < tol:
            break
    return y, f


if __name__ == "__main__":
    N = int(sys.argv[1]); nst = int(sys.argv[2]); seed = int(sys.argv[3])
    amp = float(sys.argv[4]) if len(sys.argv) > 4 else 0.6
    S = Burby(N, 0.5)
    rng = np.random.default_rng(seed)
    A = S.A
    t0 = time.time()
    print(f"N={N} unknowns {6*S.n} equations {8*S.ne+6} amp {amp}", flush=True)
    for ist in range(nst):
        y0 = np.zeros(6 * S.n)
        lowmask = np.concatenate([A.deg] * 6) <= 3
        y0[lowmask] = rng.normal(size=int(lowmask.sum())) * amp * (0.5 ** np.concatenate([A.deg] * 6)[lowmask])
        norm = jnp.asarray([0.3 + rng.random(), 0.3 + rng.random()]) * jnp.asarray(rng.choice([-1, 1], 2))
        y, f = lm(S, y0, norm)
        line = f"start {ist}: res {f:.1e}"
        if f < 1e-10:
            d = S.diagnostics(y)
            line += (f" | sigma={d['sigma']:.2e} S3jet={S.strain_jet(y, 3):.1e} killB(K={N-3})={S.killing_defect_B(y, N-3):.1e}"
                     f" kappa={d['kappa']:.2e} Omega={d['Omega']:.2e} b.gradB={d['bgB']:.2e} u.gradB={d['ugB']:.1e}"
                     f" C={d['C']:.2f} |gCxgpsi|={d['gCxgpsi']:.1e}")
            np.save(f"/home/d92/Code/mhd/swarm/C4/burby_sol_N{N}_s{seed}_{ist}.npy", np.asarray(y))
        print(line, f"t={time.time()-t0:.0f}s", flush=True)
