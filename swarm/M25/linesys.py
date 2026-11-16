"""M25: the stellarator-symmetric vacuum quasisymmetry system on the symmetry line, chi-only form.

Setting.  l = x-axis, w = y + i z, chi odd under (x,w) -> (x,-w), harmonic:
    chi = Re sum_{m odd} sum_{j>=0} a_{m,j} |w|^{2j} c_m^{(2j)}(x) w^m,   a_{m,j} = (-1)^j m!/(4^j j! (j+m)!).
c_1 = B_y - i B_z on l.  Gauge (rotation about l, scaling of chi): c_m = gamma_m c_1^{(m+1)/2} cbar_1^{(1-m)/2},
lambda = c_1'/c_1.  All line quantities are polynomials in the jets of lambda, gamma_3, gamma_5, ... and conjugates
(times a monomial in c_1, cbar_1 which is 1 at the base point).

Scalars: F = |grad chi|^2, G = B.grad F, H = B.grad G.  With d = d/dw, db = d/dwbar:
    J  = 2 (F_w G_wb - F_wb G_w)          (= i (grad F x grad G)_x)
    V  = 2 (F_x G_wb - G_x F_wb)          (= -i (grad F x grad G)_c,  c = y + i z component)
    Lam(f) = f_x J - f_w V + f_wb Vbar    (= i grad f . (grad F x grad G))
    Om = Lam(chi) = i W,   Th = Lam(H) = i T,   Dn = -Lam(Om) = D = grad W . (grad F x grad G).
Witness: u_x = J/Om, u_c = -V/Om.

A series is a dict {(p,q): poly} in w^p wbar^q with attributes (d, e, N): the coefficient of w^p wbar^q carries the
gauge factor c_1^P cbar_1^Q with P - Q = p - q - e, P + Q = d; N = stage: the coefficient at normal degree n is known
as a function of x to order N - n (pointwise jet truncation: dx and dw, dwb lower N by one).
"""
from flint import fmpq_mpoly_ctx, fmpq, Ordering
from math import factorial
from fractions import Fraction


class Ring:
    def __init__(self, nlam, ngam, kill=False):
        """nlam: max derivative order of lambda; ngam: dict m -> max derivative order of gamma_m (m = 3, 5, ...).
        kill=True: jets beyond the allocated orders are treated as zero (legitimate when the final polynomials are
        known not to involve them: killing commutes with the ring operations and eps D = eps D eps)."""
        names = []
        self.kill = kill
        self.nlam = nlam
        self.ngam = dict(ngam)
        names += ['L%d' % j for j in range(nlam + 1)] + ['M%d' % j for j in range(nlam + 1)]
        for m in sorted(ngam):
            names += ['G%d_%d' % (m, j) for j in range(ngam[m] + 1)]
            names += ['K%d_%d' % (m, j) for j in range(ngam[m] + 1)]
        self.names = names
        self.ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
        self.gens = self.ctx.gens()
        self.idx = {n: i for i, n in enumerate(names)}
        self.one = self.ctx.from_dict({tuple([0] * len(names)): 1})
        self.zero = self.ctx.from_dict({})
        # next-jet table and conjugation table
        self.next = {}
        self.conj_images = list(self.gens)
        self.weight = [0] * len(names)
        for j in range(nlam + 1):
            self.weight[self.idx['L%d' % j]] = j + 1
            self.weight[self.idx['M%d' % j]] = j + 1
            if j < nlam:
                self.next[self.idx['L%d' % j]] = self.idx['L%d' % (j + 1)]
                self.next[self.idx['M%d' % j]] = self.idx['M%d' % (j + 1)]
            self.conj_images[self.idx['L%d' % j]] = self.gens[self.idx['M%d' % j]]
            self.conj_images[self.idx['M%d' % j]] = self.gens[self.idx['L%d' % j]]
        for m in ngam:
            for j in range(ngam[m] + 1):
                a, b = self.idx['G%d_%d' % (m, j)], self.idx['K%d_%d' % (m, j)]
                self.weight[a] = self.weight[b] = m - 1 + j
                if j < ngam[m]:
                    self.next[a] = self.idx['G%d_%d' % (m, j + 1)]
                    self.next[b] = self.idx['K%d_%d' % (m, j + 1)]
                self.conj_images[a] = self.gens[b]
                self.conj_images[b] = self.gens[a]
        self.L0 = self.gens[self.idx['L0']]
        self.M0 = self.gens[self.idx['M0']]

    def var(self, name):
        return self.gens[self.idx[name]]

    def D(self, f):
        """total x-derivative of a polynomial in the jets (plain, without gauge term)"""
        out = self.zero
        if f.is_zero():
            return out
        used = [i for i, dg in enumerate(f.degrees()) if dg > 0]
        for i in used:
            if i not in self.next:
                if self.kill:
                    continue
                raise ValueError('jet order exhausted for ' + self.names[i])
            out = out + f.derivative(i) * self.gens[self.next[i]]
        return out

    def conj(self, f):
        if f.is_zero():
            return f
        return f.compose(*self.conj_images)

    def wdeg(self, f):
        """set of weighted degrees of the terms of f"""
        ws = set()
        for mon in f.monoms():
            ws.add(sum(e * w for e, w in zip(mon, self.weight)))
        return ws


class Series:
    __slots__ = ('R', 'c', 'd', 'e', 'N')

    def __init__(self, R, c, d, e, N):
        self.R, self.c, self.d, self.e, self.N = R, c, d, e, N

    def clean(self):
        self.c = {k: v for k, v in self.c.items() if not v.is_zero() and k[0] + k[1] <= self.N}
        return self

    def __add__(self, o):
        assert self.d == o.d and self.e == o.e, (self.d, self.e, o.d, o.e)
        c = dict(self.c)
        for k, v in o.c.items():
            c[k] = c[k] + v if k in c else v
        return Series(self.R, c, self.d, self.e, min(self.N, o.N)).clean()

    def __neg__(self):
        return Series(self.R, {k: -v for k, v in self.c.items()}, self.d, self.e, self.N)

    def __sub__(self, o):
        return self + (-o)

    def scale(self, s):
        return Series(self.R, {k: v * s for k, v in self.c.items()}, self.d, self.e, self.N)

    def __mul__(self, o):
        N = min(self.N, o.N)
        c = {}
        for (p1, q1), v1 in self.c.items():
            for (p2, q2), v2 in o.c.items():
                if p1 + q1 + p2 + q2 <= N:
                    k = (p1 + p2, q1 + q2)
                    t = v1 * v2
                    c[k] = c[k] + t if k in c else t
        return Series(self.R, c, self.d + o.d, self.e + o.e, N).clean()

    def dx(self):
        R = self.R
        c = {}
        for (p, q), v in self.c.items():
            if p + q > self.N - 1:
                continue            # stage truncation: the top normal degree has no x-budget left
            P2 = self.d + p - q - self.e
            Q2 = self.d - p + q + self.e
            assert P2 % 2 == 0 and Q2 % 2 == 0, (self.d, self.e, p, q)
            c[(p, q)] = R.D(v) + (R.L0 * (P2 // 2) + R.M0 * (Q2 // 2)) * v
        return Series(R, c, self.d, self.e, self.N - 1).clean()

    def dw(self):
        c = {(p - 1, q): v * p for (p, q), v in self.c.items() if p >= 1}
        return Series(self.R, c, self.d, self.e - 1, self.N - 1).clean()

    def dwb(self):
        c = {(p, q - 1): v * q for (p, q), v in self.c.items() if q >= 1}
        return Series(self.R, c, self.d, self.e + 1, self.N - 1).clean()

    def conj(self):
        return Series(self.R, {(q, p): self.R.conj(v) for (p, q), v in self.c.items()}, self.d, -self.e, self.N)

    def get(self, p, q):
        return self.c.get((p, q), self.R.zero)


def a_coef(m, j):
    return Fraction((-1) ** j * factorial(m), 4 ** j * factorial(j) * factorial(j + m))


def make_ring(Nchi, extra=0, kill=False):
    """ring with the jets needed for chi up to normal degree Nchi (weight <= Nchi + extra)"""
    Wt = Nchi + extra
    ngam = {m: Wt - m for m in range(3, Nchi + 1, 2)}
    return Ring(Wt - 2, ngam, kill=kill)


def chi_series(R, Nchi, Nser=None):
    """chi up to normal degree Nchi; coefficient (m+j, j) = a_{m,j} C_m^{(2j)} / 2, C_m^{(i)} = (D + p_m L + q_m M)^i gamma_m.
    Nser: stage attribute of the series (default Nchi; larger only with a killing ring)."""
    c = {}
    Ns = Nchi if Nser is None else Nser
    for m in range(1, Nchi + 1, 2):      # gamma_m with m > Nchi is killed
        pm, qm = (m + 1) // 2, (1 - m) // 2
        C = R.one if m == 1 else R.var('G%d_0' % m)
        i = 0
        for j in range(0, (Ns - m) // 2 + 1):
            while i < 2 * j:
                C = R.D(C) + (R.L0 * pm + R.M0 * qm) * C
                i += 1
            a = a_coef(m, j)
            val = C * fmpq(a.numerator, 2 * a.denominator)
            c[(m + j, j)] = val
            c[(j, m + j)] = R.conj(val)
    return Series(R, c, 1, 0, Nchi if Nser is None else Nser).clean()


def build(Nchi, extra=0, verbose=False, R=None, Nser=None):
    """returns dict with the series chi, F, G, H, J, V, Vb, Om, Th, Dn (Th = i T valid to normal degree Nchi-4).
    With Nser > Nchi: jets of stage > Nchi are killed (ring with kill=True) and the series are carried to stage Nser;
    exact for every output polynomial that does not involve jets of stage > Nchi."""
    import time
    t0 = time.time()
    if R is None:
        R = make_ring(Nchi, extra, kill=(Nser is not None and Nser > Nchi))
    chi = chi_series(R, Nchi, Nser)
    cx, cw, cwb = chi.dx(), chi.dw(), chi.dwb()
    F = cx * cx + (cw * cwb).scale(4)
    Fx, Fw, Fwb = F.dx(), F.dw(), F.dwb()
    G = cx * Fx + (cwb * Fw).scale(2) + (cw * Fwb).scale(2)
    Gx, Gw, Gwb = G.dx(), G.dw(), G.dwb()
    H = cx * Gx + (cwb * Gw).scale(2) + (cw * Gwb).scale(2)
    if verbose:
        print('F,G,H done', time.time() - t0, flush=True)
    J = (Fw * Gwb - Fwb * Gw).scale(2)
    V = (Fx * Gwb - Gx * Fwb).scale(2)
    Vb = (Fx * Gw - Gx * Fw).scale(2)

    def Lam(f):
        return f.dx() * J - f.dw() * V + f.dwb() * Vb
    Om = Lam(chi)
    if verbose:
        print('Om done', time.time() - t0, flush=True)
    Th = Lam(H)
    if verbose:
        print('Th done', time.time() - t0, flush=True)
    Dn = -Lam(Om)
    if verbose:
        print('Dn done', time.time() - t0, flush=True)
    return dict(R=R, chi=chi, F=F, G=G, H=H, J=J, V=V, Vb=Vb, Om=Om, Th=Th, Dn=Dn)


def lap(S):
    """3D Laplacian of a scalar series: d_x^2 + 4 d_w d_wb (stage drops by 2)."""
    return S.dx().dx() + S.dw().dwb().scale(4)


def chi_weight(R):
    """chi-jet weight ('stage') of each variable: lambda^(j) <-> c_1^(j+1): j+2; gamma_m^(j): m+j."""
    cw = []
    for n in R.names:
        if n[0] in 'LM':
            cw.append(int(n[1:]) + 2)
        else:
            m, j = n[1:].split('_')
            cw.append(int(m) + int(j))
    return cw


def top_stage(R, f, cw=None):
    """largest chi-jet weight of a variable occurring in f, and the variables of that weight"""
    if cw is None:
        cw = chi_weight(R)
    if f.is_zero():
        return 0, []
    dg = f.degrees()
    used = [i for i, d in enumerate(dg) if d > 0]
    if not used:
        return 0, []
    top = max(cw[i] for i in used)
    return top, [(R.names[i], dg[i]) for i in used if cw[i] == top]
