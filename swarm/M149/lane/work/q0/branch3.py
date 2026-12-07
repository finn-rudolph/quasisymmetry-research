"""Same as work/q0/branch2.py, but with the linearisation done analytically (no finite differences), so that the
kernel condition can be solved to rounding accuracy.  (float)

Helix: omega = 1, t = t0, q = i*qI, reversible constants.  Complexified mode e^{lam s}, lam = i nu, with amplitudes
(T, Q, Qb) of (dt, dq, dqbar).  From the definitions of BRIEF.md, with sig = delta t0 + 2(q - qbar), Sg = delta T + 2(Q - Qb):
   q_j = (-sig)^j q,  qbar_j = sig^j qbar,  a = q + qbar - delta t0/2,
   dq_{j+1} = (lam - sig) dq_j - Sg q_j,   dqbar_{j+1} = (lam + sig) dqbar_j + Sg qbar_j,
   da = Q + Qb - delta T/2 - lam T/(2 t0),   item 1:  lam da + 2 a da + 2 delta (T q + t0 Q),
   row R:  sum over x in {t, a, q_j, qbar_j} of dR/dx * dx   (partial derivatives of the q-form polynomials).
M(p) = the 11 x 3 matrix of these linear forms, p = (t0, omF, lGG, mFGG, nu).

    python3 -u work/q0/branch3.py K SIGN [QMAX]     (K = 1..6: helix of Proposition 9;  SIGN = +1/-1: sign of qI)
"""
import sys; sys.path.insert(0, 'work/q0')
from fractions import Fraction
import numpy as np, branch2 as B
from scipy.optimize import least_squares
qform = B.qform; dl = B.dl
VARS = list(qform.VARS); JET = ['t', 'a'] + [f'q{j}' for j in range(7)] + [f'qb{j}' for j in range(7)]

class Poly:
    def __init__(self, E, c):
        self.E, self.c = E, c
        self.used = [j for j in range(E.shape[1]) if E[:, j].any()] if len(c) else []
        if len(c):
            self.lo = E.min(axis=0); self.hi = E.max(axis=0); self.idx = [E[:, j] - self.lo[j] for j in self.used]
        self.ders = {}
    def __call__(self, vals):
        if not len(self.c):
            return 0j
        val = self.c.copy()
        for j, ix in zip(self.used, self.idx):
            val = val * (vals[j] ** np.arange(self.lo[j], self.hi[j] + 1))[ix]
        return val.sum()
    def der(self, j):
        if j not in self.ders:
            m = self.E[:, j] != 0
            E2 = self.E[m].copy(); e = E2[:, j].copy(); E2[:, j] -= 1
            self.ders[j] = Poly(E2, self.c[m] * e)
        return self.ders[j]

POLY = {n: Poly(np.array(list(B.Qrows[n].keys()), dtype=int), np.array([complex(v) for v in B.Qrows[n].values()])) for n in qform.ROWS}

def Mexact(p, qI):
    t0, omF, lGG, mFGG, nu = p
    c, defect, base = B.base_consts(t0, qI, omF, lGG, mFGG)
    lam = 1j * nu; q = 1j * qI; qb = -1j * qI; sig = dl * t0 + 2 * (q - qb); a0 = q + qb - dl * t0 / 2
    qs = [q * (-sig) ** j for j in range(7)]; qbs = [qb * sig ** j for j in range(7)]
    pt = dict(c, t=t0, a=a0); pt.update({f'q{j}': qs[j] for j in range(7)}); pt.update({f'qb{j}': qbs[j] for j in range(7)})
    vals = np.array([pt.get(v, 0) for v in VARS], dtype=complex)
    grads = {n: {x: POLY[n].der(VARS.index(x))(vals) for x in JET} for n in qform.ROWS}
    cols = []
    for T, Q, Qb in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        Sg = dl * T + 2 * (Q - Qb); dq = [Q + 0j]; dqb = [Qb + 0j]
        for j in range(6):
            dq.append((lam - sig) * dq[-1] - Sg * qs[j]); dqb.append((lam + sig) * dqb[-1] + Sg * qbs[j])
        da = Q + Qb - dl * T / 2 - lam * T / (2 * t0)
        dx = dict(t=T, a=da); dx.update({f'q{j}': dq[j] for j in range(7)}); dx.update({f'qb{j}': dqb[j] for j in range(7)})
        cols.append([lam * da + 2 * a0 * da + 2 * dl * (T * q + t0 * Q)] + [sum(grads[n][x] * dx[x] for x in JET) for n in qform.ROWS])
    return np.array(cols).T, c, defect, base

B.Mmat = Mexact          # kernel() and resid() of branch2 now use the analytic linearisation

def start(K):
    sols = eval(open("work/q0/lin8.real").read().strip().rstrip(":").replace("^", "**"))[1][1]
    names = ["z", "mFGG", "lGG", "N", "omF", "mu"]
    pts = [v for v in ({n: float((Fraction(x) + Fraction(y)) / 2) for n, (x, y) in zip(names, r)} for r in sols) if v["mu"] > 0 and v["N"] > 0]
    v = pts[K - 1]
    return np.array([v["mu"], v["omF"], v["lGG"], v["mFGG"], v["N"] ** 0.5])

if __name__ == "__main__":
    K, sign = int(sys.argv[1]), int(sys.argv[2]); qmax = float(sys.argv[3]) if len(sys.argv) > 3 else 0.2
    p = start(K); sc = np.linalg.norm(Mexact(p, 0.0)[0], axis=1)
    r, S, w, c, defect, base = B.kernel(p, 0.0, sc)
    print(f"helix {K}, qI=0: singular values of M (rows scaled): {S[0]:.4f} {S[1]:.4f} {S[2]:.2e}; kernel (T,Q,Qb)={np.array2string(w, precision=6)}", flush=True)
    qa = 0.0; dq = 0.0005; pprev = None; qprev = None; tol = 1e-11; n = 0
    while qa < qmax - 1e-12 and dq > 1e-6:
        qn = min(qa + dq, qmax); qI = sign * qn
        guess = p if pprev is None else p + (p - pprev) * (qn - qa) / (qa - qprev)
        s = least_squares(B.resid, guess, args=(qI, sc), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=60, x_scale='jac')
        r, S, w, c, defect, base = B.kernel(s.x, qI, sc)
        if S[-1] < tol * S[0] and S[-2] > 1e-4 * S[0] and np.linalg.norm(s.x - guess) < 0.3 * (1 + np.linalg.norm(p)) and s.x[0] > 0 and s.x[4] > 0:
            pprev, qprev, p, qa = p, qa, s.x, qn; n += 1
            print(f"q={qI:+.8f}i t={p[0]:.13f} omF={p[1]:.13f} lGG={p[2]:.13f} mFGG={p[3]:.12f} nu={p[4]:.13f} | hF={c['hF']:.8f} hFF={c['hFF']:.6f} lFF={c['lFF']:.6f} hFFF={c['hFFF']:.6f} mFFF={c['mFFF']:.6f} hFFFF={c['hFFFF']:.5f}"
                  f" | smin/smax={S[-1] / S[0]:.1e} s2/smax={S[-2] / S[0]:.2f} base={base:.0e}", flush=True)
            dq *= 1.5
        else:
            print(f"  q={qI:+.8f}i: not converged (smin/smax={S[-1] / S[0]:.1e}, s2/smax={S[-2] / S[0]:.1e}); halving the step", flush=True)
            dq /= 2
    print("done")
