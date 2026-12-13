"""M182 direct local drift D_b on one Boozer surface (own implementation).

Physical definition: NOTES.md "Derivation of the direct quantity" (same quantity as X166 response (5)).
Field lines: phi = u + t/w, theta = t + N phi + chi0, w = iota - N.  Labels u uniform over one period 2pi/P.
For every line and level y: the well containing the line minimum near the projected minimum, turning points
bracketed on a uniform t grid and refined by bisection + safeguarded Newton on the exact series, quadrature
t = mid - half cos(tau) with Gauss-Legendre in tau, Gauss-Legendre in q per band piece.
Topology check: within the 2pi segment centred on the well, no other sample with B < y; the well minimum is
below y; the crossings are found within that segment. Any failure flags the (piece) as non-simple.
"""
import ctypes
import subprocess
import time
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
SO = HERE / "scratch" / "direct.so"
GRIDS = {"base": (64, 16, 48, 512), "refined": (128, 32, 96, 2048)}
PIECES = ((0.05, 0.15), (0.15, 0.85), (0.85, 0.95))
_lib = None


def lib():
    global _lib
    if _lib is None:
        SO.parent.mkdir(exist_ok=True)
        src = HERE / "direct.c"
        if not SO.exists() or SO.stat().st_mtime < src.stat().st_mtime:
            subprocess.run(["gcc", "-O3", "-march=native", "-fopenmp", "-D_GNU_SOURCE", "-fPIC", "-shared",
                            str(src), "-lm", "-o", str(SO)], check=True)
        c = ctypes.CDLL(str(SO)).evalb
        a = np.ctypeslib.ndpointer(np.float64, flags="C_CONTIGUOUS")
        ai = np.ctypeslib.ndpointer(np.int32, flags="C_CONTIGUOUS")
        ci, cd = ctypes.c_int, ctypes.c_double
        c.argtypes = [ci, ai, ai, a, a, ci, ci, ci, cd, cd, ci, a, a, a, a, a]
        c.restype = None
        _lib = c
    return _lib


class Series:
    """b/B00 along lines, from rows [m, n, C, S] (n full-turn units)."""

    def __init__(self, rows, iota, N, nfp):
        rows = np.asarray(rows, dtype=float)
        m, n, C, S = rows.T
        b00 = C[(m == 0) & (n == 0)]
        if len(b00) != 1 or b00[0] <= 0:
            raise ValueError("need one positive (0,0) row")
        self.b00 = float(b00[0])
        self.N, self.nfp, self.iota = int(N), int(nfp), float(iota)
        self.w = self.iota - self.N
        k = m * self.N - n
        on = (k == 0)
        c1 = rows[(m == 1) & on]
        if len(c1) != 1:
            raise ValueError("no projected first harmonic")
        # first projected harmonic minimum at t=0
        self.chi0 = np.pi - np.angle(c1[0, 2] - 1j * c1[0, 3])
        A = (C - 1j * S) / self.b00 * np.exp(1j * m * self.chi0)
        keep = np.abs(A) > 0
        self.m, self.k, self.A = m[keep], k[keep], A[keep]
        self.on = (self.k == 0)
        self.nu = self.m + self.k / self.w
        self._set(self.A)
        # projected waveform b_s(t)
        self.ms, self.As = self.m[self.on], self.A[self.on]
        tt = np.linspace(-np.pi, np.pi, 8192, endpoint=False)
        bs = self.bs(tt)
        i0, i1 = int(np.argmin(bs)), int(np.argmax(bs))
        h = 2 * np.pi / 8192
        d = lambda x: self.bs(np.array([x]), 1)[0]
        self.t0 = brentq(d, tt[i0] - 2 * h, tt[i0] + 2 * h, xtol=1e-15) if d(tt[i0] - 2 * h) * d(tt[i0] + 2 * h) < 0 else tt[i0]
        self.t1 = brentq(d, tt[i1] - 2 * h, tt[i1] + 2 * h, xtol=1e-15) if d(tt[i1] - 2 * h) * d(tt[i1] + 2 * h) < 0 else tt[i1]
        self.bmin, self.bmax = float(self.bs(np.array([self.t0]))[0]), float(self.bs(np.array([self.t1]))[0])
        # count projected extrema: simple projected well?
        db = self.bs(tt, 1)
        self.proj_extrema = int(np.sum(np.sign(db) != np.sign(np.roll(db, 1))))

    def _set(self, A):
        self.ar = np.ascontiguousarray(A.real)
        self.ai = np.ascontiguousarray(A.imag)
        if np.any(self.m < 0):
            raise ValueError("rows must have m >= 0")
        kp = self.k / self.nfp
        if np.any(kp != np.round(kp)):
            raise ValueError("k off the period lattice")
        self.mi = np.ascontiguousarray(self.m.astype(np.int32))
        self.kpi = np.ascontiguousarray(np.round(kp).astype(np.int32))
        self.mmax, self.kpmin, self.kpmax = int(self.mi.max()), int(self.kpi.min()), int(self.kpi.max())

    def bs(self, t, order=0):
        e = np.exp(1j * np.multiply.outer(t, self.ms)) * (1j * self.ms) ** order
        return (e @ self.As).real

    def eval(self, t, u):
        t = np.ascontiguousarray(np.broadcast_to(t, np.broadcast(t, u).shape), dtype=float)
        u = np.ascontiguousarray(np.broadcast_to(u, t.shape), dtype=float)
        sh = t.shape
        t, u = t.ravel(), u.ravel()
        B, Bt, Bu = (np.empty_like(t) for _ in range(3))
        lib()(len(self.ar), self.mi, self.kpi, self.ar, self.ai, self.mmax, self.kpmin, self.kpmax,
              float(self.nfp), float(self.w), len(t), t, u, B, Bt, Bu)
        return B.reshape(sh), Bt.reshape(sh), Bu.reshape(sh)

    def inv2_mean(self, nth=None, nph=None):
        """Flat mean of b^-2 over the torus (actual field), separable sum."""
        mmax = int(np.abs(self.m).max())
        nn = (self.m * self.N - self.k)  # n
        nmax = int(np.abs(nn).max()) // self.nfp
        nth = nth or max(64, 4 * mmax + 8)
        nph = nph or max(64, 4 * nmax + 8)
        th = 2 * np.pi * np.arange(nth) / nth
        ph = 2 * np.pi * np.arange(nph) / (nph * self.nfp)
        # b = Re sum A e^{i m (theta - chi0)} e^{-i n phi}  (A includes e^{i m chi0})
        A0 = self.A * np.exp(-1j * self.m * self.chi0)
        mu, mi = np.unique(self.m, return_inverse=True)
        nu_, ni = np.unique(nn, return_inverse=True)
        M = np.zeros((len(mu), len(nu_)), complex)
        np.add.at(M, (mi, ni), A0)
        b = (np.exp(1j * np.outer(th, mu)) @ M @ np.exp(-1j * np.outer(nu_, ph))).real
        return float(np.mean(b ** -2)), float(b.min())


def roots(S, u, y, lo, hi, it_bis=8, it_newt=6):
    """Vectorized crossing of B(t,u)=y inside brackets [lo,hi] with sign change."""
    flo = S.eval(lo, u)[0] - y
    for _ in range(it_bis):
        mid = 0.5 * (lo + hi)
        fm = S.eval(mid, u)[0] - y
        same = np.sign(fm) == np.sign(flo)
        lo = np.where(same, mid, lo)
        flo = np.where(same, fm, flo)
        hi = np.where(same, hi, mid)
    t = 0.5 * (lo + hi)
    for _ in range(it_newt):
        B, Bt, _ = S.eval(t, u)
        step = (B - y) / np.where(Bt == 0, 1e-300, Bt)
        tn = t - step
        bad = (tn < lo) | (tn > hi) | ~np.isfinite(tn)
        t = np.where(bad, 0.5 * (lo + hi), tn)
        # keep bracket
        f = S.eval(t, u)[0] - y
        same = np.sign(f) == np.sign(flo)
        lo = np.where(same, t, lo)
        flo = np.where(same, f, flo)
        hi = np.where(same, hi, t)
    return t, np.abs(S.eval(t, u)[0] - y)


def direct(rows, iota, N, nfp, grid="base", pieces=PIECES, scale_off=1.0):
    """Return per-piece D_b^2, P_b, flags, FFT check for b = b_s + scale_off*(b - b_s)."""
    nu_, nq, ntau, nbr = GRIDS[grid] if isinstance(grid, str) else grid
    tic = time.time()
    S = Series(rows, iota, N, nfp)
    if scale_off != 1.0:
        A = S.A.copy()
        A[~S.on] *= scale_off
        S.A = A
        S._set(A)
    w = S.w
    v2, bmin_actual = S.inv2_mean()
    P = 2 * np.pi / nfp
    u = P * np.arange(nu_) / nu_
    # bracketing samples on [t0 - 3pi/2, t0 + 3pi/2]
    ns = int(1.5 * nbr)
    tg = S.t0 - 1.5 * np.pi + 3 * np.pi * np.arange(ns + 1) / ns
    Bg = S.eval(tg[None, :], u[:, None])[0]                       # (nu, ns+1)
    win = np.abs(tg - S.t0) <= 0.5 * np.pi
    imin = np.where(win)[0][np.argmin(Bg[:, win], axis=1)]       # per line
    depth = S.bmax - S.bmin
    xg, wg = leggauss(ntau)
    tau = 0.5 * np.pi * (xg + 1)
    wt = 0.5 * np.pi * wg
    out = dict(w=w, chi0=S.chi0, t0=S.t0, bmin_s=S.bmin, bmax_s=S.bmax, v2=v2, bmin_actual=bmin_actual,
               proj_extrema=S.proj_extrema, nmodes=len(S.A), grid=[nu_, nq, ntau, nbr], pieces=[])
    idx = np.arange(ns + 1)
    for (qa, qb) in pieces:
        xq, wq = leggauss(nq)
        q = qa + (qb - qa) * 0.5 * (xq + 1)
        y = S.bmin + depth * q                                     # levels (b/B00 units)
        wy = depth * (qb - qa) * 0.5 * wq
        Y = y[None, :, None]
        below = Bg[:, None, :] < Y                                 # (nu, nq, ns+1)
        flags = 0
        # left crossing: last index < imin with B >= y ; right: first index > imin with B >= y
        im = imin[:, None]
        notb = ~below
        leftmask = notb & (idx[None, None, :] < im[:, :, None])
        rightmask = notb & (idx[None, None, :] > im[:, :, None])
        haveL = leftmask.any(axis=2)
        haveR = rightmask.any(axis=2)
        iL = np.where(haveL, ns - np.argmax(leftmask[:, :, ::-1], axis=2), 0)
        iR = np.where(haveR, np.argmax(rightmask, axis=2), ns)
        minbelow = below[np.arange(nu_)[:, None], np.arange(nq)[None, :], imin[:, None]]
        ok = haveL & haveR & minbelow
        # other wells in the 2pi segment centred on this one
        tc = 0.5 * (tg[iL] + tg[np.maximum(iR - 1, 0)])
        seg = np.abs(tg[None, None, :] - tc[:, :, None]) < np.pi
        inside = (idx[None, None, :] > iL[:, :, None]) & (idx[None, None, :] < iR[:, :, None])
        other = (below & seg & ~inside).any(axis=2)
        ok &= ~other
        seg_ok = (tg[iR] - tg[iL]) < 2 * np.pi
        ok &= seg_ok
        nbad = int((~ok).sum())
        UU = np.broadcast_to(u[:, None], (nu_, nq))
        YY = np.broadcast_to(y[None, :], (nu_, nq))
        iLc, iRc = np.clip(iL, 0, ns - 1), np.clip(iR, 1, ns)
        tl, el = roots(S, UU, YY, tg[iLc], tg[iLc + 1])
        tr, er = roots(S, UU, YY, tg[iRc - 1], tg[iRc])
        mid, half = 0.5 * (tl + tr), 0.5 * (tr - tl)
        tt = mid[..., None] - half[..., None] * np.cos(tau)
        dt = half[..., None] * np.sin(tau) * wt
        B, _, Bu = S.eval(tt, np.broadcast_to(UU[..., None], tt.shape))
        z2 = 1 - B / YY[..., None]
        clipped = int((z2 <= 0).sum())
        z = np.sqrt(np.maximum(z2, 1e-300))
        T = np.sum(dt / (B * z), axis=-1)
        J = np.sum(dt * z / B, axis=-1)
        C = np.sum(dt * (1 - B / (2 * YY[..., None])) / (B ** 2 * z) * Bu, axis=-1)
        # FFT check of dJ/du = -C (period 2pi/nfp)
        kk = nfp * np.fft.fftfreq(nu_, d=1.0 / nu_)
        dJ = np.fft.ifft(1j * kk[:, None] * np.fft.fft(J, axis=0), axis=0).real
        fft_rel = float(np.sqrt(np.sum((dJ + C) ** 2) / max(np.sum(C ** 2), 1e-300)))
        D2 = float(np.sum(wy * np.mean(C ** 2 / T, axis=0) / y ** 2) / (4 * np.pi * w * w * v2))
        Pb = float(np.sum(wy * np.mean(T, axis=0) / y ** 2) / (4 * np.pi * v2))
        D2fft = float(np.sum(wy * np.mean(dJ ** 2 / T, axis=0) / y ** 2) / (4 * np.pi * w * w * v2))
        out["pieces"].append(dict(band=[qa, qb], D2=D2, P=Pb, D2fft=D2fft, fft_rel=fft_rel, nonsimple=nbad,
                                  root_res=float(max(el.max(), er.max())), clipped=clipped,
                                  min_gap=float(np.min(np.abs(np.diff(y)))) if nq > 1 else 0.0))
    out["seconds"] = time.time() - tic
    return out


if __name__ == "__main__":
    import json
    import sys
    sys.path.insert(0, str(HERE))
    import data
    name = sys.argv[1] if len(sys.argv) > 1 else "NCSX"
    st = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
    grid = sys.argv[3] if len(sys.argv) > 3 else "base"
    r = data.surfaces(name, [st])[0]
    res = direct(r["rows"], r["iota"], r["N"], r["nfp"], grid=grid)
    print(json.dumps(dict(config=name, s=r["s"], **res), indent=1))
