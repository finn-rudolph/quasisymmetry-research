"""Hypotheses (H1), (H2) of Proposition 10 at all points of the continuation logs work/q0/branch3_*.log with nu > 1e-3,
hF < 0 and |q_I| >= QMIN (float, chart).  For each point (refined at the printed q_I):
  lin  = max_i |dR_i.v| / sum_j |v_j d_j R_i|, i = 0..7, on the eigenvector v of i nu          (linear test fails: ~ 0)
  gap  = distance of i nu from the rest of the spectrum of dD                                   ((H1): simple)
  h1   = min over the other eigenvectors v' with |Re lambda| < 1e-6 of max_{i in {0,1,2,5}} |dR_i.v'| / sum_j |v'_j d_j R_i|
  d2   = distance of 2 i nu from the spectrum
  h2   = max_{i in {0,1,2,5}} |dR_i.Y + R_i''(v,v)/4| / (|dR_i.Y| + |R_i''(v,v)/4|),  Y = (2 i nu - J)^{-1} D''(v,v)/4

    python3 -u work/q0/scan_branch.py [QMIN]        (default 0.02)
"""
import sys, glob, re; sys.path.insert(0, 'work'); sys.path.insert(0, 'work/q0')
import numpy as np, num, hopf_lib as H, linper as LP, branch2 as B, branch3
from num import ALL
from scipy.optimize import least_squares
qmin = float(sys.argv[1]) if len(sys.argv) > 1 else 0.02
rows = [LP.FP(r.E, r.c) for r in num.ROWS]; field = [LP.FP(f.E, f.c) for f in num.FIELD]
def rel(r, x, v):
    return abs(LP.dirder(r, x, v)) / sum(abs(v[j] * r.der[j](x)) for j in range(7) if r.der[j] is not None)
def analyse(qI, p0):
    sc = np.linalg.norm(B.Mmat(p0, qI)[0], axis=1)
    p = least_squares(B.resid, p0, args=(qI, sc), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=40, x_scale='jac').x
    r, S, w, c, defect, base = B.kernel(p, qI, sc)
    t0, omF, lGG, mFGG, nu = p
    x, tau = H.stationary(np.array([t0, 0.0, qI, omF, 0.0, 0.0, lGG]))
    for name in ('hFFF', 'hFFFF', 'mFFF', 'mFFG', 'mFGG', 'mGGG'):
        x[ALL.index(name)] = c[name]
    J = np.array([num.chartgrad(f, x) for f in num.FIELD]); ev, vec = np.linalg.eig(J)
    k = int(np.argmin(abs(ev - 1j * nu))); v = vec[:, k] / np.linalg.norm(vec[:, k])
    for r_ in rows: LP.dirder(r_, x, v)
    lin = max(rel(r_, x, v) for r_ in rows)
    gap = min(abs(ev[j] - ev[k]) for j in range(7) if j != k)
    kb = int(np.argmin(abs(ev + 1j * nu)))
    h1 = min([max(rel(rows[i], x, vec[:, j] / np.linalg.norm(vec[:, j])) for i in (0, 1, 2, 5)) for j in range(7) if j not in (k, kb) and abs(ev[j].real) < 1e-6] or [np.inf])
    d2 = min(abs(ev - 2j * nu)); h = 1e-5
    def second(f):
        xp = x.astype(complex).copy(); xm = xp.copy(); xp[:7] += h * v; xm[:7] -= h * v
        return (LP.dirder(f, xp, v) - LP.dirder(f, xm, v)) / (2 * h)
    Y = np.linalg.solve(2j * nu * np.eye(7) - J, np.array([second(f) for f in field]) / 4)
    h2 = 0.0
    for i in (0, 1, 2, 5):
        a1 = LP.dirder(rows[i], x, Y); a2 = second(rows[i]) / 4; h2 = max(h2, abs(a1 + a2) / (abs(a1) + abs(a2)))
    return S[-1] / S[0], abs(ev[k].real), lin, gap, h1, d2, h2, c['hF'], nu
tot = []
for f in sorted(glob.glob("work/q0/branch3_*.log")):
    for line in open(f):
        m = re.match(r"q=([-+0-9.]+)i t=([-0-9.]+) omF=([-0-9.]+) lGG=([-0-9.]+) mFGG=([-0-9.]+) nu=([-0-9.]+) \| hF=([-0-9.]+)", line)
        if not m: continue
        g = [float(a) for a in m.groups()]
        if g[5] <= 1e-3 or g[6] >= 0 or abs(g[0]) < qmin: continue
        try:
            res = analyse(g[0], np.array(g[1:6]))
        except Exception as e:
            print(f"{f[-6:-4]} q={g[0]:+.5f}i: failed {e!r}"[:120]); continue
        tot.append(res)
        print(f"{f[-6:-4]} q={g[0]:+.5f}i hF={res[7]:8.4f} nu={res[8]:7.4f}  smin/smax={res[0]:.0e} Re(lam)={res[1]:.0e} lin={res[2]:.0e}  gap={res[3]:.3f} h1={res[4]:.3f} d2={res[5]:.3f} h2={res[6]:.3f}", flush=True)
tot = np.array(tot)
ok = tot[tot[:, 0] < 1e-10]
print(f"{len(tot)} points, {len(ok)} with smin/smax < 1e-10; over these: max lin = {ok[:, 2].max():.1e}, min gap = {ok[:, 3].min():.3f}, min h1 = {ok[:, 4].min():.3f}, min d2 = {ok[:, 5].min():.3f}, min h2 = {ok[:, 6].min():.3f}")
