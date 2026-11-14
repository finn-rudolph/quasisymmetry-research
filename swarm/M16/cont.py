"""M16: float solver for the bilinear vacuum witness system (vj.Stage): min-norm Gauss-Newton, stage-to-stage
homotopy (M2's scheme), and local analysis (rank of J, dimensions of the projections of T Z_L onto low levels,
strain of u per degree, non-degeneracy G(0), |dF ^ dG|(0)).

The system is weighted homogeneous: scaling level-l unknowns by lam^(l-1) scales level-L equations by lam^(L-1)
(the x-scaling gauge).  'nrm' normalises so that the level-2 block has unit norm.
"""
import numpy as np
from vj import Stage


_SC = {}


def scales(S):
    """apolar weights: column / row factors sqrt(alpha!/d!) of the monomial (x^alpha, |alpha| = d), cached"""
    key = (S.L, id(S))
    if key in _SC:
        return _SC[key]
    from math import factorial
    R = S.R
    H, hdeg, free = R.harmonic_basis()
    w = lambda m: np.sqrt(factorial(m[0]) * factorial(m[1]) * factorial(m[2]) / factorial(sum(m)))
    cs = np.ones(S.nunk)
    for i, c in enumerate(S.cols):
        m = free[c[2]] if c[0] == 'chi' else R.mons[c[3]]
        cs[i] = 1.0 / w(m)            # X = cs * Xtilde (Xtilde = apolar coordinates)
    rs = np.array([w(R.mons[r[3]]) for r in S.rows])
    _SC[key] = (cs, rs)
    return cs, rs


def svd_solve(J, F, rcut=1e-11, S=None):
    """min-norm solution of J dX = -F; with S given, in apolar-scaled rows and columns"""
    if S is not None:
        cs, rs = scales(S)
        J = (rs[:, None] * J) * cs[None, :]
        F = rs * F
    U, s, Vt = np.linalg.svd(J, full_matrices=False)
    k = int((s > rcut * s[0]).sum())
    dX = -(Vt[:k].T @ ((U[:, :k].T @ F) / s[:k]))
    if S is not None:
        dX = cs * dX
    return dX, s


def newton(S, X, tol=1e-13, maxit=30, rcut=1e-11, verbose=False, fixed=None):
    """min-norm Gauss-Newton; 'fixed' = boolean mask of unknowns held fixed"""
    hist = []
    for it in range(maxit):
        F = S.residual(X)
        nF = np.linalg.norm(F)
        hist.append(nF)
        if verbose:
            print(f"    it {it}: |F| = {nF:.3e}", flush=True)
        if nF < tol:
            return X, True, hist
        J = S.jacobian(X)
        if fixed is not None:
            J[:, fixed] = 0
        dX, s = svd_solve(J, F, rcut, S)
        X = X + dX
        if it > 3 and nF > 0.9 * hist[-2] and nF > 1e3 * tol:
            if len(hist) > 8 and nF > 0.99 * min(hist[:-1]):
                return X, False, hist
    F = S.residual(X)
    hist.append(np.linalg.norm(F))
    return X, hist[-1] < tol * 10, hist


def embed(S_old, X_old, S_new):
    """stage-L vector -> stage-L' vector (L' > L) with zeros in the new levels (same column semantics)"""
    X = np.zeros(S_new.nunk)
    pos = {c: i for i, c in enumerate(S_new.cols)}
    for i, c in enumerate(S_old.cols):
        X[pos[c]] = X_old[i]
    return X


def restrict(S_big, X_big, S_small):
    pos = {c: i for i, c in enumerate(S_big.cols)}
    return np.array([X_big[pos[c]] for c in S_small.cols])


def fill_top(S, X):
    """least-squares choice of the top-level unknowns given the lower ones (only the genuine part remains)"""
    L = S.L
    top = S.collev == L
    J = S.jacobian(X)
    F = S.residual(X)
    rows = S.rowlev == L
    A = J[np.ix_(rows, top)]
    d, *_ = np.linalg.lstsq(A, -F[rows], rcond=1e-12)
    X = X.copy(); X[top] += d
    return X


def homotopy(S, X0, tol=1e-10, h0=0.05, hmin=1e-5, maxit=8, verbose=True, rcut=1e-11):
    """solve S.residual(X) = 0 by H(X,t) = F(X) - (1-t) F(X0), t: 0 -> 1, Newton corrector (min-norm)"""
    F0 = S.residual(X0)
    X, t, h = X0.copy(), 0.0, h0
    nsteps = 0
    while t < 1.0:
        tn = min(1.0, t + h)
        Y = X.copy()
        ok = False
        hist = []
        for it in range(maxit):
            H = S.residual(Y) - (1 - tn) * F0
            nH = np.linalg.norm(H)
            hist.append(nH)
            if nH < tol * max(1.0, np.linalg.norm(F0)):
                ok = True
                break
            dY, s = svd_solve(S.jacobian(Y), H, rcut, S)
            Y = Y + dY
            if it >= 2 and nH > 0.5 * hist[-2]:
                break
        if ok:
            X, t = Y, tn
            nsteps += 1
            h = min(2 * h, 0.25)
        else:
            h /= 2
            if h < hmin:
                if verbose:
                    print(f"    homotopy stalled at t = {t:.5f} (|H| hist {[f'{v:.1e}' for v in hist]})", flush=True)
                return X, False, t
    return X, True, 1.0


def analyse(S, X, rgap=1e-9, Kmax=None, quiet=False):
    """rank of J at X (singular value gap), dim T Z_L = nunk - rank, projections onto levels <= K"""
    J = S.jacobian(X)
    cs, rs = scales(S)
    J = (rs[:, None] * J) * cs[None, :]
    U, s, Vt = np.linalg.svd(J)
    r = int((s > rgap * s[0]).sum())
    gap = (s[r - 1] / s[0], s[r] / s[0] if r < len(s) else 0.0)
    Nb = Vt[r:].T                                       # kernel basis (nunk x dimT)
    proj = []
    for K in range(1, (Kmax or S.L) + 1):
        sel = S.collev <= K
        if Nb.shape[1] == 0:
            proj.append(0); continue
        sv = np.linalg.svd(Nb[sel], compute_uv=False)
        proj.append(int((sv > 1e-6).sum()))
    return dict(rank=r, gap=gap, dimT=S.nunk - r, proj=proj, s=s)


def strain_norms(S, X):
    """norm of the strain S_u per degree (degree <= L-2); S_u == 0 <=> u Killing"""
    St = S.strain(X)
    out = []
    for d in range(S.L - 1):
        sel = S.R.deg == d
        out.append(float(np.sqrt(sum(np.sum(c[sel] ** 2) for c in St))))
    return out


def invariants(S, X):
    """at the base point: |B|, alpha = |u_perp|/|B| ... , G = B.grad F, |grad F x grad G|, strain eigenvalues"""
    R = S.R
    chi, u = S.fields(X)
    B = [R.d(chi, k) for k in range(3)]
    F = sum(R.mul(B[k], B[k]) for k in range(3))
    gF = [R.d(F, k) for k in range(3)]
    G = sum(R.mul(B[k], gF[k]) for k in range(3))
    gG = [R.d(G, k) for k in range(3)]
    b0 = np.array([B[k][0] for k in range(3)]); u0 = np.array([u[k][0] for k in range(3)])
    gF0 = np.array([gF[k][0] for k in range(3)]); gG0 = np.array([gG[k][0] for k in range(3)])
    St = S.strain(X)
    M = np.array([[St[0][0], St[3][0], St[4][0]], [St[3][0], St[1][0], St[5][0]], [St[4][0], St[5][0], St[2][0]]])
    ev = np.linalg.eigvalsh(M)
    nb = np.linalg.norm(b0)
    return dict(B0=nb, uperp=np.linalg.norm(np.cross(u0, b0)) / nb, G0=G[0], eFG=np.linalg.norm(np.cross(gF0, gG0)),
                strain_ev=ev)


def normalise(S, X):
    """x-scaling gauge: make the level-2 block unit norm"""
    n2 = np.linalg.norm(X[S.collev == 2])
    lam = 1.0 / n2
    return X * lam ** (S.collev - 1.0)


def balance(S, X):
    """x-scaling gauge chosen so that log max|X_l| is flat in l (least-squares slope over levels 2..L)"""
    ls = np.arange(2, S.L + 1)
    m = np.array([np.log(np.abs(X[S.collev == l]).max() + 1e-300) for l in ls])
    slope = np.polyfit(ls - 1.0, m, 1)[0]
    lam = np.exp(-slope)
    return X * lam ** (S.collev - 1.0)


def cosines(S, X):
    """scale-invariant non-degeneracy: cos(B, grad F), sin(grad F, grad G), |u_perp|/|u| at the base point"""
    R = S.R
    chi, u = S.fields(X)
    B = [R.d(chi, k) for k in range(3)]
    F = sum(R.mul(B[k], B[k]) for k in range(3))
    gF = np.array([R.d(F, k)[0] for k in range(3)])
    G = sum(R.mul(B[k], R.d(F, k)) for k in range(3))
    gG = np.array([R.d(G, k)[0] for k in range(3)])
    b0 = np.array([B[k][0] for k in range(3)]); u0 = np.array([u[k][0] for k in range(3)])
    c1 = b0 @ gF / (np.linalg.norm(b0) * np.linalg.norm(gF))
    c2 = np.linalg.norm(np.cross(gF, gG)) / (np.linalg.norm(gF) * np.linalg.norm(gG))
    c3 = np.linalg.norm(np.cross(u0, b0)) / (np.linalg.norm(u0) * np.linalg.norm(b0))
    return c1, c2, c3


def track(S, X0, tol=1e-10, h0=0.05, hmin=1e-7, hmax=0.25, maxit=5, verbose=False, rcut=1e-11, F0=None):
    """predictor-corrector for H(X,t) = F(X) - (1-t) F0: tangent Xdot = -J^+ F0 (min-norm, apolar metric),
    Newton corrector; returns X, ok, t, nsteps"""
    if F0 is None:
        F0 = S.residual(X0)
    X, t, h = X0.copy(), 0.0, h0
    tolabs = tol * max(1.0, np.linalg.norm(F0))
    nsteps = 0
    while t < 1.0:
        Xdot, _ = svd_solve(S.jacobian(X), F0, rcut, S)
        tn = min(1.0, t + h)
        Y = X + (tn - t) * Xdot
        ok, hist = False, []
        for it in range(maxit):
            H = S.residual(Y) - (1 - tn) * F0
            nH = np.linalg.norm(H)
            hist.append(nH)
            if nH < tolabs:
                ok = True
                break
            if it >= 1 and nH > 0.3 * hist[-2]:
                break
            dY, s = svd_solve(S.jacobian(Y), H, rcut, S)
            Y = Y + dY
        if ok:
            X, t = Y, tn
            nsteps += 1
            h = min(hmax, h * (2.0 if len(hist) <= 3 else 1.0))
        else:
            h /= 3
            if h < hmin:
                if verbose:
                    print(f"    track stalled at t = {t:.6f} |H| {[f'{v:.1e}' for v in hist]}", flush=True)
                return X, False, t, nsteps
    return X, True, 1.0, nsteps


def gauge_generators(S, X):
    """5 infinitesimal gauge motions at X (columns, unscaled coordinates): x-scaling, chi-scaling (u -> u/mu),
    rotations about e_x, e_y, e_z (delta f = -(Om x).grad f, delta u = Om u - (Om x).grad u)"""
    R = S.R
    chi, u = S.fields(X)
    G = [X * (S.collev - 1.0)]
    G.append(S.pack(chi, [-c for c in u]))
    xs = [R.zero() for _ in range(3)]
    for k in range(3):
        xs[k][R.idx[tuple(1 if j == k else 0 for j in range(3))]] = 1.0
    for a in range(3):
        Om = np.zeros((3, 3))
        b, c = (a + 1) % 3, (a + 2) % 3
        Om[c, b], Om[b, c] = 1.0, -1.0                      # Om v = e_a x v
        Omx = [sum(Om[i, j] * xs[j] for j in range(3)) for i in range(3)]
        adv = lambda f: sum(R.mul(Omx[i], R.d(f, i)) for i in range(3))
        dchi = -adv(chi)
        du = [sum(Om[i, j] * u[j] for j in range(3)) - adv(u[i]) for i in range(3)]
        G.append(S.pack(dchi, du))
    return np.array(G).T
