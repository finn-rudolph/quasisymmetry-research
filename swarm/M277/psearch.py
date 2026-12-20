"""M277. Numerical search for periodic P4 solutions off the conics (float64; evidence level: numerical).

Run: swarm/sw run M277 swarm/M277/psearch.py MODE NSTART SEED [NH] [NG]
  MODE = sym      stellarator-symmetric cell: K = sum a_m cos(m th), sigma = sum d_m sin(m th), th = om0 l
         gen      general periodic K, sigma
         vac      sym with I2 = pp = I4 = 0 (vacuum)
         cc       constant curvature: K = a_0, sigma general periodic
The Fourier series for sigma is in fact the series of S = K sigma (on a conic S = -e sin th exactly).
Unknowns: Fourier coefficients (NH harmonics; a_1 is fixed at a random nonzero amplitude, which excludes Killing
data and fixes the phase), n, I2, om0.  For each trial point the constants are eliminated by the two staged linear
least-squares problems (Q2 affine in b20, b02, b11, pp; C32, Q3 affine in c30, c21, c12, I4, j2; gauge c03 = 0),
and scipy's least_squares minimizes the remaining residual of Q2, C32, Q3 on NG grid points.
A converged point is classified by its distance from a conic: harmonics m >= 2 of K, and the variation of
G = p^2 + Y^2 and of E = K (1 + sigma^2) + 1/K (both constant on conics).
Output: one line per start; lines 'FOUND' for converged non-conic solutions.
"""
import sys
import time
import numpy as np
from scipy.optimize import least_squares

sys.path.insert(0, "swarm/X162")
import cartesian as C  # noqa: E402

MODE = sys.argv[1]
NSTART = int(sys.argv[2])
SEED = int(sys.argv[3])
NH = int(sys.argv[4]) if len(sys.argv) > 4 else 5
NG = int(sys.argv[5]) if len(sys.argv) > 5 else 64
rng = np.random.default_rng(SEED)
LIN2 = ["b20", "b02", "b11", "pp"]
LIN3 = ["c30", "c21", "c12", "I4", "j2"]
if MODE == "vac":
    LIN2 = ["b20", "b02", "b11"]
    LIN3 = ["c30", "c21", "c12", "j2"]
NAMES = C.names
IDX = {s: i for i, s in enumerate(NAMES)}

# ---------------- rows as float arrays, split by the linear constant they contain
raw = C.raw(top=4, plateau=False)
used = set()
for s in ("Q2", "C32", "Q3"):
    for mon in raw[s].to_dict():
        used |= {i for i, e in enumerate(mon) if e}
USED = sorted(used)
UPOS = {i: j for j, i in enumerate(USED)}
JMAX = max(int(NAMES[i][1:]) for i in USED if NAMES[i][0] in "PT" and NAMES[i][1:].isdigit())


def split(row, lin):
    parts = {u: ([], []) for u in lin + ["1"]}
    lidx = {IDX[u]: u for u in lin}
    for mon, c in row.to_dict().items():
        which = "1"
        ex = np.zeros(len(USED), dtype=np.int64)
        for i, e in enumerate(mon):
            e = int(e)
            if not e:
                continue
            if i in lidx:
                assert e == 1 and which == "1"
                which = lidx[i]
            else:
                ex[UPOS[i]] = e
        parts[which][0].append(float(int(c.p)) / float(int(c.q)))
        parts[which][1].append(ex)
    return {u: (np.array(cs), np.array(es).reshape(len(cs), len(USED))) for u, (cs, es) in parts.items()}


ROWS = {"Q2": split(raw["Q2"], LIN2), "C32": split(raw["C32"], LIN3), "Q3": split(raw["Q3"], LIN3)}
MAXE = max(int(es.max()) for r in ROWS.values() for cs, es in r.values() if len(cs))


def evalpart(part, pw):
    cs, es = part
    if not len(cs):
        return 0.0
    out = np.repeat(cs[:, None], pw.shape[2], axis=1)
    for j in range(len(USED)):
        col = es[:, j]
        if col.any():
            out = out * pw[j][col, :]
    return out.sum(axis=0)


def powers(vals):
    """vals: dict name -> array(NG) or scalar.  Returns pw[j][e] = value^e."""
    pw = np.ones((len(USED), MAXE + 1, NG))
    for i in USED:
        v = np.broadcast_to(np.asarray(vals.get(NAMES[i], 0.0), dtype=float), (NG,))
        for e in range(1, MAXE + 1):
            pw[UPOS[i], e] = pw[UPOS[i], e - 1] * v
    return pw


TH = 2 * np.pi * np.arange(NG) / NG
MC = min(NG // 2 - 1, 24)   # band limit of the spectral derivatives (limits the amplification of rounding noise)
FREQ = np.fft.fftfreq(NG, d=1.0 / NG)  # integer wave numbers


def ddth(f, order=1):
    F = np.fft.fft(f)
    F[np.abs(FREQ) > MC] = 0
    return np.real(np.fft.ifft(F * (1j * FREQ) ** order))


def nparam():
    if MODE in ("sym", "vac", "check"):
        return (NH + 1) - 1 + NH + 3      # a_0, a_2..a_NH; d_1..d_NH; n, I2, om0
    if MODE == "gen":
        return (2 * NH + 1) - 2 + (2 * NH + 1) + 3   # a_0, a_2.., b_2.. ; sigma all; n, I2, om0
    if MODE == "cc":
        return 1 + (2 * NH + 1) + 3


def unpack(u, a1):
    if MODE in ("sym", "vac"):
        a = np.concatenate([[u[0], a1], u[1:NH]])
        d = u[NH:2 * NH]
        n, I2, om0 = u[2 * NH:2 * NH + 3]
        K = sum(a[m] * np.cos(m * TH) for m in range(NH + 1))
        sig = sum(d[m - 1] * np.sin(m * TH) for m in range(1, NH + 1))
    elif MODE == "gen":
        a = np.concatenate([[u[0], a1], u[1:NH]])
        b = np.concatenate([[0.0, 0.0], u[NH:2 * NH - 1]])
        c = u[2 * NH - 1:3 * NH]
        d = u[3 * NH:4 * NH]
        n, I2, om0 = u[4 * NH:4 * NH + 3]
        K = sum(a[m] * np.cos(m * TH) + b[m] * np.sin(m * TH) for m in range(NH + 1))
        sig = c[0] + sum(c[m] * np.cos(m * TH) + d[m - 1] * np.sin(m * TH) for m in range(1, NH + 1))
    else:  # cc: K constant, sigma general with fixed first cosine amplitude a1
        K = np.full(NG, u[0])
        c = np.concatenate([[u[1], a1], u[2:NH + 1]])
        d = u[NH + 1:2 * NH + 1]
        n, I2, om0 = u[2 * NH + 1:2 * NH + 4]
        sig = c[0] + sum(c[m] * np.cos(m * TH) for m in range(1, NH + 1)) + sum(d[m - 1] * np.sin(m * TH) for m in range(1, NH + 1))
    if MODE == "vac":
        I2 = 0.0
    # the Fourier series above is S = K sigma (on a conic S = -e sin th exactly), so:
    sig = sig / K
    return K, sig, n, I2, om0


def state(u, a1):
    K, sig, n, I2, om0 = unpack(u, a1)
    if np.min(K) <= 0.02 or abs(n) < 1e-3 or abs(om0) < 1e-3:
        return None
    D = lambda f, o=1: om0 ** o * ddth(f, o)
    x = -n * sig
    p = D(K) / (2 * K) + x
    Y = (K / (2 * n)) * (D(x) - x * x - n * n * (1 - 1 / K ** 2))
    vals = {"k": np.sqrt(K), "ki": 1 / np.sqrt(K), "nu": n, "ni": 1 / n, "x": x, "I2": I2, "c03": 0.0}
    for j in range(JMAX + 1):
        vals[f"P{j}"] = D(p, j) if j else p
        vals[f"T{j}"] = D(Y, j) if j else Y
    return vals, K, sig, p, Y, n, I2, om0


def project(vals):
    """Staged elimination of the constants.  Returns residual vector and the constants."""
    pw = powers(vals)
    A2 = np.stack([evalpart(ROWS["Q2"][u], pw) for u in LIN2], axis=1)
    r2 = evalpart(ROWS["Q2"]["1"], pw)
    c2, *_ = np.linalg.lstsq(A2, -r2, rcond=None)
    res2 = A2 @ c2 + r2
    v2 = dict(vals)
    v2.update(dict(zip(LIN2, c2)))
    pw = powers(v2)
    A3 = np.concatenate([np.stack([evalpart(ROWS[s][u], pw) * np.ones(NG) for u in LIN3], axis=1) for s in ("C32", "Q3")])
    r3 = np.concatenate([evalpart(ROWS[s]["1"], pw) for s in ("C32", "Q3")])
    c3, *_ = np.linalg.lstsq(A3, -r3, rcond=None)
    res3 = A3 @ c3 + r3
    consts = {**dict(zip(LIN2, c2)), **dict(zip(LIN3, c3))}
    return np.concatenate([res2, res3]), consts


def resid(u, a1):
    st = state(u, a1)
    if st is None:
        return np.full(3 * NG, 1e3)
    r, _ = project(st[0])
    return r / np.sqrt(NG)


def classify(u, a1):
    vals, K, sig, p, Y, n, I2, om0 = state(u, a1)
    Kh = np.abs(np.fft.rfft(K)) / NG * 2
    G = p * p + Y * Y
    E = K * (1 + sig * sig) + 1 / K
    return dict(n=n, I2=I2, om0=om0, K0=Kh[0] / 2, K1=Kh[1], Khigh=float(np.max(Kh[2:NH + 1])),
                Gmean=float(G.mean()), Gvar=float(G.std()), Evar=float(E.std()), Kmin=float(K.min()),
                sigamp=float(np.abs(sig).max()))


def start():
    a1 = rng.uniform(0.15, 0.8) * rng.choice([1.0])
    n = rng.uniform(0.3, 2.0) * rng.choice([-1.0, 1.0])
    I2 = rng.uniform(-2.0, 2.0)
    om0 = rng.uniform(0.5, 3.0)
    dec = 0.5 ** np.arange(1, NH + 1)
    if MODE in ("sym", "vac"):
        a0 = rng.uniform(1.0, 3.0)
        u = np.concatenate([[a0], 0.2 * a1 * rng.normal(size=NH - 1) * dec[1:], 0.5 * rng.normal(size=NH) * dec,
                            [n, I2, om0]])
    elif MODE == "gen":
        a0 = rng.uniform(1.0, 3.0)
        u = np.concatenate([[a0], 0.2 * a1 * rng.normal(size=NH - 1) * dec[1:], 0.2 * a1 * rng.normal(size=NH - 1) * dec[1:],
                            [0.2 * rng.normal()], 0.5 * rng.normal(size=NH) * dec, 0.5 * rng.normal(size=NH) * dec,
                            [n, I2, om0]])
    else:
        u = np.concatenate([[rng.uniform(0.5, 2.5)], [0.3 * rng.normal()], 0.3 * rng.normal(size=NH - 1) * dec[1:],
                            0.3 * rng.normal(size=NH) * dec, [n, I2, om0]])
    assert len(u) == nparam(), (len(u), nparam())
    return u, a1


if MODE == "check":
    # validation on the exact X31 point A = 2, om = 2, n = 1, J = 0 (I2 = -2): residual must be at rounding level
    MODE = "sym"
    A_, om_, n_, J_ = 2.0, 2.0, 1.0, 0.0
    e_ = np.sqrt(A_ * A_ - 1)
    d = [-e_] + [0.0] * (NH - 1)      # S = K sigma = -e sin th
    u = np.concatenate([[A_], np.zeros(NH - 1), d, [n_, J_ + (n_ - om_) * A_, 2 * om_]])
    r = resid(u, e_)
    st = state(u, e_)
    _, consts = project(st[0])
    print("check on X31's exact point: residual norm", float(np.sqrt(np.sum(r ** 2))), "(exact representation)")
    print("solved constants", {k: round(float(v), 8) for k, v in consts.items()},
          "| exact: b20 = 5/4, b02 = -1/4, pp = -4, c30 = -5/48, c12 = -31/16, j2 = -15, I4 = -77/4")
    print("classification", classify(u, e_))
    # control: detuned I2 must give an O(1) residual
    u2 = u.copy(); u2[-2] += 0.1
    print("control (I2 + 0.1): residual norm", float(np.sqrt(np.sum(resid(u2, e_) ** 2))))
    sys.exit(0)
print(f"mode {MODE}, NH {NH}, NG {NG}, jets to order {JMAX}, unknowns {nparam()}, residuals {3 * NG}", flush=True)
t0 = time.time()
nconic = nfound = nfail = 0
for it in range(NSTART):
    u0, a1 = start()
    lo = np.full(len(u0), -np.inf); hi = np.full(len(u0), np.inf)
    sgn = np.sign(u0[-3])
    lo[-3], hi[-3] = (0.15, 4.0) if sgn > 0 else (-4.0, -0.15)     # n keeps its sign and stays away from 0
    lo[-2], hi[-2] = -6.0, 6.0                                      # I2
    lo[-1], hi[-1] = 0.4, 8.0                                       # om0 (om0 -> 0 is the adiabatic Killing limit)
    lo[0], hi[0] = 0.3, 6.0                                         # mean of K
    try:
        sol = least_squares(resid, u0, args=(a1,), method="trf", x_scale="jac", max_nfev=300, xtol=1e-14, ftol=1e-14,
                            gtol=1e-14, bounds=(lo, hi))
    except Exception as exc:  # noqa: BLE001
        print(it, "error", repr(exc)[:80], flush=True)
        nfail += 1
        continue
    rn = float(np.sqrt(np.sum(sol.fun ** 2)))
    atbound = bool(np.any(np.isclose(sol.x, lo, atol=1e-6) | np.isclose(sol.x, hi, atol=1e-6)))
    if rn > 1e-7 or state(sol.x, a1) is None or atbound:
        nfail += 1
        print(f"{it:3d} no convergence: residual {rn:.2e} (nfev {sol.nfev}){' at a bound' if atbound else ''}", flush=True)
        continue
    c = classify(sol.x, a1)
    conic = c["Khigh"] < 1e-5 and c["Gvar"] < 1e-5 * max(1.0, c["Gmean"]) and c["Evar"] < 1e-5
    tag = "conic" if conic else "FOUND non-conic"
    if MODE == "cc":
        tag = "FOUND periodic constant-curvature"
    if conic:
        nconic += 1
    else:
        nfound += 1
    ratio = c["n"] / (c["om0"] / 2)
    print(f"{it:3d} {tag}: residual {rn:.1e}; n = {c['n']:.6f}, om = om0/2 = {c['om0'] / 2:.6f} (n/om = {ratio:.5f}), "
          f"I2 = {c['I2']:.6f}, A = {c['K0']:.6f}, K1 = {c['K1']:.4f}, max higher K harmonic {c['Khigh']:.1e}, "
          f"G = {c['Gmean']:.3e} +- {c['Gvar']:.1e}, E var {c['Evar']:.1e}, Kmin {c['Kmin']:.3f}", flush=True)
    if not conic:
        print("   FOUND parameters:", np.array2string(sol.x, precision=10, separator=","), "a1 =", a1, flush=True)
print(f"SUMMARY mode {MODE}: starts {NSTART}, conic {nconic}, non-conic {nfound}, no convergence {nfail}, "
      f"time {time.time() - t0:.0f} s", flush=True)
