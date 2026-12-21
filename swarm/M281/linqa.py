"""Linear QA rigidity test on a shell of an axisymmetric Solov'ev equilibrium (M281).

First-order QS deformations of an axisymmetric equilibrium, toroidal mode n != 0, are the solutions W e^{in phi} of
    div W = 0,   sigma(W) b = 0,   sigma = grad W + grad W^T,  b = B/|B|          (linear.md, Section 1)
on the shell psi1 < psi < psi2.  Rigid motions: n = 0 (rotation about z, translation along z: 2) and n = +-1
(one complex translation and one complex rotation each).  This script discretizes W in flux coordinates
(s = psi, theta geometric), Chebyshev in s and Fourier in theta, collocates the four equations at Gauss-Chebyshev x
uniform points, and prints the smallest singular values of the weighted collocation matrix, normalized by the
L2 norm of W on the same grid (generalized SVD via QR of the value matrix).

Background: psi = R^2 Z^2 / E^2 + (R^2 - R0^2)^2 / 4 [+ DELTA (R^2 - 1) Z, env M281_DELTA], F = F0 (Grad-Shafranov with p' = -(2 + 2/E^2), FF' = 0).
usage: linqa.py n K M [psi1 psi2 E F0]
"""
import sys
import numpy as np
from numpy.polynomial import chebyshev as C
import scipy.linalg as sla

R0 = 1.0
# optional up-down asymmetric homogeneous term DELTA * (R^2 - 1) Z (Delta* of it vanishes; axis stays at (1, 0))
import os
DELTA = float(os.environ.get("M281_DELTA", "0"))


def psi_fun(R, Z, E):
    return R**2 * Z**2 / E**2 + (R**2 - R0**2)**2 / 4 + DELTA * (R**2 - R0**2) * Z


def psi_grad(R, Z, E):
    pR = 2 * R * Z**2 / E**2 + R * (R**2 - R0**2) + 2 * DELTA * R * Z
    pZ = 2 * R**2 * Z / E**2 + DELTA * (R**2 - R0**2)
    return pR, pZ


def psi_hess(R, Z, E):
    pRR = 2 * Z**2 / E**2 + 3 * R**2 - R0**2
    pRZ = 4 * R * Z / E**2
    pZZ = 2 * R**2 / E**2
    return pRR, pRZ, pZZ


def flux_map(s, th, E):
    """r(s, theta) with psi(R0 + r cos th, r sin th) = s, and derivatives."""
    c, sn = np.cos(th), np.sin(th)
    r = np.sqrt(s) * np.ones_like(th)
    for _ in range(60):
        R, Z = R0 + r * c, r * sn
        pR, pZ = psi_grad(R, Z, E)
        f = psi_fun(R, Z, E) - s
        fr = pR * c + pZ * sn
        dr = f / fr
        r = r - dr
        if np.max(np.abs(dr)) < 1e-16:
            break
    R, Z = R0 + r * c, r * sn
    pR, pZ = psi_grad(R, Z, E)
    fr = pR * c + pZ * sn
    fth = r * (-pR * sn + pZ * c)
    r_s = 1.0 / fr
    r_th = -fth / fr
    return r, r_s, r_th


def iota_profile(s, E, F0, nth=2048):
    """iota(s) = (1/2pi) * dPsi_pol/dPhi_tor via the line integral q = (1/2pi) oint F/(R |grad psi|) dl."""
    th = np.linspace(0, 2 * np.pi, nth, endpoint=False)
    r, r_s, r_th = flux_map(s, th, E)
    R, Z = R0 + r * np.cos(th), r * np.sin(th)
    pR, pZ = psi_grad(R, Z, E)
    gp = np.hypot(pR, pZ)
    dl = np.hypot(r_th * np.cos(th) - r * np.sin(th), r_th * np.sin(th) + r * np.cos(th))
    q = np.mean(F0 / (R * gp) * dl)  # (1/2pi) * integral over 2pi dtheta
    return 1.0 / q


def build(n, K, M, psi1, psi2, E, F0, Kq=None, Nq=None):
    Kq = Kq or (3 * K) // 2 + 2
    Nq = Nq or 3 * (2 * M + 1) // 2 + 2
    # Gauss-Chebyshev points in x
    j = np.arange(Kq)
    x = np.cos(np.pi * (j + 0.5) / Kq)
    s = psi1 + (x + 1) * (psi2 - psi1) / 2
    dxds = 2.0 / (psi2 - psi1)
    th = 2 * np.pi * np.arange(Nq) / Nq
    S, TH = np.meshgrid(s, th, indexing="ij")
    X = np.broadcast_to(x[:, None], S.shape)
    r, r_s, r_th = flux_map(S.ravel(), TH.ravel(), E)
    th_f = TH.ravel()
    c, sn = np.cos(th_f), np.sin(th_f)
    R = R0 + r * c
    Z = r * sn
    R_s, R_th = r_s * c, r_th * c - r * sn
    Z_s, Z_th = r_s * sn, r_th * sn + r * c
    det = R_s * Z_th - R_th * Z_s
    # [d_R, d_Z] = J^{-T} [d_s, d_th] with J = [[R_s, R_th], [Z_s, Z_th]]
    # d_s = R_s dR + Z_s dZ, d_th = R_th dR + Z_th dZ  ->  dR = ( Z_th d_s - Z_s d_th)/det, dZ = (-R_th d_s + R_s d_th)/det
    pR, pZ = psi_grad(R, Z, E)
    BR, Bphi, BZ = pZ / R, F0 / R, -pR / R
    Bn = np.sqrt(BR**2 + Bphi**2 + BZ**2)
    b = np.stack([BR / Bn, Bphi / Bn, BZ / Bn])  # (3, P)
    # basis
    ks = np.arange(K)
    ms = np.arange(-M, M + 1)
    Tk = np.stack([C.chebval(X.ravel(), np.eye(K)[k]) for k in ks], axis=1)  # (P, K)
    dTk = np.stack([C.chebval(X.ravel(), C.chebder(np.eye(K)[k])) for k in ks], axis=1) * dxds
    Em = np.exp(1j * np.outer(th_f, ms))  # (P, 2M+1)
    P = S.size
    V = (Tk[:, :, None] * Em[:, None, :]).reshape(P, -1)
    Vs = (dTk[:, :, None] * Em[:, None, :]).reshape(P, -1)
    Vth = (Tk[:, :, None] * (1j * ms[None, :] * Em)[:, None, :]).reshape(P, -1)
    VR = (Z_th[:, None] * Vs - Z_s[:, None] * Vth) / det[:, None]
    VZ = (-R_th[:, None] * Vs + R_s[:, None] * Vth) / det[:, None]
    Nb = V.shape[1]
    Z0 = np.zeros_like(V)
    # W = (W_R, W_phi, W_Z) = V a_R, V a_phi, V a_Z ; build grad tensor T[i][j] as (P, 3Nb) blocks
    blk = lambda a, b_, c_: np.concatenate([a, b_, c_], axis=1)
    iR = 1.0 / R[:, None]
    T = [[None] * 3 for _ in range(3)]
    # row i = R (d_R)
    T[0][0] = blk(VR, Z0, Z0); T[0][1] = blk(Z0, VR, Z0); T[0][2] = blk(Z0, Z0, VR)
    # row i = phi: (1/R)(d_phi W + e_phi-connection): (in W_R - W_phi)/R, (in W_phi + W_R)/R, in W_Z / R
    T[1][0] = blk(1j * n * V * iR, -V * iR, Z0)
    T[1][1] = blk(V * iR, 1j * n * V * iR, Z0)
    T[1][2] = blk(Z0, Z0, 1j * n * V * iR)
    # row i = Z
    T[2][0] = blk(VZ, Z0, Z0); T[2][1] = blk(Z0, VZ, Z0); T[2][2] = blk(Z0, Z0, VZ)
    rows = []
    for jj in range(3):
        acc = 0
        for ii in range(3):
            acc = acc + b[ii][:, None] * (T[ii][jj] + T[jj][ii])
        rows.append(acc)
    div = T[0][0] + T[1][1] + T[2][2]
    rows.append(div)
    # weights: Gauss-Chebyshev in x (uniform pi/Kq with weight 1/sqrt(1-x^2)), uniform in theta
    A = np.concatenate(rows, axis=0)
    Vall = np.concatenate([blk(V, Z0, Z0), blk(Z0, V, Z0), blk(Z0, Z0, V)], axis=0)
    info = dict(R=R, Z=Z, P=P, Nb=Nb, Kq=Kq, Nq=Nq)
    return A, Vall, info


def gsvd_small(A, Vall, nsmall=8):
    # Generalized singular values min ||A a|| / ||V a||: QR of V (full column rank), then SVD of A R^{-1}.
    Rv = sla.qr(Vall, mode="r", overwrite_a=False)[0][: Vall.shape[1], :]
    # scale A by its typical size so that the numbers are relative
    Ar = sla.solve_triangular(Rv.T, A.T, lower=True).T  # A R^{-1}
    sv = sla.svdvals(Ar)
    return sv[::-1][:nsmall], sv[0]


if __name__ == "__main__":
    n = int(sys.argv[1]); K = int(sys.argv[2]); M = int(sys.argv[3])
    psi1, psi2, E, F0 = (float(v) for v in (sys.argv[4:8] if len(sys.argv) >= 8 else (0.02, 0.06, 1.3, 1.0)))
    io = [iota_profile(s, E, F0) for s in (psi1, (psi1 + psi2) / 2, psi2)]
    A, Vall, info = build(n, K, M, psi1, psi2, E, F0)
    small, big = gsvd_small(A, Vall)
    print(f"n={n} K={K} M={M} shell=[{psi1},{psi2}] E={E} F0={F0} iota(in,mid,out)=" +
          ",".join(f"{v:.5f}" for v in io) + f" unknowns={3*info['Nb']} rows={A.shape[0]}")
    print("  largest sv: %.3e" % big)
    print("  smallest sv:", " ".join("%.3e" % v for v in small))
