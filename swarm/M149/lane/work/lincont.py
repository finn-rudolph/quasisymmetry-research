"""Search by continuation for real helices at which the linear test of Proposition 8 fails (float exploration).

Seven real functions G = (Re lambda, Re alpha, Im alpha, Pr . r5) of the helix z = (t, cR, cI, omF, omG, lFG, lGG)
(omega = 1), where lambda is the tracked eigenvalue of dD, alpha = dR0.v normalised, r5 the level-5 residual of
work/linper.py and Pr a fixed random 4 x 6 matrix.  The test fails at z iff G(z) = 0 (lambda = i nu).  The curve
{G_1 = ... = G_6 = 0} is followed by a predictor-corrector method and sign changes of G_7 are refined by Newton.

    python3 -u work/lincont.py SEED NPATHS NSTEPS
"""
import sys; sys.path.insert(0, 'work')
import time
import numpy as np, num, linper as LP, hopf_lib as H
from num import ALL
from scipy.optimize import least_squares
np.set_printoptions(linewidth=220, precision=6, suppress=True)


class Tracker:
    def __init__(self, seed):
        self.Pr = np.random.default_rng(seed).normal(size=(4, 6))
        self.ref_lam = None; self.ref_v = None

    def state(self, z):
        x, tau = H.stationary(z)
        x[LP.IH] = 0; x[LP.IH] = LP.R0(x)
        J = np.array([num.chartgrad(f, x) for f in num.FIELD])
        ev, vec = np.linalg.eig(J)
        if self.ref_lam is None:
            cand = [k for k in range(7) if ev[k].imag > 1e-3]
            if not cand:
                return None
            k = min(cand, key=lambda k: abs(ev[k].real))
        else:
            k = int(np.argmin(abs(ev - self.ref_lam)))
        v = vec[:, k] / np.linalg.norm(vec[:, k])
        if self.ref_v is None:
            k0 = np.argmax(abs(v)); v = v * np.conj(v[k0]) / abs(v[k0])
        else:
            ph = np.vdot(self.ref_v, v); v = v * np.conj(ph) / abs(ph)
        return x, tau, ev, ev[k], v

    def G(self, z):
        st = self.state(z)
        if st is None:
            return np.full(7, 10.0)
        x, tau, ev, lam, v = st
        g = num.chartgrad(num.ROWS[0], x)
        al = LP.dirder(LP.R0, x, v) / np.linalg.norm(g)
        r5, rk, c5, nb, cons = LP.level5(x, v)
        self.last = (rk, x[ALL.index('hF')].real, lam, np.linalg.norm(r5))
        return np.concatenate([[lam.real, al.real, al.imag], self.Pr @ r5])

    def update(self, z):
        st = self.state(z); self.ref_lam = st[3]; self.ref_v = st[4]

    def jac(self, z, h=1e-6):
        Jm = np.zeros((7, 7))
        for j in range(7):
            zp = z.copy(); zp[j] += h; zm = z.copy(); zm[j] -= h
            Jm[:, j] = (self.G(zp) - self.G(zm)) / (2 * h)
        return Jm


def correct(T, z, m, tol=1e-11, itmax=8):
    for it in range(itmax):
        g = T.G(z)[:m]
        if not np.all(np.isfinite(g)):
            return None
        if np.linalg.norm(g) < tol:
            return z
        Jm = T.jac(z)[:m]
        dz = -np.linalg.lstsq(Jm, g, rcond=None)[0]
        if np.linalg.norm(dz) > 0.5:
            return None
        z = z + dz
    return z if np.linalg.norm(T.G(z)[:m]) < 1e-8 else None


def tangent(T, z, prev=None):
    Jm = T.jac(z)[:6]
    _, sv, Vt = np.linalg.svd(Jm)
    tan = Vt[-1]
    if prev is not None and tan @ prev < 0:
        tan = -tan
    return tan, sv


def follow(T, z0, direction, nsteps, tag, out):
    z = z0.copy(); T.update(z)
    tan, sv = tangent(T, z); tan = direction * tan
    g7 = T.G(z)[6]; h = 0.01; t0 = time.time(); k = 0; hmin = 1e-6
    while k < nsteps:
        zp = correct(T, z + h * tan, 6)
        if zp is None or np.linalg.norm(zp - z) > 3 * h:
            h /= 2
            if h < hmin:
                print(f"   {tag}: step size underflow at step {k}, z={z}", flush=True); break
            continue
        gp = T.G(zp)[6]; rk, hF, lam, n5 = T.last
        if rk != 3 or zp[0] < 0.03 or abs(zp[1] + 1j * zp[2]) < 0.01 or np.abs(zp).max() > 40 or lam.imag < 1e-3:
            print(f"   {tag}: stop at step {k}: rank {rk}, t={zp[0]:.4f}, |q|={abs(zp[1] + 1j * zp[2]):.4f}, max|z|={np.abs(zp).max():.2f}, nu={lam.imag:.4f}", flush=True)
            break
        if gp * g7 < 0:
            # refine the zero of G on the segment by Newton on the 7 x 7 system
            zs = z + (zp - z) * (abs(g7) / (abs(g7) + abs(gp)))
            zr = correct(T, zs, 7, tol=1e-12, itmax=12)
            if zr is not None and np.linalg.norm(zr - zs) < 10 * h + 0.05:
                Gz = T.G(zr); rk, hFr, lamr, n5r = T.last
                print(f"*** {tag}: zero of G near step {k}: |G|={np.linalg.norm(Gz):.2e}, scaled level-5 residual {n5r:.2e}, hF={hFr:.6f}, nu={lamr.imag:.6f}, z={np.array2string(zr, precision=10)}", flush=True)
                out.append((zr, hFr, lamr.imag, n5r))
            else:
                print(f"   {tag}: sign change of G7 at step {k} not confirmed (discontinuity?)", flush=True)
        z, g7 = zp, gp; T.update(z)
        tan, sv = tangent(T, z, tan)
        k += 1; h = min(h * 1.3, 0.05)
        if k % 200 == 0:
            print(f"   {tag}: step {k}, t={z[0]:.4f} q={z[1]:.4f}{z[2]:+.4f}i hF={hF:.4f} nu={lam.imag:.4f} |r5|={n5:.3f} G7={g7:.3e} [{time.time() - t0:.0f}s]", flush=True)
    return z


if __name__ == "__main__":
    seed, npaths, nsteps = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = np.random.default_rng(seed); out = []; done = 0; st = 0
    while done < npaths and st < 400:
        st += 1
        z0 = np.array([rng.uniform(0.5, 2.5), rng.normal() * 0.6, rng.normal() * 0.6, *(rng.normal(size=4) * 1.5)])
        T = Tracker(seed)
        try:
            s1 = least_squares(LP.resid, z0, args=(1,), xtol=1e-12, ftol=1e-12)
            if abs(s1.fun[0]) > 1e-7 or s1.x[0] <= 0: continue
            s2 = least_squares(LP.resid, s1.x, args=(2,), xtol=1e-13, ftol=1e-13, gtol=1e-13, max_nfev=300)
            if np.linalg.norm(s2.fun) > 1e-6 or s2.x[0] <= 0: continue
            s3 = least_squares(lambda z: T.G(z)[:6], s2.x, xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=300)
            if np.linalg.norm(s3.fun) > 1e-8 or s3.x[0] <= 0 or T.last[0] != 3: continue
        except Exception as e:
            print("start", st, "failed:", repr(e)[:100], flush=True); continue
        done += 1
        print(f"path {done} (start {st}): z0={s3.x}, hF={T.last[1]:.4f}", flush=True)
        for direction in (1, -1):
            T = Tracker(seed)
            try:
                follow(T, s3.x, direction, nsteps, f"path {done}{'+' if direction > 0 else '-'}", out)
            except Exception as e:
                print("   path failed:", repr(e)[:100], flush=True)
    print("done; zeros found:", len(out))
    for zr, hF, nu, n5 in out:
        print(f"  hF={hF:.6f} nu={nu:.6f} resid={n5:.2e} z={np.array2string(zr, precision=10)}")
