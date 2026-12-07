"""Do the periodic linear modes of Proposition 9 continue to helices with q != 0?  (float; q-form rows only)

Class: omega = 1, reversible constants (omG = lFG = mFFG = mGGG = 0), constant solution t = t0, q = i*qI (qI real).
For p = (t0, omF, lGG, mFGG, nu) the other constants are fixed by item 1 and the base values of C3, W11, R0, R1, R5.
M(p) = 11 x 3 complex matrix: first harmonic of the linearised equations (item 1 and the ten q-form rows, obtained by
fourth-order central differences on the definitions of BRIEF.md) on the mode dt = 2Re(T e^{i nu s}), dq = Q e^{i nu s} +
conj(Qb e^{i nu s}).  The linearised system (S) has a solution of period 2 pi/nu at the helix iff M(p) has a kernel.
For qI = 0 this must reproduce Proposition 9; then qI is increased step by step and p corrected by least squares.

    python3 -u work/q0/branch2.py K SIGN [QMAX [TOL]]   (K = 1..6: helix of Proposition 9;  SIGN = +1/-1: sign of qI;
                                                         TOL: accepted sigma_min/sigma_max, default 3e-8)
"""
import sys
from fractions import Fraction
import numpy as np
sys.path.insert(0, "rows")
import qform
from scipy.optimize import least_squares
np.set_printoptions(linewidth=220, precision=6, suppress=True)
Qrows = qform.load("rows")

class RowEval:
    def __init__(self, f):
        E = np.array(list(f.keys()), dtype=int); self.c = np.array([complex(v) for v in f.values()])
        self.used = [j for j in range(E.shape[1]) if E[:, j].any()]
        self.lo = E.min(axis=0); self.hi = E.max(axis=0)
        self.idx = [E[:, j] - self.lo[j] for j in self.used]
    def __call__(self, vals):
        val = self.c.copy()
        for j, ix in zip(self.used, self.idx):
            val = val * (vals[j] ** np.arange(self.lo[j], self.hi[j] + 1))[ix]
        return val.sum()

EV = {name: RowEval(Qrows[name]) for name in qform.ROWS}
NAMES = ["item1"] + list(qform.ROWS)
M = 16; PTS = [0, 4, 8, 12]; dl = -2j; eta = 1e-3

def jets(t, q, d):
    qb = np.conj(q)
    a = q + qb - dl * t / 2 - d(t) / (2 * t)
    sig = dl * t + 2 * (q - qb)
    qs, qbs = [q], [qb]
    for j in range(6):
        qs.append(d(qs[-1]) - sig * qs[-1]); qbs.append(d(qbs[-1]) + sig * qbs[-1])
    return a, qs, qbs

def evalrows(c, t, a, qs, qbs, i, names):
    pt = dict(c, t=complex(t[i]), a=complex(a[i]))
    for j in range(7):
        pt[f"q{j}"] = complex(qs[j][i]); pt[f"qb{j}"] = complex(qbs[j][i])
    vals = [pt.get(v, 0) for v in qform.VARS]
    return [EV[n](vals) for n in names]

def base_consts(t0, qI, omF, lGG, mFGG):
    c = dict(dl=dl, hF=-t0 * t0 + 4 * t0 * qI, omF=omF, omG=0.0, lFG=0.0, lGG=lGG, mFFG=0.0, mGGG=0.0, mFGG=mFGG,
             hFF=0.0, lFF=0.0, hFFF=0.0, mFFF=0.0, hFFFF=0.0)
    t = np.array([t0 + 0j]); q = np.array([1j * qI]); a, qs, qbs = jets(t, q, lambda f: 0 * f)
    defect = 0.0
    for row, name in (("C3", "hFF"), ("W11", "lFF"), ("R0_Xi", "hFFF"), ("R1_W12", "mFFF"), ("R5_H22", "hFFFF")):
        c[name] = 0.0; v0 = evalrows(c, t, a, qs, qbs, 0, [row])[0]
        c[name] = 1.0; v1 = evalrows(c, t, a, qs, qbs, 0, [row])[0]
        sol = -v0 / (v1 - v0); defect = max(defect, abs(sol.imag) / (1 + abs(sol))); c[name] = sol.real
    base = max(abs(x) for x in evalrows(c, t, a, qs, qbs, 0, list(qform.ROWS)))
    return c, defect, base

def Mmat(p, qI):
    t0, omF, lGG, mFGG, nu = p
    c, defect, base = base_consts(t0, qI, omF, lGG, mFGG)
    s = np.arange(M) * (2 * np.pi / nu) / M
    k = np.fft.fftfreq(M, d=1.0 / M) * nu
    d = lambda f: np.fft.ifft(1j * k * np.fft.fft(f))
    e = np.exp(1j * nu * s)
    def rows(dt, dq):
        t = t0 + dt; q = 1j * qI + dq
        a, qs, qbs = jets(t, q, d)
        out = np.zeros((11, len(PTS)), dtype=complex)
        out[0] = (d(a) - (c['hF'] - a * a - 2 * dl * t * q))[PTS]
        for n, i in enumerate(PTS):
            out[1:, n] = evalrows(c, t, a, qs, qbs, i, list(qform.ROWS))
        return out
    proj = np.exp(-1j * nu * s[PTS]) / len(PTS)
    cols = []
    for bt, bq in (((e + np.conj(e)).real, 0 * e), (0 * e.real, e), (0 * e.real, np.conj(e))):
        cols.append(((-rows(2 * eta * bt, 2 * eta * bq) + 8 * rows(eta * bt, eta * bq) - 8 * rows(-eta * bt, -eta * bq)
                      + rows(-2 * eta * bt, -2 * eta * bq)) / (12 * eta)) @ proj)
    return np.array(cols).T, c, defect, base

def kernel(p, qI, sc):
    Mm, c, defect, base = Mmat(p, qI)
    U, S, Vh = np.linalg.svd(Mm / sc[:, None])
    w = np.conj(Vh[-1]); k0 = np.argmax(abs(w)); w = w * np.conj(w[k0]) / abs(w[k0])
    return (Mm / sc[:, None]) @ w, S, w, c, defect, base

def resid(p, qI, sc):
    try:
        r = kernel(p, qI, sc)[0]
    except Exception:
        return np.full(22, 10.0)
    r = np.concatenate([r.real, r.imag])
    return r if np.all(np.isfinite(r)) else np.full(22, 10.0)

if __name__ == "__main__":
    sols = eval(open("work/q0/lin8.real").read().strip().rstrip(":").replace("^", "**"))[1][1]
    names = ["z", "mFGG", "lGG", "N", "omF", "mu"]
    pts = [v for v in ({n: float((Fraction(x) + Fraction(y)) / 2) for n, (x, y) in zip(names, r)} for r in sols) if v["mu"] > 0 and v["N"] > 0]
    K, sign = int(sys.argv[1]), int(sys.argv[2]); qmax = float(sys.argv[3]) if len(sys.argv) > 3 else 0.2
    v = pts[K - 1]
    p = np.array([v["mu"], v["omF"], v["lGG"], v["mFGG"], v["N"] ** 0.5])
    sc = np.linalg.norm(Mmat(p, 0.0)[0], axis=1)
    r, S, w, c, defect, base = kernel(p, 0.0, sc)
    print(f"helix {K}, qI=0: singular values of M (rows scaled): {S}, base rows {base:.1e}, kernel (T,Q,Qb)={w}", flush=True)
    hist = []; qa = 0.0; dq = 0.001; pprev = None; qprev = None; tol = float(sys.argv[4]) if len(sys.argv) > 4 else 3e-8
    while qa < qmax - 1e-12 and dq > 2e-6:
        qn = min(qa + dq, qmax); qI = sign * qn
        guess = p if pprev is None else p + (p - pprev) * (qn - qa) / (qa - qprev)
        s = least_squares(resid, guess, args=(qI, sc), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=80, x_scale='jac')
        r, S, w, c, defect, base = kernel(s.x, qI, sc)
        if S[-1] < tol * S[0] and S[-2] > 1e-4 * S[0] and np.linalg.norm(s.x - guess) < 0.5 * (1 + np.linalg.norm(p)):
            pprev, qprev, p, qa = p, qa, s.x, qn
            hist.append((qI, p.copy(), dict(c), w.copy(), S.copy(), base, defect))
            print(f"  q={qI:+.6f}i: sigma_min/max={S[-1] / S[0]:.1e} sigma_2/max={S[-2] / S[0]:.2f}  t={p[0]:.6f} omF={p[1]:.6f} lGG={p[2]:.6f} mFGG={p[3]:.6f} nu={p[4]:.6f} hF={c['hF']:.6f}  base {base:.0e}", flush=True)
            dq *= 1.6
        else:
            print(f"  q={qI:+.6f}i: not converged (sigma_min/max={S[-1] / S[0]:.1e}); halving the step", flush=True)
            dq /= 2
    print("points with full data (every 4th and the last):")
    for n, (qI, p, c, w, S, base, defect) in enumerate(hist):
        if n % 4 == 3 or n == len(hist) - 1:
            print(f"q={qI:+.9f}i t={p[0]:.12f} omF={p[1]:.12f} lGG={p[2]:.12f} mFGG={p[3]:.12f} nu={p[4]:.12f}\n   hF={c['hF']:.12f} hFF={c['hFF']:.12f} lFF={c['lFF']:.12f} hFFF={c['hFFF']:.12f} mFFF={c['mFFF']:.12f} hFFFF={c['hFFFF']:.12f}\n"
                  f"   sigma={S}, base rows {base:.1e}, reality defect {defect:.1e}, kernel (T,Q,Qb)={np.array2string(w, precision=10)}", flush=True)
