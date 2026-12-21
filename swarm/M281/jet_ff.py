"""Per-torus j-jet test on an axisymmetric FORCE-FREE background (M281, linear.md Section 5).
psi = R J1(alpha R) cos(beta Z), F(psi) = lam psi, lam^2 = alpha^2 + beta^2 (Delta* psi = -F F'), O-point at
R = 2.404826/alpha = 1, Z = 0.  Flux label s = psi_max - psi.  Same equations and jet construction as jetk.py.
usage: jet_ff.py n M j s0 beta"""
import sys
import numpy as np
from numpy.polynomial import chebyshev as C
import scipy.linalg as sla
from scipy.special import j0, j1
from math import factorial
ALPHA = 2.404825557695773
R0 = 1.0


def setup(beta):
    lam = np.sqrt(ALPHA**2 + beta**2)
    pmax = R0 * j1(ALPHA * R0)
    G = lambda R, Z: pmax - R * j1(ALPHA * R) * np.cos(beta * Z)
    def Ggrad(R, Z):
        return -ALPHA * R * j0(ALPHA * R) * np.cos(beta * Z), R * j1(ALPHA * R) * beta * np.sin(beta * Z)
    return lam, pmax, G, Ggrad


def flux_map(s, th, beta):
    lam, pmax, G, Gg = setup(beta)
    c, sn = np.cos(th), np.sin(th)
    r = np.sqrt(s / 1.5) * np.ones_like(th)
    for _ in range(80):
        R, Z = R0 + r * c, r * sn
        gR, gZ = Gg(R, Z)
        dr = (G(R, Z) - s) / (gR * c + gZ * sn)
        r = r - dr
        if np.max(np.abs(dr)) < 1e-16:
            break
    R, Z = R0 + r * c, r * sn
    gR, gZ = Gg(R, Z)
    fr = gR * c + gZ * sn
    fth = r * (-gR * sn + gZ * c)
    return r, 1.0 / fr, -fth / fr


def rows_poly(n, M, j, s, th, beta, s0, dref):
    lam, pmax, G, Gg = setup(beta)
    r, r_s, r_th = flux_map(s, th, beta)
    c, sn = np.cos(th), np.sin(th)
    R = R0 + r * c; Z = r * sn
    R_s, R_th = r_s * c, r_th * c - r * sn
    Z_s, Z_th = r_s * sn, r_th * sn + r * c
    det = R_s * Z_th - R_th * Z_s
    gR, gZ = Gg(R, Z)                      # grad of s = pmax - psi, so grad psi = -(gR, gZ)
    psi = pmax - G(R, Z)
    BR, Bp, BZ = -gZ / R, lam * psi / R, gR / R
    Bn = np.sqrt(BR**2 + Bp**2 + BZ**2)
    b = np.stack([BR, Bp, BZ]) / Bn
    gp = np.hypot(gR, gZ)
    nv = np.stack([gR / gp, 0 * gR, gZ / gp])
    ev = np.cross(nv.T, b.T).T
    ms = np.arange(-M, M + 1)
    Em = np.exp(1j * np.outer(th, ms))
    P = s.size
    t = (s - s0) / dref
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


def iota(s0, beta, nth=2048):
    lam, pmax, G, Gg = setup(beta)
    th = np.linspace(0, 2 * np.pi, nth, endpoint=False)
    r, r_s, r_th = flux_map(np.full(nth, s0), th, beta)
    R, Z = R0 + r * np.cos(th), r * np.sin(th)
    gR, gZ = Gg(R, Z)
    dl = np.hypot(r_th * np.cos(th) - r * np.sin(th), r_th * np.sin(th) + r * np.cos(th))
    F = lam * (pmax - G(R, Z))
    return 1.0 / np.mean(F / (R * np.hypot(gR, gZ)) * dl)


def jet_matrix(n, M, j, s0, beta, Ns=16):
    Nq = 2 * (2 * M + 1)
    th = 2 * np.pi * np.arange(Nq) / Nq
    dref, delta = 0.1 * s0, 0.25 * s0
    xs = np.cos(np.pi * (np.arange(Ns) + 0.5) / Ns)
    allrows = [rows_poly(n, M, j, np.full(Nq, s0 + delta * x), th, beta, s0, dref) for x in xs]
    def taylor(q, k):
        arr = np.stack([allrows[i][q] for i in range(Ns)])
        coef = C.chebfit(xs, arr.reshape(Ns, -1), Ns - 1)
        d = C.chebder(coef, k) if k > 0 else coef
        return (C.chebval(0.0, d) * (dref / delta)**k / factorial(k)).reshape(arr.shape[1:])
    blocks = []
    for k in range(j + 1):
        blocks += [taylor(0, k), taylor(1, k)]
    for k in range(j):
        blocks += [taylor(2, k), taylor(3, k)]
    return np.concatenate(blocks, axis=0)


if __name__ == "__main__":
    n, M, j = (int(v) for v in sys.argv[1:4])
    s0, beta = float(sys.argv[4]), float(sys.argv[5])
    sv = sla.svdvals(jet_matrix(n, M, j, s0, beta))[::-1]
    print(f"force-free beta={beta} s0={s0} iota={iota(s0, beta):.5f} n={n} M={M} jet={j}: smallest "
          + " ".join("%.3e" % v for v in sv[:4]) + f" | max {sv[-1]:.2e}", flush=True)
