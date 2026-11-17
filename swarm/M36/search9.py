"""M36 search9: Levenberg-Marquardt search for stage-L jets (default L = 9) at an axis-type point in normal form
(B0 = u0 = e_z, kappa = 1) with NON-ZERO strain, in plain coefficient space (jetsys.JetSys), real or complex.

Start: random second jet (P, T, u11, u12, u21), then level by level the least-squares solution of the level-n linear
system plus a random kernel element (amplitude amp^(n-2)); then LM on all unknowns of level >= 2 (the normal-form entries
chi_xz = 1, chi_yz = 0 and level 1 held fixed).  Reports for every converged run the second jet, W0 ~ T + u12, the strain
(s1, s2) = (u11, (u12+u21)/2), the size of the sigma-odd part (0 for jets invariant under the half-turn about e_x) and the
nullity of the Jacobian.

usage: search9.py [--L 9] [--n 20] [--seed 1] [--complex] [--amp 0.5] [--fix name=value ...] [--out file.npz]
       --fix u11=1.0 holds second-jet entries fixed (names P, T, u11, u12, u21).
"""
import sys, argparse, time
import numpy as np
from jetsys import JetSys, E3, add

ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--n', type=int, default=20)
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--complex', action='store_true')
ap.add_argument('--amp', type=float, default=0.5)
ap.add_argument('--fix', nargs='*', default=[])
ap.add_argument('--out', default='')
ap.add_argument('--maxit', type=int, default=300)
ap.add_argument('--quiet', action='store_true')
A = ap.parse_args()
L = A.L
S = JetSys(L)
dt = complex if A.complex else float
rng = np.random.default_rng(A.seed)
lev, rlev = S.collev, S.rowlev

# index of the five second-jet parameters as (list of (unknown index, factor)) so that "fix" can hold them
PAR = {'P': [(S.ic[(0, 2, 0)], 0.5), (S.ic[(2, 0, 0)], -0.5)], 'T': [(S.ic[(1, 1, 0)], -1.0)],
       'u11': [(S.iu[0][(1, 0, 0)], 1.0), (S.iu[1][(0, 1, 0)], -1.0)], 'u12': [(S.iu[0][(0, 1, 0)], 1.0)],
       'u21': [(S.iu[1][(1, 0, 0)], 1.0)]}
fixpar = {}
for f in A.fix:
    nm, v = f.split('=')
    fixpar[nm] = complex(v) if A.complex else float(v)
fix = S.fixed_mask('k')
for nm in fixpar:
    for i, _ in PAR[nm]:
        fix[i] = True
free = np.nonzero(~fix)[0]
# sigma-parity of the unknowns (half-turn about e_x): invariant jets have X[odd] = 0
odd = np.zeros(S.n, dtype=bool)
for i, c in enumerate(S.cols):
    m = c[-1]
    par = (m[1] + m[2]) % 2
    if c[0] == 'chi':
        odd[i] = (par == 0)
    else:
        odd[i] = (par == 0) if c[1] == 0 else (par == 1)
# column scaling by level (dilation weights)
wcol = np.array([1.0 for _ in range(S.n)])


def rnd(size=None):
    if A.complex:
        return rng.normal(size=size) + 1j * rng.normal(size=size)
    return rng.normal(size=size)


def gn_stage(X, n, maxit=60, tol=1e-12, lam0=0.0):
    """Gauss-Newton (minimum-norm steps, backtracking; LM fallback) on the stage-n subsystem: rows of level <= n,
    free unknowns of level <= n"""
    rows = np.nonzero(rlev <= n)[0]
    cols = np.array([i for i in free if lev[i] <= n])
    r = S.residual(X)[rows]; f = np.linalg.norm(r)
    mu = lam0
    for it in range(maxit):
        if f < tol:
            return X, f, it, 'ok'
        J = S.jacobian(X)[np.ix_(rows, cols)]
        ok = False
        if mu == 0.0:
            d, *_ = np.linalg.lstsq(J, -r, rcond=1e-11)
            t = 1.0
            while t > 1e-3:
                Xn = X.copy(); Xn[cols] += t * d
                rn = S.residual(Xn)[rows]; fn = np.linalg.norm(rn)
                if fn < f * (1 - 0.1 * t):
                    ok = True; break
                t *= 0.5
            if not ok:
                mu = 1e-3
        if not ok:
            JH = J.conj().T; g = JH @ r; H = JH @ J
            while mu < 1e10:
                d = np.linalg.solve(H + mu * np.eye(len(cols)), -g)
                Xn = X.copy(); Xn[cols] += d
                rn = S.residual(Xn)[rows]; fn = np.linalg.norm(rn)
                if fn < f:
                    ok = True; mu = mu / 5 if mu > 1e-12 else 0.0; break
                mu *= 4
            if not ok:
                return X, f, it, 'stuck'
        X, r, f = Xn, rn, fn
    return X, f, maxit, 'maxit'


def start():
    par = {nm: rnd() for nm in PAR}
    par.update(fixpar)
    X = S.zero(dt)
    S.set_normal_form(X, par['P'], par['T'], par['u11'], par['u12'], par['u21'])
    J0 = S.jacobian(X)                      # level-n blocks depend on level 1 only
    log = []
    for n in range(3, L + 1):
        cols = np.nonzero(lev == n)[0]; rows = np.nonzero(rlev == n)[0]
        An = J0[np.ix_(rows, cols)]
        b = S.residual(X)[rows]
        x, *_ = np.linalg.lstsq(An, -b, rcond=None)
        _, sv, Vh = np.linalg.svd(An)
        rk = int((sv > 1e-9 * sv[0]).sum())
        K = Vh[rk:].conj().T
        x = x + K @ (rnd(K.shape[1]) * A.amp ** (n - 2))
        X[cols] = x
        X, f, it, st = gn_stage(X, n, maxit=(A.maxit if n == L else 80))
        log.append('%d:%.0e/%d' % (n, f, it))
        if f > 1e-9 and n < L:
            return X, ' '.join(log) + ' FAILED at stage %d' % n
    return X, ' '.join(log)


def lm(X, maxit=300, tol=1e-13):
    mu = 1e-2
    r = S.residual(X); f = np.linalg.norm(r)
    for it in range(maxit):
        J = S.jacobian(X)[:, free]
        JH = J.conj().T
        g = JH @ r
        H = JH @ J
        while True:
            try:
                d = np.linalg.solve(H + mu * np.eye(len(free)), -g)
            except np.linalg.LinAlgError:
                mu *= 10; continue
            Xn = X.copy(); Xn[free] += d
            rn = S.residual(Xn); fn = np.linalg.norm(rn)
            if fn < f:
                X, r, f = Xn, rn, fn
                mu = max(mu / 5, 1e-14)
                break
            mu *= 4
            if mu > 1e12:
                return X, f, it, 'stuck'
        if f < tol:
            return X, f, it, 'ok'
    return X, f, maxit, 'maxit'


def polish(X, nit=6):
    """undamped Gauss-Newton (minimum-norm steps)"""
    for _ in range(nit):
        r = S.residual(X)
        J = S.jacobian(X)[:, free]
        d, *_ = np.linalg.lstsq(J, -r, rcond=1e-12)
        Xn = X.copy(); Xn[free] += d
        if np.linalg.norm(S.residual(Xn)) < np.linalg.norm(r):
            X = Xn
        else:
            break
    return X


def describe(X):
    P, T, u11, u12, u21, k = S.second_jet(X)
    J = S.jacobian(X)[:, free]
    sv = np.linalg.svd(J, compute_uv=False)
    null = int((sv < 1e-8 * sv[0]).sum()) + max(0, len(free) - len(sv))
    gap = sv[len(sv) - null - 1] / sv[0] if null < len(sv) else 0.0
    W0d = -8 * T + 8 * X[S.ic[(0, 1, 2)]]        # W(0) = 2 d_y G(0) computed from chi alone (k = 1)
    return dict(P=P, T=T, u11=u11, u12=u12, u21=u21, W0=W0d, s2=(u12 + u21) / 2, oddnorm=np.linalg.norm(X[odd]),
                norm=np.linalg.norm(X), null=null, gap=gap)


res = []
t0 = time.time()
for trial in range(A.n):
    X, log = start()
    f = np.linalg.norm(S.residual(X))
    d = describe(X) if f < 1e-9 else None
    res.append((X, f, d))
    if not A.quiet:
        if d is None:
            print('trial %3d: |R| %.2e  [%s]' % (trial, f, log), flush=True)
        else:
            fm = (lambda v: '%+.4f%+.4fi' % (v.real, v.imag)) if A.complex else (lambda v: '%+.5f' % v)
            print('trial %3d: |R| %.1e | P %s u11 %s | T %s u12 %s u21 %s | W0 %s s2 %s | odd %.2e |X| %.1e null %d gap %.1e [%s]'
                  % (trial, f, fm(d['P']), fm(d['u11']), fm(d['T']), fm(d['u12']), fm(d['u21']), fm(d['W0']), fm(d['s2']),
                     d['oddnorm'], d['norm'], d['null'], d['gap'], log), flush=True)
conv = [r for r in res if r[2] is not None]
print('converged %d of %d (%.0f s)' % (len(conv), A.n, time.time() - t0))
if A.out:
    np.savez_compressed(A.out, X=np.array([r[0] for r in conv]), f=np.array([r[1] for r in conv]))
