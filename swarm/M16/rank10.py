"""R5: is the rank defect of the level-(L+1) conditions on T Z_L structural?  Random walk on Z_L from a jet
(steps of relative size eps in random tangent directions, Newton back onto Z_L), and at each sample: dim T Z_L
(cut 1e-13), rank of D (conditions x T Z_L), rank of D on the level-L symbol-kernel block (X_{<L} fixed), sigma,
non-degeneracy, and where the null direction of D lives (norm by level).
usage: rank10.py jet_L{L}.npy L nsamples eps [seed]"""
import sys
import numpy as np
from vj import Stage
from cont import embed, scales, newton, cosines
from cgn import sigma


def Dstruct(S, Sn, X, cut=1e-13):
    L = S.L
    Xn = embed(S, X, Sn)
    F = Sn.residual(Xn); J = Sn.jacobian(Xn)
    cs, rs = scales(Sn)
    Js = (rs[:, None] * J) * cs[None, :]
    Fs = rs * F
    tr, tc = Sn.rowlev == L + 1, Sn.collev == L + 1
    U, s, Vt = np.linalg.svd(Js[np.ix_(tr, tc)])
    Q = U[:, int((s > 1e-12 * s[0]).sum()):]
    c = Q.T @ Fs[tr]
    _, sL, VtL = np.linalg.svd(Js[np.ix_(~tr, ~tc)])
    rL = int((sL > cut * sL[0]).sum())
    T = VtL[rL:].T
    D = Q.T @ Js[np.ix_(tr, ~tc)] @ T
    Ud, sd, Vtd = np.linalg.svd(D)
    rd = int((sd > 1e-12 * sd[0]).sum())
    # symbol-kernel block of level L: tangent vectors supported on level L
    lev = S.collev
    A = Js[np.ix_(S.rowlev == L, lev == L)] if False else None
    JLs = Js[np.ix_(~tr, ~tc)]
    blk = JLs[np.ix_(S.rowlev == L, lev == L)]
    _, sb, Vtb = np.linalg.svd(blk)
    Kb = Vtb[int((sb > 1e-12 * sb[0]).sum()):].T
    Tb = np.zeros((S.nunk, Kb.shape[1])); Tb[lev == L] = Kb
    Db = Q.T @ Js[np.ix_(tr, ~tc)] @ Tb
    sdb = np.linalg.svd(Db, compute_uv=False)
    rdb = int((sdb > 1e-12 * sdb[0]).sum())
    null = T @ Vtd[rd:].T if rd < T.shape[1] else np.zeros((S.nunk, 0))
    bylev = [np.linalg.norm(null[lev == l]) for l in range(1, L + 1)] if null.shape[1] else []
    return dict(dimT=T.shape[1], gapT=(sL[rL - 1] / sL[0], sL[rL] / sL[0]), rankD=rd, sd=sd / sd[0],
                kerblk=Kb.shape[1], rankDb=rdb, c=np.linalg.norm(c), nulllev=bylev, T=T, cs=cs[~tc])


if __name__ == "__main__":
    f, L, ns, eps = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    rng = np.random.default_rng(int(sys.argv[5]) if len(sys.argv) > 5 else 0)
    S, Sn = Stage(L), Stage(L + 1)
    X = np.load(f)
    for k in range(ns + 1):
        d = Dstruct(S, Sn, X)
        cc = cosines(S, X)
        sd = d['sd']; r = d['rankD']
        print(f"sample {k}: dimT {d['dimT']} (gap {d['gapT'][0]:.0e}|{d['gapT'][1]:.0e}) rank D {r} of {len(sd)} "
              f"(sv ..{' '.join(f'{v:.1e}' for v in sd[max(r - 3, 0):r + 2])}); level-{L} kernel block {d['kerblk']}"
              f" -> rank {d['rankDb']}; |c| {d['c']:.2e}; sigma {sigma(S, X):.3f} cos/sin {np.round(cc, 2)}; "
              f"null dir by level {' '.join(f'{v:.0e}' for v in d['nulllev'])}", flush=True)
        # random step along T Z_L (scaled coordinates -> unscaled)
        a = rng.standard_normal(d['T'].shape[1])
        dX = d['cs'] * (d['T'] @ a)
        dX *= eps * np.linalg.norm(X) / np.linalg.norm(dX)
        Y, ok, hist = newton(S, X + dX, maxit=15, tol=1e-12)
        if ok:
            X = Y
        else:
            print(f"   (projection failed |F| {hist[-1]:.1e}; step not taken)")
    np.save(f.replace('.npy', '_walk.npy'), X)
