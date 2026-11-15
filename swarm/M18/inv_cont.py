"""M18: stellarator-symmetric (involution-invariant) jets of the vacuum witness system, float continuation.

Invariant subspace as in inv_counts.py (I = rotation by pi about the x-axis; chi odd; u_x odd, u_y, u_z even).
Stage by stage (L = Lstart .. Lmax): pad the stage-(L-1) solution with zero level-L unknowns and follow the homotopy
F(X) - (1 - tau) F(X_pad) = 0, tau: 0 -> 1, with min-norm Gauss-Newton on the invariant unknowns (apolar scaling),
equations = invariant rows (the anti-invariant rows vanish identically on invariant jets; checked).
Diagnostics at each stage: residual (all rows), dim of the invariant tangent space (#unk - rank J_inv), base-point
strain sigma = |S_u(0)| / |grad u(0)|, G0 = B.grad F(0), |grad F x grad G|(0), level-2 norm, max coefficient.
usage: inv_cont.py seed [Lmax] [Lstart]"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M16'))
from vj import Stage

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
Lmax = int(sys.argv[2]) if len(sys.argv) > 2 else 10
Lstart = int(sys.argv[3]) if len(sys.argv) > 3 else 4
rng = np.random.default_rng(seed)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')


def par(m):
    return (m[1] + m[2]) % 2


def masks(S):
    R = S.R
    H, hdeg, free = R.harmonic_basis()
    cm = np.zeros(S.nunk, bool)
    for i, c in enumerate(S.cols):
        if c[0] == 'chi':
            cm[i] = par(free[c[2]]) == 1
        else:
            m = R.mons[c[3]]
            cm[i] = (par(m) == 1) if c[2] == 0 else (par(m) == 0)
    rm = np.zeros(S.neq, bool)
    for i, r in enumerate(S.rows):
        m = R.mons[r[3]]
        if r[0] == 'div':
            rm[i] = par(m) == 1
        elif r[0] == 'br':
            rm[i] = (par(m) == 0) if r[2] == 0 else (par(m) == 1)
        else:
            rm[i] = par(m) == 0
    return cm, rm


def apolar(S):
    from math import factorial
    R = S.R
    H, hdeg, free = R.harmonic_basis()
    w = lambda m: np.sqrt(factorial(m[0]) * factorial(m[1]) * factorial(m[2]) / factorial(sum(m)))
    cs = np.array([1.0 / w(free[c[2]] if c[0] == 'chi' else R.mons[c[3]]) for c in S.cols])
    rs = np.array([w(R.mons[r[3]]) for r in S.rows])
    return cs, rs


CROSS = {'c2': None}


def cross2(S, X):
    R = S.R
    chi, u = S.fields(X)
    B = [R.d(chi, k) for k in range(3)]
    F = sum(R.mul(B[k], B[k]) for k in range(3))
    G = sum(R.mul(B[k], R.d(F, k)) for k in range(3))
    gF = np.array([R.d(F, k)[0] for k in range(3)])
    gG = np.array([R.d(G, k)[0] for k in range(3)])
    return float(np.dot(np.cross(gF, gG), np.cross(gF, gG)))


def extra(S, X, cm):
    """extra residual and its gradient (FD over invariant columns of level <= 3)"""
    if CROSS['c2'] is None:
        return None, None
    f = cross2(S, X) - CROSS['c2']
    g = np.zeros(cm.sum())
    idx = np.nonzero(cm)[0]
    for k, i in enumerate(idx):
        if S.collev[i] <= 3:
            Xp = X.copy(); Xp[i] += 1e-7; Xm = X.copy(); Xm[i] -= 1e-7
            g[k] = (cross2(S, Xp) - cross2(S, Xm)) / 2e-7
    return f, g


def gn(S, X, cm, rm, F0=None, tau=1.0, tol=1e-13, maxit=40, rcut=1e-12):
    cs, rs = apolar(S)
    for it in range(maxit):
        F = S.residual(X)
        G = F[rm] - ((1 - tau) * F0[rm] if F0 is not None else 0)
        fe, ge = extra(S, X, cm)
        nG = np.linalg.norm(rs[rm] * G) + (abs(fe) if fe is not None else 0)
        if nG < tol:
            return X, True, nG
        J = S.jacobian(X)[np.ix_(rm, cm)]
        Js = (rs[rm][:, None] * J) * cs[cm][None, :]
        if fe is not None:
            Js = np.vstack([Js, ge * cs[cm]])
            G = np.concatenate([G, [fe]])
            rsx = np.concatenate([rs[rm], [1.0]])
        else:
            rsx = rs[rm]
        U, s, Vt = np.linalg.svd(Js, full_matrices=False)
        k = int((s > rcut * s[0]).sum())
        d = -(Vt[:k].T @ ((U[:, :k].T @ (rsx * G)) / s[:k]))
        X = X.copy()
        X[cm] += cs[cm] * d
    F = S.residual(X)
    G = F[rm] - ((1 - tau) * F0[rm] if F0 is not None else 0)
    fe, ge = extra(S, X, cm)
    nG = np.linalg.norm(rs[rm] * G) + (abs(fe) if fe is not None else 0)
    return X, nG < 1e-9, nG


def diagnostics(S, X, cm, rm):
    R = S.R
    chi, u = S.fields(X)
    B = [R.d(chi, k) for k in range(3)]
    F = sum(R.mul(B[k], B[k]) for k in range(3))
    G = sum(R.mul(B[k], R.d(F, k)) for k in range(3))
    gF = np.array([R.d(F, k)[0] for k in range(3)])
    gG = np.array([R.d(G, k)[0] for k in range(3)])
    gu = np.array([[R.d(u[i], j)[0] for j in range(3)] for i in range(3)])
    Su = (gu + gu.T) / 2
    b0 = np.array([B[k][0] for k in range(3)])
    J = S.jacobian(X)
    Ji = J[np.ix_(rm, cm)]
    sv = np.linalg.svd(Ji, compute_uv=False)
    r = int((sv > 1e-9 * sv[0]).sum())
    res = S.residual(X)
    return dict(res_all=float(np.abs(res).max()), res_anti=float(np.abs(res[~rm]).max()),
                dim_inv_tangent=int(cm.sum() - r), gap=[float(sv[r - 1] / sv[0]), float(sv[r] / sv[0]) if r < len(sv) else 0.0],
                sigma=float(np.linalg.norm(Su) / np.linalg.norm(gu)), G0=float(G[0]),
                FxG=float(np.linalg.norm(np.cross(gF, gG))), gradF=gF.tolist(), gradG=gG.tolist(), B0=b0.tolist(),
                lev2=float(np.linalg.norm(X[S.collev == 2])), maxcoef=float(np.abs(X).max()))


if __name__ == '__main__':
    S = Stage(Lstart, None)
    cm, rm = masks(S)
    X = np.zeros(S.nunk)
    X[cm] = rng.normal(size=cm.sum())
    X[cm & (S.collev >= 3)] *= 0.3
    X, ok, nG = gn(S, X, cm, rm, maxit=80)
    print(f"stage {Lstart}: converged {ok} |F| {nG:.2e}", flush=True)
    if os.environ.get('M18_FIXCROSS'):
        CROSS['c2'] = cross2(S, X)
        print(f"fixing |dF x dG|^2(0) = {CROSS['c2']:.4f}", flush=True)
    log = []
    for L in range(Lstart, Lmax + 1):
        if L > Lstart:
            S2 = Stage(L, None)
            cm2, rm2 = masks(S2)
            Xp = np.zeros(S2.nunk)
            Xp[S2.collev < L] = X            # same ordering of lower-level unknowns
            F0 = S2.residual(Xp)
            okall = True
            for tau in np.linspace(0, 1, 11)[1:]:
                Xp, ok, nG = gn(S2, Xp, cm2, rm2, F0=F0, tau=tau)
                if not ok:
                    okall = False
            Xp, ok, nG = gn(S2, Xp, cm2, rm2, maxit=60)
            S, cm, rm, X = S2, cm2, rm2, Xp
            print(f"stage {L}: homotopy ok {okall}, final converged {ok} |F| {nG:.2e}", flush=True)
        d = diagnostics(S, X, cm, rm)
        d['L'] = L
        log.append(d)
        print(f"  L={L}: res {d['res_all']:.1e} (anti rows {d['res_anti']:.1e}), dim T Z_inv {d['dim_inv_tangent']} "
              f"gap {d['gap'][0]:.1e}|{d['gap'][1]:.1e}, sigma {d['sigma']:.3f}, G0 {d['G0']:.1e}, |dFxdG| {d['FxG']:.3f}, "
              f"lev2 {d['lev2']:.2f}, max {d['maxcoef']:.1f}", flush=True)
        np.save(os.path.join(OUT, f"inv_s{seed}_L{L}.npy"), X)
    json.dump(log, open(os.path.join(OUT, f"inv_cont_s{seed}.json"), 'w'), indent=1)
