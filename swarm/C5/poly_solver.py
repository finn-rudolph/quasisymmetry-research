"""Polynomial Cartesian fields: B of degree <= d, div B = 0 built in (null-space basis).
Equations at random collocation points:  curl(J x B) = 0  (force balance, p polynomial by integration),
(grad p x grad B^2) . grad(B . grad B^2) = 0 with grad p = J x B  (quasisymmetry, triple-product form).
Gauge/normalisation (WLOG for a non-isodynamic solution with grad p != 0): B(0) = e_z, (J x B)(0) = e_x.
usage: poly_solver.py d nstarts out.txt [seed] [mode] [defl] [isodefl]   mode: qs (default) | mhs (force balance only)
defl / isodefl: deflation strength for Killing-symmetric / isodynamic solutions (0 = off)
"""
import sys, time, json, itertools, numpy as np, jax, jax.numpy as jnp
jax.config.update("jax_enable_x64", True)


class Poly:
    def __init__(self, d, npts=None, seed=0, qs=True, box=1.0, defl=0.0, isodefl=0.0):
        self.d = d; self.qs = qs; self.defl = defl; self.isodefl = isodefl
        ex = [e for e in itertools.product(range(d + 1), repeat=3) if sum(e) <= d]
        self.ex = np.array(ex); M = len(ex); self.M = M
        idx = {e: i for i, e in enumerate(ex)}
        exl = [e for e in ex if sum(e) <= d - 1]; il = {e: i for i, e in enumerate(exl)}
        Dv = np.zeros((len(exl), 3 * M))
        for c in range(3):
            for e in ex:
                if e[c] > 0:
                    f = list(e); f[c] -= 1
                    Dv[il[tuple(f)], c * M + idx[e]] = e[c]
        u, s, vt = np.linalg.svd(Dv); self.N = jnp.asarray(vt[len(exl):].T)      # [3M, nfree]
        self.nfree = self.N.shape[1]
        rng = np.random.default_rng(1234 + seed)
        self.npts = npts or max(3 * self.nfree, 150)
        self.pts = jnp.asarray(rng.uniform(-box, box, size=(self.npts, 3)))
        self.exj = jnp.asarray(self.ex, dtype=jnp.float64)
        self.kpts = jnp.asarray(rng.uniform(-box, box, size=(40, 3)))
        self.res = jax.jit(self._res); self.jac = jax.jit(jax.jacfwd(self._res))

    def mono(self, x):
        pw = [jnp.ones(3)]
        for _ in range(self.d): pw.append(pw[-1] * x)
        pw = jnp.stack(pw)                                   # [d+1, 3]
        return pw[self.ex[:, 0], 0] * pw[self.ex[:, 1], 1] * pw[self.ex[:, 2], 2]

    def B(self, th, x):
        return (self.N @ th).reshape(3, self.M) @ self.mono(x)

    def local(self, th, x):
        Bf = lambda y: self.B(th, y)
        def JxB(y):
            dB = jax.jacfwd(Bf)(y)
            J = jnp.array([dB[2, 1] - dB[1, 2], dB[0, 2] - dB[2, 0], dB[1, 0] - dB[0, 1]])
            return jnp.cross(J, Bf(y))
        F = JxB(x); dF = jax.jacfwd(JxB)(x)
        curlF = jnp.array([dF[2, 1] - dF[1, 2], dF[0, 2] - dF[2, 0], dF[1, 0] - dF[0, 1]])
        B2 = lambda y: jnp.dot(Bf(y), Bf(y))
        BgB2 = lambda y: jnp.dot(Bf(y), jax.grad(B2)(y))
        g2 = jax.grad(B2)(x); g3 = jax.grad(BgB2)(x)
        return F, curlF, jnp.dot(jnp.cross(F, g2), g3), g2, g3

    def _res(self, th):
        F, cF, tri, g2, g3 = jax.vmap(lambda x: self.local(th, x))(self.pts)
        z = jnp.zeros(3); F0 = self.local(th, z)[0]; B0 = self.B(th, z)
        parts = [jnp.ravel(cF) / np.sqrt(self.npts), 3.0 * (B0 - jnp.array([0, 0, 1.0])), 3.0 * (F0 - jnp.array([1.0, 0, 0]))]
        if self.qs: parts.append(tri / np.sqrt(self.npts))
        r = jnp.concatenate(parts)
        if self.defl > 0.0:      # deflate Killing-symmetric fields: smallest eigenvalue of the Gram matrix of [xi, B]
            K = self.kpts
            def rows(x):
                Bf = lambda y: self.B(th, y); d = jax.jacfwd(Bf)(x); b = Bf(x)
                cols = [d @ e for e in jnp.eye(3)] + [d @ jnp.cross(e, x) - jnp.cross(e, b) for e in jnp.eye(3)]
                return jnp.stack(cols, axis=1)
            A = jax.vmap(rows)(K).reshape(-1, 6); A = A / (jnp.linalg.norm(A) / jnp.sqrt(6.0) + 1e-300)   # global scale: per-column scaling turns a zero column into noise
            ev = jnp.linalg.eigvalsh(A.T @ A)
            r = r * (1.0 + self.defl ** 2 / (ev[0] + 1e-30))
        if self.isodefl > 0.0:   # deflate isodynamic fields: grad p x grad B^2 = 0
            num = jnp.sum(jnp.cross(F, g2) ** 2); den = jnp.sum(F ** 2) * jnp.sum(g2 ** 2) / self.npts + 1e-300
            r = r * (1.0 + self.isodefl ** 2 / (num / den + 1e-30))
        return r

    def check(self, th, npts=400, seed=99, box=1.0):
        """Residuals at fresh points + Killing defect + isodynamic measure."""
        rng = np.random.default_rng(seed); P = jnp.asarray(rng.uniform(-box, box, size=(npts, 3)))
        F, cF, tri, g2, g3 = jax.vmap(lambda x: self.local(th, x))(P)
        Bv = jax.vmap(lambda x: self.B(th, x))(P); dB = jax.vmap(lambda x: jax.jacfwd(lambda y: self.B(th, y))(x))(P)
        # Killing: xi = a + b x X with [xi, B] = (xi.grad)B - (B.grad)xi = 0, (B.grad)xi = b x B
        rows = []
        Pn, Bn, dBn = np.asarray(P), np.asarray(Bv), np.asarray(dB)
        for x, b, d in zip(Pn, Bn, dBn):
            A = np.zeros((3, 6))
            for k in range(3):
                e = np.zeros(3); e[k] = 1.0
                A[:, k] = d @ e                                   # xi = e_k
                A[:, 3 + k] = d @ np.cross(e, x) - np.cross(e, b)  # xi = e_k x X
            rows.append(A)
        sv = np.linalg.svd(np.concatenate(rows), compute_uv=False)
        scale = float(jnp.max(jnp.abs(F))) + 1e-300
        iso = float(jnp.max(jnp.linalg.norm(jnp.cross(F, g2), axis=1)) / (scale * (float(jnp.max(jnp.abs(g2))) + 1e-300)))
        tscale = float(jnp.max(jnp.linalg.norm(F, axis=1) * jnp.linalg.norm(g2, axis=1) * jnp.linalg.norm(g3, axis=1))) + 1e-300
        return dict(curlF=float(jnp.max(jnp.abs(cF))), tri=float(jnp.max(jnp.abs(tri))) / tscale, kill=float(sv[-1] / sv[0]),
                    kill2=float(sv[-2] / sv[0]), iso=iso)


def lm(P, th0, maxit=300, tol=1e-13):
    th = np.array(th0); mu = 1e-2; r = np.asarray(P.res(jnp.asarray(th))); f = np.linalg.norm(r)
    for it in range(maxit):
        Jm = np.asarray(P.jac(jnp.asarray(th))); g = Jm.T @ r; H = Jm.T @ Jm; ok = False
        for _ in range(10):
            try: d = np.linalg.solve(H + mu * np.diag(np.diag(H) + 1e-12), -g)
            except np.linalg.LinAlgError: mu *= 8; continue
            r2 = np.asarray(P.res(jnp.asarray(th + d))); f2 = np.linalg.norm(r2)
            if np.isfinite(f2) and f2 < f:
                th, r, f, ok = th + d, r2, f2, True; mu = max(mu / 5, 1e-14); break
            mu *= 8
        if not ok or f < tol: break
    return th, f


if __name__ == "__main__":
    d, nst, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0; mode = sys.argv[5] if len(sys.argv) > 5 else "qs"
    defl = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0; isodefl = float(sys.argv[7]) if len(sys.argv) > 7 else 0.0
    P = Poly(d, seed=seed, qs=(mode == "qs"), defl=defl, isodefl=isodefl); rng = np.random.default_rng(seed)
    print("degree", d, "free coefs", P.nfree, "points", P.npts, "mode", mode, flush=True)
    t0 = time.time(); fo = open(out, "a"); stats = dict(conv=0, nonK=0)
    for i in range(nst):
        th, f = lm(P, rng.normal(size=P.nfree) * rng.choice([0.3, 1.0]))
        line = dict(d=d, start=i, seed=seed, res=float(f))
        if f < 1e-10:
            c = P.check(jnp.asarray(th)); Jm = np.asarray(P.jac(jnp.asarray(th))); sv = np.linalg.svd(Jm, compute_uv=False)
            c["nullity"] = int(np.sum(sv < 1e-8 * sv[0])); line.update(c); stats["conv"] += 1
            if c["kill"] > 1e-6:
                stats["nonK"] += 1; line["th"] = [float(v) for v in th]
            print(i, f"res={f:.1e}", {k: (f"{v:.1e}" if isinstance(v, float) else v) for k, v in c.items()}, f"t={time.time()-t0:.0f}s", flush=True)
        fo.write(json.dumps(line) + "\n"); fo.flush()
    print("done", stats, f"t={time.time()-t0:.0f}s", flush=True)
