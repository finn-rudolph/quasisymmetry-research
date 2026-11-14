"""Truncated Taylor jets of the chart system (swarm/L5/chart_system.md) at q0 = (p, b, e) = (0, 1, 1).

Unknowns: X (3 series in xi = q - q0, degree N; X(0) = 0 and the rotation gauge X_e(0) || z, X_b(0).y = 0
removed), beta(p, b) (degree N-1, 2 variables), C(p), D(p) (degree N-1).
Residuals: R1, R2 to degree N-1, R3pb, R3pe, R3be to degree N-2 (all derivatives of the equations).
use_R2=False drops R2 (third coordinate free: one gauge function).
"""
import sys, os, itertools
import numpy as np
import jax
import jax.numpy as jnp

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src"))
from pjets import PAlg  # noqa: E402

jax.config.update("jax_enable_x64", True)


class Chart:
    def __init__(self, N, use_R2=True, rho=1.0, fix_Xe=None, fix_C=None, extra=(), gauge='e', fix_es=None):
        self.N, self.use_R2, self.fix_Xe, self.fix_C = N, use_R2, fix_Xe, fix_C
        self.gauge, self.fix_es = gauge, fix_es
        self.extra = tuple(extra)
        self.A = A = PAlg(N, rho)
        n = A.n
        m = A.monos
        idx = A.index
        # free coefficient masks
        drop = [set() for _ in range(3)]
        for k in range(3):
            drop[k].add(0)
        drop[0].add(idx[(0, 0, 1)]); drop[1].add(idx[(0, 0, 1)])      # X_e(0) along z
        drop[0].add(idx[(0, 1, 0)])                                      # X_b(0) in the yz-plane
        if fix_Xe is not None:
            drop[2].add(idx[(0, 0, 1)])                                  # |X_e(0)| fixed
        self.ie = idx[(0, 0, 1)]
        self.xfree = [np.array([i for i in range(n) if i not in drop[k]]) for k in range(3)]
        self.bfree = np.array([i for i in range(n) if m[i, 2] == 0 and m[i].sum() <= N - 1])
        self.pfree = np.array([i for i in range(n) if m[i, 1] == 0 and m[i, 2] == 0 and m[i].sum() <= N - 1])
        self.cfree = self.pfree[1:] if fix_C is not None else self.pfree
        sizes = [len(f) for f in self.xfree] + [len(self.bfree), len(self.cfree), len(self.pfree)]
        self.off = np.concatenate([[0], np.cumsum(sizes)])
        self.ny = int(self.off[-1])
        # degree of each unknown (for projections to K-jets)
        self.degy = np.concatenate([m[f].sum(axis=1) for f in self.xfree] +
                                   [m[self.bfree].sum(axis=1) + 1, m[self.cfree].sum(axis=1) + 1,
                                    m[self.pfree].sum(axis=1) + 1])
        self.n1, self.n2 = A.nd[N - 1], A.nd[N - 2]
        self.F = jax.jit(self.residual)
        self._jvp = jax.jit(lambda y, V: jax.vmap(lambda v: jax.jvp(self.residual, (y,), (v,))[1])(V))
        self.chunk = 96
        self.parts = jax.jit(self.basic)

    def Jf(self, y):
        """Jacobian in column chunks (memory-safe)."""
        y = jnp.asarray(y)
        cols = []
        for s0 in range(0, self.ny, self.chunk):
            k = min(self.chunk, self.ny - s0)
            V = np.zeros((self.chunk, self.ny)); V[np.arange(k), s0 + np.arange(k)] = 1.0
            cols.append(np.asarray(self._jvp(y, jnp.asarray(V)))[:k])
        return jnp.asarray(np.concatenate(cols, axis=0).T)

    def unpack(self, y):
        A, n = self.A, self.A.n
        o = self.off
        X = [jnp.zeros(n, dtype=y.dtype).at[self.xfree[k]].set(y[o[k]:o[k + 1]]) for k in range(3)]
        if self.fix_Xe is not None:
            X[2] = X[2].at[self.ie].set(self.fix_Xe)
        beta = jnp.zeros(n, dtype=y.dtype).at[self.bfree].set(y[o[3]:o[4]])
        C = jnp.zeros(n, dtype=y.dtype).at[self.cfree].set(y[o[4]:o[5]])
        if self.fix_C is not None:
            C = C.at[0].set(self.fix_C)
        D = jnp.zeros(n, dtype=y.dtype).at[self.pfree].set(y[o[5]:o[6]])
        return X, beta, C, D

    def basic(self, y):
        A = self.A
        X, beta, C, D = self.unpack(y)
        Xq = [[A.d(X[k], i) for k in range(3)] for i in range(3)]   # Xq[i] = d_i X (vector of 3 series)
        Xp, Xb, Xe = Xq
        Delta = A.dot(Xp, A.cross(Xb, Xe))
        Gbe, Gee = A.dot(Xb, Xe), A.dot(Xe, Xe)
        mu = A.inv(A.mul(beta, Delta))
        nu = A.mul(A.mul(beta, A.mul(C, Delta) - Gbe), A.inv(Gee))
        B = [A.mul(beta, Xb[k]) + A.mul(nu, Xe[k]) for k in range(3)]
        Ai = [A.dot(B, Xq[i]) for i in range(3)]
        return dict(Xq=Xq, Delta=Delta, mu=mu, nu=nu, B=B, Ai=Ai, beta=beta, C=C, D=D)

    def residual(self, y):
        A = self.A
        d = self.basic(y)
        Xq, Delta, B, Ai, nu, beta, D = d["Xq"], d["Delta"], d["B"], d["Ai"], d["nu"], d["beta"], d["D"]
        bser = A.const(1.0) + A.var(1, 0.0) - A.const(0.0)
        eser = A.const(1.0) + A.var(2, 0.0)
        R1 = A.dot(B, B) - bser
        cr = A.cross(Xq[1], Xq[2])
        R2 = A.dot(cr, cr) - A.mul(eser, A.mul(Delta, Delta))
        F = lambda i, j: A.d(Ai[j], i) - A.d(Ai[i], j)
        R3pb = F(0, 1) + A.inv(beta) + A.mul(A.mul(Delta, D), nu)
        R3pe = F(0, 2) - A.mul(A.mul(Delta, D), beta)
        R3be = F(1, 2)
        if self.gauge == 's':      # third coordinate = u-flow parameter s: mu = 1 replaces R2
            R2 = d["mu"] - A.const(1.0)
        parts = [R1[:self.n1]] + ([R2[:self.n1]] if self.use_R2 else []) + \
                [R3pb[:self.n2], R3pe[:self.n2], R3be[:self.n2]]
        if 'ray' in self.extra:
            parts.append(self.raychaudhuri(d)[:self.n2])
        if self.fix_es is not None:     # gauge 's': fix u(e) = e_s at the base point
            parts.append(jnp.array([A.d(self.e_series(d), 2)[0] - self.fix_es]))
        if 'com' in self.extra:   # [u,B] = 0 rest (<=> div B = 0); implied by R3be when C != 0
            mu = d["mu"]
            parts.append((A.mul(beta, A.d(mu, 1)) + A.mul(nu, A.d(mu, 2)) - A.mul(mu, A.d(nu, 2)))[:self.n2])
        return jnp.concatenate(parts)

    def e_series(self, d):
        A = self.A
        Xp, Xb, Xe = d["Xq"]
        cr = A.cross(Xb, Xe)
        iD = A.inv(d["Delta"])
        return A.mul(A.dot(cr, cr), A.mul(iD, iD))

    def raychaudhuri(self, d):
        """rho = tr((grad B)^2) - Laplace(p + b/2): second order in X, holds on every solution (div B = 0)."""
        A = self.A
        Xp, Xb, Xe = d["Xq"]
        iD = A.inv(d["Delta"])
        gq = [[A.mul(c, iD) for c in v] for v in (A.cross(Xb, Xe), A.cross(Xe, Xp), A.cross(Xp, Xb))]
        cart = lambda f, k: sum(A.mul(A.d(f, i), gq[i][k]) for i in range(3))   # d f / d x_k
        dB = [[cart(d["B"][a], k) for k in range(3)] for a in range(3)]
        tr2 = sum(A.mul(dB[a][k], dB[k][a]) for a in range(3) for k in range(3))
        V = [gq[0][k] + 0.5 * gq[1][k] for k in range(3)]
        divV = sum(cart(V[k], k) for k in range(3))
        return tr2 - divV

    def counts(self):
        neq = (2 if self.use_R2 else 1) * self.n1 + 3 * self.n2
        nid = self.A.nd[self.N - 3] if self.N >= 3 else 0
        return dict(N=self.N, unknowns=self.ny, equations=neq, identities=nid, net=neq - nid)

    def random_start(self, rng, scale=0.3):
        """X = a generic linear map plus small higher terms; beta(0) ~ 1, C(0) ~ 1."""
        y = rng.normal(size=self.ny) * scale / (1.0 + self.degy) ** 2
        A, o = self.A, self.off
        lin = {(1, 0, 0): 0, (0, 1, 0): 1, (0, 0, 1): 2}
        M = np.eye(3) + 0.3 * rng.normal(size=(3, 3))
        for k in range(3):
            for mono, i in lin.items():
                j = np.where(self.xfree[k] == A.index[mono])[0]
                if len(j):
                    y[o[k] + j[0]] = M[k, i]
        y[o[3]] += 1.0       # beta(0)
        if self.fix_C is None:
            y[o[4]] += 1.0   # C(0)
        return y

    def pad_from(self, other, y_other):
        """Embed a solution of a lower-degree Chart into this one (new coefficients zero)."""
        y = np.zeros(self.ny)
        Xo, bo, Co, Do = other.unpack(jnp.asarray(y_other))
        A, Ao = self.A, other.A
        def put(series_o, free_new, off):
            out = []
            for i in free_new:
                mono = tuple(A.monos[i])
                j = Ao.index.get(mono)
                out.append(float(series_o[j]) if j is not None else 0.0)
            return np.array(out)
        o = self.off
        for k in range(3):
            y[o[k]:o[k + 1]] = put(Xo[k], self.xfree[k], 0)
        y[o[3]:o[4]] = put(bo, self.bfree, 0)
        y[o[4]:o[5]] = put(Co, self.cfree, 0)
        y[o[5]:o[6]] = put(Do, self.pfree, 0)
        return y


def lm(sys_, y, iters=200, lam=1e-3, tol=1e-15, verbose=False):
    """Plain Levenberg-Marquardt with geodesic-free damping; returns y, |F| history."""
    F = np.asarray(sys_.F(jnp.asarray(y)))
    f0 = np.linalg.norm(F)
    hist = [f0]
    for it in range(iters):
        J = np.asarray(sys_.Jf(jnp.asarray(y)))
        g = J.T @ F
        H = J.T @ J
        while True:
            step = -np.linalg.solve(H + lam * np.diag(np.diag(H) + 1e-12), g)
            yn = y + step
            Fn = np.asarray(sys_.F(jnp.asarray(yn)))
            if np.all(np.isfinite(Fn)) and np.linalg.norm(Fn) < np.linalg.norm(F):
                y, F = yn, Fn
                lam = max(lam / 3, 1e-12)
                break
            lam *= 4
            if lam > 1e12:
                return y, hist
        hist.append(np.linalg.norm(F))
        if verbose and it % 20 == 0:
            print(f"   it {it}: |F| = {hist[-1]:.3e} lam = {lam:.1e}", flush=True)
        if hist[-1] < tol:
            break
    return y, hist


if __name__ == "__main__":
    from math import comb
    for N in range(3, 17):
        nX = 3 * comb(N + 3, 3) - 6
        nb, npf = comb(N + 1, 2), 2 * N
        neq = 2 * comb(N + 2, 3) + 3 * comb(N + 1, 3)
        nid = comb(N, 3)
        print(f"N={N:2d}: unknowns {nX + nb + npf:5d}  equations {neq:5d}  identities {nid:4d}  "
              f"net excess {neq - nid - (nX + nb + npf):5d}")
    for N in (3, 4):
        S = Chart(N)
        print(S.counts(), flush=True)
        rng = np.random.default_rng(1)
        y, h = lm(S, S.random_start(rng), iters=100)
        print(f"N={N}: |F| {h[0]:.2e} -> {h[-1]:.2e} in {len(h)-1} its", flush=True)
