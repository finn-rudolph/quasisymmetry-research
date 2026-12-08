"""REAL (physical) Killing data with ONE surviving mode (floating point; a numerical observation, not a certificate).

Same as onemode.py, but at real data in the sense of Part B: t > 0, d = conj(c), dl = i*dl', a = conj(a) - dl t,
v = conj(u), eta imaginary, real constants; the mode e is tangent to the real locus and lam is real.

General constants (no symmetry assumed).  Killing datum: p = (t, c, d, a, -sig, sig, 0), a = c + d - dl t/2,
sig = dl t + 2(c - d); hF, hFF, lFF, hFFF, mFFF, mFFG, hFFFF are solved from D(p) = 0, R0 = R1 = R2 = R3 = 0.
Free: t, c, d, dl, omF, omG, lFG, lGG, mFGG, mGGG (the Killing family, dimension 10).
One surviving mode: Lam e = lam e, dR_i(p) e = 0 (i = 0..3): 4 conditions.  We fix t, c, d, dl, omG, lFG at random and
solve for (omF, lGG, mFGG, mGGG, lam, e) with scipy (real arithmetic), starting from an eigenpair of Lam.
At a solution: rank of [dR_i Lam^k] (dim T_p = 7 - rank), det(Lam - 2 lam), and the second-order coefficients
rho(R_i) = dR_i.q + 1/2 R_i''[e,e], q = -1/2 (Lam - 2 lam)^(-1) D''[e,e]   (result.md, Theorem G.5 and the remark after it).

Usage: pyenv/bin/python work/onemode_real.py [seed] [ntries]
"""
import sys, os, time
import numpy as np
from scipy.optimize import least_squares
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rows"))
import laurent
from laurent import ALL, CHART, ROWS

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
ntries = int(sys.argv[2]) if len(sys.argv) > 2 else 40
L = laurent.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rows"))
IDX = {n: i for i, n in enumerate(ALL)}

class Poly:
    def __init__(self, f):
        self.f = f
        if f:
            self.E = np.array(list(f.keys()), dtype=np.int64)
            self.C = np.array([float(co) for co in f.values()])
        else:
            self.E = np.zeros((1, len(ALL)), dtype=np.int64); self.C = np.zeros(1)
        self._d = {}
        self.cols = [i for i in range(len(ALL)) if np.any(self.E[:, i] != 0)]
        self.lo = {i: int(self.E[:, i].min()) for i in self.cols}
        self.hi = {i: int(self.E[:, i].max()) for i in self.cols}
        self.ix = {i: self.E[:, i] - self.lo[i] for i in self.cols}
    def __call__(self, x):
        term = self.C.astype(complex)
        for i in self.cols:
            pw = np.array([x[i] ** k if (k >= 0 or x[i] != 0) else np.inf for k in range(self.lo[i], self.hi[i] + 1)])
            term *= pw[self.ix[i]]
        return term.sum()
    def d(self, i):
        if i not in self._d:
            df = {}
            for ex, co in self.f.items():
                if ex[i]:
                    k = list(ex); k[i] -= 1
                    df[tuple(k)] = df.get(tuple(k), 0) + co * ex[i]
            self._d[i] = Poly(df)
        return self._d[i]

t0 = time.time()
FIELD = [Poly(L.field[k]) for k in CHART]
APOL = Poly(L.A)
RP = [Poly(L.chart[n]) for n in ROWS[:4]]
for P_ in FIELD + RP:
    for i in range(7):
        P_.d(i)
print("polynomials loaded (%.0f s); terms of R0..R3: %s" % (time.time() - t0, [len(p.C) for p in RP]))

def killing(t, c, d, dl, omF, omG, lFG, lGG, mFGG, mGGG):
    x = np.zeros(len(ALL), dtype=complex)
    a = c + d - dl * t / 2; sig = dl * t + 2 * (c - d)
    for n, v_ in (("t", t), ("c", c), ("d", d), ("a", a), ("u", -sig), ("v", sig), ("e", 0.0), ("dl", dl), ("omF", omF),
                  ("omG", omG), ("lFG", lFG), ("lGG", lGG), ("mFGG", mFGG), ("mGGG", mGGG), ("hF", a * a + 2 * dl * t * c)):
        x[IDX[n]] = v_
    def aff(P_, name, target=0.0):
        x[IDX[name]] = 0.0; f0 = P_(x); x[IDX[name]] = 1.0; f1 = P_(x)
        x[IDX[name]] = (target - f0) / (f1 - f0)
    aff(APOL, "hFF", sig * sig)
    aff(FIELD[6], "lFF")
    aff(RP[0], "hFFF")
    # R1 = R2 = 0: affine in (mFFF, mFFG)
    i1, i2 = IDX["mFFF"], IDX["mFFG"]
    x[i1] = x[i2] = 0.0; b = np.array([RP[1](x), RP[2](x)])
    x[i1] = 1.0; c1 = np.array([RP[1](x), RP[2](x)]) - b
    x[i1] = 0.0; x[i2] = 1.0; c2 = np.array([RP[1](x), RP[2](x)]) - b
    sol = np.linalg.solve(np.array([c1, c2]).T, -b)
    x[i1], x[i2] = sol
    aff(RP[3], "hFFFF")
    return x

def lam_dr(x):
    Lam = np.array([[FIELD[k].d(j)(x) for j in range(7)] for k in range(7)])
    dR = np.array([[RP[i].d(j)(x) for j in range(7)] for i in range(4)])
    return Lam, dR

rng = np.random.default_rng(seed)

def evec(r, dlp):
    """tangent vector of the real locus from 7 real parameters"""
    return np.array([r[0], r[1] + 1j * r[2], r[1] - 1j * r[2], r[3] - 0.5j * dlp * r[0], r[4] + 1j * r[5], r[4] - 1j * r[5], 1j * r[6]])

found = []
for trial in range(ntries):
    fx = dict(cr=rng.uniform(-1, 1), ci=rng.uniform(-1, 1), dlp=rng.uniform(-2, 2), omG=rng.uniform(-2, 2), lFG=rng.uniform(-2, 2))
    cc = fx["cr"] + 1j * fx["ci"]
    def kp(z):
        return killing(1.0, cc, np.conj(cc), 1j * fx["dlp"], z[0], fx["omG"], fx["lFG"], z[1], z[2], z[3])
    start = [rng.uniform(-3, 3) for _ in range(4)]
    try:
        x = kp(start)
    except np.linalg.LinAlgError:
        continue
    Lam, dR = lam_dr(x)
    w = np.linalg.eigvals(Lam)
    real = [k for k in range(7) if abs(w[k].imag) < 1e-8 and abs(w[k].real) > 1e-3]
    if not real:
        continue
    lam0 = w[real[int(rng.integers(len(real)))]].real
    Bm = np.array([evec(np.eye(7)[k], fx["dlp"]) for k in range(7)]).T            # 7 complex x 7 real
    Mm = (Lam - lam0 * np.eye(7)) @ Bm
    _, sv_, Vt = np.linalg.svd(np.vstack([Mm.real, Mm.imag]))
    r0 = Vt[-1]
    def F(z):
        x = kp(z)
        Lam, dR = lam_dr(x)
        e = evec(z[5:12], fx["dlp"])
        r1 = Lam @ e - z[4] * e
        r2 = (dR @ e) / np.linalg.norm(dR, axis=1)
        return np.concatenate([r1.real, r1.imag, r2.real, r2.imag, [z[5:12] @ z[5:12] - 1.0]])
    z0 = np.array(start + [lam0] + list(r0))
    try:
        res = least_squares(F, z0, method="lm", xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=600)
    except Exception as ex:
        continue
    z = res.x
    rn = np.linalg.norm(F(z))
    if rn < 1e-9 and abs(z[4]) > 1e-3 and np.all(np.abs(z[:4]) < 1e3):
        found.append((fx, z, kp(z)))
        print("trial %d: solution, residual %.1e, lam = %.10f (smallest singular value at the start: %.1e)" % (trial, rn, z[4], sv_[-1]), flush=True)
        if len(found) >= 2:
            break
print("search: %d solutions in %d trials (%.0f s)" % (len(found), trial + 1, time.time() - t0))

def cs(q):
    return "%.10g%+.10gi" % (q.real, q.imag)
for fx, z, x in found:
    print("=" * 100)
    print("real Killing datum: " + ", ".join("%s = %s" % (n, cs(x[IDX[n]])) for n in ALL))
    print("   curvature of the axis 1/sqrt(t) = 1, torsion (i/2) sigma = %.10g" % ((0.5j * (x[IDX["dl"]] * x[IDX["t"]] + 2 * (x[IDX["c"]] - x[IDX["d"]]))).real))
    print("   largest |imaginary part| of the fourteen constants other than dl: %.1e" % max(abs(x[IDX[n]].imag) for n in ALL[8:]))
    Lam, dR = lam_dr(x)
    lam, e = z[4], evec(z[5:12], fx["dlp"])
    print("D(p) =", ["%.1e" % abs(FIELD[k](x)) for k in range(7)], " |R0..R3(p)| =", ["%.1e" % abs(RP[i](x)) for i in range(4)])
    print("spectrum of Lam:", np.round(np.linalg.eigvals(Lam), 8))
    print("mode: lam = %.12f (real), |Lam e - lam e| = %.1e, |dR_i.e|/|dR_i| = %s" % (lam, np.linalg.norm(Lam @ e - lam * e), ["%.1e" % abs(q) for q in (dR @ e) / np.linalg.norm(dR, axis=1)]))
    rowsO = []
    for i in range(4):
        r = dR[i] / np.linalg.norm(dR[i])
        for k in range(7):
            rowsO.append(r / np.linalg.norm(r)); r = r @ Lam
    sv = np.linalg.svd(np.array(rowsO), compute_uv=False)
    print("singular values of [dR_i Lam^k] (rows normalized):", ["%.2e" % q for q in sv], " => dim T_p = %d" % int(np.sum(sv < 1e-7)))
    HD = [np.array([[FIELD[k].d(i).d(j)(x) for j in range(7)] for i in range(7)]) for k in range(7)]
    B = np.array([e @ HD[k] @ e for k in range(7)])
    M = Lam - 2 * lam * np.eye(7)
    q = np.linalg.solve(M, -B / 2)
    print("det(Lam - 2 lam) = %s" % cs(np.linalg.det(M)))
    for i in range(4):
        HR = np.array([[RP[i].d(a_).d(b_)(x) for b_ in range(7)] for a_ in range(7)])
        rho = dR[i] @ q + e @ HR @ e / 2
        print("   rho(R%d) = %s    (|rho| / (|dR%d| |e|^2) = %.6g)" % (i, cs(rho), i, abs(rho) / np.linalg.norm(dR[i])))
    for eps in (1e-3, 1e-4):
        x2 = x.copy(); x2[:7] += eps * e + eps * eps * q
        print("   eps = %.0e: R_i(p + eps e + eps^2 q)/eps^2 = %s" % (eps, [cs(RP[i](x2) / eps ** 2) for i in range(4)]))
print("total time %.0f s" % (time.time() - t0))
