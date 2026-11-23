"""Referee of M79: E_T's fibre points in M56's raw Q-model (the 56 x 56 system 'ET' of swarm/M65/m65_et.py, here over
C), written independently of M79's code (etfast.py, trk.py, bfs.py) and of M70's cores.

Model: M56's lift of M40's model to Q (swarm/M56/runs/qmodel.pkl, read-only), 36 variables: 33 even kernel coordinates
(the five free ones e7_4, e8_0, e8_2, e8_5, e8_6 set to 0, as in M40, M56, M65), (h, g, s).
  F(y; h, g, s) = 0          the 28 raw even invariant conditions (y: the 28 non-free coordinates);
  M = [C | c_P | c_u]        the linearised odd matrix, 28 x 32 (C = columns 0..29);
  v = (q + 4hs, -q + (g - 4h) s), q = 2 u2_200(y)   (M40 Lemma 1).
System 'ET' (h fixed), unknowns z = (y[28], w[26], g, s):  F = 0,  M[:, I + (30, 31)] (w; v) = 0,  I a set of 26
columns of C.  A zero with g s != 0 is an invariant stage-9 jet y with v(y) in Pi(y) = {(a, b): C x + a c_P + b c_u = 0
for some x}: a point of E_T (dd5bb762).  The column set I is chosen per point by pivoted QR of the scaled C at that
point (M65 used M56's fixed I; any I with C_I of rank 26 gives the same zeros).

The only input taken from M70's cores is the back-substitution of the 23 eliminated even coordinates (evencore_q.pkl
'elim'), used to build a starting point from M79's 11 coordinates; Newton in the system above then decides.

Evaluation: numpy (complex128, vectorised term lists) for Newton in float64 and for tracking; python-flint acb
(complex balls) for Newton at high precision and the Krawczyk test.
"""
import os, sys, pickle, time
from fractions import Fraction
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
QPATH = os.path.join(ROOT, 'swarm', 'M56', 'runs', 'qmodel.pkl')
FREE = ('e7_4', 'e8_0', 'e8_2', 'e8_5', 'e8_6')
CORE = ['e3_1', 'e3_2', 'e3_3', 'e4_2', 'e4_4']
KMAX = 5


class Family:
    """polynomials as term lists: target index, coefficient, up to K (variable, exponent) factors per term"""
    def __init__(self, entries, nv, free_idx):
        tg, cq, facs = [], [], []
        for t, d in entries:
            for m, c in d.items():
                if any(m[i] for i in free_idx):
                    continue
                facs.append([(i, e) for i, e in enumerate(m) if e])
                tg.append(t); cq.append(Fraction(int(c)) if not isinstance(c, Fraction) else c)
        self.K = K = max([len(f) for f in facs] + [1])
        var = [[f[0] for f in fac] + [nv] * (K - len(fac)) for fac in facs]   # dummy variable nv: row of ones
        ex = [[f[1] for f in fac] + [0] * (K - len(fac)) for fac in facs]
        self.tg = np.array(tg, dtype=np.int64)
        self.cf = np.array([float(c) for c in cq])
        self.cq = cq
        self.var = np.array(var, dtype=np.int64).reshape(-1, K)
        self.ex = np.array(ex, dtype=np.int64).reshape(-1, K)
        self.exm1 = np.maximum(self.ex - 1, 0)
        self.n = len(tg)
        # for acb: per term (target, fmpq coefficient, factors)
        self.terms = [(t, c, tuple(f)) for t, c, f in zip(tg, cq, facs)]

    def ev(self, P, grad=False):
        fac = P[self.var, self.ex]                         # n x K
        if not grad:
            return self.cf * np.prod(fac, axis=1)
        K = self.K
        pre = np.ones_like(fac); suf = np.ones_like(fac)
        for k in range(1, K):
            pre[:, k] = pre[:, k - 1] * fac[:, k - 1]
            suf[:, K - 1 - k] = suf[:, K - k] * fac[:, K - k]
        mon = self.cf * pre[:, -1] * fac[:, -1]
        dmon = (self.cf[:, None] * self.ex) * P[self.var, self.exm1] * pre * suf   # n x K
        return mon, dmon


def cbin(idx, w, n):
    return np.bincount(idx, weights=w.real, minlength=n) + 1j * np.bincount(idx, weights=w.imag, minlength=n)


class Model56:
    def __init__(self, qpath=QPATH, evencore=None):
        Q = pickle.load(open(qpath, 'rb'))
        self.names = Q['names']; self.nv = nv = len(self.names)
        self.free = [self.names.index(n) for n in FREE]
        self.U = [i for i, n in enumerate(self.names[:33]) if n not in FREE]
        assert len(self.U) == 28
        self.ih, self.ig, self.is_ = [self.names.index(n) for n in ('ph', 'pg', 'ps')]
        self.core = [self.names.index(n) for n in CORE]
        self.F = Family([(r, Q['inv'][lab]) for r, lab in enumerate(Q['inv_labels'])], nv, self.free)
        on = Q['onames']; assert len(on) == 32 and on[30] == 'Pp' and on[31] == 'q11'
        ent = []
        for r, (st, mon) in enumerate(Q['odd_labels']):
            for c, n in enumerate(on):
                if (st, mon, n) in Q['odd']:
                    ent.append((32 * r + c, Q['odd'][(st, mon, n)]))
        self.O = Family(ent, nv, self.free)
        self.Ocol = self.O.tg % 32; self.Orow = self.O.tg // 32
        self.q = Family([(0, {m: 2 * Fraction(c) for m, c in Q['ex']['u2_200'].items()})], nv, self.free)
        self.maxe = int(max(self.F.ex.max(), self.O.ex.max(), self.q.ex.max())) + 1
        if evencore:
            E = pickle.load(open(evencore, 'rb'))
            assert E['names'] == self.names and tuple(E['free']) == FREE
            self.elim = [(self.names.index(v), Family([(0, num)], nv, self.free), Family([(0, cf)], nv, self.free))
                         for v, num, cf in E['elim']]
            self.maxe_lift = int(max(max(n.ex.max(), c.ex.max()) for _, n, c in self.elim)) + 1

    # ------------------------------------------------------------------ float64
    def ptab(self, x, maxe=None):
        maxe = maxe or self.maxe
        P = np.ones((self.nv + 1, maxe), dtype=complex)
        for e in range(1, maxe):
            P[:self.nv, e] = P[:self.nv, e - 1] * x
        return P

    def xfull(self, y, h, g, s):
        x = np.zeros(self.nv, dtype=complex)
        x[self.U] = y; x[self.ih] = h; x[self.ig] = g; x[self.is_] = s
        return x

    def lift(self, X, h):
        """M79's X = (e3_1, e3_2, e3_3, e4_2, e4_4, w0..w3, g, s) -> the 28 even coordinates y by M70's
        back-substitution (only a starting point)"""
        x = np.zeros(self.nv, dtype=complex)
        x[self.core] = X[:5]; x[self.ih] = h; x[self.ig] = X[9]; x[self.is_] = X[10]
        for v, num, cf in reversed(self.elim):
            P = self.ptab(x, self.maxe_lift)
            x[v] = np.sum(num.ev(P)) / np.sum(cf.ev(P))
        return x[self.U]

    def oddM(self, x):
        P = self.ptab(x)
        return cbin(self.O.tg, self.O.ev(P), 28 * 32).reshape(28, 32)

    def choose_I(self, y, h, g, s):
        """26 columns of C by pivoted QR of the column-scaled C"""
        import scipy.linalg as sl
        M = self.oddM(self.xfull(y, h, g, s))
        C = M[:, :30]
        Cs = C / np.maximum(np.abs(C).max(axis=0), 1e-300)
        _, R, piv = sl.qr(Cs, pivoting=True)
        d = np.abs(np.diag(R))
        return sorted(piv[:26].tolist()), d[25] / d[0], d[26] / d[0] if len(d) > 26 else 0.0

    def init_w(self, y, h, g, s, I):
        M = self.oddM(self.xfull(y, h, g, s))
        q = 2 * self.ev_q(self.xfull(y, h, g, s))
        vP, vu = q + 4 * h * s, -q + (g - 4 * h) * s
        b = -(vP * M[:, 30] + vu * M[:, 31])
        w, *_ = np.linalg.lstsq(M[:, I], b, rcond=None)
        return w

    def ev_q(self, x):
        return np.sum(self.q.ev(self.ptab(x))) / 2

    def system(self, z, h, I, need_scale=False, need_h=False):
        """R (56), J (56 x 56) in z = (y, w, g, s) [, scale (56): sum of |terms| per equation] [, dR/dh]"""
        nv = self.nv
        y, w, g, s = z[:28], z[28:54], z[54], z[55]
        x = self.xfull(y, h, g, s)
        P = self.ptab(x)
        # even
        mon, dmon = self.F.ev(P, grad=True)
        Fv = cbin(self.F.tg, mon, 28)
        dF = cbin((self.F.tg[:, None] * (nv + 1) + self.F.var).ravel(), dmon.ravel(), 28 * (nv + 1)).reshape(28, nv + 1)
        # q
        qm, qd = self.q.ev(P, grad=True)
        q = np.sum(qm)
        dq = cbin(self.q.var.ravel(), qd.ravel(), nv + 1)
        vP, vu = q + 4 * h * s, -q + (g - 4 * h) * s
        cols = list(I) + [30, 31]
        n32 = np.zeros(32, dtype=complex); n32[I] = w; n32[30] = vP; n32[31] = vu
        om, od = self.O.ev(P, grad=True)
        M = cbin(self.O.tg, om, 28 * 32).reshape(28, 32)
        wt = n32[self.Ocol]
        G = cbin((self.Orow[:, None] * (nv + 1) + self.O.var).ravel(), (od * wt[:, None]).ravel(),
                 28 * (nv + 1)).reshape(28, nv + 1)
        R = np.empty(56, dtype=complex)
        R[:28] = Fv
        R[28:] = M @ n32
        J = np.zeros((56, 56), dtype=complex)
        J[:28, :28] = dF[:, self.U]
        J[:28, 54] = dF[:, self.ig]; J[:28, 55] = dF[:, self.is_]
        M26, M27 = M[:, 30], M[:, 31]
        J[28:, :28] = G[:, self.U] + np.outer(M26 - M27, dq[self.U])
        J[28:, 28:54] = M[:, I]
        J[28:, 54] = G[:, self.ig] + M27 * s + (M26 - M27) * dq[self.ig]
        J[28:, 55] = G[:, self.is_] + M26 * (4 * h) + M27 * (g - 4 * h) + (M26 - M27) * dq[self.is_]
        out = [R, J]
        if need_scale:
            sc = np.empty(56)
            sc[:28] = np.bincount(self.F.tg, weights=np.abs(mon), minlength=28)
            Ma = np.bincount(self.O.tg, weights=np.abs(om), minlength=28 * 32).reshape(28, 32)
            sc[28:] = Ma @ np.abs(n32)
            out.append(sc)
        if need_h:
            Rh = np.empty(56, dtype=complex)
            Rh[:28] = dF[:, self.ih]
            Rh[28:] = G[:, self.ih] + M26 * (4 * s) + M27 * (-4 * s) + (M26 - M27) * dq[self.ih]
            out.append(Rh)
        return out

    def newton64(self, z, h, I, its=8, verbose=False):
        """Newton with column scaling; returns z, relative residual (max |R_i| / scale_i), last scaled step,
        scaled condition number"""
        last = np.inf
        for it in range(its):
            R, J, sc = self.system(z, h, I, need_scale=True)
            cs = np.maximum(np.abs(z), 1.0)
            A = (J * cs[None, :]) / sc[:, None]
            d = np.linalg.solve(A, -R / sc)
            last = float(np.max(np.abs(d)))
            z = z + d * cs
            if verbose:
                print('  it %d: res %.2e step %.2e' % (it, np.max(np.abs(R) / sc), last))
            if last < 1e-14:
                break
        R, J, sc = self.system(z, h, I, need_scale=True)
        cs = np.maximum(np.abs(z), 1.0)
        A = (J * cs[None, :]) / sc[:, None]
        sv = np.linalg.svd(A, compute_uv=False)
        return z, float(np.max(np.abs(R) / sc)), last, float(sv[0] / sv[-1])


# ---------------------------------------------------------------------- acb (complex balls)
class Acb56:
    def __init__(self, M):
        self.M = M
        self._prec = None

    def _prep(self):
        import flint
        from flint import acb, fmpq
        if self._prec == flint.ctx.prec:
            return
        cv = lambda fam: [(t, acb(fmpq(c.numerator, c.denominator)), fac) for t, c, fac in fam.terms]
        self.Ft = cv(self.M.F); self.Ot = cv(self.M.O); self.qt = cv(self.M.q)
        self._prec = flint.ctx.prec

    @staticmethod
    def _ev(terms, pw, nout, grad, weight=None):
        """values (dict target -> acb) and gradients (dict (target, var) -> acb) of a term family"""
        from flint import acb
        val = {}
        gr = {} if grad else None
        for t, c, fac in terms:
            f = [pw[v][e] for v, e in fac]
            k = len(f)
            p = c
            for a in f:
                p = p * a
            val[t] = val[t] + p if t in val else p
            if grad:
                wgt = weight(t) if weight else None
                if wgt is not None and wgt == 0:
                    continue
                for j in range(k):
                    v, e = fac[j]
                    d = c * e
                    if e > 1:
                        d = d * pw[v][e - 1]
                    for jj in range(k):
                        if jj != j:
                            d = d * f[jj]
                    if wgt is not None:
                        d = d * wgt
                    key = (t, v)
                    gr[key] = gr[key] + d if key in gr else d
        return val, gr

    def system(self, z, h, I):
        """z: 56 acb, h acb; returns R (list of 56 acb), J (list of lists)"""
        from flint import acb
        self._prep()
        M = self.M
        nv = M.nv
        x = [acb(0)] * nv
        for k, i in enumerate(M.U):
            x[i] = z[k]
        x[M.ih] = h; x[M.ig] = z[54]; x[M.is_] = z[55]
        pw = []
        for i in range(nv):
            t = [acb(1)]
            for _ in range(M.maxe - 1):
                t.append(t[-1] * x[i])
            pw.append(t)
        Fv, dF = self._ev(self.Ft, pw, 28, True)
        qv, dq = self._ev(self.qt, pw, 1, True)
        q = qv.get(0, acb(0))
        s, g = z[55], z[54]
        vP, vu = q + 4 * h * s, -q + (g - 4 * h) * s
        n32 = [acb(0)] * 32
        for k, c in enumerate(I):
            n32[c] = z[28 + k]
        n32[30] = vP; n32[31] = vu
        Mv, G = self._ev(self.Ot, pw, 28 * 32, True, weight=lambda t: n32[t % 32])
        Mm = [[Mv.get(32 * r + c, acb(0)) for c in range(32)] for r in range(28)]
        Gm = {}
        for (t, v), d in G.items():
            r = t // 32
            Gm[(r, v)] = Gm[(r, v)] + d if (r, v) in Gm else d
        R = [Fv.get(r, acb(0)) for r in range(28)]
        for r in range(28):
            acc = acb(0)
            for c in range(32):
                if n32[c] != 0 or True:
                    acc += Mm[r][c] * n32[c]
            R.append(acc)
        z0 = acb(0)
        J = []
        for r in range(28):
            row = [dF.get((r, i), z0) for i in M.U] + [z0] * 26 + [dF.get((r, M.ig), z0), dF.get((r, M.is_), z0)]
            J.append(row)
        for r in range(28):
            M26, M27 = Mm[r][30], Mm[r][31]
            D = M26 - M27
            row = [Gm.get((r, i), z0) + D * dq.get((0, i), z0) for i in M.U]
            row += [Mm[r][c] for c in I]
            row += [Gm.get((r, M.ig), z0) + M27 * s + D * dq.get((0, M.ig), z0),
                    Gm.get((r, M.is_), z0) + M26 * (4 * h) + M27 * (g - 4 * h) + D * dq.get((0, M.is_), z0)]
            J.append(row)
        return R, J, Mm

    def init_w_acb(self, y, h, g, s, prec=256):
        """for points whose jet overflows float64 (|y| ~ 1e20): the column set I, rows J and w = the solution of
        C_{J,I} w = -(v_P c_P + v_u c_u)_J, from the odd matrix in acb, scaled by powers of two before the float QR"""
        import flint, math
        import scipy.linalg as sl
        from flint import acb, acb_mat, arb
        flint.ctx.prec = prec
        z = [acb(complex(v)) for v in y] + [acb(0)] * 26 + [acb(complex(g)), acb(complex(s))]
        _, _, Mm = self.system(z, acb(h), list(range(26)))
        def l2(x):
            a = arb(abs(x).upper())
            v = float(a.log() / arb(2).log()) if not (a == 0) else float('nan')
            return math.floor(v) if v == v else -10000
        L = [[l2(Mm[r][c]) for c in range(32)] for r in range(28)]
        ce = [max(L[r][c] for r in range(28)) for c in range(32)]
        Cs = np.array([[complex((Mm[r][c] * arb(2) ** (-ce[c] - 1)).mid()) for c in range(30)] for r in range(28)])
        _, R, piv = sl.qr(Cs, pivoting=True)
        I = sorted(piv[:26].tolist())
        _, R2, piv2 = sl.qr(Cs[:, I].T, pivoting=True)
        Jr = sorted(piv2[:26].tolist())
        x = [acb(0)] * self.M.nv
        q = 2 * (-z[self.M.U.index(self.M.core[2])] - 2 * acb(h) * z[55])   # q = 2 u2_200 = -2 e3_3 - 4 h s
        vP, vu = q + 4 * acb(h) * z[55], -q + (z[54] - 4 * acb(h)) * z[55]
        A = acb_mat([[Mm[r][c] for c in I] for r in Jr])
        b = acb_mat([[-(vP * Mm[r][30] + vu * Mm[r][31])] for r in Jr])
        w = A.solve(b, nonstop=True)
        return I, [w[k, 0].mid() for k in range(26)]

    def newton(self, z, h, I, prec, its=10, tol_bits=None, verbose=False):
        """z: list of python complex or acb midpoints; Newton at prec bits (midpoint arithmetic); returns z (acb
        midpoints), last relative step (float)"""
        import flint
        from flint import acb, acb_mat
        flint.ctx.prec = prec
        z = [acb(x).mid() for x in z]
        last = float('inf')
        for it in range(its):
            R, J, _ = self.system(z, acb(h), I)
            A = acb_mat([[J[r][c].mid() for c in range(56)] for r in range(56)])
            d = A.solve(acb_mat([[-R[r].mid()] for r in range(56)]), nonstop=True)
            step = 0.0
            for c in range(56):
                sc = max(abs(complex(z[c])), 1.0)
                try:
                    step = max(step, abs(complex(d[c, 0].mid())) / sc)
                except Exception:
                    step = float('nan')
            z = [(z[c] + d[c, 0]).mid() for c in range(56)]
            last = step
            if verbose:
                print('   acb it %d: step %.3e' % (it, step), flush=True)
            if not (step == step):
                break
            if tol_bits is not None and step > 0 and step < 2.0 ** (-tol_bits):
                break
            if step == 0:
                break
        return z, last

    def krawczyk(self, m, h, I, rho_bits, prec):
        """complex Krawczyk on X = prod (m_i + [-r_i, r_i] + i [-r_i, r_i]), r_i = 2^-rho |m_i| (or 2^-rho if
        |m_i| < 1): K(X) in int X  =>  exactly one zero of the system in X and J invertible on X.
        Returns ok, max margin (bound_i / r_i), the box (list of acb), the odd matrix on the box"""
        import flint
        from flint import acb, arb, acb_mat, arb_mat
        flint.ctx.prec = prec
        n = 56
        m = [acb(x).mid() for x in m]
        r = []
        for x in m:
            ax = abs(x).mid()
            base = ax if ax > 1 else arb(1)
            r.append((base * arb(2) ** (-rho_bits)).mid())
        Rm, Jm, _ = self.system(m, acb(h), I)
        Yi = acb_mat([[Jm[i][j].mid() for j in range(n)] for i in range(n)]).inv(nonstop=True)
        Y = acb_mat([[Yi[i, j].mid() for j in range(n)] for i in range(n)])
        X = [m[i] + acb(arb(0, r[i]), arb(0, r[i])) for i in range(n)]
        _, JX, MX = self.system(X, acb(h), I)
        E = acb_mat([[acb(1) if i == j else acb(0) for j in range(n)] for i in range(n)]) - Y * acb_mat(JX)
        c = Y * acb_mat([[f] for f in Rm])
        sq2 = arb(2).sqrt()
        ok, marg = True, []
        for i in range(n):
            bound = abs(c[i, 0]) + sum((abs(E[i, j]) * r[j] * sq2 for j in range(n)), arb(0))
            ratio = bound / r[i]
            marg.append(float(ratio.upper()))
            if not (ratio < 1):
                ok = False
        return ok, max(marg), X, MX


# ---------------------------------------------------------------------- faster float64 evaluation
class Fast56:
    """the same system as Model56.system, evaluated through the unique monomials (values and first derivatives) and
    sparse coefficient matrices; checked against Model56.system in selftest()"""
    def __init__(self, M):
        import scipy.sparse as sp
        from fractions import Fraction
        self.M = M
        nv = M.nv
        self.nv1 = nv1 = nv + 1
        Q = pickle.load(open(QPATH, 'rb'))
        free = set(M.free)
        mons = {}

        def mi(e):
            if e not in mons:
                mons[e] = len(mons)
            return mons[e]
        blocks = {}

        def add(name, target, d):
            rv, cv, dv, rg, cg, dg = blocks.setdefault(name, ([], [], [], [], [], []))
            for m, c in d.items():
                if any(m[i] for i in free):
                    continue
                c = float(Fraction(c))
                rv.append(target); cv.append(mi(tuple(m))); dv.append(c)
                for v, e in enumerate(m):
                    if e:
                        m2 = list(m); m2[v] -= 1
                        rg.append(target * nv1 + v); cg.append(mi(tuple(m2))); dg.append(c * e)
        for r, lab in enumerate(Q['inv_labels']):
            add('F', r, Q['inv'][lab])
        on = Q['onames']
        for r, (st, mon) in enumerate(Q['odd_labels']):
            for c, n in enumerate(on):
                if (st, mon, n) in Q['odd']:
                    add('O', 32 * r + c, Q['odd'][(st, mon, n)])
        add('q', 0, {m: 2 * Fraction(c) for m, c in Q['ex']['u2_200'].items()})
        nm = len(mons)
        self.nmon = nm
        sizes = dict(F=28, O=28 * 32, q=1)
        self.S = {}
        for name, (rv, cv, dv, rg, cg, dg) in blocks.items():
            n = sizes[name]
            self.S[name] = (sp.csr_matrix((dv, (rv, cv)), shape=(n, nm)),
                            sp.csr_matrix((dg, (rg, cg)), shape=(n * nv1, nm)))
        self.Sabs = {k: abs(v[0]) for k, v in self.S.items()}
        E = np.zeros((nm, nv), dtype=np.int64)
        for m, i in mons.items():
            E[i] = m
        K = int((E > 0).sum(axis=1).max())
        var = np.full((nm, K), nv, dtype=np.int64); ex = np.zeros((nm, K), dtype=np.int64)
        for i in range(nm):
            nz = np.nonzero(E[i])[0]
            var[i, :len(nz)] = nz; ex[i, :len(nz)] = E[i, nz]
        self.var, self.ex = var, ex
        self.maxe = int(E.max()) + 1

    def monvals(self, x):
        P = np.ones((self.nv1, self.maxe), dtype=complex)
        for e in range(1, self.maxe):
            P[:-1, e] = P[:-1, e - 1] * x
        return np.prod(P[self.var, self.ex], axis=1)

    @staticmethod
    def _mul(S, v):
        r = S @ np.column_stack([v.real, v.imag])
        return r[:, 0] + 1j * r[:, 1]

    def system(self, z, h, I, need_scale=False, need_h=False):
        M = self.M
        nv1 = self.nv1
        y, w, g, s = z[:28], z[28:54], z[54], z[55]
        x = M.xfull(y, h, g, s)
        mv = self.monvals(x)
        mvr = np.column_stack([mv.real, mv.imag])
        def mul(S):
            r = S @ mvr
            return r[:, 0] + 1j * r[:, 1]
        Fv = mul(self.S['F'][0])
        dF = mul(self.S['F'][1]).reshape(28, nv1)
        q = mul(self.S['q'][0])[0]
        dq = mul(self.S['q'][1])
        Mv = mul(self.S['O'][0]).reshape(28, 32)
        vP, vu = q + 4 * h * s, -q + (g - 4 * h) * s
        n32 = np.zeros(32, dtype=complex); n32[I] = w; n32[30] = vP; n32[31] = vu
        Gfull = mul(self.S['O'][1]).reshape(28, 32, nv1)
        G = np.einsum('rcv,c->rv', Gfull, n32)
        R = np.empty(56, dtype=complex)
        R[:28] = Fv
        R[28:] = Mv @ n32
        J = np.zeros((56, 56), dtype=complex)
        J[:28, :28] = dF[:, M.U]
        J[:28, 54] = dF[:, M.ig]; J[:28, 55] = dF[:, M.is_]
        M26, M27 = Mv[:, 30], Mv[:, 31]
        J[28:, :28] = G[:, M.U] + np.outer(M26 - M27, dq[M.U])
        J[28:, 28:54] = Mv[:, I]
        J[28:, 54] = G[:, M.ig] + M27 * s + (M26 - M27) * dq[M.ig]
        J[28:, 55] = G[:, M.is_] + M26 * (4 * h) + M27 * (g - 4 * h) + (M26 - M27) * dq[M.is_]
        out = [R, J]
        if need_scale:
            am = np.abs(mv)
            sc = np.empty(56)
            sc[:28] = self.Sabs['F'] @ am
            Ma = (self.Sabs['O'] @ am).reshape(28, 32)
            sc[28:] = Ma @ np.abs(n32)
            out.append(sc)
        if need_h:
            Rh = np.empty(56, dtype=complex)
            Rh[:28] = dF[:, M.ih]
            Rh[28:] = G[:, M.ih] + M26 * (4 * s) + M27 * (-4 * s) + (M26 - M27) * dq[M.ih]
            out.append(Rh)
        return out


def selftest_fast():
    import time
    M = Model56(evencore=os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'tmp', 'evencore_q.pkl'))
    t0 = time.time(); F = Fast56(M); print('Fast56 built in %.1fs; %d monomials' % (time.time() - t0, F.nmon))
    X = np.load(os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'tmp', 'start_ET1.npy'))
    rng = np.random.default_rng(3)
    y = M.lift(X, 1.0); I, _, _ = M.choose_I(y, 1.0, X[9], X[10]); w = M.init_w(y, 1.0, X[9], X[10], I)
    z0 = np.concatenate([y, w, [X[9], X[10]]])
    for t in range(3):
        z = z0 * (1 + 0.05 * (rng.normal(size=56) + 1j * rng.normal(size=56)))
        h = 1 + 0.2 * (rng.normal() + 1j * rng.normal())
        a = M.system(z, h, I, need_scale=True, need_h=True)
        b = F.system(z, h, I, need_scale=True, need_h=True)
        print('trial %d: relative differences R, J, scale, Rh: %s' % (t, ' '.join(
            '%.1e' % (np.max(np.abs(u - v)) / np.max(np.abs(u))) for u, v in zip(a, b))))
    for name, S in (('Model56', M), ('Fast56', F)):
        t0 = time.time()
        for _ in range(50):
            S.system(z0, 1.0 + 0.1j, I, need_h=True)
        print('%s: %.2f ms per system' % (name, (time.time() - t0) / 50 * 1000))


if __name__ == '__main__':
    selftest_fast()
