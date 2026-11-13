"""One-surface quasisymmetry system in adapted parameters (C5 NOTES, 'QS surface' system):
   surface x(s, t), u = x_s (symmetry direction), B ~ x_t,   E := |x_t|^2 = E(t),   F := x_s . x_t = const.
Necessary on every flux surface of a QS equilibrium (any r-extension, any tau).
Class I : x trigonometric polynomial of degree K in s (u-time), coefficients functions of t.
Class II: x trigonometric polynomial of degree K in t (B-time), coefficients functions of s.
Coefficient functions are Taylor jets of degree n in the other variable v; equations imposed to order n-1.
usage: surf_jets.py class K n nstarts [seed] [fixnorm]
"""
import sys, time, numpy as np, jax, jax.numpy as jnp
jax.config.update("jax_enable_x64", True)


class Surf:
    def __init__(self, cls, K, n, fixnorm=True):
        self.cls, self.K, self.n, self.fixnorm = cls, K, n, fixnorm
        self.nth = 3 * (n + 1) + 6 * K * (n + 1) + 1
        self.res = jax.jit(self._res); self.jac = jax.jit(jax.jacfwd(self._res))

    def coef(self, th):
        """C[k+K, i, comp] complex, k = -K..K, Taylor order i = 0..n."""
        K, n = self.K, self.n
        c0 = th[:3 * (n + 1)].reshape(n + 1, 3)
        cc = th[3 * (n + 1):3 * (n + 1) + 6 * K * (n + 1)].reshape(K, n + 1, 3, 2)
        ck = cc[..., 0] + 1j * cc[..., 1]
        return jnp.concatenate([jnp.conj(ck[::-1]), c0[None].astype(jnp.complex128), ck], axis=0), th[-1]

    def series_dot(self, A, B, m):
        """sum over Taylor orders (Cauchy, truncated to m terms) and components: A[i,3], B[i,3] -> [m]."""
        out = []
        for i in range(m):
            acc = 0.0
            for a in range(i + 1):
                if a < A.shape[0] and i - a < B.shape[0]: acc = acc + jnp.sum(A[a] * B[i - a])
            out.append(acc)
        return jnp.stack(out)

    def modes(self, th):
        """Fourier modes m = 0..2K of E and F as Taylor series in v (orders 0..n-1)."""
        K, n = self.K, self.n; C, chat = self.coef(th)
        D = jnp.stack([(i + 1) * C[:, i + 1] for i in range(n)], axis=1)        # d/dv, orders 0..n-1
        ks = np.arange(-K, K + 1)
        if self.cls == 1:   # x_s = sum ik C_k e^{iks}, x_t = sum D_k e^{iks}
            Xw = [1j * k * C[k + K] for k in ks]; Xv = [D[k + K] for k in ks]
            Bf = Xv
        else:               # x_t = sum ik C_k e^{ikt}, x_s = sum D_k e^{ikt}
            Xw = [1j * k * C[k + K] for k in ks]; Xv = [D[k + K] for k in ks]
            Bf = Xw
        E, F = [], []
        for m in range(0, 2 * K + 1):
            e = 0.0; f = 0.0
            for k in ks:
                l = m - k
                if -K <= l <= K:
                    e = e + self.series_dot(Bf[k + K], Bf[l + K], n if self.cls == 2 else n)[:n]
                    f = f + self.series_dot(Xw[k + K], Xv[l + K], n)
            E.append(e); F.append(f)
        return jnp.stack(E), jnp.stack(F), C, chat

    def _res(self, th):
        K, n = self.K, self.n; E, F, C, chat = self.modes(th)
        e0 = jnp.zeros(n).at[0].set(1.0)
        if self.cls == 1:
            parts = [E[1:].ravel(), F[1:].ravel(), F[0] - chat * e0]
        else:   # E_m independent of s: Taylor orders >= 1 vanish (orders 1..n-1 of the truncated product)
            parts = [E[:, 1:].ravel(), F[1:].ravel(), F[0] - chat * e0]
        r = jnp.concatenate([jnp.ravel(p) for p in parts])
        r = jnp.concatenate([jnp.real(r), jnp.imag(r)])
        if self.fixnorm:    # both top modes present at v = 0 (excludes single-frequency solutions), scale fixed
            nrm = [jnp.sum(jnp.abs(C[k + K, 0]) ** 2) - 1.0 for k in range(1, K + 1)]
            r = jnp.concatenate([r, jnp.stack(nrm)])
        # exclude the trivial solutions with zero v-derivative (curve instead of surface)
        r = jnp.concatenate([r, jnp.stack([jnp.sum(jnp.abs(C[:, 1]) ** 2) - 1.0])])
        return r

    def killing(self, th):
        """Relative lstsq defect of x_s = alpha + beta x X as an identity in Fourier modes and Taylor orders."""
        K, n = self.K, self.n; C, _ = self.coef(th); C = np.asarray(C)
        ks = np.arange(-K, K + 1)
        if self.cls == 1:
            U = np.stack([1j * k * C[k + K] for k in ks]); X = C                 # all orders 0..n
        else:
            U = np.stack([(np.arange(1, n + 1)[:, None]) * C[k + K, 1:] for k in ks]); X = C[:, :n]
        A = np.zeros(U.shape + (6,), complex)
        for a in range(3):
            e = np.zeros(3); e[a] = 1.0
            A[K, 0, :, a] = e                                                     # constant vector: mode 0, order 0
            A[..., 3 + a] = np.cross(e, X)
        Am = A.reshape(-1, 6); b = U.reshape(-1)
        Ar = np.concatenate([Am.real, Am.imag]); br = np.concatenate([b.real, b.imag])
        sol, *_ = np.linalg.lstsq(Ar, br, rcond=None)
        return float(np.linalg.norm(Ar @ sol - br) / (np.linalg.norm(br) + 1e-300))


def lm(S, th0, maxit=400, tol=1e-13):
    th = np.array(th0); mu = 1e-2; r = np.asarray(S.res(jnp.asarray(th))); f = np.linalg.norm(r)
    for it in range(maxit):
        Jm = np.asarray(S.jac(jnp.asarray(th))); g = Jm.T @ r; H = Jm.T @ Jm; ok = False
        for _ in range(10):
            try: d = np.linalg.solve(H + mu * np.diag(np.diag(H) + 1e-12), -g)
            except np.linalg.LinAlgError: mu *= 8; continue
            r2 = np.asarray(S.res(jnp.asarray(th + d))); f2 = np.linalg.norm(r2)
            if np.isfinite(f2) and f2 < f:
                th, r, f, ok = th + d, r2, f2, True; mu = max(mu / 5, 1e-14); break
            mu *= 8
        if not ok or f < tol: break
    return th, f


if __name__ == "__main__":
    cls, K, n, nst = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else 0; fix = (sys.argv[6] != "0") if len(sys.argv) > 6 else True
    S = Surf(cls, K, n, fix); rng = np.random.default_rng(seed)
    nres = S.res(jnp.zeros(S.nth) + 0.1).size
    print(f"class {cls} K={K} n={n}: unknowns {S.nth}, equations {nres}, fixnorm={fix}", flush=True)
    t0 = time.time(); fs = []; nk = 0
    for i in range(nst):
        th, f = lm(S, rng.normal(size=S.nth) * 0.6); fs.append(f)
        if f < 1e-10:
            kd = S.killing(th); C, chat = S.coef(jnp.asarray(th)); C = np.asarray(C)
            Jm = np.asarray(S.jac(jnp.asarray(th))); sv = np.linalg.svd(Jm, compute_uv=False)
            amp = " ".join(f"{np.linalg.norm(C[k + K, 0]):.2f}" for k in range(0, K + 1))
            E, F, _, _ = S.modes(jnp.asarray(th)); Evar = float(jnp.linalg.norm(E[1:, 0]) if cls == 2 else jnp.linalg.norm(E[0, 1:]))
            flag = "NONKILLING" if kd > 1e-6 else ""
            nk += kd > 1e-6
            print(f"start {i}: res={f:.1e} kill={kd:.2e} nullity={int(np.sum(sv < 1e-8 * sv[0]))} chat={float(chat):+.3f} "
                  f"|c_k(0)|={amp} Evar={Evar:.2e} {flag}", flush=True)
            if kd > 1e-6: np.save(f"swarm/C5/surf_sol_c{cls}_K{K}_n{n}_s{seed}_{i}.npy", th)
    fs = np.array(fs)
    print(f"done: {np.sum(fs < 1e-10)}/{nst} converged, non-Killing {nk}; residual quantiles "
          f"{np.quantile(fs, [0, .25, .5, .75, 1])}  t={time.time()-t0:.0f}s", flush=True)
