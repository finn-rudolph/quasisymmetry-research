"""Fourier-Taylor jets around a circle (R0, Z0): Taylor series in (R - R0, Z - Z0),
toroidal dependence handled per Fourier harmonic exp(i n phi).

Used to linearise the quasisymmetric-MHS system about an axisymmetric seed and
count formal deformations for each toroidal mode number n separately.
Vector components are orthonormal cylindrical (R, phi, Z).  The phi-derivatives
of the fields enter the residual as independent inputs, so that the linearised
operator for harmonic n is  A + i n A_phi  with real matrices A, A_phi.
"""
import numpy as np
import jax
import jax.numpy as jnp
from jax.scipy.signal import convolve

jax.config.update("jax_enable_x64", True)


class Alg2:
    def __init__(self, N, R0, Z0, rho=1.0):
        self.N, self.n, self.rho, self.R0, self.Z0 = N, N + 1, rho, R0, Z0
        i, j = np.meshgrid(np.arange(N + 1), np.arange(N + 1), indexing="ij")
        self.deg = i + j
        self.mask = jnp.asarray(self.deg <= N, dtype=jnp.float64)
        self.ix = [jnp.asarray(a, dtype=jnp.float64) for a in (i, j)]
        self.R = self.const(R0).at[1, 0].set(rho)
        self.Z = self.const(Z0).at[0, 1].set(rho)
        self.invR = self.inv(self.R)

    def const(self, c):
        return jnp.zeros((self.n, self.n)).at[0, 0].set(c)

    def mul(self, a, b):
        return convolve(a, b, mode="full")[: self.n, : self.n] * self.mask

    def d(self, a, axis):
        return jnp.roll(a * self.ix[axis], -1, axis=axis) / self.rho

    def inv(self, a):
        b = self.const(1.0 / a[0, 0])
        for _ in range(int(np.ceil(np.log2(self.N + 1))) + 1):
            b = self.mul(b, self.const(2.0) - self.mul(a, b))
        return b

    def sqrt(self, a):
        b = self.const(jnp.sqrt(a[0, 0]))
        for _ in range(int(np.ceil(np.log2(self.N + 1))) + 2):
            b = 0.5 * (b + self.mul(a, self.inv(b)))
        return b

    def poly(self, c, s):
        out = self.const(c[-1])
        for cj in c[-2::-1]:
            out = self.mul(out, s) + self.const(cj)
        return out

    def dot(self, A, B):
        return sum(self.mul(A[i], B[i]) for i in range(3))

    def cross(self, A, B):
        m = self.mul
        return [m(A[1], B[2]) - m(A[2], B[1]), m(A[2], B[0]) - m(A[0], B[2]), m(A[0], B[1]) - m(A[1], B[0])]

    # cylindrical operators; Bp / sp are the phi-derivatives of B / s
    def div(self, B, Bp):
        return self.mul(self.invR, self.d(self.mul(self.R, B[0]), 0) + Bp[1]) + self.d(B[2], 1)

    def grad(self, s, sp):
        return [self.d(s, 0), self.mul(self.invR, sp), self.d(s, 1)]

    def curl(self, B, Bp):
        iR = self.invR
        return [self.mul(iR, Bp[2]) - self.d(B[1], 1),
                self.d(B[0], 1) - self.d(B[2], 0),
                self.mul(iR, self.d(self.mul(self.R, B[1]), 0) - Bp[0])]


class Pack2:
    """y = (B_R, B_phi, B_Z, psi) coefficients of degree <= N (all, including constants)."""

    def __init__(self, alg):
        self.alg = alg
        self.idx = np.argwhere(alg.deg <= alg.N)
        self.ie = np.argwhere(alg.deg <= alg.N - 1)
        self.m = len(self.idx)
        self.ny = 4 * self.m
        self.degy = np.tile(alg.deg[tuple(self.idx.T)], 4)

    def unpack(self, y):
        f = lambda v: jnp.zeros((self.alg.n,) * 2).at[tuple(self.idx.T)].set(v)
        return [f(y[i * self.m:(i + 1) * self.m]) for i in range(4)]

    def pack(self, fields):
        return jnp.concatenate([a[tuple(self.idx.T)] for a in fields])

    def eq(self, tensors):
        return jnp.concatenate([t[tuple(self.ie.T)] for t in tensors])


def residual_qs(pk, y, yp, c):
    """E1, E2, E3 of pjets.System in cylindrical components; yp = d(y)/dphi; c = Taylor coeffs of C(psi),
    with D = C' (true for the Solov'ev seeds used here, whose pressure is linear in the poloidal flux;
    the profiles are not perturbed for toroidal mode numbers n != 0, so nothing is lost there)."""
    A = pk.alg
    BR, Bph, BZ, psi = pk.unpack(y)
    BRp, Bphp, BZp, psip = pk.unpack(yp)
    B, Bp = [BR, Bph, BZ], [BRp, Bphp, BZp]
    g = A.grad(psi, psip)
    b2 = A.dot(B, B)
    J = A.curl(B, Bp)
    C = A.poly(c, psi)
    dC = A.poly(c[1:] * jnp.arange(1, len(c)), psi)
    gxB = A.cross(g, B)
    E3 = [A.mul(b2, J[i]) + A.mul(C, B[i]) + gxB[i] + A.mul(A.mul(dC, b2), B[i]) for i in range(3)]
    return pk.eq([A.div(B, Bp), A.dot(B, g)] + E3)


def residual_mhs(pk, y, yp):
    A = pk.alg
    BR, Bph, BZ, psi = pk.unpack(y)
    BRp, Bphp, BZp, psip = pk.unpack(yp)
    B, Bp = [BR, Bph, BZ], [BRp, Bphp, BZp]
    g = A.grad(psi, psip)
    JxB = A.cross(A.curl(B, Bp), B)
    return pk.eq([A.div(B, Bp)] + [JxB[i] - g[i] for i in range(3)])


def seed_solovev(alg, c1, c2, c3, c4, I0):
    """Psi = c1 R^4/8 + c2 Z^2/2 + c3 R^2 + c4 (R^4 - 4 R^2 Z^2); p = -c1 Psi; I^2 = I0^2 - 2 c2 Psi."""
    A = alg
    R2 = A.mul(A.R, A.R)
    Z2 = A.mul(A.Z, A.Z)
    R4 = A.mul(R2, R2)
    Psi = c1 / 8 * R4 + c2 / 2 * Z2 + c3 * R2 + c4 * (R4 - 4 * A.mul(R2, Z2))
    I = A.sqrt(A.const(I0**2) - 2 * c2 * Psi)
    BR = A.mul(A.invR, A.d(Psi, 1))
    BZ = -A.mul(A.invR, A.d(Psi, 0))
    Bph = A.mul(A.invR, I)
    psi = -c1 * Psi
    psi = psi - A.const(psi[0, 0])
    return [BR, Bph, BZ, psi]
