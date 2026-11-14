"""exact derivative of the level-(L+1) conditions c_amb(X) = P(X_1) F_top(X) (P = orthogonal projector onto the
cokernel of the level-(L+1) symbol, which depends linearly on X_1 only) along T Z_L, INCLUDING the dP F term
(dP = -(P dA A^+ + (A^+)^T dA^T P)), and of c_rel = c_amb / |F_top|.  Reports ranks with and without dP F.
usage: dtrue.py jet_L{L}.npy L"""
import sys
import numpy as np
from vj import Stage
from cont import embed, scales, gauge_generators
from cgn import gnorm


def dtrue(S, Sn, X, cut=1e-13, gauge_fix=True):
    L = S.L
    Xn = embed(S, X, Sn)
    F = Sn.residual(Xn); J = Sn.jacobian(Xn)
    cs, rs = scales(Sn)
    Js = (rs[:, None] * J) * cs[None, :]
    Fs = rs * F
    tr, tc = Sn.rowlev == L + 1, Sn.collev == L + 1
    A = Js[np.ix_(tr, tc)]
    Ap = np.linalg.pinv(A, rcond=1e-12)
    P = np.eye(A.shape[0]) - A @ Ap
    Ft = Fs[tr]; nF = np.linalg.norm(Ft)
    c = P @ Ft
    _, sL, VtL = np.linalg.svd(Js[np.ix_(~tr, ~tc)])
    T = VtL[int((sL > cut * sL[0]).sum()):].T
    if gauge_fix:
        Gg = gauge_generators(S, X) / cs[~tc][:, None]
        Gq, _ = np.linalg.qr(T @ (T.T @ Gg))
        Tf = T - Gq @ (Gq.T @ T)
        uf, sf, _ = np.linalg.svd(Tf, full_matrices=False)
        T = uf[:, :T.shape[1] - Gg.shape[1]]
    dF = Js[np.ix_(tr, ~tc)] @ T
    # dA along the level-1 coordinates (A is linear in X_1): A_k = symbol at the point with X_1 = e_k
    lev1 = np.nonzero(Sn.collev == 1)[0]
    dPF = np.zeros((A.shape[0], T.shape[1]))
    Xk = np.zeros(Sn.nunk)
    for j, col in enumerate(lev1):
        Xk[:] = 0; Xk[col] = 1.0
        Ak = ((rs[:, None] * Sn.jacobian(Xk)) * cs[None, :])[np.ix_(tr, tc)]
        # frame-independent derivative of the genuine conditions: P (dF - dA A^+ F); the term (A^+)^T dA^T P F of
        # dP F lies in range(A) (frame tilt) and vanishes at zeros, so it is NOT included
        dPk = -(P @ Ak @ Ap)
        t1 = T[col, :]                                    # level-1 components (scaled = unscaled at level 1)
        dPF += np.outer(dPk @ Ft, t1)
    D0 = P @ dF
    Dt = D0 + dPF
    Drel = Dt / nF - np.outer(c, Ft @ dF) / nF ** 3
    dtrue.T, dtrue.cs = T, cs[~tc]
    # low-level normalisation (cannot be gamed by the high levels): c_n = P F_top / |X_2|^L, |X_2| unscaled
    l2 = S.collev == 2
    X2 = X[l2]; n2 = np.linalg.norm(X2)
    dX2 = cs[~tc][l2][:, None] * T[l2]                 # unscaled level-2 components of the tangent vectors
    dtrue.cn = c / n2 ** L
    dtrue.Dn = Dt / n2 ** L - np.outer(c / n2 ** L, L * (X2 @ dX2) / n2 ** 2)
    return c / nF, D0 / nF, Dt / nF, Drel


def rk(M):
    s = np.linalg.svd(M, compute_uv=False)
    r = int((s > 1e-11 * s[0]).sum())
    return r, s


if __name__ == "__main__":
    L = int(sys.argv[2]); S, Sn = Stage(L), Stage(L + 1)
    for f in sys.argv[1].split(','):
        X = gnorm(S, np.load(f))
        for gf in (True, False):
            crel, D0, Dt, Drel = dtrue(S, Sn, X, gauge_fix=gf)
            out = []
            for name, M in (("no dP", D0), ("with dP", Dt), ("c_rel", Drel)):
                r, s = rk(M)
                U, _, _ = np.linalg.svd(M)
                cout = crel - U[:, :r] @ (U[:, :r].T @ crel)
                out.append(f"{name}: rank {r} (tail {s[r - 1]:.1e}|{(s[r] if r < len(s) else 0):.1e}), c outside {np.linalg.norm(cout):.1e}")
            print(f"{f.split('/')[-1]} {'gauge-fixed' if gf else 'full T'} ({D0.shape[1]}): |c|rel {np.linalg.norm(crel):.2e}; "
                  + "; ".join(out), flush=True)
