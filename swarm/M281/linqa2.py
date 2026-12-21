"""Memory-lean version of linqa.py (same discretization, same output), for higher resolution.  M281.
usage: linqa2.py n K M [psi1 psi2 E F0] [--vec]   (--vec: save the smallest right singular vectors to scratch)
"""
import sys
import numpy as np
from numpy.polynomial import chebyshev as C
import scipy.linalg as sla
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from linqa import flux_map, psi_grad, iota_profile, R0


def build_lean(n, K, M, psi1, psi2, E, F0, Kq=None, Nq=None):
    Kq = Kq or (3 * K) // 2 + 2
    Nq = Nq or 3 * (2 * M + 1) // 2 + 2
    j = np.arange(Kq)
    x = np.cos(np.pi * (j + 0.5) / Kq)
    s = psi1 + (x + 1) * (psi2 - psi1) / 2
    dxds = 2.0 / (psi2 - psi1)
    th = 2 * np.pi * np.arange(Nq) / Nq
    S, TH = np.meshgrid(s, th, indexing="ij")
    X = np.broadcast_to(x[:, None], S.shape).ravel()
    r, r_s, r_th = flux_map(S.ravel(), TH.ravel(), E)
    th_f = TH.ravel()
    c, sn = np.cos(th_f), np.sin(th_f)
    R = R0 + r * c; Z = r * sn
    R_s, R_th = r_s * c, r_th * c - r * sn
    Z_s, Z_th = r_s * sn, r_th * sn + r * c
    det = R_s * Z_th - R_th * Z_s
    pR, pZ = psi_grad(R, Z, E)
    BR, Bp, BZ = pZ / R, F0 / R, -pR / R
    Bn = np.sqrt(BR**2 + Bp**2 + BZ**2)
    bR, bp, bZ = BR / Bn, Bp / Bn, BZ / Bn
    ms = np.arange(-M, M + 1)
    Tk = C.chebvander(X, K - 1)
    dTk = np.stack([C.chebval(X, C.chebder(np.eye(K)[k])) for k in range(K)], axis=1) * dxds
    Em = np.exp(1j * np.outer(th_f, ms))
    P = S.size
    V = (Tk[:, :, None] * Em[:, None, :]).reshape(P, -1)
    Vs = (dTk[:, :, None] * Em[:, None, :]).reshape(P, -1)
    Vth = V * np.tile(1j * ms, K)[None, :]
    VR = (Z_th[:, None] * Vs - Z_s[:, None] * Vth) / det[:, None]
    VZ = (-R_th[:, None] * Vs + R_s[:, None] * Vth) / det[:, None]
    del Vs, Vth
    Nb = V.shape[1]
    iR = (1.0 / R)[:, None]
    A = np.zeros((4 * P, 3 * Nb), dtype=complex)
    col = lambda k: slice(k * Nb, (k + 1) * Nb)
    row = lambda k: slice(k * P, (k + 1) * P)
    bR_, bp_, bZ_ = bR[:, None], bp[:, None], bZ[:, None]
    inV = 1j * n * V * iR
    # (sigma b)_R = 2bR dR WR + bp(dR Wp + (in WR - Wp)/R) + bZ(dZ WR + dR WZ)
    A[row(0), col(0)] = 2 * bR_ * VR + bp_ * inV + bZ_ * VZ
    A[row(0), col(1)] = bp_ * (VR - V * iR)
    A[row(0), col(2)] = bZ_ * VR
    # (sigma b)_p = bR(dR Wp + (in WR - Wp)/R) + 2bp(in Wp + WR)/R + bZ(dZ Wp + in WZ/R)
    A[row(1), col(0)] = bR_ * inV + 2 * bp_ * V * iR
    A[row(1), col(1)] = bR_ * (VR - V * iR) + 2 * bp_ * inV + bZ_ * VZ
    A[row(1), col(2)] = bZ_ * inV
    # (sigma b)_Z = bR(dR WZ + dZ WR) + bp(dZ Wp + in WZ/R) + 2bZ dZ WZ
    A[row(2), col(0)] = bR_ * VZ
    A[row(2), col(1)] = bp_ * VZ
    A[row(2), col(2)] = bR_ * VR + bp_ * inV + 2 * bZ_ * VZ
    # div = dR WR + WR/R + in Wp/R + dZ WZ
    A[row(3), col(0)] = VR + V * iR
    A[row(3), col(1)] = inV
    A[row(3), col(2)] = VZ
    del VR, VZ, inV
    Rv = sla.qr(V, mode="r")[0][:Nb, :]
    del V
    for k in range(3):
        A[:, col(k)] = sla.solve_triangular(Rv.T, A[:, col(k)].T, lower=True).T
    return A, Rv, dict(P=P, Nb=Nb, R=R, Z=Z, th=th_f, s=S.ravel())


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    n = int(args[0]); K = int(args[1]); M = int(args[2])
    psi1, psi2, E, F0 = (float(v) for v in (args[3:7] if len(args) >= 7 else (0.02, 0.06, 1.3, 1.0)))
    io = [iota_profile(s, E, F0) for s in (psi1, (psi1 + psi2) / 2, psi2)]
    A, Rv, info = build_lean(n, K, M, psi1, psi2, E, F0)
    print(f"n={n} K={K} M={M} shell=[{psi1},{psi2}] E={E} F0={F0} iota(in,mid,out)=" +
          ",".join(f"{v:.5f}" for v in io) + f" unknowns={3*info['Nb']} rows={A.shape[0]}", flush=True)
    if '--vec' in sys.argv:
        Rq = sla.qr(A, mode='r', overwrite_a=True)[0][:A.shape[1], :]
        U, sv, Vh = sla.svd(Rq)
        print("  largest sv: %.3e" % sv[0])
        print("  smallest sv:", " ".join("%.3e" % v for v in sv[::-1][:8]))
        np.savez(f"scratch/M281_vec_n{n}_K{K}_M{M}_F{F0}.npz", sv=sv[::-1][:8], vh=Vh[::-1][:4], Nb=info['Nb'], K=K, M=M)
    else:
        sv = sla.svdvals(A, overwrite_a=True)
        print("  largest sv: %.3e" % sv[0])
        print("  smallest sv:", " ".join("%.3e" % v for v in sv[::-1][:8]))
