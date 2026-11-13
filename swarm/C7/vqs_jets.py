"""Ansatz-free local search for vacuum weak quasisymmetry (non-resonant), with no flux function as unknown.

For any field, weak QS (the |B| profile along the lines of a surface is the same up to a shift; implied by the
triple-product, two-term and Boozer forms) is equivalent, where grad F x grad G != 0, to the functional dependence of
    F = |B|^2,   G = B.grad F,   H = B.grad G,          T3 := det(grad F, grad G, grad H) = 0:
if F, G, H are functions of (psi, F) they are dependent; conversely H = h(F, G) makes any first integral psi(F, G) of
dF/dtau = G, dG/dtau = h a flux function, B.grad psi = psi_F G + psi_G H = 0.
Vacuum: B = grad chi, chi a harmonic jet of degree N at the origin (2d+1 free coefficients in degree d), gauge
grad chi(0) = e_z.  Equations: Taylor coefficients of T3 up to degree N-4.

Diagnostics for a jet: Killing defect (smallest singular value of the 6 jets xi.grad chi - const, xi Killing: zero iff
the field has a Euclidean symmetry), rank defect of (grad F, grad G) (junk branch G = k(F)), B.grad|B|^2.
"""
import itertools
import numpy as np
import jax
import jax.numpy as jnp
from pjets import PAlg

jax.config.update("jax_enable_x64", True)


class VQS:
    def __init__(self, N):
        self.N = N
        self.A = A = PAlg(N, 1.0)
        mon = [tuple(m) for m in A.monos]
        # harmonic parametrisation: free coefficients are the monomials with z-exponent 0 or 1, degree >= 2
        free = [i for i, m in enumerate(mon) if m[2] <= 1 and sum(m) >= 2]
        self.ny = len(free)
        L = np.zeros((A.n, self.ny))
        for col, i in enumerate(free):
            L[i, col] = 1.0
        base = np.zeros(A.n)
        base[A.index[(0, 0, 1)]] = 1.0                       # gauge: grad chi(0) = e_z
        for c in range(2, N + 1):
            for i, m in enumerate(mon):
                if m[2] != c:
                    continue
                a, b = m[0], m[1]
                row = np.zeros(self.ny)
                for (aa, bb) in ((a + 2, b), (a, b + 2)):
                    j = A.index.get((aa, bb, c - 2))
                    if j is not None:
                        fac = (aa * (aa - 1)) if aa == a + 2 else (bb * (bb - 1))
                        row -= fac * L[j]
                L[i] = row / (c * (c - 1))
        self.L, self.base = jnp.asarray(L), jnp.asarray(base)
        self.free_deg = np.array([sum(mon[i]) for i in free])
        self.neq = A.nd[N - 4]
        self.F = jax.jit(self.residual)
        self.J = jax.jit(jax.jacfwd(self.residual))

    def chi(self, y):
        return self.base + self.L @ y

    def fgh(self, y):
        A = self.A
        B = A.grad(self.chi(y))
        F = A.dot(B, B)
        G = A.dot(B, A.grad(F))
        H = A.dot(B, A.grad(G))
        return B, F, G, H

    def residual(self, y):
        A = self.A
        B, F, G, H = self.fgh(y)
        gF, gG, gH = A.grad(F), A.grad(G), A.grad(H)
        T = A.dot(A.cross(gF, gG), gH)
        return T[: self.neq]

    # ---- diagnostics
    def killing_defect(self, y, K):
        """smallest singular value (relative) of the jets, to degree K-1 without constant term, of xi.grad chi for the 6
        Killing fields; 0 iff some Killing field leaves B invariant on the K-jet."""
        A = self.A
        chi = self.chi(y)
        g = A.grad(chi)
        X = [A.var(ax, 0.0) for ax in range(3)]
        cols = [g[0], g[1], g[2],
                A.mul(X[1], g[2]) - A.mul(X[2], g[1]), A.mul(X[2], g[0]) - A.mul(X[0], g[2]),
                A.mul(X[0], g[1]) - A.mul(X[1], g[0])]
        M = np.stack([np.asarray(c)[1: A.nd[K - 1]] for c in cols], axis=1)
        M = M / np.linalg.norm(M, axis=0, keepdims=True)
        return float(np.linalg.svd(M, compute_uv=False)[-1])

    def rank_defect(self, y, K):
        """relative size of grad F x grad G and of G on the K-jet (junk branches)."""
        A = self.A
        B, F, G, H = self.fgh(y)
        gF, gG = A.grad(F), A.grad(G)
        cr = A.cross(gF, gG)
        nrm = lambda v, d: float(np.sqrt(sum(np.sum(np.asarray(c)[: A.nd[d]] ** 2) for c in v)))
        return nrm(cr, K - 3) / (nrm(gF, K - 3) * nrm(gG, K - 3) + 1e-300), nrm([G], K - 2) / (nrm([F], K - 2) + 1e-300)

    def random_start(self, rng, gamma=0.5, amp=1.0):
        return amp * rng.normal(size=self.ny) * gamma ** self.free_deg

    def from_function(self, chifun):
        """jet of an explicit harmonic function (jax callable of x) at the origin, rescaled to the gauge
        (only for functions with grad chi(0) parallel to e_z)."""
        A = self.A
        coeffs = np.zeros(A.n)
        f = chifun
        ders = {0: lambda x: f(x)}
        # Taylor coefficients by repeated forward-mode differentiation along random directions is overkill; use jets
        import jax.experimental.jet as jet
        dirs = []
        # multivariate Taylor via polarization: evaluate univariate jets along enough directions and solve
        for d in range(1, self.N + 1):
            idx = [i for i in range(A.n) if A.deg[i] == d]
            rng = np.random.default_rng(d)
            V = rng.normal(size=(len(idx) + 3, 3))
            rows, rhs = [], []
            for v in V:
                series = [jnp.asarray(v)] + [jnp.zeros(3)] * (d - 1)
                _, terms = jet.jet(f, (jnp.zeros(3),), (series,))
                rhs.append(float(terms[d - 1]) / float(np.prod(np.arange(1, d + 1))))
                rows.append([np.prod(v ** A.monos[i]) for i in idx])
            sol = np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)[0]
            coeffs[idx] = sol
        scale = coeffs[A.index[(0, 0, 1)]]
        coeffs = coeffs / scale
        free = [i for i, m in enumerate(map(tuple, A.monos)) if m[2] <= 1 and sum(m) >= 2]
        return jnp.asarray(coeffs[free]), coeffs
