"""Referee's own check, in the chart (rows_chart.txt, field.txt; own parser and own derivatives, numpy complex128),
of the helices A, B, C of M149 result.md Proposition 9 (continuation) and of the hypotheses of Proposition 10 there.

For a reversible helix (omega = 1, q = i qI, omG = lFG = mFFG = mGGG = 0) with given (t, omF, lGG, mFGG):
  P* = (t, c = i qI, d = -i qI, a = i t, u = 2 i tau, v = -2 i tau, eta = 0), tau = t - 2 qI, hF = 4 qI^2 - tau^2;
  hFF, lFF, hFFF, hFFFF, mFFF solved (Newton, complex) from D_u = D_e = R0 = R1 = R5 = 0; then all rows and D checked.
Linear test (Prop. 8): M = [J - i nu; dR0; dR1; dR2; dR5] (rows normalised); refined by Gauss-Newton in
(t, omF, lGG, mFGG, nu, v) at fixed qI.  Prop. 10: (H1) and the second-harmonic sufficient condition for (H2).
Run: swarm/sw run M149 swarm/M149/review/p10_chart.py
"""
import re, os, sys, time
from fractions import Fraction as Fr
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RDIR = os.path.join(HERE, "..", "attach", "rows")
RAW = ["t", "ti", "c", "ci", "d", "di", "a", "u", "v", "e"]
CON = ["dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
VARS = RAW + CON
IX = {n: i for i, n in enumerate(VARS)}

def parse_poly(s):
    s = s.replace(" ", "")
    terms = re.findall(r"[+-]?[^+-]+", s)
    E = np.zeros((len(terms), len(VARS)), dtype=np.int64); C = np.zeros(len(terms))
    for k, tm in enumerate(terms):
        sign = -1 if tm[0] == "-" else 1
        tm = tm.lstrip("+-")
        coef = Fr(1)
        for f in tm.split("*"):
            if re.fullmatch(r"\d+(/\d+)?", f):
                coef *= Fr(f)
            else:
                nm, _, ex = f.partition("^")
                E[k, IX[nm]] += int(ex) if ex else 1
        C[k] = float(sign * coef)
    return E, C

def load(path):
    out = {}
    for line in open(path):
        m = re.match(r"poly (\w+) = (.*);\s*$", line)
        if m:
            out[m.group(1)] = parse_poly(m.group(2))
    return out

T0 = time.time()
FIELD = load(os.path.join(RDIR, "field.txt"))
ROWS = load(os.path.join(RDIR, "rows_chart.txt"))
DN = ["D_t", "D_c", "D_d", "D_a", "D_u", "D_v", "D_e"]
RN = ["R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40"]
print(f"parsed: {time.time()-T0:.1f} s; terms per row:", [len(ROWS[n][1]) for n in RN])

def full(P, K):
    t, c, d, a, u, v, e = P
    x = dict(t=t, ti=1/t, c=c, ci=1/c, d=d, di=1/d, a=a, u=u, v=v, e=e)
    x.update(K)
    return np.array([x[n] for n in VARS], dtype=complex)

def terms(E, C, x, shift=None):
    Ee = E if shift is None else E - shift
    with np.errstate(all="ignore"):
        vals = np.prod(np.where(Ee == 0, 1.0 + 0j, x[None, :] ** Ee), axis=1)
    return C * vals

def value(poly, x):
    E, C = poly
    return terms(E, C, x).sum()

def raw_grad_hess(poly, x, need_hess=True):
    E, C = poly
    n = len(RAW)
    g = np.zeros(n, complex); H = np.zeros((n, n), complex)
    for al in range(n):
        sel = E[:, al] > 0
        if not sel.any():
            continue
        Ea, Ca = E[sel], C[sel] * E[sel, al]
        sh = np.zeros(len(VARS), np.int64); sh[al] = 1
        g[al] = terms(Ea, Ca, x, sh).sum()
        if need_hess:
            Eb = Ea - sh
            for be in range(n):
                sel2 = Eb[:, be] > 0
                if not sel2.any():
                    continue
                sh2 = np.zeros(len(VARS), np.int64); sh2[be] = 1
                H[al, be] = terms(Eb[sel2], Ca[sel2] * Eb[sel2, be], x, sh2).sum()
    return g, H

def chart_grad_hess(poly, P, K, need_hess=True):
    """gradient and Hessian in the 7 chart coordinates (t, c, d, a, u, v, e), inverses by the chain rule"""
    x = full(P, K)
    g, H = raw_grad_hess(poly, x, need_hess)
    t, c, d = P[0], P[1], P[2]
    J1 = np.zeros((10, 7), complex)
    J1[0, 0] = 1; J1[1, 0] = -1 / t**2; J1[2, 1] = 1; J1[3, 1] = -1 / c**2; J1[4, 2] = 1; J1[5, 2] = -1 / d**2
    J1[6, 3] = 1; J1[7, 4] = 1; J1[8, 5] = 1; J1[9, 6] = 1
    G = J1.T @ g
    if not need_hess:
        return G, None
    Hc = J1.T @ H @ J1
    Hc[0, 0] += g[1] * 2 / t**3; Hc[1, 1] += g[3] * 2 / c**3; Hc[2, 2] += g[5] * 2 / d**3
    return G, Hc

def helix(qI, t, omF, lGG, mFGG, K0=None):
    tau = t - 2 * qI
    P = np.array([t, 1j * qI, -1j * qI, 1j * t, 2j * tau, -2j * tau, 0], complex)
    K = dict(dl=-2j, hF=4 * qI**2 - tau**2, omF=omF, omG=0, lFG=0, lGG=lGG, mFFG=0, mGGG=0, mFGG=mFGG,
             hFF=0, lFF=0, hFFF=0, hFFFF=0, mFFF=0)
    unk = ["hFF", "lFF", "hFFF", "hFFFF", "mFFF"]
    eqs = [FIELD["D_u"], FIELD["D_e"], ROWS["R0_Xi"], ROWS["R1_W12"], ROWS["R5_H22"]]
    z = np.array([K0[n] for n in unk], complex) if K0 else np.zeros(5, complex)
    for it in range(8):          # affine in each unknown; Newton converges in one or two steps
        for n, val in zip(unk, z):
            K[n] = val
        f = np.array([value(p, full(P, K)) for p in eqs])
        Jm = np.zeros((5, 5), complex)
        for j, n in enumerate(unk):
            K2 = dict(K); K2[n] = K[n] + 1.0
            Jm[:, j] = np.array([value(p, full(P, K2)) for p in eqs]) - f
        z = z - np.linalg.solve(Jm, f)
    for n, val in zip(unk, z):
        K[n] = val
    return P, K

def linear_data(P, K):
    Jac = np.array([chart_grad_hess(FIELD[n], P, K, need_hess=False)[0] for n in DN])
    dR = {n: chart_grad_hess(ROWS[n], P, K, need_hess=False)[0] for n in RN}
    return Jac, dR

def test_matrix(Jac, dR, nu):
    rows = [Jac - 1j * nu * np.eye(7)]
    for n in ("R0_Xi", "R1_W12", "R2_W21", "R5_H22"):
        r = dR[n]; rows.append((r / np.linalg.norm(r))[None, :])
    return np.vstack(rows)

def refine(qI, x0, iters=12):
    """Gauss-Newton on (t, omF, lGG, mFGG, nu) and v: M(x) v = 0, <v, v0> = 1"""
    x = np.array(x0, float)
    P, K = helix(qI, *x[:4]); Jac, dR = linear_data(P, K)
    M = test_matrix(Jac, dR, x[4]); _, s, Vh = np.linalg.svd(M); v = Vh[-1].conj(); v0 = v.copy()
    def res(x, v):
        P, K = helix(qI, *x[:4]); Jac, dR = linear_data(P, K)
        M = test_matrix(Jac, dR, x[4])
        r = np.concatenate([M @ v, [np.vdot(v0, v) - 1]])
        return np.concatenate([r.real, r.imag])
    for it in range(iters):
        y = np.concatenate([x, v.real, v.imag])
        def F(y):
            return res(y[:5], y[5:12] + 1j * y[12:19])
        r = F(y)
        Jn = np.zeros((len(r), len(y)))
        for j in range(len(y)):
            h = 1e-7 * max(1.0, abs(y[j]))
            yp = y.copy(); yp[j] += h
            Jn[:, j] = (F(yp) - r) / h
        dy = np.linalg.lstsq(Jn, -r, rcond=None)[0]
        y = y + dy
        x, v = y[:5], y[5:12] + 1j * y[12:19]
        if np.linalg.norm(dy) < 1e-13:
            break
    return x, v, np.linalg.norm(F(np.concatenate([x, v.real, v.imag])))

def report(label, qI, x0):
    print(f"\n=== helix {label}: qI = {qI}; lane's values (t, omF, lGG, mFGG, nu) = {x0}")
    P, K = helix(qI, *x0[:4]); Jac, dR = linear_data(P, K)
    s = np.linalg.svd(test_matrix(Jac, dR, x0[4]), compute_uv=False)
    print(f"  at the lane's values: sigma_min/sigma_max of [J - i nu; dR0,1,2,5] = {s[-1]/s[0]:.2e}, next {s[-2]/s[0]:.2e}")
    x, v, rn = refine(qI, x0)
    print(f"  refined: t={x[0]:.13f} omF={x[1]:.13f} lGG={x[2]:.13f} mFGG={x[3]:.13f} nu={x[4]:.13f}  residual {rn:.1e}")
    P, K = helix(qI, *x[:4]); Jac, dR = linear_data(P, K)
    xx = full(P, K)
    print("  constants:", {n: complex(np.round(K[n], 10)) for n in ("hF", "hFF", "lFF", "hFFF", "mFFF", "hFFFF")})
    print("  max |Im| of the solved constants:", max(abs(K[n].imag) for n in ("hFF", "lFF", "hFFF", "mFFF", "hFFFF")))
    scale = lambda p: np.abs(terms(*p, xx)).sum()
    print("  |D_i(P*)|/scale:", [f"{abs(value(FIELD[n], xx))/max(scale(FIELD[n]),1e-300):.0e}" for n in DN])
    print("  |R_i(P*)|/scale:", [f"{abs(value(ROWS[n], xx))/scale(ROWS[n]):.0e}" for n in RN])
    ev, W = np.linalg.eig(Jac)
    order = np.argsort(ev.imag); ev, W = ev[order], W[:, order]
    print("  eigenvalues of dD:", ", ".join(f"{z.real:+.6f}{z.imag:+.6f}i" for z in ev))
    k = int(np.argmin(abs(ev - 1j * x[4]))); vv = W[:, k]
    gap = min(abs(ev[j] - ev[k]) for j in range(7) if j != k)
    print(f"  eigenvalue i nu: {ev[k]:.10f}; distance to the rest of the spectrum {gap:.3f}; "
          f"distance of 2 i nu from the spectrum {min(abs(ev - 2j*x[4])):.3f}")
    def rel(n, w):
        r = dR[n]; return abs(r @ w) / (np.abs(r) @ np.abs(w))
    print("  on the i nu eigenvector, |dR_i v| / sum|v_j d_j R_i|, i = 0..7:",
          [f"{rel(n, vv):.0e}" for n in RN])
    for j in range(7):
        if j != k and abs(ev[j].real) < 1e-6 * max(1, abs(ev[j])):
            print(f"  other centre eigenvalue {ev[j]:.6f}: max_i in (0,1,2,5) of the same ratio = "
                  f"{max(rel(n, W[:, j]) for n in ('R0_Xi','R1_W12','R2_W21','R5_H22')):.3f}")
    # second order (Prop. 10, sufficient condition for (H2))
    D2 = np.array([vv @ chart_grad_hess(FIELD[n], P, K)[1] @ vv for n in DN])
    Y = np.linalg.solve(2j * x[4] * np.eye(7) - Jac, D2 / 4)
    out = []
    for n in ("R0_Xi", "R1_W12", "R2_W21", "R5_H22"):
        g, H = chart_grad_hess(ROWS[n], P, K)
        p1, p2 = g @ Y, (vv @ H @ vv) / 4
        out.append(abs(p1 + p2) / (abs(p1) + abs(p2)))
    print("  second harmonic: |dR_i Y + R_i''(v,v)/4| / (|dR_i Y| + |R_i''(v,v)/4|), i = 0,1,2,5:",
          [f"{z:.3f}" for z in out])

pts = {"A": (0.085, [0.6003041756328, 4.5736786726190, -1.5340733071299, 5.5995042422511, 0.9825853313887]),
       "B": (0.1, [0.7133480252, 10.65519242, -257.2581133, 107.1625005, 5.199136699]),
       "C": (-0.2, [0.5057917448224, 5.3367598771701, -8.6745521599196, 26.5480476238729, 0.6958439412274])}
for lab, (qI, x0) in pts.items():
    report(lab, qI, x0)
print(f"\ndone: {time.time()-T0:.1f} s")
