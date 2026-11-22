"""M65 library: real common zeros of the stage-9 core of CORE10 and a subset of its informative stage-10 rows.

CORE10 (rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz; loader and sha256 pin in prior/realfib.py): polynomials
over Z in x = (s1v, s2v, nr2, nr3, ni2) and the parameters (h0, g0, s0); core[0..4] = stage 9, core[5..18] = stage 10.
Informative rows (M63 Sec. 6, REVIEW verdict 9): core[8] = c F1, core[5] = c F2, core[9], core[6] (with them: the
span of F1..F4), core[17] (F5 + c Omega F3).

System S(rows, free): the 5 stage-9 polynomials and the chosen rows, in the unknowns x and the free parameters
(as many as rows); the other parameters are fixed rationals.  Tools:
  FastPoly       rigorous ball evaluation (arb) of a polynomial and its 8 first partial derivatives: the polynomial is
                 stored as sum_e x^e sum_(b,c) A_(e,b,c)(h) g^b s^c with A univariate over Z (evaluated in C);
  newton(...)    damped Newton (affine-invariant monotonicity test) on arb midpoints at PREC bits;
  krawczyk(...)  certificate in ball arithmetic at a dyadic midpoint m: K(X) = m - Y F(m) + (I - Y J(X))(X - m), with
                 J(X) enclosed by J(m) +- dJ, dJ_kj = (d_j / y_j) P_abs,k(y) sum_t d_t r_t / y_t, y = |m| + r, d_t the
                 largest exponent of variable t (a majorant of sum_t r_t |d_t d_j P_k| on the box, monomial by
                 monomial);  K(X) inside the interior of X  =>  exactly one zero of the system in the box X, and J is
                 invertible on X.  All comparisons are arb's certain comparisons.
Cross-check of FastPoly against exact fmpq_mpoly evaluation: selftest().
"""
import sys, os, json, math
from fractions import Fraction
import flint
from flint import fmpq, fmpz, arb, arb_mat, fmpz_poly, fmpq_mpoly_ctx, Ordering

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'prior'))
import realfib as RF  # noqa: E402

NAMES = ('s1v', 's2v', 'nr2', 'nr3', 'ni2', 'h0', 'g0', 's0')
INFO = (8, 5, 9, 6, 17)
PIDX = {'h': 5, 'g': 6, 's': 7}


def F2q(c):
    c = Fraction(c)
    return fmpq(c.numerator, c.denominator)


def q2F(x):
    return Fraction(int(x.p), int(x.q))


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


def qf(x):
    try:
        return float(Fraction(int(x.p), int(x.q)))
    except OverflowError:
        return float('inf')


def alog10(a):
    """log10 of |midpoint| of an arb (-inf for 0)"""
    m, e = a.mid().man_exp()
    m = int(m)
    if m == 0:
        return float('-inf')
    return math.log10(abs(m)) + int(e) * math.log10(2)


class FastPoly:
    def __init__(self, q, absolute=False):
        """q: dict x-exponent (5) -> dict parameter-exponent (3) -> int"""
        self.terms = []
        self.maxe = [0] * 8
        for e, cp in q.items():
            byc = {}
            for (a, b, c), v in cp.items():
                byc.setdefault((b, c), {})[a] = abs(v) if absolute else v
                self.maxe[5] = max(self.maxe[5], a); self.maxe[6] = max(self.maxe[6], b); self.maxe[7] = max(self.maxe[7], c)
            lst = []
            for (b, c), d in byc.items():
                A = fmpz_poly([d.get(k, 0) for k in range(max(d) + 1)])
                lst.append((b, c, A, A.derivative()))
            self.terms.append((tuple(e), lst))
            for i in range(5):
                self.maxe[i] = max(self.maxe[i], e[i])

    def eval(self, v, deriv=True):
        """v: 8 arbs. Returns (value, [8 partials]) (arb)."""
        z = arb(0)
        h, g, s = v[5], v[6], v[7]
        gp = [arb(1)]
        for _ in range(self.maxe[6]):
            gp.append(gp[-1] * g)
        sp = [arb(1)]
        for _ in range(self.maxe[7]):
            sp.append(sp[-1] * s)
        xp = []
        for i in range(5):
            t = [arb(1)]
            for _ in range(self.maxe[i]):
                t.append(t[-1] * v[i])
            xp.append(t)
        val = z
        d = [z] * 8
        for e, lst in self.terms:
            ce = ch = cg = cs = z
            for b, c, A, dA in lst:
                gs = gp[b] * sp[c]
                Ah = A(h)
                ce += Ah * gs
                if deriv:
                    ch += dA(h) * gs
                    if b:
                        cg += Ah * (b * gp[b - 1] * sp[c])
                    if c:
                        cs += Ah * (c * gp[b] * sp[c - 1])
            pw = [xp[i][e[i]] for i in range(5)]
            mon = pw[0] * pw[1] * pw[2] * pw[3] * pw[4]
            val += ce * mon
            if deriv:
                d[5] += ch * mon; d[6] += cg * mon; d[7] += cs * mon
                for i in range(5):
                    if e[i]:
                        t = e[i] * xp[i][e[i] - 1]
                        for k in range(5):
                            if k != i:
                                t = t * pw[k]
                        d[i] += ce * t
        return val, d


class Core:
    def __init__(self, rows=INFO):
        self.raw = RF.load_core()
        self.rows = tuple(rows)
        self.FP = {j: FastPoly(self.raw[j]) for j in list(range(5)) + list(rows)}
        self.FA = {j: FastPoly(self.raw[j], absolute=True) for j in list(range(5)) + list(rows)}
        self._exact = None

    def exact(self, j):
        if self._exact is None:
            self._exact = {}
            self._ctx = fmpq_mpoly_ctx.get(NAMES, Ordering.degrevlex)
        if j not in self._exact:
            d = {}
            for e, cp in self.raw[j].items():
                for a, c in cp.items():
                    d[tuple(e) + tuple(a)] = fmpq(c)
            self._exact[j] = self._ctx.from_dict(d)
        return self._exact[j]

    def selftest(self, seed=3):
        import random
        rr = random.Random(seed)
        old = flint.ctx.prec
        flint.ctx.prec = 300
        v = [fmpq(rr.randint(-99, 99), rr.randint(1, 50)) for _ in range(8)]
        ok = True
        for j in self.FP:
            p = self.exact(j)
            val, d = self.FP[j].eval([arb(x) for x in v])
            ok &= val.contains(arb(p(*v))) and val.rad() < abs(val.mid()) * 1e-60 + 1e-200
            for i in range(8):
                ok &= d[i].contains(arb(p.derivative(i)(*v)))
            pa, _ = self.FA[j].eval([arb(abs(x)) for x in v], deriv=False)
            ex = sum((abs(c) * math.prod(abs(x) ** e for x, e in zip(v, m)) for m, c in zip(p.monoms(), p.coeffs())), fmpq(0))
            ok &= pa.contains(arb(ex))
        flint.ctx.prec = old
        return bool(ok)


class System:
    def __init__(self, core, rows, free, fixed):
        """rows: informative row indices; free: parameter letters (as many as rows); fixed: dict letter -> Fraction"""
        assert len(rows) == len(free)
        self.core, self.rows, self.free = core, tuple(rows), tuple(free)
        self.eqs = [0, 1, 2, 3, 4] + list(rows)
        self.unk = [0, 1, 2, 3, 4] + [PIDX[c] for c in free]
        self.fixed = {PIDX[c]: F2q(v) for c, v in fixed.items()}
        assert sorted(self.unk + list(self.fixed)) == list(range(8))
        self.n = len(self.unk)

    def full(self, w):
        v = [None] * 8
        for k, i in enumerate(self.unk):
            v[i] = w[k]
        for i, c in self.fixed.items():
            v[i] = c
        return v

    def FJ(self, w, deriv=True):
        """w: list of fmpq (exact dyadic point). Returns F (list of arb), J (n x n list of arb) as rigorous balls."""
        v = [arb(x) for x in self.full(w)]
        Fv, Jm = [], []
        for j in self.eqs:
            val, d = self.core.FP[j].eval(v, deriv=deriv)
            Fv.append(val)
            Jm.append([d[i] for i in self.unk])
        return Fv, Jm

    def scale(self, w):
        return [max(abs(x), fmpq(1, 10 ** 40)) for x in w]

    def solve_scaled(self, Jm, Fv, sc):
        n = self.n
        A = arb_mat([[Jm[r][c] * arb(sc[c]) for c in range(n)] for r in range(n)])
        b = arb_mat([[-f] for f in Fv])
        return A.solve(b, nonstop=True)

    @staticmethod
    def _norm(dz, n):
        try:
            v = max(abs(float(dz[c, 0].mid())) for c in range(n))
        except Exception:
            return float('nan')
        return v

    def newton(self, w, prec=300, tol=1e-60, maxit=60, verbose=False, stay=None):
        """damped Newton from w (list of fmpq). Returns (w, converged, its, last scaled correction)."""
        flint.ctx.prec = prec
        n = self.n
        w = [rnd(x, prec) for x in w]
        nd = float('inf')
        for it in range(maxit):
            Fv, Jm = self.FJ(w)
            sc = self.scale(w)
            dz = self.solve_scaled(Jm, Fv, sc)
            nd = self._norm(dz, n)
            if not (nd == nd) or nd == float('inf'):
                return w, False, it, nd
            lam, ok = 1.0, False
            while lam > 1e-7:
                lq = F2q(Fraction(lam))
                wn = [rnd(w[c] + lq * a2q(dz[c, 0]) * sc[c], prec) for c in range(n)]
                if stay is not None and not stay(self.full(wn)):
                    lam /= 2
                    continue
                if nd < 1e-8:
                    ok = True
                    break
                Fn, _ = self.FJ(wn, deriv=False)
                nb = self._norm(self.solve_scaled(Jm, Fn, sc), n)
                if nb == nb and nb <= (1 - lam / 2) * nd:
                    ok = True
                    break
                lam /= 2
            if verbose:
                print('   it %d: |dz| = %.3e, lambda = %.3g' % (it, nd, lam), flush=True)
            if not ok:
                return w, False, it, nd
            w = wn
            if nd < tol and lam == 1.0:
                return w, True, it + 1, nd
        return w, False, maxit, nd

    def krawczyk(self, m, rho_bits=600, prec=None, verbose=False):
        """m: list of fmpq (a polished dyadic point).  Box X = prod [m_i - r_i, m_i + r_i], r_i = 2^-rho_bits |m_i|
        (m_i != 0 is required).  Returns (ok, info)."""
        n = self.n
        old = flint.ctx.prec
        flint.ctx.prec = prec or (6 * rho_bits + 600)
        try:
            assert all(x != 0 for x in m)
            r = [abs(x) / (fmpz(2) ** rho_bits) for x in m]
            Fm, Jm = self.FJ(m)
            A = arb_mat([[Jm[i][j].mid() for j in range(n)] for i in range(n)])
            Yi = A.inv(nonstop=True)
            Y = [[arb(a2q(Yi[i, j])) for j in range(n)] for i in range(n)]      # exact dyadic matrix
            c = [sum((Y[i][k] * Fm[k] for k in range(n)), arb(0)) for i in range(n)]
            E0 = [[(arb(1) if i == j else arb(0)) - sum((Y[i][k] * Jm[k][j] for k in range(n)), arb(0)) for j in range(n)] for i in range(n)]
            fullm = self.full(m)
            fullr = self.full(r)
            y = [arb(abs(fullm[i])) + (arb(fullr[i]) if i in self.unk else arb(0)) for i in range(8)]
            sumt = sum((arb(self._maxdeg(t)) * arb(r[k]) / y[t] for k, t in enumerate(self.unk)), arb(0))
            dJ = []
            for kk, j in enumerate(self.eqs):
                pa, _ = self.core.FA[j].eval(y, deriv=False)
                dJ.append([arb(self.core.FA[j].maxe[t]) / y[t] * pa * sumt for t in self.unk])
            marg, ok = [], True
            for i in range(n):
                bound = abs(c[i])
                for j in range(n):
                    eb = abs(E0[i][j]) + sum((abs(Y[i][k]) * dJ[k][j] for k in range(n)), arb(0))
                    bound += eb * arb(r[j])
                ratio = bound / arb(r[i])
                marg.append(float(ratio.upper()))
                if not (ratio < 1):
                    ok = False
            if verbose:
                print('   Krawczyk margins (bound / radius, must be < 1): ' + ' '.join('%.2e' % x for x in marg), flush=True)
            return ok, dict(margins=marg, rho_bits=rho_bits)
        finally:
            flint.ctx.prec = old

    def _maxdeg(self, t):
        return max(self.core.FA[j].maxe[t] for j in self.eqs)


def load_boxes(path):
    return [[(lo + hi) / 2 for lo, hi in box] for box in RF.parse_boxes(open(path).read())]


if __name__ == '__main__':
    import time
    t0 = time.time()
    C = Core()
    print('core loaded %.1fs; selftest (FastPoly against exact fmpq_mpoly, values, 8 partials, absolute majorant): %s (%.1fs)'
          % (time.time() - t0, C.selftest(), time.time() - t0))
    S = System(C, (8, 5, 9), ('h', 'g', 's'), {})
    w = [fmpq(3, 7)] * 8
    flint.ctx.prec = 300
    t0 = time.time(); S.FJ(w); print('one F, J evaluation of the 8 x 8 system: %.2fs' % (time.time() - t0))
