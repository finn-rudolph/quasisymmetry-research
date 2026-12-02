"""Weighted harmonic forms on a torus and astra's QS ratio test (X70 first test, brief writer's fork).

Torus T^2 = [0,2pi)^2, metric g = exp(2 phi) G with G a constant positive matrix (a general conformal class),
weight m > 0 (m = 1/|grad t| in 3D). The Hodge star on 1-forms is conformally invariant, so beta_c depends on
(G, m) only: beta_c = c + df with div_G(m G^{-1}(c + df)) = 0 (spectral collocation, CG with a flat
preconditioner). F_c = |beta_c|_g^2 = exp(-2 phi) G^{ij} beta_i beta_j.
f1 = beta ^ dF / dA,  f2 = gamma ^ dF / dA = -m <dF, beta>_g   (gamma = m * beta).
F_c is invariant along a direction constant in the (beta, gamma) frame iff f1, f2 are linearly dependent over R.
"""
import numpy as np
from scipy.sparse.linalg import cg, LinearOperator

TWO_PI = 2 * np.pi


class Torus:
    def __init__(self, N, G, phi, m):
        self.N = N
        x = np.arange(N) * TWO_PI / N
        self.X, self.Y = np.meshgrid(x, x, indexing="ij")
        k = np.fft.fftfreq(N, 1.0 / N)
        self.KX, self.KY = np.meshgrid(k, k, indexing="ij")
        self.G = np.array(G, float)
        self.Gi = np.linalg.inv(self.G)
        self.sqrtG = np.sqrt(np.linalg.det(self.G))
        self.phi = phi(self.X, self.Y) if callable(phi) else phi
        self.m = m(self.X, self.Y) if callable(m) else m
        assert np.all(self.m > 0)
        self.basis = [self.solve((1.0, 0.0)), self.solve((0.0, 1.0))]

    def dx(self, f):
        return np.real(np.fft.ifft2(1j * self.KX * np.fft.fft2(f)))

    def dy(self, f):
        return np.real(np.fft.ifft2(1j * self.KY * np.fft.fft2(f)))

    def flux(self, bx, by):
        Gi = self.Gi
        return self.m * (Gi[0, 0] * bx + Gi[0, 1] * by), self.m * (Gi[1, 0] * bx + Gi[1, 1] * by)

    def solve(self, c):
        N = self.N
        Gi = self.Gi
        mbar = self.m.mean()
        lap = Gi[0, 0] * self.KX**2 + 2 * Gi[0, 1] * self.KX * self.KY + Gi[1, 1] * self.KY**2

        def L(fv):
            f = fv.reshape(N, N)
            jx, jy = self.flux(self.dx(f), self.dy(f))
            return -(self.dx(jx) + self.dy(jy)).ravel()

        def P(rv):
            rh = np.fft.fft2(rv.reshape(N, N))
            with np.errstate(divide="ignore", invalid="ignore"):
                out = rh / (mbar * lap)
            out[0, 0] = 0
            return np.real(np.fft.ifft2(out)).ravel()

        jx, jy = self.flux(c[0] * np.ones((N, N)), c[1] * np.ones((N, N)))
        rhs = (self.dx(jx) + self.dy(jy)).ravel()
        A = LinearOperator((N * N, N * N), matvec=L, dtype=float)
        M = LinearOperator((N * N, N * N), matvec=P, dtype=float)
        f, info = cg(A, rhs, M=M, rtol=1e-14, atol=0, maxiter=2000)
        assert info == 0, info
        f = f.reshape(N, N)
        f -= f.mean()
        bx, by = c[0] + self.dx(f), c[1] + self.dy(f)
        # residual of d(m * beta) = 0
        jx, jy = self.flux(bx, by)
        res = np.abs(self.dx(jx) + self.dy(jy)).max()
        self.last_res = res
        return bx, by

    def beta(self, c):
        (ax, ay), (bx, by) = self.basis
        return c[0] * ax + c[1] * bx, c[0] * ay + c[1] * by

    def fpair(self, c):
        bx, by = self.beta(c)
        Gi = self.Gi
        e = np.exp(-2 * self.phi)
        F = e * (Gi[0, 0] * bx * bx + 2 * Gi[0, 1] * bx * by + Gi[1, 1] * by * by)
        Fx, Fy = self.dx(F), self.dy(F)
        f1 = (bx * Fy - by * Fx) * e / self.sqrtG
        f2 = -self.m * e * (Gi[0, 0] * Fx * bx + Gi[0, 1] * (Fx * by + Fy * bx) + Gi[1, 1] * Fy * by)
        return F, f1, f2

    def sigma_ratio(self, c):
        F, f1, f2 = self.fpair(c)
        A = np.stack([f1.ravel(), f2.ravel()], axis=1)
        s = np.linalg.svd(A, compute_uv=False)
        Fvar = F.std() / F.mean()
        return s[1] / s[0], Fvar

    def sextic(self, P, Q):
        """Coefficients (in c1^6, c1^5 c2, ..., c2^6) of D_PQ(c) = f1(P) f2(Q) - f2(P) f1(Q), by fitting 7+ samples."""
        th = np.linspace(0, np.pi, 15, endpoint=False)
        vals = []
        for t in th:
            c = (np.cos(t), np.sin(t))
            _, f1, f2 = self.fpair(c)
            vals.append(f1[P] * f2[Q] - f2[P] * f1[Q])
        V = np.array([[np.cos(t) ** (6 - i) * np.sin(t) ** i for i in range(7)] for t in th])
        coef, *_ = np.linalg.lstsq(V, np.array(vals), rcond=None)
        fit = np.abs(V @ coef - np.array(vals)).max()
        return coef, fit


def fourier_field(rng, K, amp, symmetric=None):
    """Random smooth function sum a_k cos(k.x) + b_k sin(k.x), |k_i| <= K; symmetric='x' keeps k_y = 0, etc."""
    terms = []
    for kx in range(-K, K + 1):
        for ky in range(-K, K + 1):
            if (kx, ky) <= (0, 0):
                continue
            if symmetric == "x" and ky != 0:
                continue
            if symmetric == "y" and kx != 0:
                continue
            if symmetric == "x-y" and kx != -ky:
                continue
            if symmetric == "x+y" and kx != ky:
                continue
            a, b = rng.normal(size=2) * amp / (1 + kx * kx + ky * ky)
            terms.append((kx, ky, a, b))

    def f(X, Y):
        out = np.zeros_like(X)
        for kx, ky, a, b in terms:
            out += a * np.cos(kx * X + ky * Y) + b * np.sin(kx * X + ky * Y)
        return out

    return f
