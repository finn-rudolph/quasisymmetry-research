"""Per-torus j-jet test of linear QA (M281, linear.md Section 5).  W = sum_{i<=j} W_i t^i e^{in phi},
t = (psi - psi0)/dref.  Equations: tangential rows (sigma b).b, (sigma b).e and their t-derivatives of order 0..j at
psi0; normal rows (sigma b).n, div W and their t-derivatives of order 0..j-1.  (The k-th t-derivative of a row at
psi0 involves only W_0..W_{k+1} for normal rows and W_0..W_k for tangential rows.)  Taylor coefficients of the
rows in t are computed exactly up to round-off by a Chebyshev fit on Ns nodes in [psi0 - delta, psi0 + delta].
usage: jetk.py n M j psi0 E F0"""
import sys
import numpy as np
from numpy.polynomial import chebyshev as C
import scipy.linalg as sla
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from linqa import flux_map, psi_grad, iota_profile, R0
from math import factorial


def rows_poly(n, M, j, s, th, E, F0, psi0, dref):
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
    Tk = np.stack([t**i for i in range(j + 1)], axis=1)
    dTk = np.stack([(i * t**(i - 1) if i > 0 else 0 * t) / dref for i in range(j + 1)], axis=1)
    V = (Tk[:, :, None] * Em[:, None, :]).reshape(P, -1)
    Vs = (dTk[:, :, None] * Em[:, None, :]).reshape(P, -1)
    Vth = V * np.tile(1j * ms, j + 1)[None, :]
    VR = (Z_th[:, None] * Vs - Z_s[:, None] * Vth) / det[:, None]
    VZ = (-R_th[:, None] * Vs + R_s[:, None] * Vth) / det[:, None]
    iR = (1.0 / R)[:, None]
    inV = 1j * n * V * iR
    cat = lambda a, b_, c_: np.concatenate([a, b_, c_], axis=1)
    bR, bp, bZ = (x[:, None] for x in b)
    sb = [cat(2 * bR * VR + bp * inV + bZ * VZ, bp * (VR - V * iR), bZ * VR),
          cat(bR * inV + 2 * bp * V * iR, bR * (VR - V * iR) + 2 * bp * inV + bZ * VZ, bZ * inV),
          cat(bR * VZ, bp * VZ, bR * VR + bp * inV + 2 * bZ * VZ)]
    div = cat(VR + V * iR, inV, VZ)
    proj = lambda u: sum(u[i][:, None] * sb[i] for i in range(3))
    return [proj(b), proj(ev), proj(nv), div]


def jet_matrix(n, M, j, psi0, E, F0, Nq=None, Ns=24, delta=None, dref=None):
    Nq = Nq or 2 * (2 * M + 1)
    th = 2 * np.pi * np.arange(Nq) / Nq
    dref = dref or psi0 * 0.1
    delta = delta or psi0 * 0.25
    xs = np.cos(np.pi * (np.arange(Ns) + 0.5) / Ns)
    ss = psi0 + delta * xs
    allrows = [rows_poly(n, M, j, np.full(Nq, s_), th, E, F0, psi0, dref) for s_ in ss]
    # Taylor coefficients in t at psi0 (x = 0): d^k/dt^k = (dref/delta)^k d^k/dx^k
    def taylor(q, k):
        arr = np.stack([allrows[i][q] for i in range(Ns)])        # (Ns, Nq, ncol)
        coef = C.chebfit(xs, arr.reshape(Ns, -1), Ns - 1)
        d = C.chebder(coef, k) if k > 0 else coef
        val = C.chebval(0.0, d)
        return (val * (dref / delta)**k / factorial(k)).reshape(arr.shape[1:])
    blocks = []
    for k in range(j + 1):
        blocks += [taylor(0, k), taylor(1, k)]
    for k in range(j):
        blocks += [taylor(2, k), taylor(3, k)]
    return np.concatenate(blocks, axis=0)


if __name__ == "__main__":
    n, M, j = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    psi0, E, F0 = (float(v) for v in sys.argv[4:7])
    A = jet_matrix(n, M, j, psi0, E, F0)
    sv = sla.svdvals(A)
    print(f"n={n} M={M} jet={j} psi0={psi0} E={E} F0={F0} iota={iota_profile(psi0, E, F0):.5f} "
          f"unknowns={A.shape[1]} rows={A.shape[0]} | max {sv[0]:.2e} | smallest:",
          " ".join("%.3e" % v for v in sv[::-1][:6]), flush=True)
