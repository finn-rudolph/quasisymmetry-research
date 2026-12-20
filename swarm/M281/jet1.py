"""Per-torus 1-jet test of linear QA rigidity (M281, linear.md Section 5).
On the torus psi = psi0, toroidal mode n, unknowns W0(theta), W1(theta) (cylindrical components, Fourier |m| <= M);
W(psi, theta) = W0 + (psi - psi0) W1.  Equations:
   tangential  (sigma b).b, (sigma b).e         at psi0        (no psi-derivatives: involve W0 only)
   their psi-derivative                          at psi0        (involve W0, W1)
   normal      (sigma b).n, div W               at psi0        (involve W0, W1)
with n = grad psi/|grad psi|, e = n x b.  A smooth solution of the full system restricts on every torus to a kernel
vector of this square (6 functions, 6 equations) system.  Trivial kernel on a dense set of tori => rigidity of mode n.
Prints the smallest generalized singular values (W norm: L2 of W0 and of W1 * dpsi_ref).
usage: jet1.py n M psi0 E F0 [Nq]"""
import sys
import numpy as np
import scipy.linalg as sla
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from linqa import flux_map, psi_grad, iota_profile, R0


def rows(n, M, s, th, E, F0, psi0, dref):
    """Rows of [sb.b, sb.e, sb.n, div] at points (s, th) for W = sum_j c_j (s - psi0)^j (j = 0, 1) e^{im theta}."""
    r, r_s, r_th = flux_map(s, th, E)
    c, sn = np.cos(th), np.sin(th)
    R = R0 + r * c; Z = r * sn
    R_s, R_th = r_s * c, r_th * c - r * sn
    Z_s, Z_th = r_s * sn, r_th * sn + r * c
    det = R_s * Z_th - R_th * Z_s
    pR, pZ = psi_grad(R, Z, E)
    BR, Bp, BZ = pZ / R, F0 / R, -pR / R
    Bn = np.sqrt(BR**2 + Bp**2 + BZ**2)
    b = np.stack([BR, Bp, BZ]) / Bn
    gp = np.hypot(pR, pZ)
    nv = np.stack([pR / gp, 0 * pR, pZ / gp])
    ev = np.cross(nv.T, b.T).T
    ms = np.arange(-M, M + 1)
    Em = np.exp(1j * np.outer(th, ms))
    P = s.size
    t = (s - psi0) / dref
    Tk = np.stack([np.ones_like(t), t], axis=1)
    dTk = np.stack([np.zeros_like(t), np.ones_like(t) / dref], axis=1)
    V = (Tk[:, :, None] * Em[:, None, :]).reshape(P, -1)
    Vs = (dTk[:, :, None] * Em[:, None, :]).reshape(P, -1)
    Vth = V * np.tile(1j * ms, 2)[None, :]
    VR = (Z_th[:, None] * Vs - Z_s[:, None] * Vth) / det[:, None]
    VZ = (-R_th[:, None] * Vs + R_s[:, None] * Vth) / det[:, None]
    Nb = V.shape[1]
    iR = (1.0 / R)[:, None]
    inV = 1j * n * V * iR
    Zr = np.zeros_like(V)
    cat = lambda a, b_, c_: np.concatenate([a, b_, c_], axis=1)
    bR, bp, bZ = (x[:, None] for x in b)
    sb = [cat(2 * bR * VR + bp * inV + bZ * VZ, bp * (VR - V * iR), bZ * VR),
          cat(bR * inV + 2 * bp * V * iR, bR * (VR - V * iR) + 2 * bp * inV + bZ * VZ, bZ * inV),
          cat(bR * VZ, bp * VZ, bR * VR + bp * inV + 2 * bZ * VZ)]
    div = cat(VR + V * iR, inV, VZ)
    proj = lambda u: sum(u[i][:, None] * sb[i] for i in range(3))
    return [proj(b), proj(ev), proj(nv), div], cat(V, Zr, Zr), Nb


def jet_matrix(n, M, psi0, E, F0, Nq=None, h=None, dref=None):
    Nq = Nq or 2 * (2 * M + 1)
    th = 2 * np.pi * np.arange(Nq) / Nq
    dref = dref or psi0 * 0.1
    h = h or psi0 * 2e-3
    s0 = np.full(Nq, psi0)
    R0rows, _, Nb = rows(n, M, s0, th, E, F0, psi0, dref)
    # 4th-order central difference in psi of the tangential rows
    D = 0
    for coef, k in ((8, 1), (-8, -1), (-1, 2), (1, -2)):
        rr, _, _ = rows(n, M, np.full(Nq, psi0 + k * h), th, E, F0, psi0, dref)
        D = D + coef * np.concatenate([rr[0], rr[1]], axis=0)
    D = D / (12 * h) * dref
    A = np.concatenate([R0rows[0], R0rows[1], D, R0rows[2], R0rows[3]], axis=0)
    # norm of unknowns: L2 over theta of W0 and W1 (with W1 scaled by dref): the coefficient vector itself
    return A, Nb


if __name__ == "__main__":
    n, M = int(sys.argv[1]), int(sys.argv[2])
    psi0, E, F0 = (float(v) for v in sys.argv[3:6])
    Nq = int(sys.argv[6]) if len(sys.argv) > 6 else None
    A, Nb = jet_matrix(n, M, psi0, E, F0, Nq)
    sv = sla.svdvals(A)
    print(f"n={n} M={M} psi0={psi0} E={E} F0={F0} iota={iota_profile(psi0, E, F0):.5f} "
          f"unknowns={A.shape[1]} rows={A.shape[0]} | max sv {sv[0]:.3e} | smallest:",
          " ".join("%.3e" % v for v in sv[::-1][:6]))
