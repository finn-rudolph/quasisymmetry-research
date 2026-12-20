"""Chunked Gram-matrix version of the linear QA test (M281): same equations and discretization as linqa.py, but
assembles G = A^H A and the L2 Gram matrix of W in chunks of collocation points and solves the generalized Hermitian
eigenproblem G x = lam N x for the smallest lam = sv^2.  Fits K = M = 32 in < 3 GB.
usage: linqa3.py n K M psi1 psi2 E F0 [--save]   (--save: write the lowest eigenvectors to scratch/)"""
import sys
import numpy as np
from numpy.polynomial import chebyshev as C
import scipy.linalg as sla
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from linqa import flux_map, psi_grad, iota_profile, R0


def chunk_rows(n, K, M, S, TH, X, dxds, E, F0):
    r, r_s, r_th = flux_map(S, TH, E)
    c, sn = np.cos(TH), np.sin(TH)
    R = R0 + r * c; Z = r * sn
    R_s, R_th = r_s * c, r_th * c - r * sn
    Z_s, Z_th = r_s * sn, r_th * sn + r * c
    det = R_s * Z_th - R_th * Z_s
    pR, pZ = psi_grad(R, Z, E)
    BR, Bp, BZ = pZ / R, F0 / R, -pR / R
    Bn = np.sqrt(BR**2 + Bp**2 + BZ**2)
    bR, bp, bZ = (BR / Bn)[:, None], (Bp / Bn)[:, None], (BZ / Bn)[:, None]
    ms = np.arange(-M, M + 1)
    Tk = C.chebvander(X, K - 1)
    dTk = np.stack([C.chebval(X, C.chebder(np.eye(K)[k])) for k in range(K)], axis=1) * dxds
    Em = np.exp(1j * np.outer(TH, ms))
    P = S.size
    V = (Tk[:, :, None] * Em[:, None, :]).reshape(P, -1)
    Vs = (dTk[:, :, None] * Em[:, None, :]).reshape(P, -1)
    Vth = V * np.tile(1j * ms, K)[None, :]
    VR = (Z_th[:, None] * Vs - Z_s[:, None] * Vth) / det[:, None]
    VZ = (-R_th[:, None] * Vs + R_s[:, None] * Vth) / det[:, None]
    Nb = V.shape[1]
    iR = (1.0 / R)[:, None]
    inV = 1j * n * V * iR
    A = np.zeros((4 * P, 3 * Nb), dtype=complex)
    col = lambda k: slice(k * Nb, (k + 1) * Nb)
    row = lambda k: slice(k * P, (k + 1) * P)
    A[row(0), col(0)] = 2 * bR * VR + bp * inV + bZ * VZ
    A[row(0), col(1)] = bp * (VR - V * iR)
    A[row(0), col(2)] = bZ * VR
    A[row(1), col(0)] = bR * inV + 2 * bp * V * iR
    A[row(1), col(1)] = bR * (VR - V * iR) + 2 * bp * inV + bZ * VZ
    A[row(1), col(2)] = bZ * inV
    A[row(2), col(0)] = bR * VZ
    A[row(2), col(1)] = bp * VZ
    A[row(2), col(2)] = bR * VR + bp * inV + 2 * bZ * VZ
    A[row(3), col(0)] = VR + V * iR
    A[row(3), col(1)] = inV
    A[row(3), col(2)] = VZ
    return A, V


def gram(n, K, M, psi1, psi2, E, F0, Kq=None, Nq=None, chunk=400):
    Kq = Kq or (3 * K) // 2 + 2
    Nq = Nq or 3 * (2 * M + 1) // 2 + 2
    j = np.arange(Kq)
    x = np.cos(np.pi * (j + 0.5) / Kq)
    s = psi1 + (x + 1) * (psi2 - psi1) / 2
    th = 2 * np.pi * np.arange(Nq) / Nq
    S, TH = np.meshgrid(s, th, indexing="ij")
    X = np.broadcast_to(x[:, None], S.shape).ravel()
    S, TH = S.ravel(), TH.ravel()
    Nb = K * (2 * M + 1)
    G = np.zeros((3 * Nb, 3 * Nb), dtype=complex)
    N1 = np.zeros((Nb, Nb), dtype=complex)
    for i0 in range(0, S.size, chunk):
        sl = slice(i0, i0 + chunk)
        A, V = chunk_rows(n, K, M, S[sl], TH[sl], X[sl], 2.0 / (psi2 - psi1), E, F0)
        G += A.conj().T @ A
        N1 += V.conj().T @ V
    N = sla.block_diag(N1, N1, N1)
    return G, N, Nb


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    n, K, M = int(args[0]), int(args[1]), int(args[2])
    psi1, psi2, E, F0 = (float(v) for v in args[3:7])
    io = [iota_profile(s, E, F0) for s in (psi1, (psi1 + psi2) / 2, psi2)]
    G, N, Nb = gram(n, K, M, psi1, psi2, E, F0)
    lam, vec = sla.eigh(G, N, subset_by_index=[0, 7], overwrite_a=True, overwrite_b=True)
    sv = np.sqrt(np.maximum(lam, 0))
    print(f"n={n} K={K} M={M} shell=[{psi1},{psi2}] E={E} F0={F0} iota(in,mid,out)=" +
          ",".join(f"{v:.5f}" for v in io) + f" unknowns={3*Nb}")
    print("  smallest sv:", " ".join("%.4e" % v for v in sv))
    if '--save' in sys.argv:
        np.savez(f"scratch/M281_eig_n{n}_K{K}_M{M}_F{F0}.npz", sv=sv, vec=vec[:, :4], K=K, M=M, Nb=Nb,
                 psi1=psi1, psi2=psi2, E=E, F0=F0, n=n)
