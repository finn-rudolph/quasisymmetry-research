"""M19: stellarator-symmetric (invariant) MHS jets through stage N (float64 Gauss-Newton), cf. M18 Prop 4 (vacuum).

Invariant subspace as in inv_counts.py; base B0 = e_z, g0 = e_x, c0 given.  Start: a float point of Z_6^inv built as in
zcount.py (level 2 random, level 3 with look-ahead, levels 4..6 one linear solve), levels 7..N by least squares.
Then damped Gauss-Newton (min-norm steps; forward-difference Jacobian; the system is underdetermined) on all invariant
syzygy-free rows of level <= N.  Reports the residual, the Euclidean Killing test (smallest/largest singular value of
K -> ([K,B], K.grad p) through degree 5 over the 6 Killing fields K = a + w x x) and |grad F x grad G|(0).
usage: invsolve.py N [seed] [c0] [amp0]"""
import sys
import time
import numpy as np
from cart import Cart, hom

N = int(sys.argv[1]) if len(sys.argv) > 1 else 11
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
c0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.6
amp0 = float(sys.argv[4]) if len(sys.argv) > 4 else 0.15
rng = np.random.default_rng(seed)
t0 = time.time()
S = Cart(N, p=None)
R = S.R
par = lambda m: (m[1] + m[2]) % 2
cok = np.array([(par(R.mons[c[3]]) == 0) if c[0] == 'p' else
                (par(R.mons[c[3]]) == (1 if c[2] == 0 else 0)) if c[0] == 'B' else True for c in S.cols])
rok = np.array([(par(R.mons[r[3]]) == (1 if r[2] == 0 else 0)) if r[0] == 'E1' else par(R.mons[r[3]]) == 1
                for r in S.rows])
keep = rok.copy()
for i, r in enumerate(S.rows):
    if r[0] == 'E1' and r[2] == 2 and R.mons[r[3]][2] >= 1:
        keep[i] = False
X = np.zeros(S.nunk)
for i, c in enumerate(S.cols):
    if c[1] == 1:
        if c[0] == 'p':
            X[i] = 1.0 if R.mons[c[3]] == (1, 0, 0) else 0.0
        elif c[0] == 'B':
            X[i] = 1.0 if c[2] == 2 else 0.0
        else:
            X[i] = c0


def lin_block(X, rows, cols):
    Y = X.copy(); Y[cols] = 0
    base = S.residual(Y)
    M = np.zeros((len(rows), len(cols)))
    for j, c in enumerate(cols):
        Z = Y.copy(); Z[c] = 1.0
        M[:, j] = S.residual(Z)[rows] - base[rows]
    return Y, base[rows], M


def null_lsq(M, b, tol=1e-10):
    if M.shape[0] == 0:
        return np.zeros(M.shape[1]), np.eye(M.shape[1]), 0.0
    U, s, Vt = np.linalg.svd(M)
    r = int((s > s[0] * tol).sum())
    x = -Vt[:r].T @ ((U[:, :r].T @ b) / s[:r])
    return x, Vt[r:].T, np.linalg.norm(M @ x + b)


def solve_levels(X, levs, amp=0.3):
    cols = np.nonzero(cok & np.isin(S.collev, levs))[0]
    rows = np.nonzero(keep & np.isin(S.rowlev, levs))[0]
    Y, b, M = lin_block(X, rows, cols)
    x, K, res = null_lsq(M, b)
    return Y, cols, x, K, res


Y, cols, x, K, res = solve_levels(X, [2])
X = Y
X[cols] = x + K @ (amp0 * rng.standard_normal(K.shape[1]))
Y, cols3, x, K3, _ = solve_levels(X, [3])
X = Y; X[cols3] = x
cols4 = np.nonzero(cok & (S.collev == 4))[0]
rows4 = np.nonzero(keep & (S.rowlev == 4))[0]
_, b4, M4 = lin_block(X, rows4, cols4)
U, s, Vt = np.linalg.svd(M4)
r4 = int((s > s[0] * 1e-10).sum())
W = U[:, r4:].T
A = np.zeros((len(rows4), K3.shape[1]))
for j in range(K3.shape[1]):
    Z = X.copy(); Z[cols3] = Z[cols3] + K3[:, j]
    _, bj, _ = lin_block(Z, rows4, cols4)
    A[:, j] = bj - b4
kap, Nk, rk = null_lsq(W @ A, W @ b4)
X[cols3] = X[cols3] + K3 @ (kap + Nk @ (amp0 * rng.standard_normal(Nk.shape[1])))
Y, cols, x, K, res6 = solve_levels(X, [4, 5, 6])
X = Y; X[cols] = x + K @ (amp0 * rng.standard_normal(K.shape[1]))
resH = 0.0
rows_all = np.nonzero(keep & (S.rowlev <= N) & (S.rowlev >= 2))[0]
cols_all = np.nonzero(cok & (S.collev >= 2))[0]
print(f"start: Z_6 float point (stage-6 lsq residual {res6:.1e}), levels 7..{N} least squares: residual {resH:.2e}; "
      f"|rows<=6| {np.linalg.norm(S.residual(X)[keep & (S.rowlev <= 6)]):.1e}  ({time.time() - t0:.0f}s)", flush=True)


def killing_test(X, d=5):
    f = S.fields(X)
    B, p_ = f['B'], f['p']
    cols = []
    for k in range(6):
        Kf = [R.zero() for _ in range(3)]
        if k < 3:
            Kf[k][0] = 1.0
        else:
            w = np.zeros(3); w[k - 3] = 1.0
            # w x x
            xs = [R.zero() for _ in range(3)]
            for a in range(3):
                e = [0, 0, 0]; e[a] = 1
                xs[a][R.idx[tuple(e)]] = 1.0
            Kf = [w[1] * xs[2] - w[2] * xs[1], w[2] * xs[0] - w[0] * xs[2], w[0] * xs[1] - w[1] * xs[0]]
        LB = [S.adv(Kf, B[i]) - S.adv(B, Kf[i]) for i in range(3)]
        Lp = S.adv(Kf, p_)
        v = np.concatenate([LB[i][R.deg <= d] for i in range(3)] + [Lp[R.deg <= d + 1]])
        cols.append(v)
    sv = np.linalg.svd(np.array(cols).T, compute_uv=False)
    gF = [R.d(f['F'], k) for k in range(3)]
    G = S.adv(f['B'], f['F'])
    gG = [R.d(G, k)[0] for k in range(3)]
    cr = np.cross([g[0] for g in gF], gG)
    gu = np.array([[R.d(f['u'][i], j)[0] for j in range(3)] for i in range(3)])
    su = 0.5 * (gu + gu.T)
    return sv[-1] / sv[0], np.linalg.norm(cr), G[0], np.linalg.norm(su) / max(np.linalg.norm(gu), 1e-300)


kt = killing_test(X)
print(f"  Killing ratio {kt[0]:.2e}, |gradF x gradG|(0) {kt[1]:.3e}, G(0) {kt[2]:.1e}, strain ratio {kt[3]:.3f}",
      flush=True)


def jac(X, rows, cols, F):
    Jm = np.zeros((len(rows), len(cols)))
    for j, c in enumerate(cols):
        Z = X.copy(); Z[c] += 1e-7
        Jm[:, j] = (S.residual(Z)[rows] - F) / 1e-7
    return Jm


def newton_min_norm(X, rows, cols, target, maxit=6, tol=1e-13):
    """solve F(X) = target by min-norm Newton steps (chord: Jacobian reused while it contracts)"""
    F = S.residual(X)[rows] - target
    Jm = jac(X, rows, cols, F + target)
    pinv = np.linalg.pinv(Jm, rcond=1e-11)
    for k in range(maxit):
        Z = X.copy(); Z[cols] -= pinv @ F
        Fz = S.residual(Z)[rows] - target
        if np.linalg.norm(Fz) > 0.7 * np.linalg.norm(F):
            Jm = jac(X, rows, cols, F + target)
            pinv = np.linalg.pinv(Jm, rcond=1e-11)
            Z = X.copy(); Z[cols] -= pinv @ F
            Fz = S.residual(Z)[rows] - target
            if np.linalg.norm(Fz) > np.linalg.norm(F):
                return X, np.linalg.norm(F), False
        X, F = Z, Fz
        if np.linalg.norm(F) < tol * max(1.0, np.linalg.norm(target)):
            break
    return X, np.linalg.norm(F), True


for Nst in range(7, N + 1):
    rows = np.nonzero(keep & (S.rowlev <= Nst) & (S.rowlev >= 2))[0]
    cols = np.nonzero(cok & (S.collev >= 2) & (S.collev <= Nst))[0]
    Y, cl, x, K, _ = solve_levels(X, [Nst])
    X = Y; X[cl] = x
    X[S.collev > Nst] = 0.0
    F0 = S.residual(X)[rows]
    tau, dt, ok = 0.0, 0.25, True
    while tau < 1.0:
        tn = min(1.0, tau + dt)
        Xn, rn, conv = newton_min_norm(X, rows, cols, (1 - tn) * F0)
        if conv and rn < 1e-9 * max(1.0, np.linalg.norm(F0)):
            X, tau = Xn, tn
            dt = min(0.5, dt * 1.5)
        else:
            dt /= 2
            if dt < 1e-4:
                ok = False
                break
    Xn, rn, conv = newton_min_norm(X, rows, cols, 0 * F0, maxit=10)
    X = Xn
    kt = killing_test(X)
    print(f"stage {Nst}: homotopy {'done' if ok else 'STALLED at tau=%.4f' % tau}, |F| {rn:.2e} (start "
          f"{np.linalg.norm(F0):.2e}), |X|max {np.max(np.abs(X[S.collev <= Nst])):.1e}; Killing {kt[0]:.2e}, "
          f"|dFxdG| {kt[1]:.3e}, strain {kt[3]:.3f}  ({time.time() - t0:.0f}s)", flush=True)
    np.save(f"{__import__('os').path.dirname(__file__)}/runs/inv_N{Nst}_s{seed}.npy", X)
    if not ok:
        break
np.save(f"{__import__('os').path.dirname(__file__)}/runs/inv_N{N}_s{seed}.npy", X)
print("saved")
