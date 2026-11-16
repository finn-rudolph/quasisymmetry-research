"""R5 numerical experiment (float64, CLAIM level): the per-torus kinematic system (E1), (E2) for symmetry orbits of
trigonometric degree K, as Taylor jets in t at fixed psi, in the null coordinates of the leading frame (Z_K = 0).

Unknowns: Z_k(t) (k = -K..K-1, complex), H_0(t) real, H_k(t) (k = 1..K, complex), polynomials of degree N in t.
Equations (orders 0..N-1 in t):  E1 modes 1..2K,  E2 modes 1..2K,  E2 mode 0 constant (= -2i c, c = 1).
Guards (hinges): top mode Y_K(0) != 0, some mode with index not divisible by K present (minimal period 2 pi; for K = 3
this excludes the triple cover of a circle), size normalisation, and unless 'planar_ok' is given NON-PLANARITY of
the field line through (theta, t) = (0, 0): |det(V, V', V'')| / (|V||V'||V''|) >= 0.05.
Question: do non-planar solutions exist for K = 2 (no: Theorem K2), K = 3 (conjecture: no), K = 1 (yes: control)?
usage: torus_ode.py K N nstarts seed [planar_ok]
"""
import sys
import numpy as np
from scipy.optimize import least_squares
from scipy.signal import convolve2d

K, N, nstarts, seed = (int(a) for a in sys.argv[1:5])
planar_ok = len(sys.argv) > 5
nz = 2*K
nrow = 2*nz + 1 + 2*K
npar = (N + 1)*nrow
kk = np.arange(-K, K + 1)[:, None]
nn = np.arange(1, N + 1)[None, :]

def fields(p):
    p = p.reshape(nrow, N + 1)
    Z = np.zeros((2*K + 1, N + 1), complex)
    Z[:2*K] = p[0:2*nz:2] + 1j*p[1:2*nz:2]          # rows k = -K..K-1; row K stays 0
    H = np.zeros((2*K + 1, N + 1), complex)
    H[K] = p[2*nz]
    Hp = p[2*nz + 1::2] + 1j*p[2*nz + 2::2]          # k = 1..K
    H[K + 1:] = Hp
    H[:K] = np.conj(Hp[::-1])
    Y = np.conj(Z[::-1])
    return Z, Y, H

def resid(p, full=False):
    Z, Y, H = fields(p)
    dZ, dY, dH = Z[:, 1:]*nn, Y[:, 1:]*nn, H[:, 1:]*nn      # t-derivatives, N columns
    e1 = (convolve2d(dZ, dY) + convolve2d(dH, dH))[:, :N]    # rows: modes -2K..2K
    e2 = (convolve2d(dY, kk*Z[:, :N]) + convolve2d(dZ, kk*Y[:, :N]) + 2*convolve2d(dH, kk*H[:, :N]))[:, :N]
    pos = slice(2*K + 1, 4*K + 1)                            # modes 1..2K
    eq = np.concatenate([e1[pos].real.ravel(), e1[pos].imag.ravel(), e2[pos].real.ravel(), e2[pos].imag.ravel(),
                         e2[2*K, 1:].imag, [e2[2*K, 0].imag + 2.0]])
    a0 = np.abs(Z[:, 0])**2 + np.abs(H[:, 0])**2
    size = a0.sum() - a0[K]
    top = abs(Y[2*K, 0])**2
    prim = a0[(np.arange(-K, K + 1) % K) != 0].sum() if K > 1 else 1.0
    V = np.array([dZ.sum(0).real, dZ.sum(0).imag, dH.sum(0).real])       # field line theta = 0
    v0, v1, v2 = V[:, 0], V[:, 1], 2*V[:, 2]
    det = np.linalg.det(np.array([v0, v1, v2]))/(np.linalg.norm(v0)*np.linalg.norm(v1)*np.linalg.norm(v2) + 1e-300)
    g = [Z[K, 0].real, Z[K, 0].imag, H[K, 0].real, size - 1.0, max(0.0, 0.05 - top), max(0.0, 0.05 - prim)]
    if not planar_ok:
        g.append(max(0.0, 0.05 - abs(det)))
    if full:
        return eq, np.array(g), det, V
    return np.concatenate([eq, 10*np.array(g)])

if __name__ == '__main__':
    rng = np.random.default_rng(seed)
    nconv = 0
    for s in range(nstarts):
        p0 = rng.normal(size=(nrow, N + 1))*(0.6**np.arange(N + 1))
        sol = least_squares(resid, p0.ravel(), method='lm', xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=60*npar)
        eq, g, det, V = resid(sol.x, full=True)
        sv = np.linalg.svd(V, compute_uv=False)
        conv = np.abs(eq).max() < 1e-9 and np.abs(g).max() < 1e-9
        nconv += conv
        print(f'start {s}: max|eq| = {np.abs(eq).max():.2e}  max|guard| = {np.abs(g).max():.2e}  |det| = {abs(det):.3f}'
              f'  sv(V, theta=0) = {sv[0]:.2e} {sv[1]:.2e} {sv[2]:.2e}  {"SOLUTION" if conv else ""}', flush=True)
    print(f'K = {K}, N = {N}, {npar} unknowns, {len(resid(np.zeros(npar) + 0.1))} residuals, planar_ok = {planar_ok}: '
          f'{nconv}/{nstarts} starts converged with all guards satisfied')
