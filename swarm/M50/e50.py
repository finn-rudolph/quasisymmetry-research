"""M50 e50.py: an independently written exporter of the raw stage-<=L conditions of (AX)(i) (K38 style).

Written from the definitions only: M25 theorem.md (Lemma 1, Sec. 2.1, Lemma 3), M27 theorem.md (Sec. 1, Sec. 3 Remark 3),
and the convention list in the docstring of M31's qexp.py.  No code from qexp, qslib.engines, M31, M42, M43 or M49 is
imported or copied.

Model.  l = x-axis, w = y + i z, sigma: (y, z) -> (-y, -z).  A sigma-odd harmonic chi near l is
    chi = Re sum_{m odd} sum_{j>=0} a_{m,j} |w|^{2j} c_m^{(2j)}(x) w^m,     a_{m,j} = (-1)^j m! / (4^j j! (j+m)!).
B = grad chi, F = |B|^2, G = B.grad F, H = B.grad G,
T = det(grad F, grad G, grad H),  W = det(grad F, grad G, B),  D = grad W . (grad F x grad G)       (M25 Lemma 1).
Raw conditions of stage w (5 <= w <= L): the Taylor coefficients of total degree w - 4 of T and D at the origin, computed
from chi to total degree w (labels T[i,j,k], D[i,j,k]: exponents of x, y, z).  Only sigma-odd monomials (j + k odd)
can be non-zero; the others are checked to vanish.
Adapted coordinates at the axis-type point x = 0 (k(0) = 1, a(0) = 0, c_1(0) = 1), parameters (h0, g0, s0):
    a = a1 X + sum_{n>=2} a<n>v X^n,             a1 = g0/2 - 2 h0 + 2 s0,
    m = 1 + p X + sum_{n>=2} (nr<n> + i ni<n>) X^n,   p = -1 + i (h0 - g0/2 - 2 s0),
    s = s0 + sum_{n>=1} s<n>v X^n,
    c_1 = (1 - i a)/m,   lambda = c_1'/c_1 = k + i h,
    (1 + a^2) g = 2 (k a)' + 4 k h - 4 (k^2 + h^2) a - 4 k s                                       (E0)
    24 gamma_3 = (-5 k^2 - 3 h^2 + 3 k' - 2 g a) + i (2 g - 6 k h + h'),   c_3 = gamma_3 c_1^2 / conj(c_1),
    c_m (m >= 5): free complex power series c_m = sum_n (u<m>_<n> + i v<m>_<n>) x^n  (the c-jets).
Self-check of this map from first principles (option --linecheck): on l, u = grad F x grad G / W must satisfy
u_y B_z - u_z B_y = a (u0 = (e_par - a e_perp)/b, e_perp = e_x x e_par) and W = 2 k g b^6 with g from (E0).

Coefficients: F_p (nmod_mpoly) or Q (fmpq_mpoly); parameters at a rational point, or on a line base + t*dir (t a ring
variable).

usage (library):  E = Exporter(L, point=(h0, g0, s0) | line=((h,g,s), (dh,dg,ds)), p=0|prime);  raw = E.raw()
"""
import sys
import time
from fractions import Fraction
from math import factorial, comb
import flint
from flint import Ordering


def adapted_names(L):
    T = L - 1
    return (['a%dv' % n for n in range(2, T + 1)] + ['s%dv' % n for n in range(1, L - 2)]
            + ['nr%d' % n for n in range(2, T + 1)] + ['ni%d' % n for n in range(2, T + 1)])


def cjet_names(L):
    out = []
    for m in range(5, L + 1, 2):
        for n in range(L - m + 1):
            out += ['u%d_%d' % (m, n), 'v%d_%d' % (m, n)]
    return out


def cjet_stage(name):
    m, n = name[1:].split('_')
    return int(m) + int(n)


class Exporter:
    def __init__(self, L, point=None, line=None, p=0, verbose=True):
        self.L, self.p, self.verbose = L, p, verbose
        sym = isinstance(point, str) and point == 'sym'           # (h0, g0, s0) symbolic ring variables
        names = (['t'] if line is not None else []) + (['h0', 'g0', 's0'] if sym else []) + adapted_names(L) + cjet_names(L)
        self.names = names
        if p:
            self.ctx = flint.nmod_mpoly_ctx.get(names, ordering=Ordering.degrevlex, modulus=p)
        else:
            self.ctx = flint.fmpq_mpoly_ctx.get(names, ordering=Ordering.degrevlex)
        self.gen = dict(zip(names, self.ctx.gens()))
        self.ix = {n: i for i, n in enumerate(names)}
        self.zero = self.ctx.from_dict({})
        self.one = self.const(1)
        if sym:
            self.h0, self.g0, self.s0 = self.gen['h0'], self.gen['g0'], self.gen['s0']
        elif line is not None:
            base, d = line
            t = self.gen['t']
            self.h0, self.g0, self.s0 = [self.const(b) + self.const(dd) * t for b, dd in zip(base, d)]
        else:
            self.h0, self.g0, self.s0 = [self.const(v) for v in point]

    def const(self, v):
        v = Fraction(v)
        if self.p:
            return self.ctx.constant(v.numerator % self.p * pow(v.denominator, -1, self.p) % self.p)
        return self.ctx.constant(flint.fmpq(v.numerator, v.denominator))

    # ---------------------------------------------------------------- series in one variable X (lists)
    def smul(self, a, b, n):
        out = []
        for d in range(n + 1):
            acc = self.zero
            for i in range(max(0, d - len(b) + 1), min(d, len(a) - 1) + 1):
                acc = acc + a[i] * b[d - i]
            out.append(acc)
        return out

    def sadd(self, *terms):
        """terms: (coefficient, series)"""
        n = max(len(s) for c, s in terms)
        out = [self.zero] * n
        for c, s in terms:
            cc = self.const(c)
            for i, x in enumerate(s):
                out[i] = out[i] + cc * x
        return out

    def sinv1(self, a, n):
        """1/a for a[0] == 1"""
        assert (a[0] - self.one).is_zero()
        b = [self.one]
        for d in range(1, n + 1):
            acc = self.zero
            for j in range(1, min(d, len(a) - 1) + 1):
                acc = acc + a[j] * b[d - j]
            b.append(-acc)
        return b

    @staticmethod
    def sder(a):
        return [a[i] * i for i in range(1, len(a))]

    # complex series: (re, im)
    def cmul(self, A, B, n):
        return (self.sadd((1, self.smul(A[0], B[0], n)), (-1, self.smul(A[1], B[1], n))),
                self.sadd((1, self.smul(A[0], B[1], n)), (1, self.smul(A[1], B[0], n))))

    def cinv1(self, A, n):
        """1/A for A(0) = 1: conj(A)/|A|^2"""
        nrm = self.sadd((1, self.smul(A[0], A[0], n)), (1, self.smul(A[1], A[1], n)))
        inv = self.sinv1(nrm, n)
        return (self.smul(A[0], inv, n), [-x for x in self.smul(A[1], inv, n)])

    # ---------------------------------------------------------------- line data from the adapted jets
    def line_data(self):
        L = self.L
        N1, N3 = L - 1, L - 3
        g, z, o = self.gen, self.zero, self.one
        h0, g0, s0 = self.h0, self.g0, self.s0
        half = self.const(Fraction(1, 2))
        a1 = g0 * half - 2 * h0 + 2 * s0
        a = [z, a1] + [g['a%dv' % n] for n in range(2, N1 + 1)]
        mre = [o, self.const(-1)] + [g['nr%d' % n] for n in range(2, N1 + 1)]
        mim = [z, h0 - g0 * half - 2 * s0] + [g['ni%d' % n] for n in range(2, N1 + 1)]
        s = [s0] + [g['s%dv' % n] for n in range(1, N3 + 1)]
        one_m_ia = ([o] + [z] * N1, [-x for x in a])
        c1 = self.cmul(one_m_ia, self.cinv1((mre, mim), N1), N1)              # orders 0..N1
        dc1 = (self.sder(c1[0]), self.sder(c1[1]))
        lam = self.cmul(dc1, self.cinv1(c1, N1 - 1), N1 - 1)                   # orders 0..N1-1
        k, h = lam
        assert (k[0] - o).is_zero() and (h[0] - h0).is_zero(), 'normalisation k(0) = 1, h(0) = h0'
        ka = self.smul(k, a, N3 + 1)
        kk_hh = self.sadd((1, self.smul(k, k, N3)), (1, self.smul(h, h, N3)))
        rhs = self.sadd((2, self.sder(ka)[:N3 + 1]), (4, self.smul(k, h, N3)), (-4, self.smul(kk_hh, a, N3)),
                        (-4, self.smul(k, s, N3)))
        onea2 = self.sadd((1, [o]), (1, self.smul(a, a, N3)))
        gg = self.smul(rhs, self.sinv1(onea2, N3), N3)                          # orders 0..N3
        assert (gg[0] - g0).is_zero(), 'g(0) = g0'
        dk, dh = self.sder(k)[:N3 + 1], self.sder(h)[:N3 + 1]
        c24 = Fraction(1, 24)
        gre = self.sadd((-5 * c24, self.smul(k, k, N3)), (-3 * c24, self.smul(h, h, N3)), (3 * c24, dk),
                        (-2 * c24, self.smul(gg, a, N3)))
        gim = self.sadd((2 * c24, gg[:N3 + 1]), (-6 * c24, self.smul(k, h, N3)), (c24, dh))
        c1c1 = self.cmul(c1, c1, N3)
        c3 = self.cmul(self.cmul((gre, gim), c1c1, N3), self.cinv1((c1[0], [-x for x in c1[1]]), N3), N3)
        import os
        fault = os.environ.get('M50_FAULT', '')
        if fault.startswith('c3_'):                     # negative control: double Re c_3 at X^n
            nf = int(fault[3:])
            c3[0][nf] = c3[0][nf] * 2
        self.ld = dict(k=k, h=h, a=a, g=gg, s=s, c1=c1, c3=c3)
        return c1, c3

    # ---------------------------------------------------------------- 3-d truncated Taylor series: {(i,j,k): poly}
    def d3mul(self, A, B, N):
        byd = {}
        for kb, vb in B.items():
            byd.setdefault(sum(kb), []).append((kb, vb))
        out = {}
        for ka, va in A.items():
            da = sum(ka)
            for db in range(0, N - da + 1):
                for kb, vb in byd.get(db, ()):
                    key = (ka[0] + kb[0], ka[1] + kb[1], ka[2] + kb[2])
                    pr = va * vb
                    out[key] = out[key] + pr if key in out else pr
        return {k: v for k, v in out.items() if not v.is_zero()}

    @staticmethod
    def d3add(*series):
        out = {}
        for S in series:
            for k, v in S.items():
                out[k] = out[k] + v if k in out else v
        return {k: v for k, v in out.items() if not v.is_zero()}

    @staticmethod
    def d3der(A, ax):
        out = {}
        for k, v in A.items():
            if k[ax]:
                kk = list(k); kk[ax] -= 1
                out[tuple(kk)] = v * k[ax]
        return out

    def grad(self, A):
        return [self.d3der(A, i) for i in range(3)]

    def dot(self, U, V, N):
        return self.d3add(*[self.d3mul(U[i], V[i], N) for i in range(3)])

    def cross(self, U, V, N):
        def m(a, b):
            return self.d3mul(a, b, N)
        neg = lambda S: {k: -v for k, v in S.items()}
        return [self.d3add(m(U[1], V[2]), neg(m(U[2], V[1]))),
                self.d3add(m(U[2], V[0]), neg(m(U[0], V[2]))),
                self.d3add(m(U[0], V[1]), neg(m(U[1], V[0])))]

    # ---------------------------------------------------------------- chi
    @staticmethod
    def wpow(m):
        """(y + i z)^m = P + i Q as dicts {(ey, ez): int}"""
        P, Q = {}, {}
        for kk in range(m + 1):
            c = comb(m, kk)
            # (i z)^kk = i^kk z^kk
            r = kk % 4
            if r == 0:
                P[(m - kk, kk)] = P.get((m - kk, kk), 0) + c
            elif r == 1:
                Q[(m - kk, kk)] = Q.get((m - kk, kk), 0) + c
            elif r == 2:
                P[(m - kk, kk)] = P.get((m - kk, kk), 0) - c
            else:
                Q[(m - kk, kk)] = Q.get((m - kk, kk), 0) - c
        return P, Q

    @staticmethod
    def r2pow(j):
        return {(2 * l, 2 * (j - l)): comb(j, l) for l in range(j + 1)}

    def build_chi(self):
        L = self.L
        c1, c3 = self.line_data()
        cser = {1: c1, 3: c3}
        for m in range(5, L + 1, 2):
            cser[m] = ([self.gen['u%d_%d' % (m, n)] for n in range(L - m + 1)],
                       [self.gen['v%d_%d' % (m, n)] for n in range(L - m + 1)])
        chi = {}
        for m, (cr, ci) in cser.items():
            P, Q = self.wpow(m)
            for j in range(0, (L - m) // 2 + 1):
                amj = Fraction((-1) ** j * factorial(m), 4 ** j * factorial(j) * factorial(j + m))
                R = self.r2pow(j)
                for n in range(2 * j, L - m + 1):
                    fac = amj * Fraction(factorial(n), factorial(n - 2 * j))
                    ex = n - 2 * j
                    for (ry, rz), rc in R.items():
                        for (py, pz), pc in P.items():
                            key = (ex, ry + py, rz + pz)
                            term = self.const(fac * rc * pc) * cr[n]
                            chi[key] = chi[key] + term if key in chi else term
                        for (qy, qz), qc in Q.items():
                            key = (ex, ry + qy, rz + qz)
                            term = self.const(-fac * rc * qc) * ci[n]
                            chi[key] = chi[key] + term if key in chi else term
        chi = {k: v for k, v in chi.items() if not v.is_zero()}
        assert all(sum(k) <= L for k in chi)
        return chi

    # ---------------------------------------------------------------- fields and raw conditions
    def fields(self):
        L = self.L
        t0 = time.time()
        chi = self.build_chi()
        B = self.grad(chi)                       # deg <= L-1
        F = self.dot(B, B, L - 1)
        gF = self.grad(F)                        # deg <= L-2
        G = self.dot(B, gF, L - 2)
        gG = self.grad(G)                        # deg <= L-3
        H = self.dot(B, gG, L - 3)
        gH = self.grad(H)                        # deg <= L-4
        X = self.cross(gF, gG, L - 3)            # grad F x grad G, deg <= L-3
        T = self.dot(X, gH, L - 4)               # det(gF, gG, gH)
        W = self.dot(X, B, L - 3)                # det(gF, gG, B)
        gW = self.grad(W)
        D = self.dot(gW, X, L - 4)               # grad W . (gF x gG)
        self.F, self.B, self.X, self.W = F, B, X, W
        if self.verbose:
            print('fields: %.1fs; T %d coeffs, D %d coeffs' % (time.time() - t0, len(T), len(D)), flush=True)
        return T, D

    def raw(self):
        """{w: [(label, poly)]} for 5 <= w <= L"""
        T, D = self.fields()
        out = {}
        for nm, S in (('T', T), ('D', D)):
            for key, v in S.items():
                d = sum(key)
                if (key[1] + key[2]) % 2 == 0:
                    raise AssertionError('sigma-even coefficient %s%s non-zero' % (nm, key))
                if d == 0:
                    raise AssertionError('degree-0 coefficient non-zero')
        for w in range(5, self.L + 1):
            rows = []
            for nm, S in (('T', T), ('D', D)):
                for key in sorted(S):
                    if sum(key) == w - 4:
                        rows.append(('%s[%d,%d,%d]' % ((nm,) + key), S[key]))
            out[w] = rows
        return out

    # ---------------------------------------------------------------- first-principles check of the map (points only)
    def linecheck(self, order):
        """on l: a_line = u_y B_z - u_z B_y and g_line = W/(2 k b^6) against the input a(X), g(X) (to X^order)"""
        line = lambda S, n: [S.get((i, 0, 0), self.zero) for i in range(n + 1)]
        n = order
        Wl = line(self.W, n)
        w0 = Wl[0]
        assert w0.is_constant() and not w0.is_zero()
        c0 = w0.leading_coefficient()
        inv_c0 = self.ctx.constant(c0 ** -1) if not self.p else self.ctx.constant(pow(int(c0), -1, self.p))
        Winv = [x * inv_c0 for x in self.sinv1([x * inv_c0 for x in Wl], n)]
        u = [self.smul(line(self.X[i], n), Winv, n) for i in range(3)]
        By, Bz = line(self.B[1], n), line(self.B[2], n)
        Bx = line(self.B[0], n)
        aline = self.sadd((1, self.smul(u[1], Bz, n)), (-1, self.smul(u[2], By, n)))
        udotB = self.sadd(*[(1, self.smul(u[i], line(self.B[i], n), n)) for i in range(3)])
        Fl = line(self.F, n + 1)
        assert (Fl[0] - self.one).is_zero()
        kline = self.smul(self.sder(Fl), self.sinv1(Fl, n), n)
        kline = [x * self.const(Fraction(1, 2)) for x in kline]
        b6 = self.smul(self.smul(Fl, Fl, n), Fl, n)
        den = self.smul(kline, b6, n)                         # k b^6, constant term 1
        gline = [x * self.const(Fraction(1, 2)) for x in self.smul(Wl, self.sinv1(den, n), n)]
        res = {
            'Bx_on_l_zero': all(x.is_zero() for x in Bx),
            'u.B_is_1': (udotB[0] - self.one).is_zero() and all(x.is_zero() for x in udotB[1:]),
            'k_line_eq_k': all((kline[i] - self.ld['k'][i]).is_zero() for i in range(n + 1)),
            'a_line_eq_a': all((aline[i] - self.ld['a'][i]).is_zero() for i in range(n + 1)),
            'g_line_eq_g': all((gline[i] - self.ld['g'][i]).is_zero() for i in range(n + 1)),
        }
        return res


# -------------------------------------------------------------------- c-jet elimination (field coefficients only)
def eliminate_cjets(E, raw, verbose=True):
    """Stage by stage: the top c-jets of stage w enter the stage-w rows linearly with constant coefficients (checked);
    they are solved by Gauss-Jordan with constant pivots and substituted into all later rows.
    Returns {w: [(label, poly)]} (c-jet free) and the pivot log."""
    ctx = E.ctx
    cj = cjet_names(E.L)
    solved = {}
    conds, log = {}, []
    for w in range(5, E.L + 1):
        rows = list(raw[w])
        if solved:
            imgs = [solved.get(n, E.gen[n]) for n in E.names]
            rows = [(lab, f.compose(*imgs)) for lab, f in rows]
        top = [n for n in cj if cjet_stage(n) == w]
        lower = [n for n in cj if cjet_stage(n) < w]
        rows = [(lab, f) for lab, f in rows if not f.is_zero()]
        for lab, f in rows:
            dg = f.degrees()
            assert all(dg[E.ix[n]] == 0 for n in lower), 'lower c-jet left in %s' % lab
            for n in top:
                if dg[E.ix[n]] > 1:
                    raise AssertionError('stage %d row %s not linear in %s' % (w, lab, n))
                if dg[E.ix[n]] == 1:
                    cf = f.derivative(E.ix[n])
                    if not cf.is_constant():
                        raise AssertionError('stage %d row %s: coefficient of %s not constant' % (w, lab, n))
        rows = [[lab, f] for lab, f in rows]
        for n in top:
            iv = E.ix[n]
            cand = [r for r in rows if r[1].degrees()[iv] == 1]
            if not cand:
                raise AssertionError('stage %d: %s cannot be solved' % (w, n))
            r = min(cand, key=lambda r: len(r[1]))
            f = r[1]
            cf = f.derivative(iv)
            c = cf.leading_coefficient()
            inv = E.ctx.constant(c ** -1) if not E.p else E.ctx.constant(pow(int(c), -1, E.p))
            expr = (E.gen[n] * cf - f) * inv                  # n = expr
            assert expr.degrees()[iv] == 0
            log.append((w, n, r[0], str(c)))
            new = []
            for r2 in rows:
                if r2 is r:
                    continue
                f2 = r2[1]
                if f2.degrees()[iv] == 1:
                    a2 = f2.derivative(iv)
                    f2 = f2 - a2 * E.gen[n] + a2 * expr
                new.append([r2[0], f2])
            rows = new
            for m in list(solved):
                if solved[m].degrees()[iv] == 1:
                    a2 = solved[m].derivative(iv)
                    solved[m] = solved[m] - a2 * E.gen[n] + a2 * expr
            solved[n] = expr
        rows = [(lab, f) for lab, f in rows if not f.is_zero()]
        for lab, f in rows:
            dg = f.degrees()
            assert all(dg[E.ix[n]] == 0 for n in cj), 'c-jet left in condition %s' % lab
        conds[w] = rows
        if verbose:
            print('stage %d: %d rows, solved %s, %d conditions, terms %s' % (
                w, len(raw[w]), top, len(conds[w]), [len(f) for lab, f in conds[w]]), flush=True)
    return conds, log


CORE10_ORDER = [(9, v) for v in ('a6v ni6 nr6 a5v ni5 nr5 a4v ni4 nr4 s4v a3v ni3 s3v a2v').split()] + \
               [(10, v) for v in ('a7v ni7 nr7 s5v').split()]


def tri_elim(E, rows, order=CORE10_ORDER, verbose=False):
    """Triangular elimination at a point (field coefficients).  rows: list of (stage, label, poly).
    For (pass, v) in order: among the rows of stage <= pass that are linear in v with a non-zero CONSTANT coefficient,
    take the one with fewest terms; v = expr; substitute (compose) into all other rows.
    Returns (subs: {v: expr}, remaining rows, log [(v, label, stage, coefficient)])."""
    rows = [(st, lab, f) for st, lab, f in rows if not f.is_zero()]
    subs, log = {}, []
    for ps, v in order:
        iv = E.ix[v]
        best = None
        for k, (st, lab, f) in enumerate(rows):
            if st > ps or f.degrees()[iv] != 1:
                continue
            cf = f.derivative(iv)
            if not cf.is_constant():
                continue
            if best is None or len(f) < len(rows[best][2]):
                best = k
        if best is None:
            raise AssertionError('no constant pivot for %s' % v)
        st0, lab0, f = rows[best]
        cf = f.derivative(iv)
        c = cf.leading_coefficient()
        inv = E.ctx.constant(c ** -1) if not E.p else E.ctx.constant(pow(int(c), -1, E.p))
        expr = (E.gen[v] * cf - f) * inv
        imgs = list(E.ctx.gens()); imgs[iv] = expr
        new = []
        for k, (st, lab, f2) in enumerate(rows):
            if k == best:
                continue
            if f2.degrees()[iv] > 0:
                f2 = f2.compose(*imgs)
                st = max(st, st0)
            if not f2.is_zero():
                new.append((st, lab, f2))
        rows = new
        for u in subs:
            if subs[u].degrees()[iv] > 0:
                subs[u] = subs[u].compose(*imgs)
        subs[v] = expr
        log.append((v, lab0, st0, str(c)))
        if verbose:
            print('  eliminated %s by %s (stage %d), %d rows' % (v, lab0, st0, len(rows)), flush=True)
    return subs, rows, log


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--L', type=int, default=10)
    ap.add_argument('--point', default='1,-2,3/2')
    ap.add_argument('--p', type=int, default=2147483629)
    ap.add_argument('--linecheck', type=int, default=0)
    a = ap.parse_args()
    pt = [Fraction(x) for x in a.point.split(',')]
    t0 = time.time()
    E = Exporter(a.L, point=pt, p=a.p)
    raw = E.raw()
    print('raw rows per stage', {w: len(r) for w, r in raw.items()}, '%.1fs' % (time.time() - t0))
    if a.linecheck:
        print('linecheck', E.linecheck(a.linecheck))
    conds, log = eliminate_cjets(E, raw)
    print('pivots', log)
    print('done %.1fs' % (time.time() - t0))
