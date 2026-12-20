"""Referee: high-precision version of orbit_k4.py.  From the float64 special curve of k4_survey (seed as there),
Gauss-Newton in mpmath (40 digits) on the joint system
   constant speed of X_tau (d_4 = n+, d_1..d_3 free),   (i) W.X_tau const,   (ii) W_tau.X_tau const,
   <W, X_tau>_{L2} = 0,  <W, W>_{L2} = 1      (W real, degree <= 4),
then prints the residual and the nonzero harmonics of |W|^2.  The X170 orbit lemma predicts |W|^2 constant.
Numerical evidence (40 digits), not a proof.
"""
import sys
import numpy as np
import mpmath as mp

src = open(__file__.replace("review/orbit_k4_mp.py", "k4_survey.py")).read()
src = src[:src.index('print("(1) random points')]
ns = {"__file__": __file__}
exec(compile(src, "k4_survey_head", "exec"), ns)
K, rng, unpack, resid, kernel_matrix, sing = (ns[k] for k in ("K", "rng", "unpack", "resid", "kernel_matrix", "sing"))
least_squares = ns["least_squares"]
mp.mp.dps = 40

pts = []
for trial in range(20):
    v0 = rng.normal(size=6 * (K - 1)) * rng.uniform(0.2, 2)
    r = least_squares(resid, v0, xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=2000)
    if np.linalg.norm(resid(r.x)) < 1e-11:
        pts.append(r.x)
start = None
for trial in range(10):
    v0 = pts[trial % len(pts)] + 0.3 * rng.normal(size=6 * (K - 1))

    def obj(v):
        d = unpack(v)
        sv = sing(d)
        scale = np.linalg.norm(np.concatenate([d[k] for k in range(1, K + 1)]))
        return np.concatenate([30 * resid(v), [sv[-2] / scale]])

    r = least_squares(obj, v0, xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=1500)
    d = unpack(r.x)
    U, s, Vh = np.linalg.svd(kernel_matrix(d))
    if np.linalg.norm(resid(r.x)) < 1e-9 and s[-2] < 1e-7:
        start = (r.x, Vh[-1].conj(), Vh[-2].conj(), d)
        break
if start is None:
    print("no special curve found")
    sys.exit(3)

# --- unknowns: d_1..d_3 (complex, 18 real), W coefficients w_0 (3 real), w_1..w_4 (complex, 24 real)
NPm = [mp.mpc(1), mp.mpc(0, -1), mp.mpc(0)]


def unpack_mp(v):
    d = {K: NPm}
    for j, k in enumerate(range(1, K)):
        d[k] = [mp.mpc(v[6 * j + i], v[6 * j + 3 + i]) for i in range(3)]
    off = 6 * (K - 1)
    w = {0: [mp.mpc(v[off + i]) for i in range(3)]}
    for j, k in enumerate(range(1, K + 1)):
        w[k] = [mp.mpc(v[off + 3 + 6 * j + i], v[off + 3 + 6 * j + 3 + i]) for i in range(3)]
    for k in range(1, K + 1):
        d[-k] = [mp.conj(x) for x in d[k]]
        w[-k] = [mp.conj(x) for x in w[k]]
    return d, w


def bil(a, b):
    return sum(x * y for x, y in zip(a, b))


def conv(A, B, ks_a, ks_b, m):
    return sum(bil(A[j], B[m - j]) for j in ks_a if (m - j) in ks_b)


def equations(v):
    d, w = unpack_mp(v)
    kd = [k for k in range(-K, K + 1) if k != 0]
    kw = list(range(-K, K + 1))
    wt = {k: [mp.mpc(0, k) * x for x in w[k]] for k in kw}
    out = []
    for m in range(1, 2 * K):
        c = conv(d, d, kd, kd, m)
        out += [mp.re(c), mp.im(c)]
    for A in (w, wt):
        for m in range(1, 2 * K + 1):
            c = conv(A, d, kw, kd, m)
            out += [mp.re(c), mp.im(c)]
    # L2 inner products over the period: <W,X_tau> = sum_k w_k . conj(d_k);  <W,W> = sum_k w_k . conj(w_k)
    ip = sum(bil(w[k], [mp.conj(x) for x in d[k]]) for k in kd)
    nn = sum(bil(w[k], [mp.conj(x) for x in w[k]]) for k in kw)
    out += [mp.re(ip), mp.re(nn) - 1]
    return out


# initial W: a real kernel combination orthogonal to X_tau
xv, w1, w2, d = start
cands = []
for w in (w1, w2):
    for part in (lambda z: z, lambda z: 1j * z):
        ww = part(w)
        # real function W = Re sum ww_k e^{ik tau}: coefficients (ww_k + conj(ww_{-k}))/2
        co = {k: (ww[3 * (k + K):3 * (k + K) + 3] + np.conj(ww[3 * (-k + K):3 * (-k + K) + 3])) / 2 for k in range(-K, K + 1)}
        cands.append(co)
dX = {k: d[k] for k in range(-K, K + 1) if k != 0}
best = None
for co in cands:
    ipx = sum(co[k] @ np.conj(dX[k]) for k in dX).real
    nx = sum(dX[k] @ np.conj(dX[k]) for k in dX).real
    co2 = {k: co[k] - (ipx / nx) * (dX[k] if k != 0 else 0) for k in co}
    nn = sum(co2[k] @ np.conj(co2[k]) for k in co2).real
    if best is None or nn > best[1]:
        best = (co2, nn)
co2 = {k: best[0][k] / np.sqrt(best[1]) for k in best[0]}
v = list(map(mp.mpf, xv.tolist())) + [mp.mpf(float(co2[0][i].real)) for i in range(3)]
for k in range(1, K + 1):
    v += [mp.mpf(float(co2[k][i].real)) for i in range(3)] + [mp.mpf(float(co2[k][i].imag)) for i in range(3)]
v = mp.matrix(v)
for it in range(25):
    F = mp.matrix(equations(v))
    nF = mp.norm(F)
    print(f"iteration {it}: residual {mp.nstr(nF, 3)}", flush=True)
    if nF < mp.mpf(10) ** -32:
        break
    n = len(v)
    J = mp.matrix(len(F), n)
    h = mp.mpf(10) ** -20
    for j in range(n):
        vp = v.copy()
        vp[j] += h
        Fp = mp.matrix(equations(vp))
        for i in range(len(F)):
            J[i, j] = (Fp[i] - F[i]) / h
    # minimum-norm Gauss-Newton step via normal equations of J J^T
    JJt = J * J.T
    y = mp.lu_solve(JJt + mp.eye(len(F)) * mp.mpf(10) ** -30, F)
    v = v - J.T * y
d, w = unpack_mp(v)
# harmonics of |W|^2
kw = list(range(-K, K + 1))
h = [conv(w, w, kw, kw, m) for m in range(1, 2 * K + 1)]
print(f"final residual {mp.nstr(mp.norm(mp.matrix(equations(v))), 3)}")
print("harmonics 1..8 of |W|^2: " + ", ".join(mp.nstr(abs(x), 3) for x in h))
print("|d_1..d_4| = " + ", ".join(mp.nstr(mp.sqrt(abs(bil(d[k], [mp.conj(x) for x in d[k]]))), 6) for k in range(1, K + 1)))
sys.exit(0)
