# qslib reference engine, copied from swarm/M35/pline.py (lane M35, sha256 5e1d4cd29a998dda, copied 2026-11-18 by M39).
# Changes: LineSystem(verbose=False) by default; the __main__ demonstration removed.  Nothing else.
# Checked: tests/test_engines.py (the referee's Cartesian check swarm/M35/review_checks/cart8.py run against this copy).
"""M35: the quasisymmetric one-system WITH PRESSURE on a stellarator symmetry line: normal expansion engine.

System (S) (class (b), u.B = 1, B x u = grad psi; profiles P = dp/dpsi, l = D):

    curl B = -P(psi) u - l(psi) B,     F u = B + grad psi x B,     div B = 0,     B.grad psi = 0,      F = |B|^2.

Line l = x-axis, w = y + i z, sigma: (x, w) -> (x, -w).  beta := B_y + i B_z (even in w), bx := B_x (odd), psi (even).
With d = d/dw, db = d/dwbar (J = curl B):
    J_x = 2 Im(beta_w),  J_c = i (beta_x - 2 bx_wb),  (grad psi x B)_x = 2 Im(psi_w beta),
    (grad psi x B)_c = i (psi_x beta - 2 bx psi_wb),  div B = bx_x + 2 Re(beta_w),  B.grad psi = bx psi_x + 2 Re(beta psi_w).
Equations (polynomial forms):
    X  := i * [F J_x + P (bx + 2 Im(psi_w beta)) + l F bx]       = F (beta_w - cc) + P (i bx + psi_w beta - cc) + i l F bx
    C  := F J_c + P (beta + i (psi_x beta - 2 bx psi_wb)) + l F beta
    Dv := bx_x + beta_w + cc
    T  := bx psi_x + beta psi_w + cc
    Qn := (F u).grad F = (bx + 2 Im(psi_w beta)) F_x + conj(ucn) F_wb + ucn F_w,   ucn := beta + i (psi_x beta - 2 bx psi_wb)
(Qn = 0 is a differential consequence of the others: the divergence of the first equation.)

Gauge (rotations about l, scaling of B): c_1 := conj(beta) on l, lambda := c_1'/c_1 = k + i h.  The coefficient of
w^p wbar^q of a quantity of B-degree d and charge e carries the factor c_1^A cbar_1^B, A + B = d, A - B = p - q - e,
and all invariants are functions on l; we compute at a point with c_1 = 1 with the covariant derivative
d/dx + A lambda + B lambdabar = d/dx + d k + i (p - q - e) h.   (beta: d = 1, e = 1; bx: d = 1, e = 0; psi: d = e = 0;
P: d = 2; l: d = 0; F: d = 2.)

Coefficient ring ("base"): real polynomials over Q in the jets of the free line functions
    K = k - a P0 (total-pressure derivative, K = (p + F/2)'/F),  k1, k2, .. (= k', k'', ..),  h0, h1, ..,
    a0, a1, .. (a = -psi_0'),  q0, q1, .. (q = psi_{11}),  P0, P1, .. (P^(j)(psi_0)/b^2),  l0, l1, .. (l^(j)(psi_0)),
    Q = 1/(1 + a^2),  KI = 1/K,
with the derivation D: D k_j = k_(j+1), .., D P_j = -a P_(j+1) - 2 k P_j, D l_j = -a l_(j+1), D Q = -2 a a' Q^2,
D KI = -K' KI^2.  Complex elements are pairs (re, im).
"""
from flint import fmpq_mpoly_ctx, fmpq, Ordering
from fractions import Fraction
import time


def fq(x):
    if isinstance(x, fmpq):
        return x
    x = Fraction(x)
    return fmpq(x.numerator, x.denominator)


class JetBase:
    """differential polynomial ring of the line jets (exact over Q)"""

    def __init__(self, nk=6, na=6, nq=5, nprof=6, ntemp=3, extra=()):
        names = ['K0'] + ['k%d' % j for j in range(1, nk + 1)] + ['h%d' % j for j in range(nk + 1)]
        names += ['a%d' % j for j in range(na + 1)] + ['q%d' % j for j in range(nq + 1)]
        names += ['P%d' % j for j in range(nprof + 1)] + ['l%d' % j for j in range(nprof + 1)]
        names += ['Q', 'KI', 'psi0'] + ['t%d' % j for j in range(ntemp)] + list(extra)
        self.names = names
        self.nk, self.na, self.nq, self.nprof = nk, na, nq, nprof
        self.ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
        self.gens = self.ctx.gens()
        self.idx = {n: i for i, n in enumerate(names)}
        self.zero = self.ctx.from_dict({})
        self.one = self.ctx.from_dict({tuple([0] * len(names)): 1})
        v = self.var
        self.K0, self.a0, self.h0, self.Qv, self.KI = v('K0'), v('a0'), v('h0'), v('Q'), v('KI')
        self.k0 = self.K0 + self.a0 * v('P0')
        self.rel1 = self.a0 ** 2 * self.Qv + self.Qv - 1
        self.rel2 = self.K0 * self.KI - 1
        self.iQ, self.iKI, self.iK0, self.ia0 = self.idx['Q'], self.idx['KI'], self.idx['K0'], self.idx['a0']
        # derivation table
        self.Dv = {}
        for j in range(1, nk):
            self.Dv[self.idx['k%d' % j]] = v('k%d' % (j + 1))
        for j in range(nk):
            self.Dv[self.idx['h%d' % j]] = v('h%d' % (j + 1))
        for j in range(na):
            self.Dv[self.idx['a%d' % j]] = v('a%d' % (j + 1))
        for j in range(nq):
            self.Dv[self.idx['q%d' % j]] = v('q%d' % (j + 1))
        for j in range(nprof):
            self.Dv[self.idx['P%d' % j]] = -self.a0 * v('P%d' % (j + 1)) - 2 * self.k0 * v('P%d' % j)
            self.Dv[self.idx['l%d' % j]] = -self.a0 * v('l%d' % (j + 1))
        self.Dv[self.idx['psi0']] = -self.a0
        self.Dv[self.idx['Q']] = -2 * self.a0 * v('a1') * self.Qv ** 2
        # K0 = k0 - a0 P0:  K0' = k1 - a1 P0 - a0 D(P0)
        DK = v('k1') - v('a1') * v('P0') - self.a0 * self.Dv[self.idx['P0']]
        self.Dv[self.iK0] = DK
        self.Dv[self.iKI] = -DK * self.KI ** 2
        self.DK = DK

    def var(self, n):
        return self.gens[self.idx[n]]

    def const(self, x):
        return self.one * fq(x)

    def scal(self, x):
        return fq(x)

    def D(self, f):
        if f.is_zero():
            return f
        out = self.zero
        for i, dg in enumerate(f.degrees()):
            if dg > 0:
                if i not in self.Dv:
                    raise ValueError('jet order exhausted (or temp variable) for ' + self.names[i])
                out = out + f.derivative(i) * self.Dv[i]
        return self.red(out)

    def red(self, f):
        """normal form modulo Q (1 + a^2) = 1 and K KI = 1 (a Groebner basis: coprime leading terms)"""
        if f.is_zero():
            return f
        dg = f.degrees()
        if dg[self.iQ] > 0 and dg[self.ia0] > 1:
            f = divmod(f, self.rel1)[1]
        if dg[self.iKI] > 0 and dg[self.iK0] > 0:
            f = divmod(f, self.rel2)[1]
        return f

    def iszero(self, f):
        return self.red(f).is_zero()

    def nterms(self, f):
        return len(f)


class CP:
    """complex element re + i im over a base B"""
    __slots__ = ('B', 're', 'im')

    def __init__(self, B, re, im=None):
        self.B, self.re, self.im = B, re, (B.zero if im is None else im)

    def __add__(self, o):
        return CP(self.B, self.re + o.re, self.im + o.im)

    def __sub__(self, o):
        return CP(self.B, self.re - o.re, self.im - o.im)

    def __neg__(self):
        return CP(self.B, -self.re, -self.im)

    def __mul__(self, o):
        B = self.B
        if isinstance(o, CP):
            return CP(B, B.red(self.re * o.re - self.im * o.im), B.red(self.re * o.im + self.im * o.re))
        return CP(B, B.red(self.re * o), B.red(self.im * o))      # base element or number

    def sc(self, x):
        x = self.B.scal(x)
        return CP(self.B, self.re * x, self.im * x)

    def muli(self):
        return CP(self.B, -self.im, self.re)

    def conj(self):
        return CP(self.B, self.re, -self.im)

    def iszero(self):
        return self.B.iszero(self.re) and self.B.iszero(self.im)

    def D(self):
        return CP(self.B, self.B.D(self.re), self.B.D(self.im))

    def nt(self):
        return self.B.nterms(self.re) + self.B.nterms(self.im)


class Ser:
    """series sum c[(p,q)] w^p wbar^q with gauge labels (d, e)"""
    __slots__ = ('B', 'c', 'd', 'e')

    def __init__(self, B, c, d, e):
        self.B, self.c, self.d, self.e = B, c, d, e

    def clean(self):
        self.c = {k: v for k, v in self.c.items() if not (v.re.is_zero() and v.im.is_zero())}
        return self

    def trunc(self, N):
        return Ser(self.B, {k: v for k, v in self.c.items() if k[0] + k[1] <= N}, self.d, self.e)

    def __add__(self, o):
        assert self.d == o.d and self.e == o.e, (self.d, self.e, o.d, o.e)
        c = dict(self.c)
        for k, v in o.c.items():
            c[k] = c[k] + v if k in c else v
        return Ser(self.B, c, self.d, self.e).clean()

    def __neg__(self):
        return Ser(self.B, {k: -v for k, v in self.c.items()}, self.d, self.e)

    def __sub__(self, o):
        return self + (-o)

    def sc(self, x):
        return Ser(self.B, {k: v.sc(x) for k, v in self.c.items()}, self.d, self.e)

    def muli(self):
        return Ser(self.B, {k: v.muli() for k, v in self.c.items()}, self.d, self.e)

    def mul(self, o, N, only=None):
        """product truncated at normal degree N; only: compute just the components of that total degree"""
        c = {}
        for (p1, q1), v1 in self.c.items():
            for (p2, q2), v2 in o.c.items():
                n = p1 + q1 + p2 + q2
                if n <= N and (only is None or n == only):
                    k = (p1 + p2, q1 + q2)
                    t = v1 * v2
                    c[k] = c[k] + t if k in c else t
        return Ser(self.B, c, self.d + o.d, self.e + o.e).clean()

    def dx(self):
        B = self.B
        c = {}
        for (p, q), v in self.c.items():
            g = CP(B, B.k0 * self.d, B.h0 * (p - q - self.e))
            c[(p, q)] = v.D() + v * g
        return Ser(B, c, self.d, self.e).clean()

    def dw(self):
        return Ser(self.B, {(p - 1, q): v.sc(p) for (p, q), v in self.c.items() if p >= 1}, self.d, self.e - 1)

    def dwb(self):
        return Ser(self.B, {(p, q - 1): v.sc(q) for (p, q), v in self.c.items() if q >= 1}, self.d, self.e + 1)

    def conj(self):
        return Ser(self.B, {(q, p): v.conj() for (p, q), v in self.c.items()}, self.d, -self.e)

    def get(self, p, q):
        return self.c.get((p, q), CP(self.B, self.B.zero))

    def deg(self, n):
        return Ser(self.B, {k: v for k, v in self.c.items() if k[0] + k[1] == n}, self.d, self.e)


class LineSystem:
    """normal expansion of (S) about the symmetry line; solve(n) for n = 1, 2, ..; conditions in self.cond"""

    def __init__(self, B, verbose=False, verify=True, vacuum=False, free_q=None):
        self.B = B
        self.verbose, self.verify, self.vacuum = verbose, verify, vacuum
        one = CP(B, B.one)
        self.beta = Ser(B, {(0, 0): one}, 1, 1)
        self.bx = Ser(B, {}, 1, 0)
        self.psi = Ser(B, {(0, 0): CP(B, B.psi0)}, 0, 0)
        self.level = 0
        self.cond = {}        # name -> base element (real) that must vanish
        self.qn = {}          # n -> base element q_n = psi_{n/2,n/2}
        self.info = {}
        self.free_q = free_q or {}   # n -> base element: treat q_n as given (do not solve for it)
        self.t0 = time.time()

    def log(self, *a):
        if self.verbose:
            print('[%7.1fs]' % (time.time() - self.t0), *a, flush=True)

    # ---- composite series ---------------------------------------------------------------------------------
    def Fser(self, N):
        return self.bx.mul(self.bx, N) + self.beta.mul(self.beta.conj(), N)

    def prof(self, name, N, d):
        """f(psi) = sum_k f_k delta^k / k!, delta = psi - psi_0 (starts at normal degree 2)"""
        B = self.B
        out = Ser(B, {(0, 0): CP(B, getattr(B, name)(0))}, d, 0)
        if self.vacuum:
            return Ser(B, {}, d, 0)
        delta = Ser(B, {k: v for k, v in self.psi.c.items() if k != (0, 0)}, 0, 0).trunc(N)
        pw = None
        fact = 1
        for k in range(1, N // 2 + 1):
            pw = delta if pw is None else pw.mul(delta, N)
            fact *= k
            fk = Ser(B, {(0, 0): CP(B, getattr(B, name)(k))}, d, 0)
            out = out + fk.mul(pw, N).sc(Fraction(1, fact))
        return out

    def eqs(self, N, which):
        """residual series truncated at normal degree N; which: subset of 'T','D','X','C','Q'"""
        beta, bx, psi = self.beta, self.bx, self.psi
        out = {}
        if 'T' in which:
            t = beta.mul(psi.dw(), N)
            out['T'] = bx.mul(psi.trunc(N - 1).dx(), N) + t + t.conj()
        if 'D' in which:
            bw = beta.dw().trunc(N)
            out['D'] = bx.trunc(N).dx() + bw + bw.conj()
        need_F = any(x in which for x in 'XCQ')
        if need_F:
            F = self.Fser(N + 1)
            Pe = self.prof('Pk', N, 2)
            Le = self.prof('lk', N, 0)
            pb = psi.dw().mul(beta, N)
        if 'X' in which:
            bw = beta.dw().trunc(N)
            ibx = bx.muli()
            out['X'] = F.mul(bw - bw.conj(), N) + Pe.mul(ibx + pb - pb.conj(), N) + Le.mul(F.mul(ibx, N), N)
        if 'C' in which or 'Q' in which:
            ucn = beta.trunc(N) + (psi.trunc(N).dx().mul(beta, N) - bx.mul(psi.dwb(), N).sc(2)).muli()
        if 'C' in which:
            Jc = (beta.trunc(N).dx() - bx.dwb().trunc(N).sc(2)).muli()
            out['C'] = F.mul(Jc, N) + Pe.mul(ucn, N) + Le.mul(F.mul(beta, N), N)
        if 'Q' in which:
            uxn = bx.trunc(N) + (pb - pb.conj()).muli().sc(-1)
            out['Q'] = uxn.mul(F.trunc(N - 1).dx(), N) + ucn.conj().mul(F.dwb(), N) + ucn.mul(F.dw(), N)
            self._last = dict(F=F, uxn=uxn, ucn=ucn)
        return out

    # ---- level steps ----------------------------------------------------------------------------------------
    def solve(self, n):
        assert n == self.level + 1
        if n % 2 == 1:
            self.solve_odd(n)
        else:
            self.solve_even(n)
        self.level = n

    def solve_odd(self, n):
        B = self.B
        R = self.eqs(n - 1, 'C')['C'].deg(n - 1)
        # top part: -2 i (q+1) b_{p,q+1}  =>  b_{p,q+1} = -i R_{pq} / (2 (q+1))
        new = {}
        for q in range(n):
            p = n - 1 - q
            val = R.get(p, q).muli().sc(Fraction(-1, 2 * (q + 1)))
            if p < q + 1:
                new[(p, q + 1)] = val
                new[(q + 1, p)] = val.conj()
        for kk, v in new.items():
            self.bx.c[kk] = v
        self.bx.clean()
        # the remaining components of (C)_{n-1} (equivalent to (Q)_{n-2}): must vanish on shell
        R2 = self.eqs(n - 1, 'C')['C'].deg(n - 1)
        bad = [(kk, v.nt()) for kk, v in R2.c.items() if not v.iszero()]
        self.info[('Crest', n)] = R2
        self.log('level', n, 'bx solved; sizes', {kk: v.nt() for kk, v in new.items() if kk[0] < kk[1]},
                 '; non-zero (C) components (must be in the ideal of lower conditions):', bad)

    def solve_even(self, n):
        if getattr(self.B, 'no_temp', False):
            return self.solve_even_generic(n)
        B = self.B
        m = n // 2
        zero = CP(B, B.zero)
        # --- psi_n from (T)_{n-1}, with q_n = psi_{m,m}
        if n in self.free_q:
            qn = CP(B, self.free_q[n])
            tvar = None
        elif n == 2:
            qn = CP(B, B.var('q0'))
            tvar = None
        else:
            tvar = B.var('t0')
            qn = CP(B, tvar)
        R = self.eqs(n - 1, 'T')['T'].deg(n - 1)
        new = {(m, m): qn}
        for p in range(m, n):
            q = n - 1 - p
            # (p+1) psi_{p+1,q} + (q+1) psi_{p,q+1} = -R_{pq}
            val = (-(R.get(p, q)) - new[(p, q + 1)].sc(q + 1)).sc(Fraction(1, p + 1))
            new[(p + 1, q)] = val
            new[(q, p + 1)] = val.conj()
        for kk, v in new.items():
            self.psi.c[kk] = v
        self.psi.clean()
        # --- beta_n from (D), (X) at degree n-1:  (p+1) beta_{p+1,q} = -(R^d_pq + R^x_pq)/2
        E = self.eqs(n - 1, 'DX')
        Rd, Rx = E['D'].deg(n - 1), E['X'].deg(n - 1)
        for p in range(n):
            q = n - 1 - p
            self.beta.c[(p + 1, q)] = (Rd.get(p, q) + Rx.get(p, q)).sc(Fraction(-1, 2 * (p + 1)))
        self.beta.clean()
        # --- (Q)_{n-1}: beta_{0,n} from the w^(n-1) coefficient (pivot n kappa, kappa = 1 - i a)
        Rq = self.eqs(n - 1, 'Q')['Q'].deg(n - 1)
        kap = CP(B, B.one, -B.a0)
        b0n = (Rq.get(n - 1, 0).conj() * kap * B.Qv).sc(Fraction(-1, n))
        self.beta.c[(0, n)] = b0n
        self.beta.clean()
        if n >= 4:
            if tvar is not None:
                # q_n from the imaginary part of the w^(m) wbar^(m-1) coefficient (pivot ~ K)
                c = Rq.get(m, m - 1)
                it = B.idx['t0']
                al_re, al_im = c.re.derivative(it), c.im.derivative(it)
                self.info[('alpha', n)] = (al_re, al_im)
                self.log('level', n, 'coefficient of q_n in Q_(%d,%d): re =' % (m, m - 1), al_re, ' im =', al_im)
                # expect al_re = 0 and al_im = const * K0
                rest_im = c.im - al_im * tvar
                assert B.iszero(al_re), 'real part of the q_n coefficient is not zero'
                cst = al_im.derivative(B.iK0)
                assert (al_im - cst * B.K0).is_zero() and cst.total_degree() == 0, al_im
                cst = cst.coeffs()[0]
                qval = B.red(-rest_im * B.KI * (1 / cst))
                self.qn[n] = qval
                self.subs_t(tvar, qval)
                Rq = Ser(B, {kk: self.sub1(v, tvar, qval) for kk, v in Rq.c.items()}, Rq.d, Rq.e)
            # conditions: all remaining components of (Q)_{n-1}
            for p in range(m, n - 1):
                q = n - 1 - p
                c = Rq.get(p, q)
                if p == m:
                    self.cond['E%d_re%d%d' % (n, p, q)] = c.re
                    if tvar is None:
                        self.cond['E%d_im%d%d' % (n, p, q)] = c.im
                else:
                    self.cond['E%d_re%d%d' % (n, p, q)] = c.re
                    self.cond['E%d_im%d%d' % (n, p, q)] = c.im
        if self.verify:
            E = self.eqs(n - 1, 'TDXQ')
            for nm in 'TDX':
                bad = [kk for kk, v in E[nm].deg(n - 1).c.items() if not v.iszero()]
                assert not bad, (nm, n, bad)
            Rq2 = E['Q'].deg(n - 1)
            assert Rq2.get(n - 1, 0).iszero()
            if n >= 4 and tvar is not None:
                assert B.iszero(Rq2.get(m, m - 1).im)
            if n == 2:
                assert not Rq2.c, 'level 2: (Q)_1 must be solved completely'
        self.log('level', n, 'solved; beta sizes', {kk: v.nt() for kk, v in self.beta.c.items() if kk[0] + kk[1] == n},
                 'psi sizes', {kk: v.nt() for kk, v in self.psi.c.items() if kk[0] + kk[1] == n and kk[0] >= kk[1]},
                 'conditions', {kk: B.nterms(v) for kk, v in self.cond.items() if kk.startswith('E%d' % n)})

    def _run_even(self, n, qn):
        """levels n: psi_n, beta_n (except beta_0n) with psi_(m,m) = qn; returns (psi_n, beta_n, Rq at degree n-1)"""
        m = n // 2
        for S in (self.psi, self.beta):
            for kk in [k for k in S.c if k[0] + k[1] == n]:
                del S.c[kk]
        R = self.eqs(n - 1, 'T')['T'].deg(n - 1)
        new = {(m, m): qn}
        for p in range(m, n):
            q = n - 1 - p
            val = (-(R.get(p, q)) - new[(p, q + 1)].sc(q + 1)).sc(Fraction(1, p + 1))
            new[(p + 1, q)] = val
            new[(q, p + 1)] = val.conj()
        for kk, v in new.items():
            self.psi.c[kk] = v
        E = self.eqs(n - 1, 'DX')
        Rd, Rx = E['D'].deg(n - 1), E['X'].deg(n - 1)
        bn = {}
        for p in range(n):
            q = n - 1 - p
            bn[(p + 1, q)] = (Rd.get(p, q) + Rx.get(p, q)).sc(Fraction(-1, 2 * (p + 1)))
        for kk, v in bn.items():
            self.beta.c[kk] = v
        Rq = self.eqs(n - 1, 'Q')['Q'].deg(n - 1)
        return new, bn, Rq

    def solve_even_generic(self, n):
        """same as solve_even, for bases without polynomial temp variables: the dependence on q_n is affine, so two
        runs (q_n = 0 and q_n = 1) give it"""
        B = self.B
        m = n // 2
        if n == 2 or n in self.free_q:
            qn = CP(B, self.free_q[n] if n in self.free_q else B.var('q0'))
            psin, bn, Rq = self._run_even(n, qn)
            comp = lambda p, q: Rq.get(p, q)
            solved_q = False
        else:
            p0_, b0_, R0 = self._run_even(n, CP(B, B.zero))
            p1_, b1_, R1 = self._run_even(n, CP(B, B.one))
            al = R1.get(m, m - 1) - R0.get(m, m - 1)
            assert B.iszero(al.re), 'coefficient of q_n not imaginary'
            cst = B.ratio(al.im, B.K0)             # al.im = cst * K
            qv = (R0.get(m, m - 1).im * B.KI) * B.scal(Fraction(-1) / cst)
            self.qn[n] = qv
            qc = CP(B, qv)
            mix = lambda x0, x1: x0 + (x1 - x0) * qv
            for kk in p0_:
                self.psi.c[kk] = mix(p0_[kk], p1_[kk])
            for kk in b0_:
                self.beta.c[kk] = mix(b0_[kk], b1_[kk])
            comp = lambda p, q: mix(R0.get(p, q), R1.get(p, q))
            solved_q = True
        kap = CP(B, B.one, -B.a0)
        self.beta.c[(0, n)] = (comp(n - 1, 0).conj() * kap * B.Qv).sc(Fraction(-1, n))
        self.psi.clean(); self.beta.clean()
        if n >= 4:
            for p in range(m, n - 1):
                q = n - 1 - p
                c = comp(p, q)
                self.cond['E%d_re%d%d' % (n, p, q)] = c.re
                if p > m or not solved_q:
                    self.cond['E%d_im%d%d' % (n, p, q)] = c.im
        self.log('level', n, 'solved (generic)')

    def sub1(self, v, tvar, val):
        """substitute the temp variable (occurring at most linearly) by val in a CP"""
        B = self.B
        it = B.idx['t0']
        out = []
        for f in (v.re, v.im):
            if f.is_zero() or f.degrees()[it] == 0:
                out.append(f)
            else:
                f1 = f.derivative(it)
                assert f1.degrees()[it] == 0, 'temp variable occurs non-linearly'
                out.append(B.red(f - f1 * tvar + f1 * val))
        return CP(B, out[0], out[1])

    def subs_t(self, tvar, val):
        for S in (self.beta, self.psi, self.bx):
            for kk in list(S.c):
                S.c[kk] = self.sub1(S.c[kk], tvar, val)
            S.clean()

    # ---- derived line quantities ------------------------------------------------------------------------------
    def useries(self, N):
        """the witness u = (B + grad psi x B)/F to normal degree N: (u_x series (d=-1,e=0), u_c series (d=-1,e=1))"""
        B = self.B
        E = self.eqs(N, 'Q')
        F, uxn, ucn = self._last['F'].trunc(N), self._last['uxn'], self._last['ucn']
        # 1/F = sum (-1)^j (F - 1)^j
        Fm = Ser(B, {k: v for k, v in F.c.items() if k != (0, 0)}, 0, 0)
        assert F.get(0, 0).re == B.one and F.get(0, 0).im.is_zero()
        inv = Ser(B, {(0, 0): CP(B, B.one)}, 0, 0)
        pw = None
        for j in range(1, N // 2 + 1):
            pw = Fm if pw is None else pw.mul(Fm, N)
            inv = inv + pw.sc((-1) ** j)
        inv.d = -2
        return uxn.mul(inv, N), ucn.mul(inv, N), F


def make_base(nk=6, na=6, nq=5, nprof=6, **kw):
    B = JetBase(nk, na, nq, nprof, **kw)
    B.Pk = lambda j: B.var('P%d' % j)
    B.lk = lambda j: B.var('l%d' % j)
    B.psi0 = B.var('psi0')
    return B

