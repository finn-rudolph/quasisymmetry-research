"""M79: fast float64 evaluation of E_T's square kernel form (M70: EC9 and N [w; v] = 0), and the plane family.

Same system and the same exact data as prior/etsys.py (the 41 base polynomials EC9, N_ij from M70's cores, 130 727
terms, integer coefficients < 2^53 exact in float64); the only change is the evaluation order: one sparse mat-mat
product C [P, dP/dh, dP/dg, dP/ds] (4 columns) instead of four sparse mat-vecs, and the jet contractions as one dense
product.  Checked against prior/etsys.py in selftest() (agreement to 1e-15 relative).

Plane family (for monodromy in the space of planes a h + b g + c s = d of (h, g, s)): unknowns Y = (X, h) in C^12,
equations G(Y; p) = (F(X, h), a h + b g + c s - d), p = (a, b, c, d).  The fibre over h = h0 is the plane
p = (1, 0, 0, h0).
"""
import os, pickle, time, sys
import numpy as np
import scipy.sparse as sp

JET = ['e3_1', 'e3_2', 'e3_3', 'e4_2', 'e4_4']
PAR = ['ph', 'pg', 'ps']
XN = JET + ['w0', 'w1', 'w2', 'w3', 'g', 's']


class ETFast:
    def __init__(self, tmp):
        E = pickle.load(open(os.path.join(tmp, 'evencore_q.pkl'), 'rb'))
        NC = pickle.load(open(os.path.join(tmp, 'Ncore_q.pkl'), 'rb'))
        names = E['names']
        idx = [names.index(n) for n in JET + PAR]
        polys = list(E['core']) + [NC['N'][i][j] for i in range(6) for j in range(6)]
        del E, NC
        self.npoly = len(polys)
        terms = []
        for k, d in enumerate(polys):
            for m, c in d.items():
                assert all(m[i] == 0 for i in range(len(m)) if i not in idx), 'unexpected variable'
                c = int(c)
                assert abs(c) < 2 ** 53, 'coefficient not exact in float64'
                terms.append((k, tuple(m[i] for i in idx[:5]), tuple(m[i] for i in idx[5:]), float(c)))
        self.nterms = len(terms)
        jset = set(t[1] for t in terms)
        stack = list(jset)
        while stack:
            a = stack.pop()
            for v in range(5):
                if a[v]:
                    a2 = a[:v] + (a[v] - 1,) + a[v + 1:]
                    if a2 not in jset:
                        jset.add(a2); stack.append(a2)
        self.jlist = sorted(jset)
        jix = {a: i for i, a in enumerate(self.jlist)}
        self.Jexp = np.array(self.jlist, dtype=np.int64)
        self.nJ = len(self.jlist)
        self.dsrc = []
        for v in range(5):
            src = np.full(self.nJ, -1, dtype=np.int64)
            for i, a in enumerate(self.jlist):
                if a[v]:
                    src[i] = jix[a[:v] + (a[v] - 1,) + a[v + 1:]]
            self.dsrc.append(src)
        self.dmask = [self.dsrc[v] >= 0 for v in range(5)]
        self.dsrc0 = [np.maximum(self.dsrc[v], 0) for v in range(5)]
        pset = sorted(set(t[2] for t in terms))
        pix = {b: i for i, b in enumerate(pset)}
        self.Pexp = np.array(pset, dtype=np.int64)
        self.nP = len(pset)
        rows = np.array([t[0] * self.nJ + jix[t[1]] for t in terms], dtype=np.int64)
        cols = np.array([pix[t[2]] for t in terms], dtype=np.int64)
        data = np.array([t[3] for t in terms])
        self.C = sp.csr_matrix((data, (rows, cols)), shape=(self.npoly * self.nJ, self.nP))
        self.C.sort_indices()
        self.C = self.C.tocsc()
        self.Cabs = abs(self.C)
        self.jmax = self.Jexp.max(axis=0)
        self.pmax = self.Pexp.max(axis=0)
        # derivative exponent shifts for the parameter monomials
        self.Psh = []
        for v in range(3):
            sh = self.Pexp.copy(); sh[:, v] = np.maximum(sh[:, v] - 1, 0)
            self.Psh.append(sh)
        self.nevals = 0

    @staticmethod
    def _ptabs(x, n):
        t = np.empty(n + 2, dtype=complex)
        t[0] = 1.0
        for k in range(1, n + 2):
            t[k] = t[k - 1] * x
        return t

    def base(self, e, h, g, s, need_abs=False):
        """values (41), jet derivatives (5 x 41), parameter derivatives (3 x 41) of the base polynomials"""
        self.nevals += 1
        Jv = np.ones(self.nJ, dtype=complex)
        for v in range(5):
            Jv = Jv * self._ptabs(e[v], self.jmax[v])[self.Jexp[:, v]]
        tabs = [self._ptabs(x, n) for x, n in zip((h, g, s), self.pmax)]
        Pe = self.Pexp
        Pm = np.empty((self.nP, 4), dtype=complex)
        Pm[:, 0] = tabs[0][Pe[:, 0]] * tabs[1][Pe[:, 1]] * tabs[2][Pe[:, 2]]
        for v in range(3):
            sh = self.Psh[v]
            Pm[:, 1 + v] = Pe[:, v] * tabs[0][sh[:, 0]] * tabs[1][sh[:, 1]] * tabs[2][sh[:, 2]]
        P8 = np.empty((self.nP, 8))
        P8[:, :4] = Pm.real; P8[:, 4:] = Pm.imag
        Q8 = self.C @ P8                               # C is real: one real product with 8 columns
        Q4 = (Q8[:, :4] + 1j * Q8[:, 4:]).reshape(self.npoly, self.nJ, 4)
        Jm = np.empty((self.nJ, 6), dtype=complex)
        Jm[:, 0] = Jv
        for v in range(5):
            Jm[:, 1 + v] = np.where(self.dmask[v], self.Jexp[:, v] * Jv[self.dsrc0[v]], 0)
        VJ = Q4[:, :, 0] @ Jm                       # npoly x 6: values, jet derivatives
        dp = np.einsum('pjk,j->kp', Q4[:, :, 1:], Jv)  # 3 x npoly
        out = dict(val=VJ[:, 0], dj=VJ[:, 1:].T, dp=dp)
        if need_abs:
            Pa = np.abs(Pm[:, 0]); Ja = np.abs(Jv)
            out['abs'] = ((self.Cabs @ Pa).reshape(self.npoly, self.nJ)) @ Ja
        return out

    def F(self, X, h, need_abs=False):
        """F (11), JX (11 x 11), Fh (11) [, scale (11)]"""
        e = X[:5]; w = X[5:9]; g = X[9]; s = X[10]
        b = self.base(e, h, g, s, need_abs)
        val, dj, dp = b['val'], b['dj'], b['dp']
        vP = -2 * e[2]; vu = 2 * e[2] + g * s
        F = np.empty(11, dtype=complex); JX = np.zeros((11, 11), dtype=complex); Fh = np.empty(11, dtype=complex)
        F[:5] = val[:5]
        JX[:5, :5] = dj[:, :5].T
        JX[:5, 9] = dp[1, :5]; JX[:5, 10] = dp[2, :5]
        Fh[:5] = dp[0, :5]
        # odd rows, vectorised: N values (6 x 6), N jet derivatives (5 x 6 x 6), N parameter derivatives (3 x 6 x 6)
        Nv = val[5:].reshape(6, 6)
        Nd = dj[:, 5:].reshape(5, 6, 6)
        Np = dp[:, 5:].reshape(3, 6, 6)
        wv = np.concatenate([w, [vP, vu]])
        F[5:] = Nv @ wv
        JX[5:, :5] = (Nd @ wv).T
        JX[5:, 2] += -2 * Nv[:, 4] + 2 * Nv[:, 5]
        JX[5:, 5:9] = Nv[:, :4]
        Npw = Np @ wv                                 # 3 x 6
        JX[5:, 9] = Npw[1] + s * Nv[:, 5]
        JX[5:, 10] = Npw[2] + g * Nv[:, 5]
        Fh[5:] = Npw[0]
        if need_abs:
            sc = np.empty(11)
            sc[:5] = b['abs'][:5]
            A = b['abs'][5:].reshape(6, 6)
            sc[5:] = A @ np.abs(wv)
            return F, JX, Fh, sc
        return F, JX, Fh


class PlaneSys:
    """G(Y; p) = (F(X, h), a h + b g + c s - d), Y = (X, h)"""
    def __init__(self, S):
        self.S = S

    def G(self, Y, p):
        X = Y[:11]; h = Y[11]
        F, JX, Fh = self.S.F(X, h)
        G = np.empty(12, dtype=complex)
        G[:11] = F
        G[11] = p[0] * h + p[1] * X[9] + p[2] * X[10] - p[3]
        J = np.zeros((12, 12), dtype=complex)
        J[:11, :11] = JX
        J[:11, 11] = Fh
        J[11, 9] = p[1]; J[11, 10] = p[2]; J[11, 11] = p[0]
        return G, J

    @staticmethod
    def Gt(Y, dp):
        """dG/dt along p(t) = p0 + t dp"""
        r = np.zeros(12, dtype=complex)
        r[11] = dp[0] * Y[11] + dp[1] * Y[9] + dp[2] * Y[10] - dp[3]
        return r

    def residual(self, Y, p):
        """max over equations of |G_i| / (sum of |terms| of G_i)"""
        X = Y[:11]; h = Y[11]
        F, _, _, sc = self.S.F(X, h, need_abs=True)
        r = np.abs(F) / sc
        lin = abs(p[0] * h + p[1] * X[9] + p[2] * X[10] - p[3])
        lsc = abs(p[0] * h) + abs(p[1] * X[9]) + abs(p[2] * X[10]) + abs(p[3])
        return float(max(r.max(), lin / lsc))


def selftest(tmp, start):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prior'))
    from etsys import ETSystem
    S0 = ETSystem(tmp)
    t0 = time.time(); S = ETFast(tmp); print('ETFast built in %.1fs; %d terms, nJ %d, nP %d' % (
        time.time() - t0, S.nterms, S.nJ, S.nP))
    X0 = np.load(start)
    rng = np.random.default_rng(1)
    for trial in range(3):
        X = X0 * (1 + 0.1 * (rng.normal(size=11) + 1j * rng.normal(size=11)))
        h = 1 + 0.3 * (rng.normal() + 1j * rng.normal())
        A = S0.F(X, h, need_abs=True); B = S.F(X, h, need_abs=True)
        errs = [np.max(np.abs(a - b)) / max(np.max(np.abs(a)), 1e-300) for a, b in zip(A, B)]
        print('trial %d: relative differences F, JX, Fh, scale: %s' % (trial, ' '.join('%.1e' % x for x in errs)))
    for name, SS in (('prior', S0), ('fast', S)):
        t0 = time.time()
        for _ in range(200):
            SS.F(X0, 1.0 + 0.1j)
        print('%s: %.3f ms per F, JX, Fh' % (name, (time.time() - t0) / 200 * 1000))


if __name__ == '__main__':
    selftest(sys.argv[1], sys.argv[2])
