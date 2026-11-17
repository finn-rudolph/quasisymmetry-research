"""M36 v3: numerical check, in this lane's engine, of the input of theorem.md Prop. 3 (guide Prop. 4.2):
for a stage-(n-1) jet in axis-type normal form the consistency conditions of the level-n linear system
(c = Q_n^T b_n, Q_n = left null space of A_n, (n-2)^2 numbers) are a FIXED linear function c = L phi of the
binom(n-2,2) coefficients phi = [Phi]_(n-4), Phi = Laplace(u . grad |grad chi|^2), with L injective.
Then phi = 0 <=> the level-n system is consistent.  Random real stage-(n-1) jets (they do not extend in general),
least-squares fit of L on half of them, test on the other half.
usage: v3_prop42_check.py [nmax=9] [samples per level = 3 * binom(n-2,2), at least 12]"""
import jetsys  # noqa
import sys
from math import comb
import numpy as np
from jetsys import JetSys
from jetlib import Solver
nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9


def pdiff(f, i):
    out = {}
    for m, c in f.items():
        if m[i]:
            mm = list(m); mm[i] -= 1
            out[tuple(mm)] = c * m[i]
    return out


def pmul_into(out, f, g, dmax):
    for m, c in f.items():
        dm = dmax - sum(m)
        if dm < 0:
            continue
        for n_, e in g.items():
            if sum(n_) <= dm:
                k_ = (m[0] + n_[0], m[1] + n_[1], m[2] + n_[2])
                out[k_] = out.get(k_, 0.0) + c * e


def phi_coeffs(S, X, d):
    chi = {m: X[i] for m, i in S.ic.items() if X[i] != 0}
    u = [{m: X[i] for m, i in S.iu[c].items() if X[i] != 0} for c in range(3)]
    B = [pdiff(chi, i) for i in range(3)]
    F = {}
    for i in range(3):
        pmul_into(F, B[i], B[i], d + 3)
    UF = {}
    for c in range(3):
        pmul_into(UF, u[c], pdiff(F, c), d + 2)
    Phi = {}
    for i in range(3):
        for m, c in pdiff(pdiff(UF, i), i).items():
            Phi[m] = Phi.get(m, 0.0) + c
    mons = [m for m in S.iu[0] if sum(m) == d]
    return np.array([Phi.get(m, 0.0) for m in mons])


ok_all = True
for n in range(5, nmax + 1):
    S = JetSys(n)
    sv = Solver(n - 1, 'k')
    key = {c: i for i, c in enumerate(S.cols)}
    mp_ = np.array([key[c] for c in sv.S.cols])
    Xl = np.zeros(S.n); Xl[S.ic[(0, 0, 1)]] = 1; Xl[S.iu[2][(0, 0, 0)]] = 1
    rows = np.nonzero(S.rowlev == n)[0]; cols = np.nonzero(S.collev == n)[0]
    An = S.jacobian(Xl)[np.ix_(rows, cols)]
    U, sv_, Vh = np.linalg.svd(An)
    rk = int((sv_ > 1e-9 * sv_[0]).sum())
    Qn = U[:, rk:]                                    # left null space: (n-2)^2 columns
    ng = comb(n - 2, 2)
    M = max(12, 3 * ng)
    rng = np.random.default_rng(100 + n)
    C = []; PH = []
    while len(C) < M:
        X, f, log, ok = sv.staged(rng, amp=0.6)
        if not ok:
            continue
        X = sv.polish(X)
        Z = np.zeros(S.n); Z[mp_] = X
        C.append(Qn.T @ S.residual(Z)[rows])          # level-n unknowns are 0: the residual is b_n
        PH.append(phi_coeffs(S, Z, n - 4))
    C = np.array(C); PH = np.array(PH)
    h = M // 2
    Lt, *_ = np.linalg.lstsq(PH[:h], C[:h], rcond=None)            # C = PH @ Lt
    err = np.linalg.norm(PH[h:] @ Lt - C[h:]) / np.linalg.norm(C[h:])
    rkL = np.linalg.matrix_rank(Lt, tol=1e-8 * np.linalg.norm(Lt))
    rkC = np.linalg.matrix_rank(C, tol=1e-8 * np.linalg.norm(C))
    good = err < 1e-7 and rkL == ng and rkC == ng and Qn.shape[1] == (n - 2) ** 2
    ok_all &= good
    print('level %d: cokernel %d (= (n-2)^2: %s), genuine %d; rank of the sampled conditions %d; c = L phi on the test half: relative error %.1e; rank L = %d  -> %s'
          % (n, Qn.shape[1], Qn.shape[1] == (n - 2) ** 2, ng, rkC, err, rkL, 'OK' if good else 'FAILED'), flush=True)
print('ALL OK' if ok_all else 'SOME FAILED')
