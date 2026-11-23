"""M79 prior-art check: E_T's square system (M70's kernel form: EC9 and N [w; v] = 0) evaluated numerically over C.

Unknowns X = (e3_1, e3_2, e3_3, e4_2, e4_4, w0, w1, w2, w3, g, s); parameter h.  Equations: the five EC9 polynomials
(M70 evencore_q.py) and the six rows K_i = sum_{j<4} N_ij w_j + vP N_i4 + vu N_i5 of the composed odd core
(evencore_q.py --compose), v = (vP, vu) = (-2 e3_3, 2 e3_3 + g s).  Same system as swarm/M70/et_newton.py.
Evaluation: 41 base polynomials (EC9, N_ij) stored as one sparse matrix C (rows (poly, jet monomial), cols
(h, g, s)-monomials, integer coefficients < 2^53 exact in float64): Q = C P(h, g, s), values Q J(e), jet derivatives
Q D_v(e), parameter derivatives (C dP) J.
"""
import os, pickle
import numpy as np
import scipy.sparse as sp

JET = ['e3_1', 'e3_2', 'e3_3', 'e4_2', 'e4_4']
PAR = ['ph', 'pg', 'ps']
XN = JET + ['w0', 'w1', 'w2', 'w3', 'g', 's']


class ETSystem:
    def __init__(self, tmp):
        E = pickle.load(open(os.path.join(tmp, 'evencore_q.pkl'), 'rb'))
        NC = pickle.load(open(os.path.join(tmp, 'Ncore_q.pkl'), 'rb'))
        names = E['names']
        assert NC['names'] == names if 'names' in NC and isinstance(NC['names'], list) else True
        idx = [names.index(n) for n in JET + PAR]
        polys = list(E['core']) + [NC['N'][i][j] for i in range(6) for j in range(6)]
        self.npoly = len(polys)
        terms = []
        for k, d in enumerate(polys):
            for m, c in d.items():
                assert all(m[i] == 0 for i in range(len(m)) if i not in idx), 'unexpected variable'
                c = int(c)
                assert abs(c) < 2 ** 53, 'coefficient not exact in float64'
                a = tuple(m[i] for i in idx[:5]); b = tuple(m[i] for i in idx[5:])
                terms.append((k, a, b, float(c)))
        self.nterms = len(terms)
        jset = set(t[1] for t in terms)
        # closure under a - e_v (derivatives)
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
        # derivative index maps: D_v[a] = a_v * J[a - e_v]
        self.dsrc = []
        for v in range(5):
            src = np.full(self.nJ, -1, dtype=np.int64)
            for i, a in enumerate(self.jlist):
                if a[v]:
                    src[i] = jix[a[:v] + (a[v] - 1,) + a[v + 1:]]
            self.dsrc.append(src)
        pset = sorted(set(t[2] for t in terms))
        pix = {b: i for i, b in enumerate(pset)}
        self.Pexp = np.array(pset, dtype=np.int64)
        self.nP = len(pset)
        rows = np.array([t[0] * self.nJ + jix[t[1]] for t in terms], dtype=np.int64)
        cols = np.array([pix[t[2]] for t in terms], dtype=np.int64)
        data = np.array([t[3] for t in terms])
        self.C = sp.csr_matrix((data, (rows, cols)), shape=(self.npoly * self.nJ, self.nP))
        self.Cabs = abs(self.C)
        self.jmax = self.Jexp.max(axis=0)
        self.pmax = self.Pexp.max(axis=0)

    def _ptabs(self, x, n):
        t = np.empty(n + 2, dtype=complex)
        t[0] = 1.0
        for k in range(1, n + 2):
            t[k] = t[k - 1] * x
        return t

    def base(self, e, h, g, s, need_abs=False):
        """values (41), jet derivatives (5 x 41), parameter derivatives (3 x 41) of the base polynomials"""
        Jv = np.ones(self.nJ, dtype=complex)
        for v in range(5):
            Jv = Jv * self._ptabs(e[v], self.jmax[v])[self.Jexp[:, v]]
        tabs = [self._ptabs(x, n) for x, n in zip((h, g, s), self.pmax)]
        Pe = self.Pexp
        P = tabs[0][Pe[:, 0]] * tabs[1][Pe[:, 1]] * tabs[2][Pe[:, 2]]
        dP = []
        for v in range(3):
            sh = Pe.copy(); sh[:, v] = np.maximum(sh[:, v] - 1, 0)
            dP.append(Pe[:, v] * tabs[0][sh[:, 0]] * tabs[1][sh[:, 1]] * tabs[2][sh[:, 2]])
        Q = (self.C @ P).reshape(self.npoly, self.nJ)
        val = Q @ Jv
        dj = []
        for v in range(5):
            Dv = np.where(self.dsrc[v] >= 0, self.Jexp[:, v] * Jv[np.maximum(self.dsrc[v], 0)], 0)
            dj.append(Q @ Dv)
        dp = [((self.C @ dP[v]).reshape(self.npoly, self.nJ)) @ Jv for v in range(3)]
        out = dict(val=val, dj=np.array(dj), dp=np.array(dp))
        if need_abs:   # sum of |terms|: the scale for rounding errors
            Pa = np.abs(P); Ja = np.abs(Jv)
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
        sc = np.empty(11)
        if need_abs:
            sc[:5] = b['abs'][:5]
        for i in range(6):
            base_i = 5 + 6 * i
            Nv = val[base_i:base_i + 6]
            F[5 + i] = Nv[:4] @ w + vP * Nv[4] + vu * Nv[5]
            for v in range(5):
                d = dj[v, base_i:base_i + 6]
                JX[5 + i, v] = d[:4] @ w + vP * d[4] + vu * d[5]
            JX[5 + i, 2] += -2 * Nv[4] + 2 * Nv[5]
            JX[5 + i, 5:9] = Nv[:4]
            for v, col in ((1, 9), (2, 10)):
                d = dp[v, base_i:base_i + 6]
                JX[5 + i, col] = d[:4] @ w + vP * d[4] + vu * d[5]
            JX[5 + i, 9] += s * Nv[5]
            JX[5 + i, 10] += g * Nv[5]
            d = dp[0, base_i:base_i + 6]
            Fh[5 + i] = d[:4] @ w + vP * d[4] + vu * d[5]
            if need_abs:
                A = b['abs'][base_i:base_i + 6]
                sc[5 + i] = A[:4] @ np.abs(w) + abs(vP) * A[4] + abs(vu) * A[5]
        if need_abs:
            return F, JX, Fh, sc
        return F, JX, Fh
