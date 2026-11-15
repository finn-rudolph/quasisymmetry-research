"""M19: does the invariant (stellarator-symmetric) stage-11 MHS jet of invsolve.py extend to stage 12?  (float64)
Loads runs/inv_N11_s<seed>.npy (layout of Cart(11)), embeds it in Cart(12), pads level 12 by least squares and runs
(a) the homotopy F(y) = (1-tau) F(y_start) for all invariant syzygy-free rows of level <= 12 (min-norm Newton), then
(b) Levenberg-Marquardt on the same rows from the last homotopy point, reporting the residual floor, the rows of
level <= 11, the Killing ratio and |dF x dG|(0).  Expected (count: stage 12 adds 11 conditions to an expected
1-dimensional family): no solution; this is numerical evidence only.
usage: inv12.py [seed] [lm_iters]"""
import os
import sys
import time
import numpy as np
from cart import Cart

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
lmit = int(sys.argv[2]) if len(sys.argv) > 2 else 30
HERE = os.path.dirname(os.path.abspath(__file__))
t0 = time.time()
S11 = Cart(11, p=None)
X11 = np.load(os.path.join(HERE, 'runs', f'inv_N11_s{seed}.npy'))
S = Cart(12, p=None)
R = S.R
X = np.zeros(S.nunk)
idx12 = {c: i for i, c in enumerate(S.cols)}
for i, c in enumerate(S11.cols):
    name, lev, comp, m = c
    if name in ('p', 'B'):
        m12 = R.idx[S11.R.mons[m]]
        X[idx12[(name, lev, comp, m12)]] = X11[i]
    else:
        X[idx12[c]] = X11[i]
par = lambda m: (m[1] + m[2]) % 2
cok = np.array([(par(R.mons[c[3]]) == 0) if c[0] == 'p' else
                (par(R.mons[c[3]]) == (1 if c[2] == 0 else 0)) if c[0] == 'B' else True for c in S.cols])
rok = np.array([(par(R.mons[r[3]]) == (1 if r[2] == 0 else 0)) if r[0] == 'E1' else par(R.mons[r[3]]) == 1
                for r in S.rows])
keep = rok.copy()
for i, r in enumerate(S.rows):
    if r[0] == 'E1' and r[2] == 2 and R.mons[r[3]][2] >= 1:
        keep[i] = False
rows = np.nonzero(keep & (S.rowlev >= 2))[0]
cols = np.nonzero(cok & (S.collev >= 2))[0]
r11 = keep & (S.rowlev <= 11)
print(f"loaded stage-11 jet: rows <= 11 {np.linalg.norm(S.residual(X)[r11]):.2e}", flush=True)
# pad level 12 by least squares
c12 = np.nonzero(cok & (S.collev == 12))[0]
rw12 = np.nonzero(keep & (S.rowlev == 12))[0]
base = S.residual(X)
M = np.zeros((len(rw12), len(c12)))
for j, c in enumerate(c12):
    Z = X.copy(); Z[c] = 1.0
    M[:, j] = S.residual(Z)[rw12] - base[rw12]
X[c12] = np.linalg.lstsq(M, -base[rw12], rcond=1e-12)[0]
F0 = S.residual(X)[rows]
print(f"level 12 padded: |F| {np.linalg.norm(F0):.3e} (only level-12 rows nonzero: rows<=11 "
      f"{np.linalg.norm(S.residual(X)[r11]):.1e})  ({time.time() - t0:.0f}s)", flush=True)


def jac(X, F):
    Jm = np.zeros((len(rows), len(cols)))
    for j, c in enumerate(cols):
        Z = X.copy(); Z[c] += 1e-7
        Jm[:, j] = (S.residual(Z)[rows] - F) / 1e-7
    return Jm


def killing_rank(X, d=5):
    f = S.fields(X)
    B, p_ = f['B'], f['p']
    xs = [R.zero() for _ in range(3)]
    for a in range(3):
        e = [0, 0, 0]; e[a] = 1
        xs[a][R.idx[tuple(e)]] = 1.0
    cl = []
    for k in range(6):
        if k < 3:
            Kf = [R.zero() for _ in range(3)]; Kf[k][0] = 1.0
        else:
            w = np.zeros(3); w[k - 3] = 1.0
            Kf = [w[1] * xs[2] - w[2] * xs[1], w[2] * xs[0] - w[0] * xs[2], w[0] * xs[1] - w[1] * xs[0]]
        LB = [S.adv(Kf, B[i]) - S.adv(B, Kf[i]) for i in range(3)]
        cl.append(np.concatenate([LB[i][R.deg <= d] for i in range(3)] + [S.adv(Kf, p_)[R.deg <= d + 1]]))
    sv = np.linalg.svd(np.array(cl).T, compute_uv=False)
    G = S.adv(f['B'], f['F'])
    cr = np.cross([R.d(f['F'], k)[0] for k in range(3)], [R.d(G, k)[0] for k in range(3)])
    return sv[-1] / sv[0], np.linalg.norm(cr)


# (a) homotopy
tau, dt = 0.0, 0.25
Fc = F0.copy()
while tau < 1.0 and dt > 1e-4:
    tn = min(1.0, tau + dt)
    target = (1 - tn) * F0
    Y = X.copy()
    F = S.residual(Y)[rows] - target
    Jm = jac(Y, F + target)
    pinv = np.linalg.pinv(Jm, rcond=1e-11)
    good = False
    for k in range(6):
        Z = Y.copy(); Z[cols] -= pinv @ F
        Fz = S.residual(Z)[rows] - target
        if np.linalg.norm(Fz) > 0.7 * np.linalg.norm(F):
            break
        Y, F = Z, Fz
        if np.linalg.norm(F) < 1e-9 * np.linalg.norm(F0):
            good = True
            break
    if good:
        X, tau = Y, tn
        dt = min(0.5, dt * 1.5)
    else:
        dt /= 2
kr = killing_rank(X)
print(f"(a) homotopy {'reached tau=1' if tau >= 1 else 'STALLED at tau=%.4f' % tau}; |F| {np.linalg.norm(S.residual(X)[rows]):.3e}, "
      f"Killing {kr[0]:.2e}, |dFxdG| {kr[1]:.3e}  ({time.time() - t0:.0f}s)", flush=True)
# (b) Levenberg-Marquardt floor
F = S.residual(X)[rows]
lam = 1e-4
for it in range(lmit):
    Jm = jac(X, F)
    U, s, Vt = np.linalg.svd(Jm, full_matrices=False)
    acc = False
    while lam < 1e8:
        dz = -Vt.T @ ((s / (s ** 2 + lam * s[0] ** 2)) * (U.T @ F))
        Z = X.copy(); Z[cols] += dz
        Fz = S.residual(Z)[rows]
        if np.linalg.norm(Fz) < np.linalg.norm(F):
            X, F, acc = Z, Fz, True
            lam = max(lam / 3, 1e-14)
            break
        lam *= 4
    if not acc:
        print(f"  LM: no further decrease at it {it}", flush=True)
        break
    if it % 5 == 4:
        kr = killing_rank(X)
        g = Jm.T @ F
        print(f"  LM it {it}: |F| {np.linalg.norm(F):.4e}, rel. gradient {np.linalg.norm(g) / (s[0] * np.linalg.norm(F)):.1e}, "
              f"lam {lam:.0e}, |X|max {np.max(np.abs(X)):.1e}, Killing {kr[0]:.2e}, |dFxdG| {kr[1]:.3e}  "
              f"({time.time() - t0:.0f}s)", flush=True)
np.save(os.path.join(HERE, 'runs', f'inv12_s{seed}.npy'), X)
print("saved")
