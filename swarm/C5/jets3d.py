"""3D quasisymmetric-equilibrium jets with finite Fourier content in the symmetry angle (class I).
x(r, s, t) = sum_{|k|<=K} c_k(r, t) e^{iks}:  u ~ x_s (closed orbits, u-time s), B ~ x_t, flux label r, det = 1.
  (1) det[x_r, x_s, x_t] = 1     (2) E = |x_t|^2 = E(r,t)     (3) F = x_s.x_t = chat(r)
  (4) W = x_r.x_t = W(r,t),  W_t = E_r + lam(r) E + pi(r)
c_k are Taylor jets of total degree n in (r, t); equations imposed on all monomials of degree <= n-1 (n-2 for
the last one). Options: fix |c_k(0,0)| for k = 1..K to given values (excludes Killing solutions when K >= 2).
usage: jets3d.py K n nstarts [seed] [fix: 0|1] [class 1|2] [level: 1 strong | 2 Boozer (C(p), D per line) | 0 weak | 3 weak + Jacobian per line | 4 C(p) + Jacobian, D per line] [pinorm: 0 (off), +-1] [defl: 0 (off) or eps of Killing deflation] [isodefl: same for isodynamic solutions] [hset: harmonics present, e.g. 1,3]
"""
import sys, time, numpy as np, jax, jax.numpy as jnp
jax.config.update("jax_enable_x64", True)


class J3:
    def __init__(self, K, n, fix=True, cls=1, strong=True, pinorm=0.0, defl=0.0, isodefl=0.0, hset=None):
        self.K, self.n, self.fix, self.cls, self.strong, self.pinorm, self.defl, self.isodefl = K, n, fix, cls, strong, pinorm, defl, isodefl
        self.hset = list(hset) if hset else list(range(1, K + 1))      # harmonics present (others set to zero)
        hm = np.zeros(2 * K + 1); hm[0] = 1.0
        for k in self.hset: hm[2 * k - 1] = hm[2 * k] = 1.0
        self.hmask = jnp.asarray(hm)
        Ns = 6 * K + 2; self.Ns = Ns; s = 2 * np.pi * np.arange(Ns) / Ns
        f, fs = [np.ones(Ns)], [np.zeros(Ns)]
        for k in range(1, K + 1):
            f += [np.cos(k * s), np.sin(k * s)]; fs += [-k * np.sin(k * s), k * np.cos(k * s)]
        self.Phi, self.Phis = jnp.asarray(np.stack(f)), jnp.asarray(np.stack(fs)); self.nb = 2 * K + 1
        kk = np.fft.fftfreq(Ns, 1.0 / Ns); kk[np.abs(kk) == Ns / 2] = 0
        self.Dw = jnp.asarray(np.real(np.fft.ifft(1j * kk[:, None] * np.fft.fft(np.eye(Ns), axis=0), axis=0)))
        mon = [(a, b) for a in range(n + 1) for b in range(n + 1 - a)]; self.mon = mon; Nm = len(mon)
        self.ia = np.array([a for a, b in mon]); self.ib = np.array([b for a, b in mon])
        self.ncoef = 3 * self.nb * Nm; self.nlam = max(n - 2, 0); self.nth = self.ncoef + self.nlam
        n1 = n + 1
        A, B = np.meshgrid(np.arange(n1), np.arange(n1), indexing="ij"); self.deg = A + B; self.Bidx = B
        self.amp = np.ones(K)
        self._resj = jax.jit(self._res2)
        self.res = lambda th: self._resj(th, jnp.asarray(self.amp))
        # Jacobian by chunks of forward tangents (memory-light for large n)
        self.chunk = 64 if self.nth > 200 else self.nth
        self._jvpc = jax.jit(lambda th, amp, V: jax.vmap(lambda v: jax.jvp(lambda t: self._res2(t, amp), (th,), (v,))[1])(V))
        self._eye = np.eye(self.nth)

    def jac(self, th):
        amp = jnp.asarray(self.amp); cols = []
        for i in range(0, self.nth, self.chunk):
            V = self._eye[i:i + self.chunk]
            if V.shape[0] < self.chunk: V = np.concatenate([V, np.zeros((self.chunk - V.shape[0], self.nth))])
            cols.append(np.asarray(self._jvpc(th, amp, jnp.asarray(V))))
        return np.concatenate(cols, axis=0)[:self.nth].T

    def mul(self, P, Q):
        """Truncated product of bivariate series on the last two axes (shift-and-add; memory-light)."""
        n1 = self.n + 1; out = 0.0
        for a1 in range(n1):
            for b1 in range(n1 - a1):
                sh = jnp.pad(Q[..., :n1 - a1, :n1 - b1], [(0, 0)] * (Q.ndim - 2) + [(a1, 0), (b1, 0)])
                out = out + P[..., a1:a1 + 1, b1:b1 + 1] * sh
        return out

    def fields(self, th):
        n, n1 = self.n, self.n + 1
        co = jnp.zeros((3, self.nb, n1, n1)).at[:, :, self.ia, self.ib].set(th[:self.ncoef].reshape(3, self.nb, -1))
        co = co * self.hmask[None, :, None, None]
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

    def _res2(self, th, amp):
        """Class I: Fourier variable w = s (u-time), jet variable v = t. Class II: w = t (B-time), v = s."""
        n, n1 = self.n, self.n + 1; co, X, Xw, Xr, Xv = self.fields(th)
        lam = jnp.zeros(n1).at[:self.nlam].set(th[self.ncoef:])
        Xt = Xv if self.cls == 1 else Xw
        det = self.dot(Xr, self.cross(Xw, Xv)); E = self.dot(Xt, Xt); F = self.dot(Xw, Xv); W = self.dot(Xr, Xt)
        m1 = jnp.asarray(self.deg <= n - 1, dtype=jnp.float64); m2 = jnp.asarray(self.deg <= n - 2, dtype=jnp.float64)
        b1 = jnp.asarray(self.Bidx >= 1, dtype=jnp.float64); b2 = jnp.asarray(self.Bidx >= 2, dtype=jnp.float64)
        one = jnp.zeros((n1, n1)).at[0, 0].set(1.0)
        Eb, Fb, Wb = jnp.mean(E, axis=0), jnp.mean(F, axis=0), jnp.mean(W, axis=0)
        sc = 1.0 / np.sqrt(self.Ns); ar = jnp.arange(1, n1)
        dr = lambda P: jnp.concatenate([P[..., 1:, :] * ar[:, None], jnp.zeros_like(P[..., :1, :])], axis=-2)
        dv = lambda P: jnp.concatenate([P[..., :, 1:] * ar[None, :], jnp.zeros_like(P[..., :, :1])], axis=-1)
        lamS = jnp.zeros((n1, n1)).at[:, 0].set(lam)
        parts = [(det - one) * m1 * sc, (F - Fb) * m1 * sc]
        if self.cls == 1:
            G0 = dv(Wb) - dr(Eb) - self.mul(lamS, Eb)                     # = pi(r) = p'/omega^2
            parts += [(E - Eb) * m1 * sc, G0 * m2 * b1]
            # levels: 1 strong (C(p), D(p)); 2 Boozer/two-term for closed lines (C(p), D per line); 0 weak (C, D per line)
            lev = int(self.strong)
            if lev == 1: parts += [(W - Wb) * m1 * sc, Fb * m1 * b1]
            elif lev == 2: parts += [(W - Wb) * m1 * b1 * sc, Fb * m1 * b1]
            elif lev == 0: parts[1] = F * m1 * b1 * sc; parts.append((W - Wb) * m1 * b1 * sc)
            else:
                # levels 3, 4 (closed lines, finite Fourier in s cannot be kept under relabelling of lines):
                # Jacobian per line, det = Jac(r,s) with s-mean 1.  3: C, D per line.  4: C(p) i.e. F = chat(r) Jac.
                detb = jnp.mean(det, axis=0)
                parts[0] = (det * b1 * m1) * sc
                parts.append((detb - one) * m1)
                parts.append((W - Wb) * m1 * b1 * sc)
                if lev == 3: parts[1] = F * m1 * b1 * sc
                else: parts[1] = (self.mul(F, detb[None]) - self.mul(Fb[None], det)) * m1 * sc; parts.append(F * m1 * b1 * sc)
            if self.pinorm != 0.0: parts.append(jnp.stack([G0[0, 0] - self.pinorm]))
        else:
            G = jnp.einsum("ij,jxy->ixy", self.Dw, W) - dr(E) - self.mul(lamS[None], E)
            parts += [E * m1 * b1 * sc, (G - jnp.mean(G, axis=0)) * m2 * sc]
            if self.pinorm != 0.0: parts.append(jnp.stack([-jnp.mean(G, axis=0)[0, 0] - self.pinorm]))
            lev = int(self.strong)
            if lev == 1: parts += [Fb * m1 * b1, Wb * m1 * b2]
            elif lev == 2: parts += [Fb * m1 * b1]
        r = jnp.concatenate([jnp.ravel(p) for p in parts])
        if self.isodefl > 0.0:   # deflation of isodynamic solutions (E independent of t at r = 0)
            if self.cls == 1: ev = jnp.sum(Eb[0, 1:] ** 2) / (Eb[0, 0] ** 2 + 1e-300)
            else: ev = jnp.mean((E[:, 0, 0] - Eb[0, 0]) ** 2) / (Eb[0, 0] ** 2 + 1e-300)
            r = r * (1.0 + self.isodefl ** 2 / (ev + 1e-30))
        if self.defl > 0.0:      # deflation of the Killing solutions: multiply by 1 + (defl / defect)^2
            r = r * (1.0 + self.defl ** 2 / (self.kill2(X, Xw if self.cls == 1 else Xv) + 1e-30))
        if self.fix:
            c0 = co[:, :, 0, 0]
            nrm = [jnp.sum(c0[:, 2 * k - 1] ** 2 + c0[:, 2 * k] ** 2) - amp[k - 1] ** 2 for k in self.hset]
            r = jnp.concatenate([r, jnp.stack(nrm)])
        return r

    def kill2(self, X, Xs):
        """Squared relative lstsq defect of x_s = alpha + beta x X on the r = 0 surface (differentiable)."""
        # Only LOW-degree data: the top-degree coefficients of a truncated jet are under-constrained, so a Killing
        # solution padded with top-degree junk has a nonzero full defect (found 11-13). Class II: degree 0 only, i.e.
        # x_s on the base line = Killing field there (infinitesimal congruence of neighbouring field lines).
        n1 = self.n + 1; nmax = 0 if self.cls == 2 else max(self.n - 2, 0)
        X0, U0 = X[:, :, 0, :nmax + 1], Xs[:, :, 0, :nmax + 1]
        cols = []
        for q in range(3):
            e = np.zeros(3); e[q] = 1.0
            V = np.zeros(X0.shape); V[:, q, 0] = 1.0; cols.append(jnp.asarray(V))
        for q in range(3):
            e = np.zeros(3); e[q] = 1.0
            cols.append(jnp.cross(jnp.asarray(e)[None, :, None], X0, axisa=1, axisb=1, axisc=1))
        A = jnp.stack([c.ravel() for c in cols], axis=1); b = U0.ravel()
        sol = jnp.linalg.solve(A.T @ A + 1e-13 * jnp.eye(6), A.T @ b)
        return jnp.sum((A @ sol - b) ** 2) / (jnp.sum(b ** 2) + 1e-300)

    def diag(self, th):
        """Killing defects (r = 0 surface; all r with r-dependent Killing field), |B| variation, mode amplitudes."""
        n, n1 = self.n, self.n + 1; co, X, Xw, Xr, Xv = [np.asarray(v) for v in self.fields(jnp.asarray(th))]
        Xs, Xt = (Xw, Xv) if self.cls == 1 else (Xv, Xw)
        Efull = np.asarray(self.dot(jnp.asarray(Xt), jnp.asarray(Xt))); E = Efull.mean(axis=0)
        Evar = (np.linalg.norm(E[0, 1:]) / (abs(E[0, 0]) + 1e-300) if self.cls == 1 else
                np.linalg.norm(Efull[:, 0, 0] - E[0, 0]) / np.sqrt(self.Ns) / (abs(E[0, 0]) + 1e-300))
        nmax = n if self.cls == 1 else n - 1          # x_s is exact up to this total degree
        def defect(amax, nmax=nmax):
            cols = []
            for a0 in range(amax + 1):
                for q in range(6):
                    e = np.zeros(3); e[q % 3] = 1.0
                    if q < 3:
                        V = np.zeros_like(X); V[:, q, 0, 0] = 1.0
                    else:
                        V = np.cross(e[None, :, None, None], X, axisa=1, axisb=1, axisc=1)
                    Vs = np.zeros_like(V); Vs[:, :, a0:, :] = V[:, :, :n1 - a0, :]      # multiply by r^a0
                    cols.append(Vs)
            sel = np.broadcast_to((self.deg <= nmax) & ((np.arange(n1)[:, None] == 0) | (amax > 0)), Xs.shape)
            A = np.stack([c[sel] for c in cols], axis=1); b = Xs[sel]
            sol, *_ = np.linalg.lstsq(A, b, rcond=None)
            return float(np.linalg.norm(A @ sol - b) / (np.linalg.norm(b) + 1e-300))
        amps = [float(np.sqrt(np.sum(co[:, 2 * k - 1, 0, 0] ** 2 + co[:, 2 * k, 0, 0] ** 2))) for k in range(1, self.K + 1)]
        svt = np.linalg.svd(Xt.transpose(0, 2, 3, 1).reshape(-1, 3), compute_uv=False)
        return dict(kill0=defect(0), killr=defect(n), klow=defect(n, max(nmax - 2, 0)), k00=float(np.sqrt(self.kill2(jnp.asarray(X), jnp.asarray(Xs)))),
                    planar=float(svt[-1] / svt[0]), Evar_t=float(Evar),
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
    cls = int(sys.argv[6]) if len(sys.argv) > 6 else 1; strong = int(sys.argv[7]) if len(sys.argv) > 7 else 1
    pinorm = float(sys.argv[8]) if len(sys.argv) > 8 else 0.0; defl = float(sys.argv[9]) if len(sys.argv) > 9 else 0.0
    isodefl = float(sys.argv[10]) if len(sys.argv) > 10 else 0.0
    hset = [int(v) for v in sys.argv[11].split(",")] if len(sys.argv) > 11 else None
    S = J3(K, n, fix, cls, strong, pinorm, defl, isodefl, hset); rng = np.random.default_rng(seed); self_cls = cls
    print(f"class {cls} strong={strong} K={K} n={n}: unknowns {S.nth}, residuals {S.res(jnp.ones(S.nth) * 0.1).size}, fix={fix}", flush=True)
    t0 = time.time(); fs = []; nk = 0
    for i in range(nst):
        S.amp = np.concatenate([rng.uniform(0.3, 2.0, size=K - 1), [1.0]])
        th, f = lm(S, rng.normal(size=S.nth) * 0.5); fs.append(f)
        if f < 1e-9:
            d = S.diag(th); Jm = np.asarray(S.jac(jnp.asarray(th))); sv = np.linalg.svd(Jm, compute_uv=False)
            nonk = d["klow"] > 1e-6 and (self_cls == 1 or d["k00"] > 1e-6)
            tag = ("NONKILLING" if nonk else "") + (" CANDIDATE" if nonk and d["Evar_t"] > 1e-4 and d["planar"] > 1e-6 else "")
            nk += nonk
            print(f"start {i}: res={f:.1e} k00={d['k00']:.1e} klow={d['klow']:.1e} killr={d['killr']:.1e} Evar_t={d['Evar_t']:.2e} "
                  f"planar={d['planar']:.1e} amps={np.round(d['amps'], 3)} nullity={int(np.sum(sv < 1e-8 * sv[0]))} {tag} t={time.time()-t0:.0f}s", flush=True)
            if nonk: np.save(f"swarm/C5/j3_sol_c{cls}_K{K}_n{n}_s{seed}_{i}.npy", th)
    fs = np.array(fs)
    print(f"done: {np.sum(fs < 1e-9)}/{nst} converged, non-Killing {nk}; residual quantiles "
          f"{np.array2string(np.quantile(fs, [0, .25, .5, .75, 1]), precision=2)} t={time.time()-t0:.0f}s", flush=True)
