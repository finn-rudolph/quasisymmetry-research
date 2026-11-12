"""Packed (sparse) truncated Taylor algebra in 3 variables and the QS-MHS jet system.

A series is a vector over the monomials of total degree <= N (ordered by degree) in scaled
local coordinates x = x0 + rho*xi; products use precomputed index triples, so a residual
costs O(C(N+6,6)).  The unknowns are the Taylor jets of B and of the flux label; the
equations are imposed to degree N-1, i.e. together with all their derivatives (prolongation).
"""
import itertools
import numpy as np
import jax
import jax.numpy as jnp

jax.config.update("jax_enable_x64", True)


class PAlg:
    def __init__(self, N, rho=1.0):
        self.N, self.rho = N, rho
        monos = sorted((m for m in itertools.product(range(N + 1), repeat=3) if sum(m) <= N),
                       key=lambda m: (sum(m), m))
        self.monos = np.array(monos)
        self.deg = self.monos.sum(axis=1)
        self.n = len(monos)
        self.index = {m: i for i, m in enumerate(monos)}
        self.nd = [int(np.sum(self.deg <= d)) for d in range(N + 1)]   # count of monomials of degree <= d
        I, J, K = [], [], []
        by_deg = [np.where(self.deg == d)[0] for d in range(N + 1)]
        for da in range(N + 1):
            for db in range(N + 1 - da):
                for a in by_deg[da]:
                    ma = self.monos[a]
                    for b in by_deg[db]:
                        I.append(a); J.append(b); K.append(self.index[tuple(ma + self.monos[b])])
        self.I, self.J, self.K = (np.array(v) for v in (I, J, K))
        self.dsrc, self.dtgt, self.dfac = [], [], []
        for ax in range(3):
            src = np.where(self.monos[:, ax] >= 1)[0]
            e = np.zeros(3, dtype=int); e[ax] = 1
            self.dsrc.append(src)
            self.dtgt.append(np.array([self.index[tuple(self.monos[s] - e)] for s in src]))
            self.dfac.append(self.monos[src, ax] / rho)

    # --- arithmetic (works for jnp arrays; batched tangents are handled by jax transforms)
    def mul(self, a, b):
        return jnp.zeros(self.n, dtype=jnp.result_type(a, b)).at[self.K].add(a[self.I] * b[self.J])

    def const(self, c):
        return jnp.zeros(self.n).at[0].set(c)

    def var(self, ax, x0):
        e = [0, 0, 0]; e[ax] = 1
        return self.const(x0).at[self.index[tuple(e)]].set(self.rho)

    def d(self, a, ax):
        return jnp.zeros(self.n, dtype=a.dtype).at[self.dtgt[ax]].set(a[self.dsrc[ax]] * self.dfac[ax])

    def grad(self, a):
        return [self.d(a, ax) for ax in range(3)]

    def curl(self, B):
        d = self.d
        return [d(B[2], 1) - d(B[1], 2), d(B[0], 2) - d(B[2], 0), d(B[1], 0) - d(B[0], 1)]

    def div(self, B):
        return sum(self.d(B[ax], ax) for ax in range(3))

    def dot(self, A, B):
        return sum(self.mul(A[i], B[i]) for i in range(3))

    def cross(self, A, B):
        m = self.mul
        return [m(A[1], B[2]) - m(A[2], B[1]), m(A[2], B[0]) - m(A[0], B[2]), m(A[0], B[1]) - m(A[1], B[0])]

    def inv(self, a):
        b = self.const(1.0 / a[0])
        for _ in range(int(np.ceil(np.log2(self.N + 1))) + 1):
            b = self.mul(b, self.const(2.0) - self.mul(a, b))
        return b

    def sqrt(self, a):
        b = self.const(jnp.sqrt(a[0]))
        for _ in range(int(np.ceil(np.log2(self.N + 1))) + 2):
            b = 0.5 * (b + self.mul(a, self.inv(b)))
        return b

    def poly(self, c, s):
        out = self.const(c[-1])
        for cj in c[-2::-1]:
            out = self.mul(out, s) + self.const(cj)
        return out


class System:
    """Quasisymmetric MHS with flux label psi = p - p(x0):

        E1: div B = 0      E2: B . grad psi = 0
        E3: |B|^2 curl B + C(psi) B + grad psi x B + D(psi) |B|^2 B = 0

    i.e. J = -u - D B with u = (C B + grad p x B)/|B|^2; C and D are two independent profile
    functions (equivalently J.B = -C - D |B|^2).  restricted=True ties them by D = C'
    (pressure affine in the quasisymmetry flux), which was the first version of this code.

    Unknown vector y = [Bx, By, Bz (n each), psi (n-1, no constant term), profile coefficients].
    """

    def __init__(self, N, rho=1.0, restricted=False):
        self.A = A = PAlg(N, rho)
        self.N, self.n = N, A.n
        self.restricted = restricted
        self.ne = A.nd[N - 1]                    # equations kept to degree N-1
        self.npf = (N + 1) * (1 if restricted else 2)
        self.ny = 4 * A.n - 1 + self.npf
        self.nyc = 4 * A.n - 1
        self.degy = np.concatenate([A.deg, A.deg, A.deg, A.deg[1:], np.full(self.npf, 10**6)])
        self.F_qs = jax.jit(self.residual_qs)
        self.J_qs = jax.jit(jax.jacfwd(self.residual_qs))
        self.F_mhs = jax.jit(self.residual_mhs)
        self.J_mhs = jax.jit(jax.jacfwd(self.residual_mhs))
        self.F_kill = jax.jit(self.residual_killing)
        self.J_kill = jax.jit(jax.jacfwd(self.residual_killing, argnums=(0, 1)))

    def unpack(self, y):
        n = self.n
        B = [y[i * n:(i + 1) * n] for i in range(3)]
        psi = jnp.concatenate([jnp.zeros(1, dtype=y.dtype), y[3 * n:4 * n - 1]])
        return B, psi, y[4 * n - 1:]

    def pack(self, B, psi, c):
        return jnp.concatenate([B[0], B[1], B[2], psi[1:], c])

    def jet_mask(self, K):
        return self.degy <= K

    def profiles(self, c, psi):
        """Series of C(psi) and D(psi) from the profile coefficients."""
        A, N = self.A, self.N
        if self.restricted:
            return A.poly(c, psi), A.poly(c[1:] * jnp.arange(1, N + 1), psi)
        return A.poly(c[: N + 1], psi), A.poly(c[N + 1:], psi)

    def residual_qs(self, y):
        A, ne = self.A, self.ne
        B, psi, c = self.unpack(y)
        g = A.grad(psi)
        b2 = A.dot(B, B)
        J = A.curl(B)
        C, D = self.profiles(c, psi)
        gxB = A.cross(g, B)
        E3 = [A.mul(b2, J[i]) + A.mul(C, B[i]) + gxB[i] + A.mul(A.mul(D, b2), B[i]) for i in range(3)]
        return jnp.concatenate([t[:ne] for t in [A.div(B), A.dot(B, g)] + E3])

    def residual_mhs(self, y):
        A, ne = self.A, self.ne
        B, psi, c = self.unpack(y)
        g = A.grad(psi)
        JxB = A.cross(A.curl(B), B)
        return jnp.concatenate([t[:ne] for t in [A.div(B)] + [JxB[i] - g[i] for i in range(3)]])

    def residual_killing(self, y, kv):
        """[k, B] = 0 and k.grad psi = 0 for k = a + w x (x - x0), kv = (a, w)."""
        A, ne = self.A, self.ne
        B, psi, c = self.unpack(y)
        a, w = kv[:3], kv[3:]
        r = [A.var(ax, 0.0) for ax in range(3)]
        wr = [w[1] * r[2] - w[2] * r[1], w[2] * r[0] - w[0] * r[2], w[0] * r[1] - w[1] * r[0]]
        k = [A.const(a[i]) + wr[i] for i in range(3)]
        kgB = [sum(A.mul(k[j], A.d(B[i], j)) for j in range(3)) for i in range(3)]
        wxB = [w[1] * B[2] - w[2] * B[1], w[2] * B[0] - w[0] * B[2], w[0] * B[1] - w[1] * B[0]]
        kpsi = sum(A.mul(k[j], A.d(psi, j)) for j in range(3))
        return jnp.concatenate([t[:ne] for t in [kgB[i] - wxB[i] for i in range(3)] + [kpsi]])

    def fit_c(self, y):
        """E3 is linear in the profile coefficients c: least-squares fit them."""
        yc = jnp.concatenate([y[: self.nyc], jnp.zeros(self.npf)])
        Jc = np.asarray(self.J_qs(yc))[:, self.nyc:]
        c, *_ = np.linalg.lstsq(Jc, -np.asarray(self.F_qs(yc)), rcond=None)
        return jnp.concatenate([y[: self.nyc], jnp.asarray(c)])

    def seed_axisym(self, x0, c1, c2, c3, c4, I0):
        """Solov'ev-type axisymmetric seed (see jets.seed_axisym); returns y with fitted c."""
        A = self.A
        X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
        s = A.mul(X, X) + A.mul(Y, Y)
        z2 = A.mul(Z, Z)
        Psi = c1 / 8 * A.mul(s, s) + c2 / 2 * z2 + c3 * s + c4 * (A.mul(s, s) - 4 * A.mul(s, z2))
        I = A.const(I0) if c2 == 0 else A.sqrt(A.const(I0**2) - 2 * c2 * Psi)
        inv_s = A.inv(s)
        gphi = [-A.mul(Y, inv_s), A.mul(X, inv_s), A.const(0.0)]
        pol = A.cross(gphi, A.grad(Psi))
        B = [pol[i] + A.mul(I, gphi[i]) for i in range(3)]
        psi = -c1 * Psi
        psi = psi.at[0].set(0.0)
        return self.fit_c(self.pack(B, psi, jnp.zeros(self.npf)))

    def killing_defect(self, y, K):
        """Smallest/largest singular value of kv -> Lie-derivative jets (degree <= K-1) of (B, psi).
        ~0 iff the K-jet of the solution is invariant under some Euclidean Killing field."""
        M = np.asarray(self.J_kill(y, jnp.zeros(6))[1])
        A = self.A
        rows = np.concatenate([np.arange(A.nd[K - 1]) + i * self.ne for i in range(4)])
        s = np.linalg.svd(M[rows], compute_uv=False)
        return s[-1] / s[0], s


class SystemFF(System):
    """Force-free / vacuum quasisymmetry (grad p = 0), where psi is any flux label:

        F1: div B = 0          F2: B . grad psi = 0
        F3: curl B + C'(psi) B = 0
        F4: (C B + grad psi x B) . grad |B|^2 = 0      (div u = 0, u = (C B + grad psi x B)/|B|^2)

    The label is fixed up to psi -> a psi (one trivial scaling direction).  Vacuum is C' = 0.
    Here D = C' is a gauge choice for the label, not a restriction.
    """

    def __init__(self, N, rho=1.0):
        super().__init__(N, rho, restricted=True)

    def residual_qs(self, y):
        A, ne = self.A, self.ne
        B, psi, c = self.unpack(y)
        g = A.grad(psi)
        b2 = A.dot(B, B)
        J = A.curl(B)
        C = A.poly(c, psi)
        dC = A.poly(c[1:] * jnp.arange(1, len(c)), psi)
        gxB = A.cross(g, B)
        u = [A.mul(C, B[i]) + gxB[i] for i in range(3)]
        F4 = A.dot(u, A.grad(b2))
        return jnp.concatenate([t[:ne] for t in [A.div(B), A.dot(B, g)] + [J[i] + A.mul(dC, B[i]) for i in range(3)] + [F4]])

    def residual_mhs(self, y):
        """Force-free field with nested surfaces only (no quasisymmetry): F1, F2, F3."""
        A, ne = self.A, self.ne
        B, psi, c = self.unpack(y)
        g = A.grad(psi)
        J = A.curl(B)
        dC = A.poly(c[1:] * jnp.arange(1, len(c)), psi)
        return jnp.concatenate([t[:ne] for t in [A.div(B), A.dot(B, g)] + [J[i] + A.mul(dC, B[i]) for i in range(3)]])

    def seed_axisym(self, x0, c2, c3, c4, I0):
        """Axisymmetric force-free seed: Psi = c2 Z^2/2 + c3 R^2 + c4 (R^4 - 4 R^2 Z^2),
        I^2 = I0^2 - 2 c2 Psi (vacuum for c2 = 0); psi = Psi - Psi(x0), C = I."""
        A = self.A
        X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
        s = A.mul(X, X) + A.mul(Y, Y)
        z2 = A.mul(Z, Z)
        Psi = c2 / 2 * z2 + c3 * s + c4 * (A.mul(s, s) - 4 * A.mul(s, z2))
        I = A.sqrt(A.const(I0**2) - 2 * c2 * Psi)
        inv_s = A.inv(s)
        gphi = [-A.mul(Y, inv_s), A.mul(X, inv_s), A.const(0.0)]
        pol = A.cross(gphi, A.grad(Psi))
        B = [pol[i] + A.mul(I, gphi[i]) for i in range(3)]
        psi = Psi.at[0].set(0.0)
        return self.fit_c(self.pack(B, psi, jnp.zeros(self.npf)))
