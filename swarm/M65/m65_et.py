"""M65: real points of E_T (v in Pi) on M40's model over Q (M56's lift, swarm/M56/runs/qmodel.pkl; read-only).

Model (M40 Sec. 0, M56 Sec. 2): y = 28 even kernel coordinates (the five free ones are 0), parameters (h, g, s);
F(y; h, g, s) = 0: the 28 even conditions (y is a real invariant stage-9 jet over (h, g, s));
M(y; h, g, s): the linearised odd system, 28 x 32; columns I (26 fixed odd kernel columns, M56's choice) and
(dP, du11) = columns 30, 31;  M_I := M[:, I + (30, 31)]  (28 x 28).
v(y) = (q + 4 h s, -q + (g - 4h) s),  q = 2 u2_200(y)  (M40 Lemma 1).

Systems (h fixed):
  'H'   unknowns (y, n, s) at fixed g:   F = 0,  M_I n = 0,  c.n = 1        (n in R^28: a null vector; det S = 0)
  'ET'  unknowns (y, w, g, s):           F = 0,  M_I (w; v(y)) = 0          (w in R^26)
A real zero of 'ET' with g s != 0 is a real invariant stage-9 jet y with v(y) != 0 and v(y) in Pi(y) (M40 Sec. 0:
Pi(y) = {(a, b): C w + a c_P + b c_u = 0 for some w}; here w is supported on the columns I, which is enough): a real
point of E_T, i.e. (R_A)(h, g, s) fails over R there.
Evaluation: term lists in arb (rigorous balls), values and gradients in one pass.
"""
import sys, os, json, time, math
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
M56 = os.path.join(HERE, '..', 'M56')
sys.path.insert(0, M56)
import flint
from flint import fmpq, fmpz, arb, arb_mat
import m56_track as T   # QModel (read-only use)


def a2q(a):
    m, e = a.mid().man_exp()
    e = int(e)
    return fmpq(m * fmpz(2) ** e) if e >= 0 else fmpq(m, fmpz(2) ** (-e))


def rnd(x, prec):
    old = flint.ctx.prec
    flint.ctx.prec = prec
    try:
        return a2q(arb(x))
    finally:
        flint.ctx.prec = old


def F2q(c):
    c = Fraction(c)
    return fmpq(c.numerator, c.denominator)


def qfl(x):
    try:
        return float(Fraction(int(x.p), int(x.q)))
    except OverflowError:
        return float('inf')


class Model:
    def __init__(self):
        QM = T.QModel(os.path.join(M56, 'runs', 'qmodel.pkl'))
        self.QM = QM
        self.nv = len(QM.names)
        self.U, self.ip = list(QM.U), list(QM.ip)
        self.cols = list(QM.I) + [30, 31]
        free = set(i for i, n in enumerate(QM.names[:33]) if n in T.FREE)

        def conv(f):
            out = []
            for m, c in zip(f.monoms(), f.coeffs()):
                fac = tuple((i, int(e)) for i, e in enumerate(m) if e)
                if any(i in free for i, e in fac):
                    continue
                out.append((c, fac))
            return out
        self.Fq = [conv(f) for f in QM.F]
        self.Mq = []
        for r, row in enumerate(QM.odd):
            d = dict(row)
            self.Mq.append([conv(d[c]) if c in d else [] for c in self.cols])
        self.qq = conv(QM.qpoly)
        self.maxdeg = [0] * self.nv
        for lst in self.Fq + [e for row in self.Mq for e in row] + [self.qq]:
            for c, fac in lst:
                for i, e in fac:
                    self.maxdeg[i] = max(self.maxdeg[i], e)
        self._arbprec = None

    def _prep(self):
        """coefficients as arb at the current precision"""
        if self._arbprec != flint.ctx.prec:
            cv = lambda lst: [(arb(c), fac) for c, fac in lst]
            self.Fa = [cv(l) for l in self.Fq]
            self.Ma = [[cv(l) for l in row] for row in self.Mq]
            self.qa = cv(self.qq)
            self._arbprec = flint.ctx.prec

    def tables(self, v):
        pw, einv = [], []
        for i in range(self.nv):
            t = [arb(1)]
            for _ in range(self.maxdeg[i]):
                t.append(t[-1] * v[i])
            pw.append(t)
            if self.maxdeg[i] and not v[i].contains(0):
                iv = 1 / v[i]
                einv.append([e * iv for e in range(self.maxdeg[i] + 1)])
            else:
                einv.append(None)
        return pw, einv

    @staticmethod
    def ev(terms, pw, einv=None, grad=None, weight=None):
        val = arb(0)
        for c, fac in terms:
            t = c
            for i, e in fac:
                t = t * pw[i][e]
            val += t
            if grad is not None:
                tw = t if weight is None else t * weight
                for i, e in fac:
                    grad[i] += tw * einv[i][e]
        return val

    def vfull(self, y, h, g, s):
        v = [arb(0)] * self.nv
        for k, i in enumerate(self.U):
            v[i] = y[k]
        v[self.ip[0]], v[self.ip[1]], v[self.ip[2]] = h, g, s
        return v

    def evaluate(self, y, h, g, s, n=None, need_M=True):
        """y: 28 arbs; h, g, s arbs; n: 28 arbs or None.
        Returns dict: F (28), dF (28 x nv), M (28 x 28), q, dq (nv), and if n is given Mn (28), G (28 x nv) with
        G[r][i] = sum_c n_c dM_rc/dv_i."""
        self._prep()
        v = self.vfull(y, h, g, s)
        pw, einv = self.tables(v)
        out = {}
        Fv, dF = [], []
        for terms in self.Fa:
            gr = [arb(0)] * self.nv
            Fv.append(self.ev(terms, pw, einv, gr))
            dF.append(gr)
        out['F'], out['dF'] = Fv, dF
        gq = [arb(0)] * self.nv
        out['q'] = self.ev(self.qa, pw, einv, gq)
        out['dq'] = gq
        if need_M:
            M, G = [], []
            for r in range(28):
                row = []
                gr = [arb(0)] * self.nv if n is not None else None
                for c in range(28):
                    terms = self.Ma[r][c]
                    if not terms:
                        row.append(arb(0))
                        continue
                    row.append(self.ev(terms, pw, einv, gr, None if n is None else n[c]))
                M.append(row)
                G.append(gr)
            out['M'], out['G'] = M, G
        return out

    # ------------------------------------------------------------------ systems
    def sys_ET(self, z, h):
        """z = (y[28], w[26], g, s) as arbs. Returns R (56), J (56 x 56)."""
        y, w, g, s = z[:28], z[28:54], z[54], z[55]
        e0 = self.evaluate(y, h, g, s, need_M=False)
        q = e0['q']
        vP, vu = q + 4 * h * s, -q + (g - 4 * h) * s
        n = list(w) + [vP, vu]
        e = self.evaluate(y, h, g, s, n=n)
        ig, is_ = self.ip[1], self.ip[2]
        R = list(e['F']) + [sum((e['M'][r][c] * n[c] for c in range(28)), arb(0)) for r in range(28)]
        J = []
        for r in range(28):
            J.append([e['dF'][r][i] for i in self.U] + [arb(0)] * 26 + [e['dF'][r][ig], e['dF'][r][is_]])
        for r in range(28):
            M26, M27 = e['M'][r][26], e['M'][r][27]
            row = [e['G'][r][i] + (M26 - M27) * e['dq'][i] for i in self.U]
            row += [e['M'][r][c] for c in range(26)]
            dqg, dqs = e['dq'][ig], e['dq'][is_]          # q depends on the parameters too
            row += [e['G'][r][ig] + M27 * s + (M26 - M27) * dqg,
                    e['G'][r][is_] + M26 * (4 * h) + M27 * (g - 4 * h) + (M26 - M27) * dqs]
            J.append(row)
        return R, J, dict(q=q, v=(vP, vu))

    def sys_H(self, z, h, g, cvec):
        """z = (y[28], n[28], s) as arbs; cvec: 28 arbs (normalisation c.n = 1). Returns R (57), J (57 x 57)."""
        y, n, s = z[:28], z[28:56], z[56]
        e = self.evaluate(y, h, g, s, n=n)
        is_ = self.ip[2]
        R = list(e['F']) + [sum((e['M'][r][c] * n[c] for c in range(28)), arb(0)) for r in range(28)]
        R.append(sum((cvec[c] * n[c] for c in range(28)), arb(0)) - 1)
        J = []
        for r in range(28):
            J.append([e['dF'][r][i] for i in self.U] + [arb(0)] * 28 + [e['dF'][r][is_]])
        for r in range(28):
            J.append([e['G'][r][i] for i in self.U] + [e['M'][r][c] for c in range(28)] + [e['G'][r][is_]])
        J.append([arb(0)] * 28 + list(cvec) + [arb(0)])
        q = e['q']
        return R, J, dict(q=q, v=(q + 4 * h * s, -q + (g - 4 * h) * s))

    def sys_Hg(self, z, h, cvec):
        """z = (y[28], n[28], s, g) as arbs: the curve H_R /\ {h fixed}. Returns R (57), J (57 x 58), info."""
        y, n, s, g = z[:28], z[28:56], z[56], z[57]
        e = self.evaluate(y, h, g, s, n=n)
        ig, is_ = self.ip[1], self.ip[2]
        R = list(e['F']) + [sum((e['M'][r][c] * n[c] for c in range(28)), arb(0)) for r in range(28)]
        R.append(sum((cvec[c] * n[c] for c in range(28)), arb(0)) - 1)
        J = []
        for r in range(28):
            J.append([e['dF'][r][i] for i in self.U] + [arb(0)] * 28 + [e['dF'][r][is_], e['dF'][r][ig]])
        for r in range(28):
            J.append([e['G'][r][i] for i in self.U] + [e['M'][r][c] for c in range(28)] + [e['G'][r][is_], e['G'][r][ig]])
        J.append([arb(0)] * 28 + list(cvec) + [arb(0), arb(0)])
        q = e['q']
        return R, J, dict(q=q, v=(q + 4 * h * s, -q + (g - 4 * h) * s))

    def null_vector(self, y, h, g, s):
        """approximate null vector n = (w; k) of M_I at a point where det S ~ 0 (arb midpoints): k = (S01, -S00)
        from the Schur complement on M56's rows J / Jc, w = -C_JI^-1 M_J,(P,u) k."""
        QM = self.QM
        e = self.evaluate(y, h, g, s)
        M = e['M']
        CJI = arb_mat([[M[r][c] for c in range(26)] for r in QM.J])
        X = CJI.solve(arb_mat([[M[r][c] for c in (26, 27)] for r in QM.J]), nonstop=True)
        S = [[M[r][26 + j] - sum((M[r][k] * X[k, j] for k in range(26)), arb(0)) for j in range(2)] for r in QM.Jc]
        r0 = 0 if abs(float(S[0][0].mid())) + abs(float(S[0][1].mid())) >= abs(float(S[1][0].mid())) + abs(float(S[1][1].mid())) else 1
        k = (S[r0][1], -S[r0][0])
        w = [-(X[i, 0] * k[0] + X[i, 1] * k[1]) for i in range(26)]
        return w + [k[0], k[1]], S, e


def newton(fun, z, prec=600, tol=1e-50, maxit=40, verbose=False, floor=1e-60):
    """damped Newton (affine-invariant monotonicity test, relative scaling); fun(list of arb) -> (R, J, info).
    z: list of fmpq. Returns (z, converged, its, last scaled correction)."""
    flint.ctx.prec = prec
    n = len(z)
    z = [rnd(x, prec) for x in z]
    fl = F2q(Fraction(floor))

    def solve(J, R, sc):
        A = arb_mat([[J[r][c] * arb(sc[c]) for c in range(n)] for r in range(n)])
        return A.solve(arb_mat([[-f] for f in R]), nonstop=True)

    def norm(dz):
        try:
            return max(abs(float(dz[c, 0].mid())) for c in range(n))
        except Exception:
            return float('nan')
    nd = float('inf')
    for it in range(maxit):
        R, J, _ = fun([arb(x) for x in z])
        sc = [max(abs(x), fl) for x in z]
        dz = solve(J, R, sc)
        nd = norm(dz)
        if not (nd == nd) or nd == float('inf'):
            return z, False, it, nd
        lam, ok = 1.0, False
        while lam > 1e-6:
            lq = F2q(Fraction(lam))
            zn = [rnd(z[c] + lq * a2q(dz[c, 0]) * sc[c], prec) for c in range(n)]
            if nd < 1e-6:
                ok = True
                break
            Rn, _, _ = fun([arb(x) for x in zn])
            nb = norm(solve(J, Rn, sc))
            if nb == nb and nb <= (1 - lam / 2) * nd:
                ok = True
                break
            lam /= 2
        if verbose:
            print('   it %d: |dz| = %.3e, lambda = %.3g' % (it, nd, lam), flush=True)
        if not ok:
            return z, False, it, nd
        z = zn
        if nd < tol and lam == 1.0:
            return z, True, it + 1, nd
    return z, False, maxit, nd


def krawczyk(fun, m, rho_bits=500, prec=3600):
    """Krawczyk test on the box X = prod [m_i -+ r_i], r_i = 2^-rho_bits |m_i| (m_i != 0), in ball arithmetic.
    Returns (ok, margins): ok iff K(X) lies in the interior of X (then: exactly one zero in X, J invertible on X)."""
    old = flint.ctx.prec
    flint.ctx.prec = prec
    try:
        n = len(m)
        assert all(x != 0 for x in m)
        r = [abs(x) / (fmpz(2) ** rho_bits) for x in m]
        Rm, Jm, _ = fun([arb(x) for x in m])
        Yi = arb_mat([[Jm[i][j].mid() for j in range(n)] for i in range(n)]).inv(nonstop=True)
        Y = arb_mat([[arb(a2q(Yi[i, j])) for j in range(n)] for i in range(n)])
        X = [arb(x) + arb(0, rr) for x, rr in zip(m, r)]
        _, JX, _ = fun(X)
        E = arb_mat([[arb(1) if i == j else arb(0) for j in range(n)] for i in range(n)]) - Y * arb_mat(JX)
        c = Y * arb_mat([[f] for f in Rm])
        marg, ok = [], True
        for i in range(n):
            bound = abs(c[i, 0]) + sum((abs(E[i, j]) * arb(r[j]) for j in range(n)), arb(0))
            ratio = bound / arb(r[i])
            marg.append(float(ratio.upper()))
            if not (ratio < 1):
                ok = False
        return ok, marg
    finally:
        flint.ctx.prec = old
