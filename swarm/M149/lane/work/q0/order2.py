"""Second-order (formal) test at the six quadrupole-free helices whose linearisation has a periodic mode
(floating point; uses only the definitions in BRIEF.md and the q-form rows, no linearisation formulas).

Ansatz (t, q) = (mu, 0) + eps*w1 + eps^2*w2 + O(eps^3) with w1 the periodic mode (frequency nu) and
w2 = (tau0 + 2Re(T2 e^{2i nu s}),  k0 + Q2 e^{2i nu s} + conj(B2) e^{-2i nu s})   (9 real unknowns x).
The eps^2-coefficient of every row is  Qd + L x,  Qd = quadratic term of the mode (harmonics 0, +-2), L linear.
(A frequency shift or a harmonic-1 part of w2 only changes harmonic 1 of the eps^2-coefficient.)
Printed: singular values of L (row-scaled), and min_x |Qd + L x| / |Qd|  (0 = solvable at second order).

    python3 -u work/q0/order2.py [EPS]        (default EPS = 1e-3; about 40 s)
"""
import sys, re
from fractions import Fraction
import numpy as np
sys.path.insert(0, "rows")
import qform
np.set_printoptions(linewidth=220, precision=3)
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
M = 48; PTS = list(range(0, M, 6))

E = {}
for path, rx in (("work/q0/lin3.out", r"poly (\w+) = (.*)"), ("work/q0/lin9.out", r"(\w+) = (.*)")):
    for line in open(path).read().split("\n"):
        m = re.match(rx, line.strip())
        if m:
            E[m.group(1)] = m.group(2).rstrip(";").replace("^", "**")
sols = eval(open("work/q0/lin8.real").read().strip().rstrip(":").replace("^", "**"))[1][1]
vnames = ["z", "mFGG", "lGG", "N", "omF", "mu"]

def make(mu, nu, omF, lGG, mFGG):
    s = np.arange(M) * (2 * np.pi / nu) / M
    k = np.fft.fftfreq(M, d=1.0 / M) * nu
    d = lambda f: np.fft.ifft(1j * k * np.fft.fft(f))
    dl = -2j; hF = -mu * mu
    consts = dict(dl=dl, hF=hF, omF=omF, omG=0.0, lFG=0.0, lGG=lGG, mFFG=0.0, mGGG=0.0, mFGG=mFGG,
                  hFF=-(1 + omF) * mu**2, lFF=-(omF**2 + lGG * mu**2 - 0.5 * mu**3 - 6 * omF + 12),
                  hFFF=2 * lGG * mu**4 - 0.5 * mu**5 + 3 * omF**2 * mu**2 - 31 * omF * mu**2 + 66 * mu**2)
    consts["mFFF"] = 2 * omF**3 - (4 * mu**3 + 18) * omF**2 + (51 * mu**3 + 108) / 2 * omF + mu**2 * lGG - mu**2 * mFGG - (73 * mu**3 + 96) / 2
    consts["hFFFF"] = 36 * mu**5 * omF**2 - 296 * mu**5 * omF - mu**4 * omF * lGG + 602.5 * mu**5 + 26 * mu**4 * lGG + 3 * mu**4 * mFGG - 4 * mu**2 * omF**2 + 26 * mu**2 * omF - 42 * mu**2
    def rows(dt, dq):
        t = mu + dt; q = dq.astype(complex); qb = np.conj(q)
        a = q + qb - dl * t / 2 - d(t) / (2 * t)
        sig = dl * t + 2 * (q - qb)
        out = np.zeros((len(NAMES), len(PTS)), dtype=complex)
        out[0] = (d(a) - (hF - a * a - 2 * dl * t * q))[PTS]
        qs, qbs = [q], [qb]
        for j in range(6):
            qs.append(d(qs[-1]) - sig * qs[-1]); qbs.append(d(qbs[-1]) + sig * qbs[-1])
        for n, i in enumerate(PTS):
            pt = dict(consts, t=complex(t[i]), a=complex(a[i]))
            for j in range(7):
                pt[f"q{j}"] = complex(qs[j][i]); pt[f"qb{j}"] = complex(qbs[j][i])
            vals = [pt.get(v, 0) for v in qform.VARS]
            for r, name in enumerate(qform.ROWS):
                out[r + 1, n] = EV[name](vals)
        return out
    return s, rows

for r in sols:
    v = {n: float((Fraction(x) + Fraction(y)) / 2) for n, (x, y) in zip(vnames, r)}
    if v["mu"] <= 0 or v["N"] <= 0:
        continue
    mu, omF, lGG, mFGG, nu = v["mu"], v["omF"], v["lGG"], v["mFGG"], v["N"] ** 0.5
    env = dict(I=1j, lam=1j * nu, mu=mu, mui=1 / mu, omF=omF, omG=0.0, lFG=0.0, lGG=lGG, mFFG=0.0, mGGG=0.0, mFGG=mFGG, mFFF=0.0, hFFFF=0.0)
    Q, Qb = complex(eval(E["c3Qb"], {}, env)), -complex(eval(E["c3Q"], {}, env))
    n = (abs(Q)**2 + abs(Qb)**2) ** 0.5; Q, Qb = Q / n, Qb / n
    lam = 1j * nu
    A = 4j * mu * Q / (lam + 2j * mu); T = 2 * mu * (Q + Qb - A) / (lam - 2j * mu)
    s, rows = make(mu, nu, omF, lGG, mFGG)
    e1 = np.exp(1j * nu * s); e2 = e1 * e1
    w1t = (T * e1 + np.conj(T * e1)).real; w1q = Q * e1 + np.conj(Qb * e1)
    eps = float(sys.argv[1]) if len(sys.argv) > 1 else 1e-3; eta = 1e-4
    F0 = rows(0 * w1t, 0 * w1q); Fp = rows(eps * w1t, eps * w1q); Fm = rows(-eps * w1t, -eps * w1q)
    Qd = (Fp + Fm - 2 * F0) / (2 * eps**2); L1 = (Fp - Fm) / (2 * eps)
    one = np.ones(M)
    basis = [(one, 0 * e2), (0 * one, one + 0j), (0 * one, 1j * one),
             ((e2 + np.conj(e2)).real, 0 * e2), ((1j * e2 + np.conj(1j * e2)).real, 0 * e2),
             (0 * one, e2), (0 * one, 1j * e2), (0 * one, np.conj(e2)), (0 * one, np.conj(1j * e2))]
    L = np.array([(rows(eta * bt, eta * bq) - rows(-eta * bt, -eta * bq)) / (2 * eta) for bt, bq in basis])   # (9, rows, pts)
    def solve(sel):
        sc = np.array([np.linalg.norm(Qd[r]) + np.linalg.norm(L[:, r]) + 1e-300 for r in sel])
        Am = np.concatenate([(L[:, r] / sc[i]) for i, r in enumerate(sel)], axis=1).T      # (rows*pts, 9) complex
        bm = np.concatenate([Qd[r] / sc[i] for i, r in enumerate(sel)])
        Ar = np.vstack([Am.real, Am.imag]); br = -np.concatenate([bm.real, bm.imag])
        x, *_ = np.linalg.lstsq(Ar, br, rcond=None)
        sv = np.linalg.svd(Ar, compute_uv=False)
        res = Ar @ x - br
        # the same, separately for the harmonic-0 unknowns (x[:3]) and the harmonic-2 unknowns (x[3:]) on the
        # corresponding Fourier components of the sampled rows
        npt = len(PTS); ph = np.exp(-2j * np.pi * 2 * np.arange(npt) / npt)
        parts = []
        for cols, proj in ((slice(0, 3), [np.ones(npt) / npt]), (slice(3, 9), [ph / npt, np.conj(ph) / npt])):
            Ah = np.concatenate([np.array([[(Am[i * npt:(i + 1) * npt, k] * p).sum() for k in range(9)[cols]] for i in range(len(sel))]) for p in proj])
            bh = np.concatenate([np.array([(bm[i * npt:(i + 1) * npt] * p).sum() for i in range(len(sel))]) for p in proj])
            Ahr = np.vstack([Ah.real, Ah.imag]); bhr = -np.concatenate([bh.real, bh.imag])
            xh, *_ = np.linalg.lstsq(Ahr, bhr, rcond=None)
            parts.append((np.linalg.norm(Ahr @ xh - bhr) / np.linalg.norm(bhr), np.linalg.svd(Ahr, compute_uv=False).min()))
        return np.linalg.norm(res) / np.linalg.norm(br), sv, x, parts
    print(f"mu={mu:.6f} nu={nu:.6f}: first-order coefficient of the rows on the mode, max over rows of |L1|/|Qd|: "
          f"{max(np.linalg.norm(L1[r]) / (np.linalg.norm(Qd[r]) + 1e-300) for r in range(len(NAMES))):.1e}")
    for tag, sel in (("all rows (item 1 and the ten rows)", list(range(len(NAMES)))),
                     ("rows of (S') (item 1, C3, W11, R0, R1, R2, R5)", [NAMES.index(x) for x in ("item1", "C3", "W11", "R0_Xi", "R1_W12", "R2_W21", "R5_H22")]),
                     ("item 1, C3, W11 only", [NAMES.index(x) for x in ("item1", "C3", "W11")]),
                     ("item 1, C3, W11, R0", [NAMES.index(x) for x in ("item1", "C3", "W11", "R0_Xi")])):
        rel, sv, x, parts = solve(sel)
        print(f"   {tag}: min_x |Qd + L x| / |Qd| = {rel:.3e};  smallest singular values of L: {sv[-3]:.2e} {sv[-2]:.2e} {sv[-1]:.2e} (largest {sv[0]:.2e});"
              f"  harmonic 0: residual {parts[0][0]:.3e}, s_min {parts[0][1]:.2e};  harmonic 2: residual {parts[1][0]:.3e}, s_min {parts[1][1]:.2e}", flush=True)
