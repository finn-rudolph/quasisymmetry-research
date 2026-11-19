"""M40 float engine: the same model as m40_engine.py (same kernel coordinates) evaluated NUMERICALLY (float64) at real
points: invariant jet from the even kernel coordinates, the 28 even conditions, their Jacobian, and the linearised odd
system M (28 x 32).  The linear-algebra data (pivot inverses, kernel bases, Ccal) are the rational matrices of the
mod-p model, lifted by rational reconstruction from a 26-bit prime and checked in floating point against the float
Stage of M16's vj.py (p = None).  Evidence level of everything computed with it: numerical (float64).
"""
import sys, os
from fractions import Fraction
import numpy as np
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
from m40_engine import Model, Stage
from qslib.exact import rational_reconstruction

PLIFT = 67108859


def _lift(A, p):
    out = np.zeros(A.shape, dtype=float)
    for idx, a in np.ndenumerate(A):
        if a:
            fr = rational_reconstruction(int(a), p)
            if fr is None:
                raise ValueError('rational reconstruction failed')
            out[idx] = float(fr)
    return out


class FloatModel:
    def __init__(self, LTOP=9, verbose=True):
        Mp = Model(PLIFT, LTOP, verbose=False)
        self.Mp, self.LTOP = Mp, LTOP
        self.S = Stage(LTOP, None)
        self.lev, self.rlev, self.sgn = Mp.lev, Mp.rlev, Mp.sgn
        self.nunk = Mp.nunk
        self.enames, self.onames, self.onames_all = Mp.enames, Mp.onames, Mp.onames_all
        self.X2_0 = self._jet2(0, 0, 0, 0, 0)
        self.dP = self._jet2(1, 0, 0, 0, 0) - self.X2_0
        self.dT = self._jet2(0, 1, 0, 0, 0) - self.X2_0
        self.d11 = self._jet2(0, 0, 1, 0, 0) - self.X2_0
        self.d12 = self._jet2(0, 0, 0, 1, 0) - self.X2_0
        self.d21 = self._jet2(0, 0, 0, 0, 1) - self.X2_0
        Jb = self.S.jacobian(self.X2_0)
        self.LA = {}
        worst = 0.0
        for L in range(3, LTOP):
            la = Mp.LA[L]
            d = dict(cols=la['cols'], rows=la['rows'], pc=la['pc'], pr=la['pr'], ne=la['ne'], no=la['no'],
                     par_next=la['par_next'], mons_next=la['mons_next'])
            d['Spp_inv'] = _lift(la['Spp_inv'], PLIFT)
            d['Kp'] = _lift(la['Kp'], PLIFT); d['Km'] = _lift(la['Km'], PLIFT)
            d['Ccal_next'] = _lift(la['Ccal_next'], PLIFT)
            Sig = Jb[np.ix_(la['rows'], la['cols'])]
            worst = max(worst, np.abs(Sig @ d['Kp']).max(), np.abs(Sig @ d['Km']).max(),
                        np.abs(Sig[np.ix_(la['pr'], la['pc'])] @ d['Spp_inv'] - np.eye(len(la['pc']))).max())
            self.LA[L] = d
        assert worst < 1e-9, 'lifted linear algebra does not fit the float Stage: %g' % worst
        self.rowsL = Mp.rowsL
        self.eidx = {n: i for i, n in enumerate(self.enames)}
        # row labels of the conditions
        self.even_lab, self.odd_lab = [], []
        for L in range(3, LTOP):
            for par, mon in zip(self.LA[L]['par_next'], self.LA[L]['mons_next']):
                (self.even_lab if par == 'even' else self.odd_lab).append((L + 1, mon))
        if verbose:
            print('FloatModel L=%d: linear algebra lifted from p=%d, float check %.1e; %d even, %d odd conditions'
                  % (LTOP, PLIFT, worst, len(self.even_lab), len(self.odd_lab)), flush=True)

    def _jet2(self, Pv, Tv, u11, u12, u21):
        R, S = self.S.R, self.S
        chi = R.zero(); u = [R.zero() for _ in range(3)]
        E1 = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
        Hm = [[-Pv, -Tv, 1], [-Tv, Pv, 0], [1, 0, 0]]
        Um = [[u11, u12, 1], [u21, -u11, 0], [-1, 0, 0]]
        chi[R.idx[(0, 0, 1)]] = 1; u[2][0] = 1
        for i in range(3):
            for j in range(3):
                u[i][R.idx[E1[j]]] = Um[i][j]
                e = tuple(E1[i][k] + E1[j][k] for k in range(3))
                chi[R.idx[e]] = chi[R.idx[e]] + Hm[i][j] / 2
        return S.pack(chi, u)

    def jet(self, h, g, s, e):
        """invariant jet (levels <= LTOP - 1) from the even kernel coordinates e (array in the order of enames);
        returns X0 and the even conditions (values, in the order of even_lab)."""
        X = self.X2_0 + (-h) * self.dT + (h - g / 2) * self.d12 + (2 * s - h + g / 2) * self.d21
        S, lev = self.S, self.lev
        conds = []
        k = 0
        for L in range(3, self.LTOP):
            la = self.LA[L]
            res = S.residual(X)[la['rows']]
            X[la['cols'][la['pc']]] = -la['Spp_inv'] @ res[la['pr']]
            X[la['cols']] += la['Kp'] @ e[k:k + la['ne']]
            k += la['ne']
            r = la['Ccal_next'] @ S.residual(X)[self.rowsL[L + 1]]
            for v, par in zip(r, la['par_next']):
                if par == 'even':
                    conds.append(v)
        return X, np.array(conds)

    def linearise(self, X0, extra_dirs=None, odd=True):
        """first-order parts.  Returns (Je, Mo, Jx): Je = d(even conditions)/d(even kernel coordinates) (28 x 33),
        Mo = d(odd conditions)/d(odd kernel coordinates, P, u11) (28 x 32), Jx = d(even conditions)/d(extra
        directions), extra_dirs = list of level-2 direction vectors (e.g. d/dh, d/dg, d/ds of the second jet)."""
        S, lev = self.S, self.lev
        J = S.jacobian(X0)
        ne, no = len(self.enames), len(self.onames)
        nx = len(extra_dirs) if extra_dirs else 0
        X1e = np.zeros((self.nunk, ne + nx)); X1o = np.zeros((self.nunk, no + 2))
        X1o[:, no] = self.dP; X1o[:, no + 1] = self.d11
        for i in range(nx):
            X1e[:, ne + i] = extra_dirs[i]
        Je, Mo = [], []
        ke = ko = 0
        for L in range(3, self.LTOP):
            la = self.LA[L]
            low = lev < L
            for X1 in ((X1e, X1o) if odd else (X1e,)):
                lin = J[np.ix_(la['rows'], np.nonzero(low)[0])] @ X1[low]
                X1[la['cols'][la['pc']]] = -la['Spp_inv'] @ lin[la['pr']]
            X1e[la['cols'], ke:ke + la['ne']] += la['Kp']
            X1o[la['cols'], ko:ko + la['no']] += la['Km']
            ke += la['ne']; ko += la['no']
            lowq = lev <= L
            rows = self.rowsL[L + 1]
            ce = la['Ccal_next'] @ (J[np.ix_(rows, np.nonzero(lowq)[0])] @ X1e[lowq])
            co = la['Ccal_next'] @ (J[np.ix_(rows, np.nonzero(lowq)[0])] @ X1o[lowq]) if odd else None
            for i, par in enumerate(la['par_next']):
                if par == 'even':
                    Je.append(ce[i])
                elif odd:
                    Mo.append(co[i])
        Je = np.array(Je); Mo = np.array(Mo)
        return Je[:, :ne], Mo, (Je[:, ne:] if nx else None)

    def dir_hgs(self):
        """level-2 direction vectors d/dh, d/dg, d/ds of the symmetric-type second jet"""
        return [-self.dT + self.d12 - self.d21, -0.5 * self.d12 + 0.5 * self.d21, 2.0 * self.d21]

    def q_r(self, X0):
        """q = d_xx u_z(0), r = d_xx u_y(0)"""
        S, R = self.S, self.S.R
        chi, u = S.fields(X0)
        i = R.idx[(2, 0, 0)]
        return 2 * u[2][i], 2 * u[1][i]

    def rel_residual(self, c, Je, e):
        """residual relative to the size of the terms of each condition (scale-free)"""
        scale = np.abs(Je) @ np.maximum(np.abs(e), 1e-300) + 1e-300
        return float(np.max(np.abs(c) / scale))

    def newton(self, h, g, s, e0, fixed=(), tol=1e-11, maxit=60):
        """Gauss-Newton with row and column scaling for the even conditions in the even kernel coordinates; the
        coordinates whose names are in `fixed` are held.  Returns (e, relative residual, iterations)."""
        e = np.array(e0, dtype=float)
        free = np.array([i for i, n in enumerate(self.enames) if n not in fixed])
        rel = np.inf
        for it in range(maxit):
            X, c = self.jet(h, g, s, e)
            Je, _, _ = self.linearise(X, odd=False)
            rel = self.rel_residual(c, Je, e)
            if rel < tol:
                return e, rel, it
            dcol = np.maximum(np.abs(e[free]), 1.0)
            A = Je[:, free] * dcol
            rrow = 1.0 / (np.abs(A).sum(axis=1) + 1e-300)
            y, *_ = np.linalg.lstsq(A * rrow[:, None], -c * rrow, rcond=1e-13)
            e[free] += dcol * y
        X, c = self.jet(h, g, s, e)
        Je, _, _ = self.linearise(X, odd=False)
        return e, self.rel_residual(c, Je, e), maxit
