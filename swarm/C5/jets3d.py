"""3D quasisymmetric-equilibrium jets with finite Fourier content in the symmetry angle (class I).
x(r, s, t) = sum_{|k|<=K} c_k(r, t) e^{iks}:  u ~ x_s (closed orbits, u-time s), B ~ x_t, flux label r, det = 1.
  (1) det[x_r, x_s, x_t] = 1     (2) E = |x_t|^2 = E(r,t)     (3) F = x_s.x_t = chat(r)
  (4) W = x_r.x_t = W(r,t),  W_t = E_r + lam(r) E + pi(r)
c_k are Taylor jets of total degree n in (r, t); equations imposed on all monomials of degree <= n-1 (n-2 for
the last one). Options: fix |c_k(0,0)| for k = 1..K to given values (excludes Killing solutions when K >= 2).
usage: jets3d.py K n nstarts [seed] [fix: 0|1] [n2 for promotion]
"""
import sys, time, numpy as np, jax, jax.numpy as jnp
jax.config.update("jax_enable_x64", True)


class J3:
    def __init__(self, K, n, fix=True):
        self.K, self.n, self.fix = K, n, fix
        Ns = 6 * K + 2; self.Ns = Ns; s = 2 * np.pi * np.arange(Ns) / Ns
        f, fs = [np.ones(Ns)], [np.zeros(Ns)]
        for k in range(1, K + 1):
            f += [np.cos(k * s), np.sin(k * s)]; fs += [-k * np.sin(k * s), k * np.cos(k * s)]
        self.Phi, self.Phis = jnp.asarray(np.stack(f)), jnp.asarray(np.stack(fs)); self.nb = 2 * K + 1
        mon = [(a, b) for a in range(n + 1) for b in range(n + 1 - a)]; self.mon = mon; Nm = len(mon)
        self.ia = np.array([a for a, b in mon]); self.ib = np.array([b for a, b in mon])
        self.ncoef = 3 * self.nb * Nm; self.nlam = max(n - 2, 0); self.nth = self.ncoef + self.nlam
        n1 = n + 1
        # product tensor on flattened (a,b) grid of size n1*n1
        M = np.zeros((n1 * n1, n1 * n1, n1 * n1))
        for a1 in range(n1):
            for b1 in range(n1):
                for a2 in range(n1 - a1):
                    for b2 in range(n1 - b1):
                        M[(a1 + a2) * n1 + b1 + b2, a1 * n1 + b1, a2 * n1 + b2] = 1.0
        self.M = jnp.asarray(M)
        A, B = np.meshgrid(np.arange(n1), np.arange(n1), indexing="ij"); self.deg = A + B; self.Bidx = B
        self.amp = jnp.ones(K)
        self.res = jax.jit(self._res); self.jac = jax.jit(jax.jacfwd(self._res))

    def mul(self, P, Q):
        n1 = self.n + 1
        return jnp.einsum("cab,...a,...b->...c", self.M, P.reshape(P.shape[:-2] + (n1 * n1,)),
                          Q.reshape(Q.shape[:-2] + (n1 * n1,))).reshape(P.shape[:-2] + (n1, n1))

    def fields(self, th):
        n, n1 = self.n, self.n + 1
        co = jnp.zeros((3, self.nb, n1, n1)).at[:, :, self.ia, self.ib].set(th[:self.ncoef].reshape(3, self.nb, -1))
        X = jnp.einsum("cbxy,bj->jcxy", co, self.Phi); Xs = jnp.einsum("cbxy,bj->jcxy", co, self.Phis)
        ar = jnp.arange(1, n1)
        Xr = jnp.concatenate([X[:, :, 1:, :] * ar[None, None, :, None], jnp.zeros_like(X[:, :, :1, :])], axis=2)
        Xt = jnp.concatenate([X[:, :, :, 1:] * ar[None, None, None, :], jnp.zeros_like(X[:, :, :, :1])], axis=3)
        return co, X, Xs, Xr, Xt

    def dot(self, P, Q):
        return sum(self.mul(P[:, i], Q[:, i]) for i in range(3))

    def cross(self, P, Q):
        return jnp.stack([self.mul(P[:, 1], Q[:, 2]) - self.mul(P[:, 2], Q[:, 1]),
                          self.mul(P[:, 2], Q[:, 0]) - self.mul(P[:, 0], Q[:, 2]),
                          self.mul(P[:, 0], Q[:, 1]) - self.mul(P[:, 1], Q[:, 0])], axis=1)

    def _res(self, th):
        n, n1 = self.n, self.n + 1; co, X, Xs, Xr, Xt = self.fields(th)
        lam = jnp.zeros(n1).at[:self.nlam].set(th[self.ncoef:])
        det = self.dot(Xr, self.cross(Xs, Xt)); E = self.dot(Xt, Xt); F = self.dot(Xs, Xt); W = self.dot(Xr, Xt)
        m1 = jnp.asarray(self.deg <= n - 1, dtype=jnp.float64)
        one = jnp.zeros((n1, n1)).at[0, 0].set(1.0)
        Eb, Fb, Wb = jnp.mean(E, axis=0), jnp.mean(F, axis=0), jnp.mean(W, axis=0)
        sc = 1.0 / np.sqrt(self.Ns)
        parts = [(det - one) * m1 * sc, (E - Eb) * m1 * sc, (F - Fb) * m1 * sc, (W - Wb) * m1 * sc,
                 Fb * m1 * jnp.asarray(self.Bidx >= 1, dtype=jnp.float64)]
        ar = jnp.arange(1, n1)
        Wt = jnp.concatenate([Wb[:, 1:] * ar[None, :], jnp.zeros((n1, 1))], axis=1)
        Er = jnp.concatenate([Eb[1:, :] * ar[:, None], jnp.zeros((1, n1))], axis=0)
        lamE = self.mul(jnp.zeros((n1, n1)).at[:, 0].set(lam), Eb)
        G = (Wt - Er - lamE) * jnp.asarray((self.deg <= n - 2) & (self.Bidx >= 1), dtype=jnp.float64)
        parts.append(G)
        r = jnp.concatenate([jnp.ravel(p) for p in parts])
        if self.fix:
            c0 = co[:, :, 0, 0]
            nrm = [jnp.sum(c0[:, 2 * k - 1] ** 2 + c0[:, 2 * k] ** 2) - self.amp[k - 1] ** 2 for k in range(1, self.K + 1)]
            r = jnp.concatenate([r, jnp.stack(nrm)])
        return r

    def diag(self, th):
        """Killing defects (r = 0 surface; all r with r-dependent Killing field), |B| variation, mode amplitudes."""
        n, n1 = self.n, self.n + 1; co, X, Xs, Xr, Xt = [np.asarray(v) for v in self.fields(jnp.asarray(th))]
        E = np.asarray(jnp.mean(self.dot(jnp.asarray(Xt), jnp.asarray(Xt)), axis=0))
        def defect(amax):
            cols = []
            for a0 in range(amax + 1):
                for q in range(6):
                    e = np.zeros(3); e[q % 3] = 1.0
                    if q < 3:
                        V = np.zeros_like(X); V[:, q, 0, 0] = 1.0
                    else:
                        V = np.cross(e[None, :, None, None], X, axisa=1, axisb=1, axisc=1)
                    Vs = np.zeros_like(V); Vs[:, :, a0:, :] = V[:, :, :n1 - a0, :]      # multiply by r^a0
                    cols.append((Vs * (self.deg <= (n if amax else n))[None, None]).ravel())
            A = np.stack(cols, axis=1); msk = np.broadcast_to((self.deg <= n) & ((self.ia.max() >= 0)), Xs.shape)
            if amax == 0:
                sel = np.zeros_like(Xs, bool); sel[:, :, 0, :] = True
                A = A[sel.ravel()]; b = Xs[sel]
            else:
                b = Xs.ravel()
            sol, *_ = np.linalg.lstsq(A, b, rcond=None)
            return float(np.linalg.norm(A @ sol - b) / (np.linalg.norm(b) + 1e-300))
        amps = [float(np.sqrt(np.sum(co[:, 2 * k - 1, 0, 0] ** 2 + co[:, 2 * k, 0, 0] ** 2))) for k in range(1, self.K + 1)]
        return dict(kill0=defect(0), killr=defect(n), Evar_t=float(np.linalg.norm(E[0, 1:]) / (abs(E[0, 0]) + 1e-300)),
                    E0=float(E[0, 0]), amps=amps)


def lm(S, th0, maxit=300, tol=1e-13, stall=40):
    th = np.array(th0); mu = 1e-2; r = np.asarray(S.res(jnp.asarray(th))); f = np.linalg.norm(r); hist = [f]
    for it in range(maxit):
        Jm = np.asarray(S.jac(jnp.asarray(th))); g = Jm.T @ r; H = Jm.T @ Jm; ok = False
        for _ in range(10):
            try: d = np.linalg.solve(H + mu * np.diag(np.diag(H) + 1e-12), -g)
            except np.linalg.LinAlgError: mu *= 8; continue
            r2 = np.asarray(S.res(jnp.asarray(th + d))); f2 = np.linalg.norm(r2)
            if np.isfinite(f2) and f2 < f:
                th, r, f, ok = th + d, r2, f2, True; mu = max(mu / 5, 1e-14); break
            mu *= 8
        hist.append(f)
        if not ok or f < tol: break
        if it >= stall and hist[-stall] / f < 1.5 and f > 1e-6: break
    return th, f


if __name__ == "__main__":
    K, n, nst = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0; fix = (sys.argv[5] != "0") if len(sys.argv) > 5 else True
    S = J3(K, n, fix); rng = np.random.default_rng(seed)
    print(f"K={K} n={n}: unknowns {S.nth}, residuals {S.res(jnp.ones(S.nth) * 0.1).size}, fix={fix}", flush=True)
    t0 = time.time(); fs = []; nk = 0
    for i in range(nst):
        S.amp = jnp.asarray(np.concatenate([rng.uniform(0.3, 2.0, size=K - 1), [1.0]]))
        th, f = lm(S, rng.normal(size=S.nth) * 0.5); fs.append(f)
        if f < 1e-9:
            d = S.diag(th); Jm = np.asarray(S.jac(jnp.asarray(th))); sv = np.linalg.svd(Jm, compute_uv=False)
            tag = "NONKILLING" if d["killr"] > 1e-6 else ""
            nk += d["killr"] > 1e-6
            print(f"start {i}: res={f:.1e} kill0={d['kill0']:.1e} killr={d['killr']:.1e} Evar_t={d['Evar_t']:.2e} "
                  f"amps={np.round(d['amps'], 3)} nullity={int(np.sum(sv < 1e-8 * sv[0]))} {tag} t={time.time()-t0:.0f}s", flush=True)
            if d["killr"] > 1e-6: np.save(f"swarm/C5/j3_sol_K{K}_n{n}_s{seed}_{i}.npy", th)
    fs = np.array(fs)
    print(f"done: {np.sum(fs < 1e-9)}/{nst} converged, non-Killing {nk}; residual quantiles "
          f"{np.array2string(np.quantile(fs, [0, .25, .5, .75, 1]), precision=2)} t={time.time()-t0:.0f}s", flush=True)
