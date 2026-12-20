"""Referee's independent engine for M281's per-torus jet test (linear.md Sec. 5).

Independent of the lane's jetk.py from the equations on:
  * covariant formulation: (L_W g)_{ab} = W^c d_c g_ab + g_cb d_a W^c + g_ac d_b W^c in coordinates (t, theta, phi),
    contravariant unknowns W^t, W^theta, W^phi (the lane: cylindrical physical components, Cartesian-type gradient);
  * a different poloidal angle: the geometric angle about (RC, 0), RC != 1 by default (the lane: about the axis R=1);
  * exact truncated power series in t (series reversion of psi along rays; the lane: Chebyshev fits in psi);
  * a different but equivalent row basis: sigma(B,B), sigma(B,d_theta) [tangential], sigma(B,d_t), sqrt(g) div W
    [normal], with B rescaled by a nonvanishing factor (only the direction enters).
  * L2-type normalisation: unknowns are Fourier coefficients (physical scale), rows are divided by sqrt(Ntheta) at a
    FIXED collocation grid, so the smallest singular value is nonincreasing in M (nested trial spaces).
The j-jet system: tangential rows vanish to order j in t, normal rows to order j-1 (t = (psi - psi0)/h).
Backgrounds: Solov'ev psi = R^2 Z^2/E^2 + (R^2-1)^2/4, F = F0;  force-free psi = R J1(alpha R) cos(beta Z), F = lam psi.
usage: jet_indep.py sol  n M j psi0 E F0  [RC] [NTH]
       jet_indep.py ff   n M j s0 beta    [RC] [NTH]
prints the 6 smallest singular values."""
import sys
import numpy as np
import sympy as sp
import scipy.linalg as sla
from math import comb, factorial

# ---------------------------------------------------------------- truncated power series in t (arrays (K+1, Nth))
def smul(a, b):
    K = a.shape[0] - 1
    out = np.zeros(np.broadcast_shapes(a.shape, b.shape), dtype=np.result_type(a, b))
    for i in range(K + 1):
        out[i:] += a[i] * b[: K + 1 - i]
    return out


def sdt(a):                       # d/dt, keeps length (top coefficient becomes 0)
    out = np.zeros_like(a)
    for k in range(a.shape[0] - 1):
        out[k] = (k + 1) * a[k + 1]
    return out


def dth(f):                        # spectral d/dtheta along the last axis
    N = f.shape[-1]
    ks = np.fft.fftfreq(N, 1.0 / N)
    if N % 2 == 0:
        ks[N // 2] = 0
    return np.real(np.fft.ifft(1j * ks * np.fft.fft(f, axis=-1), axis=-1))


def background(kind, pars):
    R, Z = sp.symbols('R Z', real=True)
    if kind == 'sol':
        E, F0 = pars
        psi = R**2 * Z**2 / E**2 + (R**2 - 1)**2 / 4
        Ffun = lambda P: F0 + 0 * P
        sgn = 1.0
    else:
        beta, = pars
        alpha = 2.404825557695773
        lam = np.sqrt(alpha**2 + beta**2)
        psi = -R * sp.besselj(1, alpha * R) * sp.cos(beta * Z)     # minus: increases outward from the O-point
        Ffun = lambda P: -lam * P                                   # F = lam * (R J1 cos) = -lam * psi
        sgn = 1.0
    return R, Z, psi, Ffun, sgn


def build(kind, pars, n, M, j, psi0, RC=1.05, NTH=512):
    K = j + 4                                  # series order kept for rho
    R_, Z_, psi, Ffun, _ = background(kind, pars)
    if kind == 'ff':
        psi_axis = float(psi.subs({R_: 1.0, Z_: 0.0}))
        psi = psi - psi_axis
    L = K + 1
    der = {}
    for a in range(L + 1):
        for b in range(L + 1 - a):
            der[(a, b)] = sp.lambdify((R_, Z_), sp.diff(psi, R_, a, Z_, b), modules=['numpy', 'scipy'])
    th = 2 * np.pi * np.arange(NTH) / NTH
    c, s = np.cos(th), np.sin(th)
    f = lambda rho: der[(0, 0)](RC + rho * c, rho * s) * np.ones_like(th)
    # rho_0 by Newton on psi(RC + rho c, rho s) = psi0
    rho = np.sqrt(psi0) * np.ones_like(th)
    for _ in range(100):
        Rr, Zr = RC + rho * c, rho * s
        fr = der[(1, 0)](Rr, Zr) * c + der[(0, 1)](Rr, Zr) * s
        d = (f(rho) - psi0) / fr
        rho = rho - d
        if np.max(np.abs(d)) < 1e-15:
            break
    Rr, Zr = RC + rho * c, rho * s
    # Taylor coefficients of f in rho at rho_0
    fl = []
    for l in range(L + 1):
        acc = np.zeros_like(th)
        for a in range(l + 1):
            acc = acc + comb(l, a) * c**a * s**(l - a) * der[(a, l - a)](Rr, Zr) * np.ones_like(th)
        fl.append(acc / factorial(l))
    h = 2 * psi0                                # t = (psi - psi0)/(2 psi0) ~ (normal distance)/(minor radius)
    # series reversion: sum_{l>=1} fl[l] delta^l = h t
    delta = np.zeros((K + 1, NTH))
    ht = np.zeros((K + 1, NTH)); ht[1] = h
    for _ in range(K + 2):
        acc = np.zeros((K + 1, NTH))
        p = delta.copy()
        for l in range(2, L + 1):
            p = smul(p, delta)
            acc += fl[l] * p
        delta = (ht - acc) / fl[1]
    rs = delta.copy(); rs[0] = rho
    # check: psi along a ray at small t
    tt = 1e-3
    rr = sum(rs[k] * tt**k for k in range(K + 1))
    chk = np.max(np.abs(f(rr) - psi0 - h * tt)) / (h * tt)
    # geometry series
    cS, sS = c[None, :], s[None, :]
    Rs = rs * cS; Rs[0] += RC
    Zs = rs * sS
    Rt, Zt = sdt(Rs), sdt(Zs)
    Rth, Zth = dth(Rs), dth(Zs)
    gtt = smul(Rt, Rt) + smul(Zt, Zt)
    gtth = smul(Rt, Rth) + smul(Zt, Zth)
    gthth = smul(Rth, Rth) + smul(Zth, Zth)
    gpp = smul(Rs, Rs)
    D = smul(Rt, Zth) - smul(Rth, Zt)
    sqg = smul(Rs, D)
    # psi series = psi0 + h t; F series
    psis = np.zeros((K + 1, NTH)); psis[0] = psi0; psis[1] = h
    if kind == 'ff':
        psis_full = psis.copy(); psis_full[0] += psi_axis   # physical psi = (-R J1 cos) value
        Fs = Ffun(psis_full)
    else:
        Fs = Ffun(psis)
    # rescaled contravariant B: Bhat = R^3 D * B = (0, -h R^2, F R D)
    Bth = -h * gpp
    Bph = smul(Fs, smul(Rs, D))
    # metric derivatives
    g = {('t', 't'): gtt, ('t', 'h'): gtth, ('h', 't'): gtth, ('h', 'h'): gthth, ('p', 'p'): gpp}
    G = lambda a, b: g.get((a, b), np.zeros_like(gtt))
    dG = lambda cdir, a, b: sdt(G(a, b)) if cdir == 't' else (dth(G(a, b)) if cdir == 'h' else np.zeros_like(gtt))
    Bup = {'t': np.zeros_like(gtt), 'h': Bth, 'p': Bph}
    Bdn = {a: sum(smul(G(a, b), Bup[b]) for b in 'thp') for a in 'thp'}
    # sigma_a = W^c P_ac + Bdn_c d_a W^c + g_ac (Bth d_th W^c + in Bph W^c)
    # coefficient series for each row r and component c: (C0, Ct, Cth) multiplying W, d_t W, d_th W
    Z0 = np.zeros_like(gtt, dtype=complex)
    def sigma_coefs(a, cc):
        P = sum(smul(Bup[b], dG(cc, a, b)) for b in 'thp')
        C0 = P.astype(complex) + 0j
        Ct = Z0.copy(); Cth = Z0.copy()
        if a == 't':
            Ct = Ct + Bdn[cc]
        elif a == 'h':
            Cth = Cth + Bdn[cc]
        else:
            C0 = C0 + 1j * n * Bdn[cc]
        Cth = Cth + smul(G(a, cc), Bth)
        C0 = C0 + 1j * n * smul(G(a, cc), Bph)
        return [C0, Ct, Cth]
    rows = {}
    for cc in 'thp':
        sth = sigma_coefs('h', cc)
        sph = sigma_coefs('p', cc)
        stt = sigma_coefs('t', cc)
        T1 = [smul(Bth, x) + smul(Bph, y) for x, y in zip(sth, sph)]
        rows[('T1', cc)] = T1
        rows[('T2', cc)] = sth
        rows[('N1', cc)] = stt
    # sqrt(g) div W = sqg d_t W^t + (d_t sqg) W^t + sqg d_th W^h + (d_th sqg) W^h + in sqg W^p
    rows[('N2', 't')] = [sdt(sqg) + 0j, sqg + 0j, Z0.copy()]
    rows[('N2', 'h')] = [dth(sqg) + 0j, Z0.copy(), sqg + 0j]
    rows[('N2', 'p')] = [1j * n * sqg, Z0.copy(), Z0.copy()]
    # normalise each row by a theta-only factor (value at t = 0) -> rows O(1)
    norm = {}
    for rname in ('T1', 'T2', 'N1', 'N2'):
        mx = np.zeros(NTH)
        for cc in 'thp':
            for C_ in rows[(rname, cc)]:
                mx = np.maximum(mx, np.abs(C_[0]))
        norm[rname] = mx
    # unknown scaling: physical-size components W^t * |grad t|^-1 ~ W_nu ; rho0 W^theta ; R W^phi
    rho0 = np.mean(rho)
    uscale = {'t': 1.0, 'h': 1.0 / rho0, 'p': 1.0 / RC}
    ms = np.arange(-M, M + 1)
    Em = np.exp(1j * np.outer(th, ms))       # (NTH, 2M+1)
    blocks = []
    orders = [('T1', range(j + 1)), ('T2', range(j + 1)), ('N1', range(j)), ('N2', range(j))]
    for rname, ks in orders:
        for k in ks:
            cols = []
            for cc in 'thp':
                C0, Ct, Cth = rows[(rname, cc)]
                for i in range(j + 1):
                    col = np.zeros((NTH, ms.size), dtype=complex)
                    if k - i >= 0:
                        col += (C0[k - i][:, None] + Cth[k - i][:, None] * 1j * ms[None, :]) * Em
                    if i >= 1 and k - i + 1 >= 0:
                        col += (Ct[k - i + 1][:, None] * i) * Em
                    cols.append(col * uscale[cc] / norm[rname][:, None])
            blocks.append(np.concatenate(cols, axis=1))
    A = np.concatenate(blocks, axis=0) / np.sqrt(NTH)
    geo = dict(Rs=Rs, Zs=Zs, D=D, th=th, uscale=uscale, ms=ms, K=K)
    return A, chk, geo


if __name__ == '__main__':
    kind = sys.argv[1]
    if kind == 'sol':
        n, M, j = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        psi0, E, F0 = (float(v) for v in sys.argv[5:8]); pars = (E, F0); rest = sys.argv[8:]
    else:
        n, M, j = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        psi0, beta = float(sys.argv[5]), float(sys.argv[6]); pars = (beta,); rest = sys.argv[7:]
    RC = float(rest[0]) if len(rest) > 0 else 1.05
    NTH = int(rest[1]) if len(rest) > 1 else 512
    A, chk, geo = build(kind, pars, n, M, j, psi0, RC, NTH)
    sv = sla.svdvals(A)
    print(f"{kind} pars={pars} psi0={psi0} RC={RC} NTH={NTH} n={n} M={M} j={j} shape={A.shape} series_chk={chk:.1e} "
          f"| max {sv[0]:.3e} | smallest: " + " ".join("%.3e" % v for v in sv[::-1][:6]), flush=True)
