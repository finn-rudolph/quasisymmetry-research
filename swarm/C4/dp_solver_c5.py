"""Doubly periodic quasisymmetric-equilibrium system (C5, formulation in NOTES.md).

Map x(r, s, c): 2pi-periodic in the symmetry angle s and the second angle c, flux label r with unit Jacobian.
Field B = omega(r) * bh,  bh = x_c + tau(r) x_s,  symmetry field u ~ x_s.   Conditions (QS + MHS):
  (1) det[x_r, x_s, x_c] = 1
  (2) |bh|^2 = beta(r, c)                (no s-dependence)
  (3) x_s . bh = chat(r)                 (constant on the surface)
  (4) W := x_r . bh = W(r, c),  d_c W = d_r beta + lam(r) beta + const(r),   lam = omega'/omega
Finite Fourier content in (s, c) (mode list), Taylor series in r of degree n about r = 0.
(2),(3) are imposed to order n, (1),(4) to order n-1.
"""
import numpy as np, jax, jax.numpy as jnp
jax.config.update("jax_enable_x64", True)


def smul(a, b, nmax):
    """Truncated Cauchy product of Taylor series stored along axis 0 (orders 0..nmax)."""
    out = []
    for i in range(nmax + 1):
        acc = 0.0
        for k in range(i + 1):
            if k < a.shape[0] and i - k < b.shape[0]:
                acc = acc + a[k] * b[i - k]
        out.append(acc)
    return jnp.stack(out)


class DP:
    def __init__(self, modes, n, N=None, comp_modes=None):
        """modes: list of (j, k) != (0, 0), one of each +- pair. comp_modes: optional per-component lists."""
        self.n = n
        cm = comp_modes if comp_modes is not None else [modes, modes, modes]
        self.cm = [list(m) for m in cm]
        allm = sorted(set(sum(self.cm, [])))
        jm = max([abs(j) for j, k in allm] + [1]); km = max([abs(k) for j, k in allm] + [1])
        self.Ns = N or 6 * jm + 2; self.Nc = N or 6 * km + 2
        s = 2 * np.pi * np.arange(self.Ns) / self.Ns; c = 2 * np.pi * np.arange(self.Nc) / self.Nc
        S, C = np.meshgrid(s, c, indexing="ij")
        self.S, self.C = S, C
        # basis per component: [1, cos, sin ...]
        self.Phi, self.Phis, self.Phic, self.nb = [], [], [], []
        for m in self.cm:
            f, fs, fc = [np.ones_like(S)], [np.zeros_like(S)], [np.zeros_like(S)]
            for j, k in m:
                a = j * S + k * C
                f += [np.cos(a), np.sin(a)]; fs += [-j * np.sin(a), j * np.cos(a)]; fc += [-k * np.sin(a), k * np.cos(a)]
            self.Phi.append(jnp.asarray(np.stack(f))); self.Phis.append(jnp.asarray(np.stack(fs)))
            self.Phic.append(jnp.asarray(np.stack(fc))); self.nb.append(len(f))
        self.ncoef = (n + 1) * sum(self.nb)
        self.nth = self.ncoef + (n + 1) + n          # + tau (n+1) + lam (n)
        self.kc = jnp.asarray(np.fft.rfftfreq(self.Nc, 1.0 / self.Nc))
        self.res = jax.jit(self._res); self.jac = jax.jit(jax.jacfwd(self._res))

    def unpack(self, th):
        n = self.n; co = []; o = 0
        for nb in self.nb:
            co.append(th[o:o + (n + 1) * nb].reshape(n + 1, nb)); o += (n + 1) * nb
        return co, th[o:o + n + 1], th[o + n + 1:o + 2 * n + 1]

    def pack(self, co, tau, lam):
        return jnp.concatenate([jnp.ravel(c) for c in co] + [jnp.asarray(tau), jnp.asarray(lam)])

    def fields(self, th):
        n = self.n; co, tau, lam = self.unpack(th)
        X = jnp.stack([jnp.einsum("ib,bsc->isc", co[a], self.Phi[a]) for a in range(3)], axis=1)   # [n+1,3,Ns,Nc]
        Xs = jnp.stack([jnp.einsum("ib,bsc->isc", co[a], self.Phis[a]) for a in range(3)], axis=1)
        Xc = jnp.stack([jnp.einsum("ib,bsc->isc", co[a], self.Phic[a]) for a in range(3)], axis=1)
        Xr = jnp.stack([(i + 1) * X[i + 1] for i in range(n)]) if n > 0 else None
        tb = tau[:, None, None, None]
        bh = Xc + smul(tb, Xs, n)
        return X, Xs, Xc, Xr, bh, tau, lam

    def quantities(self, th):
        n = self.n; X, Xs, Xc, Xr, bh, tau, lam = self.fields(th)
        dot = lambda a, b, m: sum(smul(a[:, i], b[:, i], m) for i in range(3))
        beta = dot(bh, bh, n); c3 = dot(Xs, bh, n)
        cr = lambda a, b, m: jnp.stack([smul(a[:, 1], b[:, 2], m) - smul(a[:, 2], b[:, 1], m),
                                        smul(a[:, 2], b[:, 0], m) - smul(a[:, 0], b[:, 2], m),
                                        smul(a[:, 0], b[:, 1], m) - smul(a[:, 1], b[:, 0], m)], axis=1)
        det = dot(Xr, cr(Xs, Xc, n - 1), n - 1); W = dot(Xr, bh, n - 1)
        return dict(X=X, Xs=Xs, Xc=Xc, bh=bh, beta=beta, c3=c3, det=det, W=W, tau=tau, lam=lam)

    def _res(self, th):
        n = self.n; q = self.quantities(th)
        beta, c3, det, W, lam = q["beta"], q["c3"], q["det"], q["W"], q["lam"]
        R1 = det - jnp.concatenate([jnp.ones((1,) + det.shape[1:]), jnp.zeros((n - 1,) + det.shape[1:])])
        R2 = beta - jnp.mean(beta, axis=1, keepdims=True)
        R3 = c3 - jnp.mean(c3, axis=(1, 2), keepdims=True)
        R4a = W - jnp.mean(W, axis=1, keepdims=True)
        Wb = jnp.mean(W, axis=1); bb = jnp.mean(beta, axis=1)                       # [n, Nc], [n+1, Nc]
        dWb = jnp.fft.irfft(1j * self.kc * jnp.fft.rfft(Wb, axis=1), n=self.Nc, axis=1)
        rhs = jnp.stack([(i + 1) * bb[i + 1] for i in range(n)]) + smul(lam[:, None], bb, n - 1)
        R4b = dWb - rhs; R4b = R4b - jnp.mean(R4b, axis=1, keepdims=True)
        sc = 1.0 / np.sqrt(self.Ns * self.Nc)
        return jnp.concatenate([jnp.ravel(R1) * sc, jnp.ravel(R2) * sc, jnp.ravel(R3) * sc, jnp.ravel(R4a) * sc,
                                jnp.ravel(R4b) / np.sqrt(self.Nc)])

    def killing_defect(self, th):
        """Relative lstsq defect of x_s = alpha + beta x X on the r = 0 surface (0 iff u is Killing there)."""
        q = self.quantities(th); X = np.asarray(q["X"][0]).reshape(3, -1).T; U = np.asarray(q["Xs"][0]).reshape(3, -1).T
        rows = []
        for p in X:
            x, y, z = p
            rows.append(np.array([[1, 0, 0, 0, z, -y], [0, 1, 0, -z, 0, x], [0, 0, 1, y, -x, 0.0]]))
        A = np.concatenate(rows); b = U.ravel()
        sol, *_ = np.linalg.lstsq(A, b, rcond=None)
        return float(np.linalg.norm(A @ sol - b) / (np.linalg.norm(b) + 1e-300))

    def info(self, th):
        q = self.quantities(th); bb = np.asarray(jnp.mean(q["beta"][0], axis=0))
        return dict(Bvar=float((bb.max() - bb.min()) / (abs(bb.mean()) + 1e-300)), chat=float(jnp.mean(q["c3"][0])),
                    tau=float(q["tau"][0]), kill=self.killing_defect(th))


def lm_solve(dp, th0, maxit=200, tol=1e-13, verbose=False):
    """Plain Levenberg-Marquardt with SVD-free normal equations; returns (theta, |res|)."""
    th = jnp.asarray(th0); mu = 1e-2; r = dp.res(th); f = float(jnp.linalg.norm(r))
    for it in range(maxit):
        J = dp.jac(th); g = J.T @ r; H = J.T @ J
        ok = False
        for _ in range(12):
            d = jnp.linalg.solve(H + mu * jnp.diag(jnp.diag(H) + 1e-12), -g)
            r2 = dp.res(th + d); f2 = float(jnp.linalg.norm(r2))
            if np.isfinite(f2) and f2 < f:
                th, r, ok = th + d, r2, True; mu = max(mu / 5, 1e-14)
                done = (f - f2) < 1e-3 * tol and f2 < 10 * tol
                f = f2; break
            mu *= 8
        if verbose and it % 10 == 0: print(it, f, mu)
        if not ok or f < tol: break
    return th, f
