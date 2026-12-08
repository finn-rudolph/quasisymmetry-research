"""Invariant curve of D along the surviving mode of a one-mode Killing datum (floating point; numerical observation).

At a Killing datum p with Lam e = lam e, dR_i(p) e = 0 (i = 0..3), dim T_p = 1, the formal invariant curve tangent to e is
P(tau) = p + tau e + tau^2 p_2 + ..., D(P(tau)) = lam tau P'(tau):  (k lam - Lam) p_k = [tau^k] D(p + sum_{j<k} p_j tau^j).
The rows along it: R_i(P(tau)) = sum_{k>=2} r_{i,k} tau^k, r_{i,2} = rho(R_i).  A branch of nonconstant solutions of the
fifth-order system leaving p along the mode exists only if all r_{i,k} vanish (result.md, Section 6).
Part 1: the r_{i,k}, k <= 5, at a one-mode datum found as in onemode.py.
Part 2: continuation of the one-mode datum (now also c, d, dl, omG free, ALL UNKNOWNS COMPLEX) to a datum with
        r_{i,2} = 0 for i = 0..3 (target s*rho0, s running from 1 to 0 along a curved path in the complex plane, which
        generically avoids turning points), and the r_{i,3} there.
        The equations are divided by the norms of dR_i at the START datum (constants), so the system is holomorphic.
        (The first version divided by the current norms; then the system is not holomorphic and the complex paths
        meet folds.  Outputs work/out/onemode_curve_c*.txt without v3/v4 in the name are from that version.)
        Outcome (v3, phase 0.9): the path is followed to |s| = 0.006; |omG| grows as s -> 0 (log-log slope about -0.44);
        no datum with r_{i,2} = 0 was reached.
Taylor coefficients are computed by sampling on a circle |tau| = RAD (FFT).
Usage: pyenv/bin/python work/onemode_curve_c.py [seed] [ntries] [nsteps] [phase] [resume]
       (needs the cache written by onemode_curve.py; the path is s(tau) = (1 - tau) exp(i*phase*pi*tau), default phase 0.9;
        the state is saved after every accepted step in work/out/onemode_curve_c_state_seed*_phase*.npy, and a fifth
        argument "resume" continues from it; an attempt that takes more than 240 s is abandoned and the step halved)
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

nsteps = int(sys.argv[3]) if len(sys.argv) > 3 else 10
RAD, MS = 0.02, 16
TAUS = RAD * np.exp(2j * np.pi * np.arange(MS) / MS)

def taylor(fun, pk, x, kmax):
    """Taylor coefficients 0..kmax in tau of fun(x with chart part p + sum_k pk[k] tau^(k+1)) (fun returns an array)"""
    vals = []
    for tau in TAUS:
        x2 = x.copy()
        for k, v_ in enumerate(pk):
            x2[:7] += tau ** (k + 1) * v_
        vals.append(fun(x2))
    vals = np.array(vals)
    co = np.fft.fft(vals, axis=0) / MS
    return [co[k] / RAD ** k for k in range(kmax + 1)]

def Dvec(x): return np.array([FIELD[k](x) for k in range(7)])
def Rvec(x): return np.array([RP[i](x) for i in range(4)])

def curve(x, Lam, lam, e, N):
    pk = [np.array(e, dtype=complex)]
    for k in range(2, N + 1):
        dk = taylor(Dvec, pk, x, k)[k]
        pk.append(np.linalg.solve(k * lam * np.eye(7) - Lam, dk))
    r = taylor(Rvec, pk, x, N)
    return pk, r

def lam_dr_c(x):
    Lam = np.array([[FIELD[k].d(j)(x) for j in range(7)] for k in range(7)])
    dR = np.array([[RP[i].d(j)(x) for j in range(7)] for i in range(4)])
    return Lam, dR

rng = np.random.default_rng(seed)
sol = None
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "onemode_start_seed%d.npy" % seed)
if os.path.exists(CACHE):
    arr = np.load(CACHE)
    sol = (dict(c=arr[0], d=arr[1], dl=arr[2], omG=arr[3], lFG=arr[4]), arr[5:])
    print("one-mode datum loaded from", CACHE)
for trial in range(ntries if sol is None else 0):
    fixed = dict(c=rng.uniform(-1, 1), d=rng.uniform(-1, 1), dl=rng.uniform(-2, 2), omG=rng.uniform(-2, 2), lFG=rng.uniform(-2, 2))
    start = [rng.uniform(-3, 3) for _ in range(4)]
    try:
        x = killing(1.0, fixed["c"], fixed["d"], fixed["dl"], start[0], fixed["omG"], fixed["lFG"], start[1], start[2], start[3])
    except np.linalg.LinAlgError:
        continue
    Lam, dR = lam_dr_c(x)
    w, V = np.linalg.eig(Lam)
    real = [k for k in range(7) if abs(w[k].imag) < 1e-9 and abs(w[k].real) > 1e-3]
    if not real:
        continue
    k = real[int(rng.integers(len(real)))]
    e0 = V[:, k].real; e0 = e0 / np.linalg.norm(e0)
    def F(z):
        x = killing(1.0, fixed["c"], fixed["d"], fixed["dl"], z[0], fixed["omG"], fixed["lFG"], z[1], z[2], z[3])
        Lam, dR = lam_dr_c(x)
        e = z[5:12]
        r1 = Lam @ e - z[4] * e
        r2 = (dR @ e) / np.linalg.norm(dR, axis=1)
        return np.concatenate([r1.real, r2.real, [e @ e - 1.0]])
    z0 = np.array(start + [w[k].real] + list(e0))
    try:
        res = least_squares(F, z0, method="lm", xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=400)
    except Exception:
        continue
    z = res.x
    if np.linalg.norm(F(z)) < 1e-9 and abs(z[4]) > 1e-3 and np.all(np.abs(z[:4]) < 1e3):
        sol = (fixed, z); print("one-mode datum found at trial %d, lam = %.10f  (%.0f s)" % (trial, z[4], time.time() - t0), flush=True)
        np.save(CACHE, np.array([fixed["c"], fixed["d"], fixed["dl"], fixed["omG"], fixed["lFG"]] + list(z)))
        break
if sol is None:
    print("no one-mode datum found"); sys.exit()
fixed, z = sol

# ---- Part 1
x = killing(1.0, fixed["c"], fixed["d"], fixed["dl"], z[0], fixed["omG"], fixed["lFG"], z[1], z[2], z[3])
Lam, dR = lam_dr_c(x)
pk, r = curve(x, Lam, z[4], z[5:12], 5)
nd = np.linalg.norm(dR, axis=1)
print("Part 1: Taylor coefficients r_{i,k} of R_i along the invariant curve, divided by |dR_i| (i = 0..3):")
for k in range(0, 6):
    print("   k = %d: %s" % (k, ["%+.6e" % (r[k][i].real / nd[i]) for i in range(4)]))
rho0 = np.array([r[2][i].real / nd[i] for i in range(4)])

# ---- Part 2 (complex): continuation to r_{i,2} = 0
def kp16(y):
    return killing(1.0, y[0], y[1], y[2], y[4], y[3], fixed["lFG"], y[5], y[6], y[7])
class TooLong(Exception): pass
GUARD = {"t": 0.0, "limit": 240.0}
def Gc(yr, s):
    if time.time() - GUARD["t"] > GUARD["limit"]:
        raise TooLong()
    if not np.all(np.isfinite(yr)):
        raise TooLong()
    y = yr[:16] + 1j * yr[16:]
    x = kp16(y)
    Lam, dR = lam_dr_c(x)
    e = y[9:16]
    r1 = Lam @ e - y[8] * e
    # the equations are divided by the CONSTANT norms ND0 of dR_i at the start datum, so that the system is holomorphic
    # in y (dividing by the current norms |dR_i|, as the first version did, makes it only real-analytic, and then the
    # complex paths meet real folds just as the real path does)
    r2 = (dR @ e) / ND0
    pk, r = curve(x, Lam, y[8], e, 2)
    r3 = np.array([r[2][i] / ND0[i] for i in range(4)]) - s * rho0c
    res = np.concatenate([r1, r2, [e @ e - 1.0], r3])
    return np.concatenate([res.real, res.imag])
y0 = np.array([fixed["c"], fixed["d"], fixed["dl"], fixed["omG"], z[0], z[1], z[2], z[3], z[4]] + list(z[5:12]), dtype=complex)
x = kp16(y0); Lam, dR = lam_dr_c(x); nd = np.sqrt(np.sum(np.abs(dR) ** 2, axis=1))
pk, r = curve(x, Lam, y0[8], y0[9:16], 2)
ND0 = nd.copy()
rho0c = np.array([r[2][i] / nd[i] for i in range(4)])
yr = np.concatenate([y0.real, y0.imag])
GUARD["t"] = time.time()
print("Part 2 (complex): residual at the start: %.1e" % np.linalg.norm(Gc(yr, 1.0)), flush=True)
PH = float(sys.argv[4]) if len(sys.argv) > 4 else 0.9
def spath(tau): return (1 - tau) * np.exp(1j * PH * np.pi * tau)
print("path s(tau) = (1 - tau) exp(i %.2f pi tau); holomorphic normalization (constant ND0)" % PH)
tau_cur, dtau, nfail, ok = 0.0, 1.0 / nsteps, 0, True
yr_prev, tau_prev = None, 0.0
# state file: written after every accepted step; a sixth argument "resume" continues from it
STATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "onemode_curve_c_state_seed%d_phase%s.npy" % (seed, PH))
if len(sys.argv) > 5 and sys.argv[5] == "resume" and os.path.exists(STATE):
    st = np.load(STATE)
    tau_cur, tau_prev, dtau = float(st[0]), float(st[1]), float(st[2])
    yr, yr_prev = st[3:35].copy(), st[35:67].copy()
    print("resumed at tau = %.5f (previous %.5f), step %.5f" % (tau_cur, tau_prev, dtau), flush=True)
while tau_cur < 1:
    tau = min(tau_cur + dtau, 1.0)
    guess = yr if yr_prev is None else yr + (yr - yr_prev) * (tau - tau_cur) / max(tau_cur - tau_prev, 1e-12)
    GUARD["t"] = time.time()
    try:
        res = least_squares(Gc, guess, args=(spath(tau),), method="lm", xtol=1e-13, ftol=1e-13, gtol=1e-13, max_nfev=600)
        GUARD["t"] = time.time()
        rn = np.linalg.norm(Gc(res.x, spath(tau)))
    except (TooLong, np.linalg.LinAlgError, ValueError) as ex:
        rn = np.inf
        print("   tau = %.5f: attempt abandoned (%s)" % (tau, type(ex).__name__), flush=True)
    if not rn <= 1e-8:
        dtau /= 2; nfail += 1
        print("   tau = %.5f: residual %.1e, step halved to %.5f" % (tau, rn, dtau), flush=True)
        if nfail > 60 or dtau < 1e-6:
            ok = False; print("   continuation failed"); break
        continue
    yr_prev, tau_prev = yr, tau_cur
    yr = res.x; tau_cur = tau
    dtau = min(dtau * 1.5, 1.0 / nsteps)           # let the step grow again after a success
    np.save(STATE, np.concatenate([[tau_cur, tau_prev, dtau], yr, yr_prev]))
    y = yr[:16] + 1j * yr[16:]
    print("   tau = %.5f: residual %.1e, lam = %s, (c, d, dl, omG) = %s  (%.0f s)" % (tau, rn, np.round(y[8], 6), np.round(y[:4], 5), time.time() - t0), flush=True)
if ok:
    y = yr[:16] + 1j * yr[16:]
    x = kp16(y)
    Lam, dR = lam_dr_c(x)
    nd = np.sqrt(np.sum(np.abs(dR) ** 2, axis=1))
    def cs(q): return "%.8g%+.8gi" % (q.real, q.imag)
    print("complex Killing datum with r_{i,2} = 0: " + ", ".join("%s = %s" % (n, cs(x[IDX[n]])) for n in ALL))
    print("   spectrum of Lam:", np.round(np.linalg.eigvals(Lam), 5), " lam = %s" % cs(y[8]))
    print("   |D(p)| = %.1e, |R(p)| = %.1e, |Lam e - lam e| = %.1e, |dR_i e|/|dR_i| = %s" % (
        np.linalg.norm(Dvec(x)), np.linalg.norm(Rvec(x)), np.linalg.norm(Lam @ y[9:16] - y[8] * y[9:16]), ["%.1e" % abs(q) for q in (dR @ y[9:16]) / nd]))
    rowsO = []
    for i in range(4):
        rr = dR[i] / nd[i]
        for k in range(7):
            rowsO.append(rr / np.linalg.norm(rr)); rr = rr @ Lam
    sv = np.linalg.svd(np.array(rowsO), compute_uv=False)
    print("   singular values of [dR_i Lam^k]:", ["%.2e" % q for q in sv])
    for RAD_ in (0.02, 0.01):
        RAD = RAD_; TAUS = RAD * np.exp(2j * np.pi * np.arange(MS) / MS)
        pk, r = curve(x, Lam, y[8], y[9:16], 5)
        print("   (sampling radius %.2f) |r_{i,k}|/|dR_i|:" % RAD)
        for k in range(1, 6):
            print("      k = %d: %s" % (k, ["%.6e" % (abs(r[k][i]) / nd[i]) for i in range(4)]))
print("total time %.0f s" % (time.time() - t0))
