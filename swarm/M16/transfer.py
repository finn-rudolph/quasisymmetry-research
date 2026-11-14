"""R6 (exact mod p): transfer rank t_L = rank of  K_{L-1} -> coker_L,  t -> Q_L^T J[level-L rows, level-(L-1) cols] t,
where K_{L-1} = kernel of the level-(L-1) symbol and Q_L the left null space of the level-L symbol (genuine
conditions + syzygies).  This pairing involves X_{L-1} (x) X_2 only, so it depends on (X_1, X_2) alone.
X_1 random, X_2 random in the solution space of the level-2 equations (linear given X_1); also at the
axisymmetric seed's (X_1, X_2).  Also: how much of coker_L is reached by the syzygy part (should be 0).
usage: transfer.py Lmax [seed]"""
import sys
from math import comb
import numpy as np
from vj import Stage, P, rank, nullspace, rref
from seeds import axisym

Lmax = int(sys.argv[1]); seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
rng = np.random.default_rng(seed)
S = Stage(Lmax, P)


def left_null(A):
    return nullspace(A.T % P)


def point(kind):
    X = np.zeros(S.nunk, dtype=np.int64)
    if kind == 'seed':
        _, Xs = axisym(Lmax, 1, ['1/3', '1/2', '-1/5', '1/7'], '3/2', '1/5', p=P, stage=S)
        X[S.collev <= 2] = Xs[S.collev <= 2]
        return X
    X[S.collev == 1] = rng.integers(0, P, (S.collev == 1).sum())
    # level-1 equation u0.B0 = 1: rescale u0
    chi, u = S.fields(X)
    b0 = [S.R.d(chi, k)[0] for k in range(3)]
    dot = sum(u[k][0] * b0[k] for k in range(3)) % P
    from vj import inv
    s = inv(dot, P)
    for i, c in enumerate(S.cols):
        if c[0] == 'u' and c[1] == 1:
            X[i] = X[i] * s % P
    assert S.residual(X)[S.rowlev == 1].any() == False
    # level 2: J2 X2 = -F2 (F2 = residual of level-2 rows at X2 = 0)
    J = S.jacobian(X)
    A = J[np.ix_(S.rowlev == 2, S.collev == 2)]
    F2 = S.residual(X)[S.rowlev == 2]
    from vj import solve_affine
    x0, N = solve_affine(A, (-F2) % P)
    X2 = (x0 + N @ rng.integers(0, P, N.shape[1])) % P
    X[S.collev == 2] = X2
    assert not S.residual(X)[S.rowlev <= 2].any()
    return X


for kind in ('random', 'random', 'seed'):
    X = point(kind)
    J = S.jacobian(X)
    out = []
    for L in range(4, Lmax + 1):
        sym_L = J[np.ix_(S.rowlev == L, S.collev == L)]
        Q = left_null(sym_L)                             # columns: cokernel functionals of level L
        sym_Lm = J[np.ix_(S.rowlev == L - 1, S.collev == L - 1)]
        K = nullspace(sym_Lm)                            # kernel of the level-(L-1) symbol
        T = (Q.T @ (J[np.ix_(S.rowlev == L, S.collev == L - 1)] @ K % P)) % P
        out.append(f"L={L}: coker {Q.shape[1]} (syz {comb(L - 1, 2)}, genuine {Q.shape[1] - comb(L - 1, 2)}), "
                   f"K_{L - 1} {K.shape[1]} -> rank {rank(T)}")
    print(f"[{kind}] " + "; ".join(out), flush=True)
