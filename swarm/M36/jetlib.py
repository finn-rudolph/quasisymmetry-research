"""M36 jetlib: numerical tools on top of jetsys.JetSys for stage-L jets at an axis-type point in normal form.

Solver(L, chart, fixpar, cplx):
  chart 'k': kappa = 1 (chi_xz = 1 fixed), second jet (P, T, u11, u12, u21) free unless listed in fixpar;
  chart 'W': scale fixed by T + u12 = 1 (so W0 = -4 k^-?.. != 0 automatically; one extra linear equation), k = chi_xz free;
  chart 'u11': u11 = 1 fixed, k free (strain != 0 and "not of symmetric type" automatically).
  staged(rng, amp): level-by-level least squares + random kernel element + Gauss-Newton on each stage.
  tangent(X): numerical rank / null space of the (dilation-scaled) Jacobian.
"""
import jetsys  # noqa (thread cap before numpy)
import numpy as np
from jetsys import JetSys

PARNAMES = ('P', 'T', 'u11', 'u12', 'u21')


class Solver:
    def __init__(self, L, chart='k', fixpar=None, cplx=False, lincon=None):
        self.S = S = JetSys(L)
        self.L = L
        self.chart = chart
        self.dt = complex if cplx else float
        self.cplx = cplx
        self.lev, self.rlev = S.collev, S.rowlev
        self.par_idx = {'P': S.ic[(0, 2, 0)], 'T': S.ic[(1, 1, 0)], 'u11': S.iu[0][(1, 0, 0)], 'u12': S.iu[0][(0, 1, 0)],
                        'u21': S.iu[1][(1, 0, 0)], 'k': S.ic[(1, 0, 1)]}
        # all unknowns tied to a parameter by the normal form (held fixed together with it)
        self.par_all = {'P': [S.ic[(0, 2, 0)], S.ic[(2, 0, 0)]], 'T': [S.ic[(1, 1, 0)]],
                        'u11': [S.iu[0][(1, 0, 0)], S.iu[1][(0, 1, 0)]], 'u12': [S.iu[0][(0, 1, 0)]], 'u21': [S.iu[1][(1, 0, 0)]]}
        self.fixpar = dict(fixpar or {})
        fix = self.lev <= 1
        fix[S.ic[(0, 1, 1)]] = True
        if chart == 'k':
            fix[S.ic[(1, 0, 1)]] = True
        elif chart == 'u11':
            self.fixpar.setdefault('u11', 1.0)
        for nm in self.fixpar:
            for i in self.par_all[nm]:
                fix[i] = True
        self.free = np.nonzero(~fix)[0]
        # extra linear equations  C X = d  (rows appended, level 2)
        self.C = np.zeros((0, S.n)); self.d = np.zeros(0)
        if chart == 'W':
            c = np.zeros(S.n); c[S.ic[(1, 1, 0)]] = -1.0; c[S.iu[0][(0, 1, 0)]] = 1.0
            self.C = c[None, :]; self.d = np.array([1.0])
        # further linear conditions on the second jet: list of ({name: coefficient}, value), names in PARNAMES
        coef = {'P': (S.ic[(0, 2, 0)], 2.0), 'T': (S.ic[(1, 1, 0)], -1.0), 'u11': (S.iu[0][(1, 0, 0)], 1.0),
                'u12': (S.iu[0][(0, 1, 0)], 1.0), 'u21': (S.iu[1][(1, 0, 0)], 1.0)}
        for form, val in (lincon or []):
            c = np.zeros(S.n)
            for nm, a_ in form.items():
                c[coef[nm][0]] += a_ * coef[nm][1]
            self.C = np.vstack([self.C, c[None, :]]); self.d = np.concatenate([self.d, [val]])
        self.rlev_ext = np.concatenate([self.rlev, 2 * np.ones(len(self.d), dtype=int)])
        odd = np.zeros(S.n, dtype=bool)
        for i, c in enumerate(S.cols):
            m = c[-1]; par = (m[1] + m[2]) % 2
            odd[i] = (par == 0) if (c[0] == 'chi' or c[1] == 0) else (par == 1)
        self.odd = odd

    # ------------------------------------------------------------------ system with the extra rows
    def res(self, X):
        r = self.S.residual(X)
        if len(self.d):
            r = np.concatenate([r, self.C @ X - self.d])
        return r

    def jac(self, X):
        J = self.S.jacobian(X)
        if len(self.d):
            J = np.vstack([J, self.C.astype(J.dtype)])
        return J

    def rnd(self, rng, size=None):
        if self.cplx:
            return rng.normal(size=size) + 1j * rng.normal(size=size)
        return rng.normal(size=size)

    def gn_stage(self, X, n, maxit=60, tol=1e-12):
        rows = np.nonzero(self.rlev_ext <= n)[0]
        cols = self.free[self.lev[self.free] <= n]
        r = self.res(X)[rows]; f = np.linalg.norm(r)
        mu = 0.0
        for it in range(maxit):
            if f < tol:
                return X, f, it, 'ok'
            J = self.jac(X)[np.ix_(rows, cols)]
            ok = False
            if mu == 0.0:
                d, *_ = np.linalg.lstsq(J, -r, rcond=1e-11)
                t = 1.0
                while t > 1e-3:
                    Xn = X.copy(); Xn[cols] += t * d
                    rn = self.res(Xn)[rows]; fn = np.linalg.norm(rn)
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
                    rn = self.res(Xn)[rows]; fn = np.linalg.norm(rn)
                    if fn < f:
                        ok = True; mu = mu / 5 if mu > 1e-12 else 0.0; break
                    mu *= 4
                if not ok:
                    return X, f, it, 'stuck'
            X, r, f = Xn, rn, fn
        return X, f, maxit, 'maxit'

    def start_level2(self, rng):
        S = self.S
        par = {nm: self.rnd(rng) for nm in PARNAMES}
        par.update(self.fixpar)
        k = 1.0
        if self.chart == 'W':
            par['u12'] = 1.0 - par['T']
            k = self.rnd(rng)
        if self.chart == 'u11':
            k = self.rnd(rng)
        X = S.zero(self.dt)
        S.set_normal_form(X, par['P'], par['T'], par['u11'], par['u12'], par['u21'], k)
        return X

    def extend(self, X, n, rng, amp, J0=None):
        """least-squares completion of level n plus a random kernel element of size amp"""
        if J0 is None:
            J0 = self.S.jacobian(X)
        cols = np.nonzero(self.lev == n)[0]; rows = np.nonzero(self.rlev == n)[0]
        An = J0[np.ix_(rows, cols)]
        b = self.S.residual(X)[rows]
        x, *_ = np.linalg.lstsq(An, -b, rcond=None)
        if amp:
            _, sv, Vh = np.linalg.svd(An)
            rk = int((sv > 1e-9 * sv[0]).sum())
            K = Vh[rk:].conj().T
            x = x + K @ (self.rnd(rng, K.shape[1]) * amp)
        X = X.copy(); X[cols] = x
        return X

    def staged(self, rng, amp=0.5, maxit_top=150, X=None, n0=3):
        """returns (X, final residual norm, log string, ok)"""
        if X is None:
            X = self.start_level2(rng)
        J0 = self.S.jacobian(X)
        log = []
        for n in range(n0, self.L + 1):
            X = self.extend(X, n, rng, amp ** (n - 2), J0)
            X, f, it, st = self.gn_stage(X, n, maxit=(maxit_top if n == self.L else 80))
            log.append('%d:%.0e/%d' % (n, f, it))
            if f > 1e-9:
                return X, f, ' '.join(log) + ' FAILED at stage %d' % n, False
        return X, f, ' '.join(log), True

    def polish(self, X, nit=5):
        for _ in range(nit):
            r = self.res(X); J = self.jac(X)[:, self.free]
            d, *_ = np.linalg.lstsq(J, -r, rcond=1e-12)
            Xn = X.copy(); Xn[self.free] += d
            if np.linalg.norm(self.res(Xn)) < np.linalg.norm(r):
                X = Xn
            else:
                break
        return X

    # ------------------------------------------------------------------ diagnostics
    def second_jet(self, X):
        P, T, u11, u12, u21, k = self.S.second_jet(X)
        return dict(P=P, T=T, u11=u11, u12=u12, u21=u21, k=k, s2=(u12 + u21) / 2,
                    W0=2 * k * (-4 * k * T + 4 * X[self.S.ic[(0, 1, 2)]]))   # W(0) = det(grad F, grad G, B) = 2 k d_y G(0)

    def dilation(self, X):
        prof = np.array([np.abs(X[self.lev == n]).max() for n in range(2, self.L + 1)])
        return float(np.exp(np.polyfit(np.arange(2, self.L + 1) - 1, np.log(prof + 1e-300), 1)[0]))

    def tangent(self, X, thr=1e-11):
        """(nullity, null-space basis in original coordinates of the free unknowns, singular-value gap)"""
        lam = self.dilation(X)
        cs = lam ** (self.lev[self.free] - 1.0); rs = lam ** (-(self.rlev_ext - 1.0))
        Js = rs[:, None] * self.jac(X)[:, self.free] * cs[None, :]
        U, sv, Vh = np.linalg.svd(Js)
        sv = np.concatenate([sv, np.zeros(len(self.free) - len(sv))])
        rank = int((sv > thr * sv[0]).sum())
        N = Vh[rank:].conj().T * cs[:, None]
        gap = sv[rank - 1] / max(sv[rank], 1e-300) if rank < len(sv) else np.inf
        return len(self.free) - rank, N, gap

    def par_rank(self, X, N, thr=1e-7):
        fidx = {int(i): j for j, i in enumerate(self.free)}
        rows = [N[fidx[self.par_idx[nm]]] for nm in PARNAMES + (('k',) if self.chart != 'k' else ()) if self.par_idx[nm] in fidx]
        if not rows:
            return 0, np.zeros(0)
        svp = np.linalg.svd(np.array(rows), compute_uv=False)
        return int((svp > thr * max(svp[0], 1e-300)).sum()), svp

    def low(self, X, nmax=6):
        """coefficients of levels 3..nmax (they are determined by the reduced point: the free directions of the
        stage-9 variety live in levels >= 7)"""
        return X[(self.lev >= 3) & (self.lev <= nmax)]

    def describe(self, X):
        d = self.second_jet(X)
        null, N, gap = self.tangent(X)
        pr, svp = self.par_rank(X, N)
        d.update(null=null, gap=gap, prank=pr, odd=float(np.linalg.norm(X[self.odd])), norm=float(np.linalg.norm(X)))
        return d

    def fmt(self, d):
        f = (lambda v: '%+.4f%+.4fi' % (v.real, v.imag)) if self.cplx else (lambda v: '%+.5f' % v)
        return ('P %s u11 %s T %s u12 %s u21 %s k %s | W0 %s s2 %s | null %d (gap %.0e) prank %d odd %.1e |X| %.1e'
                % (f(d['P']), f(d['u11']), f(d['T']), f(d['u12']), f(d['u21']), f(d['k']), f(d['W0']), f(d['s2']),
                   d['null'], d['gap'], d['prank'], d['odd'], d['norm']))


def walk(sv, X, rng, nsteps, h=0.3, verbose=False):
    """random walk on the solution set: step in the tangent direction of minimum norm that realises a random change of
    the second-jet parameters, then Gauss-Newton back.  Yields the accepted points."""
    fidx = {int(i): j for j, i in enumerate(sv.free)}
    names = [nm for nm in PARNAMES if sv.par_idx[nm] in fidx]
    out = []
    for step in range(nsteps):
        null, N, gap = sv.tangent(X)
        Pm = np.array([N[fidx[sv.par_idx[nm]]] for nm in names])
        dq = sv.rnd(rng, len(names))
        c, *_ = np.linalg.lstsq(Pm, dq, rcond=1e-6)
        v = N @ c
        hh = h
        while hh > 1e-3:
            Xn = X.copy(); Xn[sv.free] += hh * v / max(1.0, np.linalg.norm(Pm @ c))
            Xn, f, it, st = sv.gn_stage(Xn, sv.L, maxit=12)
            if f < 1e-10 and np.abs(Xn).max() < 1e6:
                break
            hh *= 0.5
        else:
            if verbose:
                print('   walk: step failed at', step)
            continue
        X = sv.polish(Xn, 2)
        out.append(X.copy())
    return out
