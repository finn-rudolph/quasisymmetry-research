"""M49: fast modular engine for the truncated dual space of the stage-10 system of (AX)(i) at the boundary orbit O*(p).

Chart nr2 = 1 of P(1, B) (as swarm/M46/m46lib.chart_nr2): sig = 1/nr2, S1 = s1/nr2^2, S2 = s2/nr2^4, N3 = nr3/nr2^3,
I2 = ni2/nr2^2; O*(p) = (S1, S2, N3, I2) = (-32/g0, 0, 0, 32/g0); local coordinates y = S - O*(p), so the five local
variables are (sig, y1, y2, y3, y4).  The 19 chart polynomials Phi_j(p; sig, O* + y) are evaluated modulo P at a
parameter point given by residues (h, g, s), truncated at total degree T = 7.

Engine A (reduced system, as swarm/M46/reduce3.py): the pivot rows PR = (0, 2) are solved for the pivot variables
(y1, y3) as power series in the free variables v = (sig, y2, y4) (Newton with a fixed inverse); substituted into the
17 other rows: psi_k(v), truncated at degree 7.  M_7 = Macaulay matrix: rows v^beta psi_k truncated at degree 7, 120
columns (monomials of degree <= 7 in v).  (I + m^8)/m^8 = row space; the truncated dual space D_7 = its annihilator.
Engine B (no reduction): the Macaulay matrix of the 19 polynomials in the five variables (792 columns).

Column orders for the reduced row echelon form (they change the kernel BASIS, hence the degrees in p of its entries):
  'Ds'  : ascending degree, then lexicographic with sig > y2 > y4 (a local monomial order).  Pivot columns = the
          monomials of in(I) of degree <= 7; free columns = the standard monomials s; row of a pivot m:
          m + sum_{s later than m} C[m, s] s in I + m^8.  Kernel vector of s: lam_s = e_s - sum_m C[m, s] e_m,
          supported in degree <= deg s: the basis is adapted to D_0 < D_1 < ... < D_7.
  'dp'  : descending degree, then lexicographic.
  'lex' : the order of swarm/M46/dualmult.monos (lexicographic in the exponent tuple, ascending).
"""
import os
import pickle
import numpy as np
from flint import nmod_mat

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, 'runs')
P = 2147483647
T = 7
B = (2, 4, 1, 3, 2)
PR = (0, 2)            # pivot rows
P0 = (1, -2, (3, 2))


def monos(n, e):
    out = []

    def rec(i, left, cur):
        if i == n:
            out.append(tuple(cur))
            return
        for a in range(left + 1):
            rec(i + 1, left - a, cur + [a])
    rec(0, e, [])
    return out


def inv(a, p=P):
    return pow(int(a) % p, -1, p)


def frac(num, den=1, p=P):
    return (num % p) * inv(den, p) % p


def binom_tab(n, p=P):
    C = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        C[i][0] = 1
        for j in range(1, i + 1):
            C[i][j] = (C[i - 1][j - 1] + (C[i - 1][j] if j <= i - 1 else 0)) % p
    return C


class Engine:
    def __init__(self, T=T, p=P, cache=None):
        self.T, self.p = T, p
        if cache is None:
            import m46lib                               # builds runs/core10_compact.pkl.out from the cluster file if absent
            F = m46lib.load_core('stage10')
        else:
            F = pickle.load(open(cache, 'rb'))['stage10']
        assert len(F) == 19
        self.M5 = monos(5, T)                      # (sig, y1, y2, y3, y4)
        self.i5 = {m: i for i, m in enumerate(self.M5)}
        self.M3 = monos(3, T)                      # (sig, y2, y4)
        self.i3 = {m: i for i, m in enumerate(self.M3)}
        n5, n3 = len(self.M5), len(self.M3)
        # ---- evaluation tables
        csrc, ccoef, ca, cb, cc = [], [], [], [], []
        esrc, etgt, ebin, epz = [], [], [], []
        nsrc = 0
        emax = max(max(e[0], e[4]) for q in F for e in q)
        C = binom_tab(emax, p)
        self.bdeg = []
        for j, q in enumerate(F):
            d = max(sum(a * b for a, b in zip(B, e)) for e in q)
            self.bdeg.append(d)
            for e, cp in q.items():
                k = d - sum(a * b for a, b in zip(B, e))
                e0, e1, e3, e4 = e[0], e[1], e[3], e[4]
                rest = T - k - e1 - e3
                if rest < 0:
                    continue
                s = nsrc
                nsrc += 1
                for (a, b, c), v in cp.items():
                    csrc.append(s); ccoef.append(v % p); ca.append(a); cb.append(b); cc.append(c)
                for a1 in range(min(e0, rest) + 1):
                    for a4 in range(min(e4, rest - a1) + 1):
                        tg = j * n5 + self.i5[(k, a1, e1, e3, a4)]
                        sgn = -1 if (e0 - a1) % 2 else 1          # z1 = -z4
                        esrc.append(s); etgt.append(tg)
                        ebin.append(sgn * C[e0][a1] * C[e4][a4] % p)
                        epz.append(e0 - a1 + e4 - a4)
        self.nsrc = nsrc
        self.csrc = np.array(csrc, dtype=np.int64); self.ccoef = np.array(ccoef, dtype=np.int64)
        self.ca = np.array(ca, dtype=np.int64); self.cb = np.array(cb, dtype=np.int64); self.cc = np.array(cc, dtype=np.int64)
        self.esrc = np.array(esrc, dtype=np.int64); self.etgt = np.array(etgt, dtype=np.int64)
        self.ebin = np.array(ebin, dtype=np.int64); self.epz = np.array(epz, dtype=np.int64)
        self.pmax = int(max(self.ca.max(), self.cb.max(), self.cc.max(), self.epz.max())) + 1
        del F
        # ---- 3-variable truncated product table
        deg3 = [sum(m) for m in self.M3]
        I, J, K = [], [], []
        for i, a in enumerate(self.M3):
            for j, b in enumerate(self.M3):
                if deg3[i] + deg3[j] <= T:
                    I.append(i); J.append(j); K.append(self.i3[tuple(x + y for x, y in zip(a, b))])
        self.PI = np.array(I); self.PJ = np.array(J); self.PK = np.array(K)
        self.deg3 = np.array(deg3)
        # shift table: SH[b, i] = index of M3[i] * M3[b] or -1
        SH = -np.ones((n3, n3), dtype=np.int64)
        for k_, i_, j_ in zip(K, I, J):
            SH[j_, i_] = k_
        self.SH = SH
        # ---- split of the 5-variable monomials: (y1 exponent, y3 exponent, index of the free part)
        self.A5 = np.array([m[1] for m in self.M5]); self.B5 = np.array([m[3] for m in self.M5])
        self.J5 = np.array([self.i3[(m[0], m[2], m[4])] for m in self.M5])
        self.one = np.zeros(n3, dtype=np.int64); self.one[self.i3[(0, 0, 0)]] = 1
        # column orders for the 3-variable matrix: list of monomial indices in the order of the columns
        self.orders = {
            'Ds': sorted(range(n3), key=lambda i: (deg3[i], tuple(-x for x in self.M3[i]))),
            'dp': sorted(range(n3), key=lambda i: (-deg3[i], tuple(-x for x in self.M3[i]))),
            'lex': list(range(n3)),
        }
        # negative lex orders for all six variable orders: 'nl' + permutation of 012 (0 = sig, 1 = y2, 2 = y4);
        # columns ascending in the permuted exponent tuple; 'nl012' = 'lex'.  'pl...' = the same descending.
        from itertools import permutations
        for pm in permutations(range(3)):
            nm = ''.join(map(str, pm))
            self.orders['nl' + nm] = sorted(range(n3), key=lambda i: tuple(self.M3[i][q] for q in pm))
            self.orders['pl' + nm] = sorted(range(n3), key=lambda i: tuple(-self.M3[i][q] for q in pm))

    # ------------------------------------------------------------------ evaluation
    def powtab(self, x):
        p = self.p
        t = [1]
        for _ in range(self.pmax):
            t.append(t[-1] * x % p)
        return np.array(t, dtype=np.int64)

    def shifted(self, h, g, s):
        """-> (19, 792) int64 array: Phi_j(p; sig, O*(p) + y) mod P truncated at degree T (5-variable monomials M5)"""
        p = self.p
        hp, gp, sp = self.powtab(h), self.powtab(g), self.powtab(s)
        w = self.ccoef * hp[self.ca] % p * gp[self.cb] % p * sp[self.cc] % p
        val = np.bincount(self.csrc, weights=w.astype(np.float64), minlength=self.nsrc)
        val = np.rint(val).astype(np.int64) % p
        z4 = 32 * inv(g, p) % p
        zp = self.powtab(z4)
        w = val[self.esrc] * self.ebin % p * zp[self.epz] % p
        out = np.bincount(self.etgt, weights=w.astype(np.float64), minlength=19 * len(self.M5))
        return (np.rint(out).astype(np.int64) % p).reshape(19, len(self.M5))

    # ------------------------------------------------------------------ truncated series in 3 variables
    def smul(self, a, b):
        w = a[self.PI] * b[self.PJ] % self.p
        c = np.bincount(self.PK, weights=w.astype(np.float64), minlength=len(self.M3))
        return np.rint(c).astype(np.int64) % self.p

    def split(self, f):
        """792-vector -> {(a, b): 120-vector}: f = sum f_ab(v) y1^a y3^b"""
        n3 = len(self.M3)
        out = {}
        nz = np.nonzero(f)[0]
        for a in range(self.T + 1):
            for b in range(self.T + 1 - a):
                sel = nz[(self.A5[nz] == a) & (self.B5[nz] == b)]
                if len(sel):
                    v = np.zeros(n3, dtype=np.int64)
                    v[self.J5[sel]] = f[sel]
                    out[(a, b)] = v
        return out

    def compose(self, fs, Y1, Y3):
        T, p = self.T, self.p
        p1, p3 = [self.one], [self.one]
        for _ in range(T):
            p1.append(self.smul(p1[-1], Y1)); p3.append(self.smul(p3[-1], Y3))
        acc = np.zeros(len(self.M3), dtype=np.int64)
        W = {}
        for (a, b), v in fs.items():
            if (a, b) not in W:
                W[(a, b)] = p1[a] if b == 0 else p3[b] if a == 0 else self.smul(p1[a], p3[b])
            acc = (acc + (v if (a, b) == (0, 0) else self.smul(v, W[(a, b)]))) % p
        return acc

    def reduced(self, h, g, s):
        """-> (psi: (17, 120) array of the reduced rows, (Y1, Y3) pivot series, det of the pivot minor)"""
        p = self.p
        Phi = self.shifted(h, g, s)
        assert not Phi[:, self.i5[(0, 0, 0, 0, 0)]].any(), 'O* is not a zero'
        iy1, iy3 = self.i5[(0, 1, 0, 0, 0)], self.i5[(0, 0, 0, 1, 0)]
        a11, a12 = int(Phi[PR[0], iy1]), int(Phi[PR[0], iy3])
        a21, a22 = int(Phi[PR[1], iy1]), int(Phi[PR[1], iy3])
        det = (a11 * a22 - a12 * a21) % p
        if det == 0:
            raise ZeroDivisionError('pivot minor vanishes')
        di = inv(det, p)
        Ai = [[a22 * di % p, -a12 * di % p], [-a21 * di % p, a11 * di % p]]
        f0, f2 = self.split(Phi[PR[0]]), self.split(Phi[PR[1]])
        n3 = len(self.M3)
        Y1 = np.zeros(n3, dtype=np.int64); Y3 = np.zeros(n3, dtype=np.int64)
        for it in range(self.T + 2):
            G0, G2 = self.compose(f0, Y1, Y3), self.compose(f2, Y1, Y3)
            if not G0.any() and not G2.any():
                break
            Y1 = (Y1 - (Ai[0][0] * G0 % p + Ai[0][1] * G2 % p)) % p
            Y3 = (Y3 - (Ai[1][0] * G0 % p + Ai[1][1] * G2 % p)) % p
        else:
            raise RuntimeError('Newton did not converge')
        psi = np.array([self.compose(self.split(Phi[j]), Y1, Y3) for j in range(19) if j not in PR])
        return psi, (Y1, Y3), det

    # ------------------------------------------------------------------ Macaulay matrix and RREF
    def macaulay3(self, psi):
        n3 = len(self.M3)
        shifts = [b for b in range(n3) if self.deg3[b] <= self.T - 1]
        rows = []
        for f in psi:
            nz = np.nonzero(f)[0]
            if not len(nz):
                continue
            for b in shifts:
                tg = self.SH[b, nz]
                ok = tg >= 0
                if ok.any():
                    r = np.zeros(n3, dtype=np.int64)
                    r[tg[ok]] = f[nz[ok]]
                    rows.append(r)
        return np.array(rows)

    def rref(self, M, order='Ds'):
        """-> (rank, pivot monomial indices (in column order), free monomial indices, C) with C[i][j] = entry of the
        RREF in the row of pivot i and the column of free monomial j (so pivot_i + sum_j C[i][j] free_j is in the row
        space)."""
        cols = self.orders[order]
        A = nmod_mat(M[:, cols].tolist(), self.p)
        R, rk = A.rref()
        tab = R.table()
        piv = []
        for i in range(rk):
            row = tab[i]
            j = 0
            while int(row[j]) == 0:
                j += 1
            piv.append(j)
        pset = set(piv)
        free = [j for j in range(len(cols)) if j not in pset]
        C = [[int(tab[i][j]) for j in free] for i in range(rk)]
        return rk, [cols[j] for j in piv], [cols[j] for j in free], C

    def hilbert(self, M):
        """Hilbert function of gr(O/I) in degrees 0..T from the ranks of the truncations (row space of M_e inside M_T
        is NOT the truncation in general; so compute M_e directly by truncating rows of shift-degree <= e - ord)."""
        raise NotImplementedError


def line_point(v, t, p=P, base=P0):
    """residues of base + t v, base = p0 = (1, -2, 3/2) by default; v integers or (num, den) pairs; t integer or
    (num, den)"""
    tn, td = t if isinstance(t, tuple) else (t, 1)
    out = []
    for c0, vi in zip(base, v):
        c0n, c0d = c0 if isinstance(c0, tuple) else (c0, 1)
        vn, vd = vi if isinstance(vi, tuple) else (vi, 1)
        out.append((frac(c0n, c0d, p) + frac(vn * tn, vd * td, p)) % p)
    return tuple(out)


# ---------------------------------------------------------------------- 5-variable functionals
def k3full(E, piv, free, C):
    """(120 x 38) int64 matrix of the kernel basis: K[mu, j] = lam_{free_j}(mu)"""
    K = np.zeros((len(E.M3), len(free)), dtype=np.int64)
    for j, f in enumerate(free):
        K[f, j] = 1
    Cn = np.array(C, dtype=np.int64)
    for i, m in enumerate(piv):
        K[m, :] = (-Cn[i]) % E.p
    return K


def rho_matrix(E, Y1, Y3):
    """(792 x 120): row m = the truncated series rho(m) = v^(k,b,d) Y1^a Y3^c of the 5-variable monomial
    m = sig^k y1^a y2^b y3^c y4^d (substitution of the pivot series)"""
    T = E.T
    p1, p3 = [E.one], [E.one]
    for _ in range(T):
        p1.append(E.smul(p1[-1], Y1)); p3.append(E.smul(p3[-1], Y3))
    W = {}
    R = np.zeros((len(E.M5), len(E.M3)), dtype=np.int64)
    idx = np.arange(len(E.M3))
    for i, m in enumerate(E.M5):
        a, c = m[1], m[3]
        if (a, c) not in W:
            W[(a, c)] = p1[a] if c == 0 else p3[c] if a == 0 else E.smul(p1[a], p3[c])
        w = W[(a, c)]
        b = E.i3[(m[0], m[2], m[4])]
        tg = E.SH[b]
        ok = (tg >= 0) & (w != 0)
        R[i, tg[ok]] = w[idx[ok]]
    return R


def k5_at(E, h, g, s, order='lex'):
    """-> (K5 (792 x 38) int64: K5[m, j] = Lam_{free_j}(m) with Lam = lam o rho, free monomial indices, Phi (19 x 792))"""
    Phi = E.shifted(h, g, s)
    psi, (Y1, Y3), det = E.reduced(h, g, s)
    rk, piv, free, C = E.rref(E.macaulay3(psi), order)
    assert rk == 82
    K3 = k3full(E, piv, free, C)
    R = rho_matrix(E, Y1, Y3)
    K5 = np.array([[int(x) for x in row] for row in (nmod_mat(R.tolist(), E.p) * nmod_mat(K3.tolist(), E.p)).table()], dtype=np.int64)
    return K5, free, Phi


def check_k5(E, K5, free, Phi):
    """modular check of the certificate conditions at one point:
    (b) Lam_s(Phi_j) = 0 for the 19 polynomials; (a) closedness: Lam_s(x_i m) = sum_s' Lam_s(x_i s') Lam_s'(m) for the
    five variables x_i and all monomials m (Lam of a monomial of degree 8 is 0); (n) Lam_s(s') = delta.
    -> (number of non-zero entries in (b), in (a), in (n))"""
    p = E.p
    Km = nmod_mat(K5.tolist(), p)
    b = nmod_mat(Phi.tolist(), p) * Km
    nb = sum(1 for row in b.table() for x in row if int(x))
    # indices of the free monomials inside M5
    f5 = [E.i5[(E.M3[f][0], 0, E.M3[f][1], 0, E.M3[f][2])] for f in free]
    nn = int((K5[f5, :] != np.eye(len(free), dtype=np.int64)).sum())
    na = 0
    for i in range(5):
        sh = np.full(len(E.M5), -1, dtype=np.int64)
        for k, m in enumerate(E.M5):
            mm = list(m); mm[i] += 1
            sh[k] = E.i5.get(tuple(mm), -1)
        XK = np.where(sh[:, None] >= 0, K5[np.maximum(sh, 0), :], 0)        # (X_i K)[m, s] = K[x_i m, s]
        A = XK[f5, :]                                                        # A[s', s] = K[x_i s', s]
        KA = Km * nmod_mat(A.tolist(), p)
        KAn = np.array([[int(x) for x in row] for row in KA.table()], dtype=np.int64)
        na += int((KAn != XK).sum())
    return nb, na, nn
