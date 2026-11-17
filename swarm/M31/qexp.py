"""M31: characteristic-0 exporter for the pointwise line system at an axis-type point (statement (AX)).

Independent of M25's pointwise engine (pjet.py / pjet2.py, mod p, complex (w, wbar) series): here everything is REAL and
exact over Q.  Cartesian Taylor series in (x, y, z) with coefficients in Q[adapted variables]; no sqrt(-1) is needed.

Setting (swarm/M25/linesys.py, swarm/M27/theorem.md Sec. 1).  l = x-axis, w = y + i z, chi odd under (y, z) -> -(y, z):
    chi = Re sum_{m odd} sum_{j>=0} a_{m,j} |w|^(2j) c_m^(2j)(x) w^m,      a_{m,j} = (-1)^j m! / (4^j j! (j+m)!)
Adapted Taylor data at the axis-type point x0 = 0 (k(0) = 1, a(0) = 0):
    a(X) = a1 X + a2 X^2 + ...,   m(X) = 1 + p X + (nr2 + i ni2) X^2 + ...,   s(X) = s0 + s1 X + ...
    a1 = g0/2 - 2 h0 + 2 s0,      p = -1 + i (h0 - g0/2 - 2 s0)
    c_1 = (1 - i a)/m,   lambda = c_1'/c_1 = k + i h,
    (1 + a^2) g = 2 (k a)' + 4 k h - 4 (k^2 + h^2) a - 4 k s                    (E0)
    24 gamma_3 = (-5 k^2 - 3 h^2 + 3 k' - 2 g a) + i (2 g - 6 k h + h'),   c_3 = gamma_3 c_1^2 / conj(c_1)
    c_m (m >= 5): unknown complex Taylor coefficients cr<m>_<j> + i ci<m>_<j>  (eliminated, pivots = rational * g0)
Equations (chi-only form, M25 Lemma 1):  F = |grad chi|^2, G = B.grad F, H = B.grad G,
    T = det(grad F, grad G, grad H) = 0,   W = det(grad F, grad G, B),   D = grad W . (grad F x grad G) = 0.
Stage w (5 <= w <= L): chi to total degree w, T and D to total degree w - 4; the coefficients of total degree w - 4 are
linear in the jets of stage w.  The top jets of c_m (m >= 5) are solved (inverse 1/g0 only, carried as the formal
variable zg with g0 * zg = 1 applied termwise; on a line g0 = c h0 the unit is h0); the remaining equations are the CONDITIONS of stage w: polynomials over Q
in (h0, g0, s0, a_n, s_j, nr_n, ni_n) after multiplication by a power of g0.

Usage:  qexp.py --L 9 [--h0 sym|p/q] [--g0 sym|p/q] [--s0 0|sym|p/q] [--n2zero 1] --tag NAME
Writes runs/<tag>_L<L>.json: {"names": [...], "conds": [[stage, label, {"e1,e2,...": "num/den", ...}], ...]}.
"""
import sys, os, time, json, argparse
from math import factorial, comb
from fractions import Fraction
from flint import fmpq_mpoly_ctx, fmpq, fmpz, Ordering

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, 'runs')


def Qf(x):
    fr = Fraction(x)
    return fmpq(fr.numerator, fr.denominator)


class QEng:
    def __init__(self, L, h0='sym', g0='sym', s0='0', n2zero=False, verbose=True):
        self.L = L
        T = L - 1                      # a_n, n_n needed for n <= L - 1;  s_j for j <= L - 3
        names = ['h0', 'g0', 's0']
        names += ['a%dv' % i for i in range(2, T + 1)]
        names += ['s%dv' % i for i in range(1, L - 2)]
        names += ['nr%d' % i for i in range(2, T + 1)] + ['ni%d' % i for i in range(2, T + 1)]
        self.cjets = []
        for m in range(5, L + 1, 2):
            for j in range(L - m + 1):
                self.cjets += ['cr%d_%d' % (m, j), 'ci%d_%d' % (m, j)]
        names += self.cjets + ['zg']
        self.names = names
        self.ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
        self.gen = dict(zip(names, self.ctx.gens()))
        self.ix = {n: i for i, n in enumerate(names)}
        self.nv = len(names)
        self.zero = self.ctx.from_dict({})
        self.one = self.c(1)
        self.verbose = verbose
        g = self.gen
        self.sym = []
        def par(nm, v):
            if v == 'sym':
                self.sym.append(nm)
                return g[nm]
            return self.c(Fraction(v))
        self.h0 = par('h0', h0)
        if g0.startswith('*'):         # g0 = c * h0 on a line through the origin; h0 must be symbolic
            assert h0 == 'sym'
            self.g0 = self.h0 * Qf(Fraction(g0[1:]))
            self.uvar = 'h0'           # the unit: pivots are rational * h0^e
        else:
            self.g0 = par('g0', g0)
            self.uvar = 'g0'
        self.s0 = par('s0', s0)
        self.g0_sym = (g0 == 'sym') or g0.startswith('*')
        self.n2zero = n2zero
        self.T = T
        half = Qf(Fraction(1, 2))
        self.a1 = self.g0 * half - self.h0 * 2 + self.s0 * 2
        self.pim = self.h0 - self.g0 * half - self.s0 * 2
        self.val = {}                  # solved c-jets: name -> polynomial (may contain zg)
        self.conditions = []           # (stage, label, poly)   z-free, g0-content stripped, primitive over Z
        self.pending = []

    # ------------------------------------------------------------------ scalars
    def c(self, v):
        return self.ctx.from_dict({tuple([0] * self.nv): Qf(v)})

    def canon(self, f):
        """apply g0 * zg = 1 termwise (only if g0 is symbolic)"""
        if not self.g0_sym or f.is_zero():
            return f
        ig, iz = self.ix[self.uvar], self.ix['zg']
        dg = f.degrees()
        if dg[ig] == 0 or dg[iz] == 0:
            return f
        d = {}
        for mon, co in f.to_dict().items():
            e = min(mon[ig], mon[iz])
            if e:
                mon = list(mon); mon[ig] -= e; mon[iz] -= e; mon = tuple(mon)
            if mon in d:
                d[mon] = d[mon] + co
            else:
                d[mon] = co
        return self.ctx.from_dict(d)

    def clear_z(self, f):
        """z-free numerator: multiply by g0^(deg_zg f); then strip the g0-content and the integer content"""
        if f.is_zero():
            return f
        f = self.canon(f)
        if self.g0_sym:
            ig, iz = self.ix[self.uvar], self.ix['zg']
            dz = f.degrees()[iz]
            d = {}
            mg = None
            for mon, co in f.to_dict().items():
                mon = list(mon)
                mon[ig] += dz - mon[iz]; mon[iz] = 0
                mg = mon[ig] if mg is None else min(mg, mon[ig])
                d[tuple(mon)] = co
            if mg:
                d2 = {}
                for mon, co in d.items():
                    mon = list(mon); mon[ig] -= mg
                    d2[tuple(mon)] = co
                d = d2
            f = self.ctx.from_dict(d)
        return self.primitive(f)

    def primitive(self, f):
        if f.is_zero():
            return f
        den = fmpz(1); num = fmpz(0)
        cs = f.coeffs()
        for co in cs:
            den = den.lcm(co.q)
        for co in cs:
            num = num.gcd(co.p * (den // co.q))
        f = f * fmpq(den, num)
        if f.leading_coefficient() < 0:
            f = -f
        return f

    # ------------------------------------------------------------------ x-series (lists)
    def xs_mul(self, a, b, n):
        out = []
        for d in range(n + 1):
            s = self.zero
            for i in range(max(0, d - len(b) + 1), min(d, len(a) - 1) + 1):
                s = s + a[i] * b[d - i]
            out.append(s)
        return out

    def xs_add(self, a, b, cb=1):
        n = max(len(a), len(b))
        return [(a[i] if i < len(a) else self.zero) + (b[i] if i < len(b) else self.zero) * cb for i in range(n)]

    def xs_scale(self, a, s):
        return [x * s for x in a]

    def xs_der(self, a):
        return [a[i] * i for i in range(1, len(a))]

    def xs_inv(self, a, n):
        """1/a for a[0] = 1"""
        assert (a[0] - self.one).is_zero()
        b = [self.one]
        for m in range(1, n + 1):
            s = self.zero
            for j in range(1, min(m, len(a) - 1) + 1):
                s = s + a[j] * b[m - j]
            b.append(-s)
        return b

    # complex x-series: pairs (re, im)
    def cx_mul(self, A, B, n):
        (ar, ai), (br, bi) = A, B
        return (self.xs_add(self.xs_mul(ar, br, n), self.xs_mul(ai, bi, n), -1),
                self.xs_add(self.xs_mul(ar, bi, n), self.xs_mul(ai, br, n)))

    def cx_inv(self, A, n):
        """1/A, A(0) = 1 (real part 1, imaginary part 0 at X = 0)"""
        ar, ai = A
        den = self.xs_inv(self.xs_add(self.xs_mul(ar, ar, n), self.xs_mul(ai, ai, n)), n)
        return (self.xs_mul(ar, den, n), self.xs_scale(self.xs_mul(ai, den, n), -1))

    # ------------------------------------------------------------------ line data
    def cur(self, nm):
        return self.val[nm] if nm in self.val else self.gen[nm]

    def line_series(self, w):
        """c_1 to X-order w - 1, c_3 to X-order w - 3 (complex pairs) from the adapted variables; also (k, h, a, g, s)"""
        g = self.gen; zero, one = self.zero, self.one
        n1 = w - 1
        a = ([zero, self.a1] + [g['a%dv' % i] for i in range(2, self.T + 1)])[:n1 + 1]
        mre = ([one, self.c(-1)] + [g['nr%d' % i] for i in range(2, self.T + 1)])[:n1 + 1]
        mim = ([zero, self.pim] + [g['ni%d' % i] for i in range(2, self.T + 1)])[:n1 + 1]
        if self.n2zero:
            mre[2] = zero; mim[2] = zero
        s = ([self.s0] + [g['s%dv' % i] for i in range(1, self.L - 2)])[:max(w - 3, 0) + 1]
        minv = self.cx_inv((mre, mim), n1)
        c1 = self.cx_mul(([one], self.xs_scale(a, -1)), minv, n1)            # (1 - i a)/m
        c1inv = self.cx_inv(c1, n1)
        dc1 = (self.xs_der(c1[0]), self.xs_der(c1[1]))
        lam = self.cx_mul(dc1, c1inv, n1 - 1)                                 # to order w - 2
        k, h = lam
        n3 = w - 3
        if n3 < 0:
            return dict(c1=c1, k=k, h=h, a=a)
        ia2 = self.xs_inv(self.xs_add([one], self.xs_mul(a, a, n3)), n3)
        ka = self.xs_mul(k, a, n3 + 1)
        num = self.xs_scale(self.xs_der(ka)[:n3 + 1], 2)
        num = self.xs_add(num, self.xs_mul(k, h, n3), 4)
        num = self.xs_add(num, self.xs_mul(self.xs_add(self.xs_mul(k, k, n3), self.xs_mul(h, h, n3)), a, n3), -4)
        num = self.xs_add(num, self.xs_mul(k, s, n3), -4)
        gg = self.xs_mul(num, ia2, n3)
        kd = self.xs_der(k)[:n3 + 1]; hd = self.xs_der(h)[:n3 + 1]
        i24 = Qf(Fraction(1, 24))
        re = self.xs_add(self.xs_add(self.xs_scale(self.xs_mul(k, k, n3), -5), self.xs_mul(h, h, n3), -3),
                         self.xs_add(self.xs_scale(kd, 3), self.xs_mul(gg, a, n3), -2))
        im = self.xs_add(self.xs_add(self.xs_scale(gg, 2), self.xs_mul(k, h, n3), -6), hd)
        gam3 = (self.xs_scale(re, i24), self.xs_scale(im, i24))
        c1b_inv = (c1inv[0][:n3 + 1], self.xs_scale(c1inv[1][:n3 + 1], -1))  # 1/conj(c_1)
        c3 = self.cx_mul(self.cx_mul(gam3, self.cx_mul(c1, c1, n3), n3), c1b_inv, n3)
        return dict(c1=c1, c3=c3, k=k, h=h, a=a, g=gg, s=s, gam3=gam3)

    # ------------------------------------------------------------------ 3D series: (dict {(i,j,l): poly}, N)
    def s_mul(self, A, B):
        (a, Na), (b, Nb) = A, B
        N = min(Na, Nb)
        out = {}
        bl = [(k, v, sum(k)) for k, v in b.items()]
        for (i1, j1, l1), v1 in a.items():
            d1 = i1 + j1 + l1
            if d1 > N:
                continue
            for (i2, j2, l2), v2, d2 in bl:
                if d1 + d2 <= N:
                    key = (i1 + i2, j1 + j2, l1 + l2)
                    t = v1 * v2
                    if key in out:
                        out[key] = out[key] + t
                    else:
                        out[key] = t
        return ({k: v for k, v in out.items() if not v.is_zero()}, N)

    def s_add(self, A, B, sb=1):
        (a, Na), (b, Nb) = A, B
        N = min(Na, Nb)
        out = {k: v for k, v in a.items() if sum(k) <= N}
        for k, v in b.items():
            if sum(k) > N:
                continue
            t = v if sb == 1 else v * sb
            if k in out:
                out[k] = out[k] + t
            else:
                out[k] = t
        return ({k: v for k, v in out.items() if not v.is_zero()}, N)

    def s_d(self, A, axis):
        out = {}
        for k, v in A[0].items():
            if k[axis] >= 1:
                kk = list(k); kk[axis] -= 1
                out[tuple(kk)] = v * k[axis]
        return (out, A[1] - 1)

    def grad(self, A):
        return [self.s_d(A, 0), self.s_d(A, 1), self.s_d(A, 2)]

    def dot(self, U, V):
        r = self.s_mul(U[0], V[0])
        r = self.s_add(r, self.s_mul(U[1], V[1]))
        return self.s_add(r, self.s_mul(U[2], V[2]))

    def cross(self, U, V):
        return [self.s_add(self.s_mul(U[1], V[2]), self.s_mul(U[2], V[1]), -1),
                self.s_add(self.s_mul(U[2], V[0]), self.s_mul(U[0], V[2]), -1),
                self.s_add(self.s_mul(U[0], V[1]), self.s_mul(U[1], V[0]), -1)]

    # ------------------------------------------------------------------ chi
    @staticmethod
    def wpow(m, j):
        """(P, Q): real and imaginary parts of (y^2 + z^2)^j (y + i z)^m as dicts {(ey, ez): int}"""
        P, Q = {}, {}
        for l in range(m + 1):
            cf = comb(m, l)
            # i^l: l mod 4 = 0: 1, 1: i, 2: -1, 3: -i
            tgt = P if l % 2 == 0 else Q
            sg = 1 if l % 4 in (0, 1) else -1
            tgt[(m - l, l)] = tgt.get((m - l, l), 0) + sg * cf
        def times_r2(D):
            out = {}
            for (ey, ez), v in D.items():
                out[(ey + 2, ez)] = out.get((ey + 2, ez), 0) + v
                out[(ey, ez + 2)] = out.get((ey, ez + 2), 0) + v
            return out
        for _ in range(j):
            P, Q = times_r2(P), times_r2(Q)
        return P, Q

    def chi(self, w, cm):
        """chi to total degree w; cm: dict m -> (re list, im list) of Taylor coefficients of c_m (to X-order w - m)"""
        out = {}
        for m in range(1, w + 1, 2):
            cr, ci = cm[m]
            for j in range(0, (w - m) // 2 + 1):
                am = Fraction((-1) ** j * factorial(m), 4 ** j * factorial(j) * factorial(j + m))
                P, Q = self.wpow(m, j)
                for i in range(0, w - m - 2 * j + 1):
                    f = Qf(am * (factorial(i + 2 * j) // factorial(i)))
                    vr = cr[i + 2 * j] * f if i + 2 * j < len(cr) else self.zero
                    vi = ci[i + 2 * j] * f if i + 2 * j < len(ci) else self.zero
                    if not vr.is_zero():
                        for (ey, ez), cf in P.items():
                            if cf:
                                key = (i, ey, ez)
                                out[key] = out.get(key, self.zero) + vr * cf
                    if not vi.is_zero():
                        for (ey, ez), cf in Q.items():
                            if cf:
                                key = (i, ey, ez)
                                out[key] = out.get(key, self.zero) - vi * cf
        return ({k: v for k, v in out.items() if not v.is_zero()}, w)

    def chi_at_stage(self, w):
        ls = self.line_series(w)
        cm = {1: ls['c1']}
        if w >= 3:
            cm[3] = ls['c3']
        for m in range(5, w + 1, 2):
            cm[m] = ([self.cur('cr%d_%d' % (m, j)) for j in range(w - m + 1)],
                     [self.cur('ci%d_%d' % (m, j)) for j in range(w - m + 1)])
        return self.chi(w, cm), ls

    def fields(self, chi):
        B = self.grad(chi)
        F = self.dot(B, B)
        gF = self.grad(F)
        G = self.dot(B, gF)
        gG = self.grad(G)
        H = self.dot(B, gG)
        gH = self.grad(H)
        Nv = self.cross(gF, gG)
        Tt = self.dot(Nv, gH)
        W = self.dot(Nv, B)
        Dd = self.dot(Nv, self.grad(W))
        return dict(B=B, F=F, G=G, H=H, N=Nv, T=Tt, W=W, D=Dd)

    # ------------------------------------------------------------------ stage solving
    def unit_inverse(self, cf):
        """inverse of cf if cf = rational * g0^e * zg^e' (a single term in g0, zg only), else None"""
        if cf.is_zero() or len(cf) != 1:
            return None
        mon = cf.monoms()[0]; co = cf.coeffs()[0]
        ig, iz = self.ix[self.uvar], self.ix['zg']
        for i, e in enumerate(mon):
            if e and i not in (ig, iz):
                return None
        if (mon[ig] or mon[iz]) and not self.g0_sym:
            return None
        inv = [0] * self.nv
        inv[ig], inv[iz] = mon[iz], mon[ig]
        return self.ctx.from_dict({tuple(inv): fmpq(co.q, co.p)})

    def solve_stage(self, w):
        t0 = time.time()
        chi, ls = self.chi_at_stage(w)
        res = self.fields(chi)
        eqs = []
        for nm in ('T', 'D'):
            ser, N = res[nm]
            assert N == w - 4, (nm, N, w)
            for key in sorted(ser):
                if sum(key) == w - 4:
                    eqs.append(['%s[%d,%d,%d]' % ((nm,) + key), self.canon(ser[key])])
        unknowns = []
        for m in range(w if w % 2 else w - 1, 4, -2):
            unknowns += ['cr%d_%d' % (m, w - m), 'ci%d_%d' % (m, w - m)]
        unknowns += list(self.pending)
        solved = {}
        remaining = list(unknowns)
        progress = True
        while progress and remaining:
            progress = False
            for u in list(remaining):
                iu = self.ix[u]
                best = None
                for r, (lab, f) in enumerate(eqs):
                    if f.is_zero() or f.degrees()[iu] != 1:
                        continue
                    cf = f.derivative(iu)
                    inv = self.unit_inverse(cf)
                    if inv is None:
                        continue
                    if best is None or len(f) < len(eqs[best[0]][1]):
                        best = (r, cf, inv)
                if best is None:
                    continue
                r, cf, inv = best
                f = eqs[r][1]
                expr = self.canon((self.gen[u] * cf - f) * inv)
                neweqs = []
                for r2, (lab2, f2) in enumerate(eqs):
                    if r2 == r or f2.is_zero():
                        continue
                    if f2.degrees()[iu] > 0:
                        A = f2.derivative(iu)
                        assert A.degrees()[iu] == 0
                        f2 = self.canon(f2 - A * self.gen[u] + A * expr)
                    if not f2.is_zero():
                        neweqs.append([lab2, f2])
                eqs = neweqs
                for n2 in list(solved):
                    if solved[n2].degrees()[iu] > 0:
                        A = solved[n2].derivative(iu)
                        solved[n2] = self.canon(solved[n2] - A * self.gen[u] + A * expr)
                solved[u] = expr
                remaining.remove(u)
                progress = True
                break
        for n, e in solved.items():
            if n in self.pending:
                self.pending.remove(n)
                raise RuntimeError('pending c-jet solved late: not implemented (%s)' % n)
            self.val[n] = e
        for n in remaining:
            if n not in self.pending:
                self.pending.append(n)
        new = []
        seen = set(str(f) for st, lab, f in self.conditions)
        for lab, f in eqs:
            f = self.clear_z(f)
            if f.is_zero():
                continue
            key = str(f)
            if key in seen:
                continue
            seen.add(key)
            new.append((w, lab, f))
        self.conditions += new
        if self.verbose:
            print('stage %d: unknown c-jets %s -> solved %d, pending %s; %d new conditions, terms %s (%.1fs)'
                  % (w, unknowns, len(solved), self.pending, len(new), [len(f) for st, lab, f in new], time.time() - t0), flush=True)
        return res, ls

    # ------------------------------------------------------------------ output
    def dump(self, path, extra=None):
        used = set()
        for st, lab, f in self.conditions:
            for i, d in enumerate(f.degrees()):
                if d:
                    used.add(i)
        idx = [i for i in range(self.nv) if i in used]
        out = dict(names=[self.names[i] for i in idx], L=self.L, conds=[])
        for st, lab, f in self.conditions:
            d = {','.join(str(mon[i]) for i in idx): str(co) for mon, co in f.to_dict().items()}
            out['conds'].append([st, lab, d])
        if extra:
            out.update(extra)
        with open(path, 'w') as fh:
            json.dump(out, fh)
        return out['names']


def load(path, extra_names=()):
    """returns (ctx, names, [(stage, label, poly)]) from a dump"""
    with open(path) as fh:
        d = json.load(fh)
    names = list(d['names']) + [n for n in extra_names if n not in d['names']]
    ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
    pad = (0,) * (len(names) - len(d['names']))
    conds = []
    for st, lab, dd in d['conds']:
        f = ctx.from_dict({tuple(int(e) for e in k.split(',')) + pad: fmpq(*[int(t) for t in (v.split('/') + ['1'])[:2]]) for k, v in dd.items()})
        conds.append((st, lab, f))
    return ctx, names, conds, d


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--L', type=int, default=9)
    ap.add_argument('--h0', default='sym'); ap.add_argument('--g0', default='sym'); ap.add_argument('--s0', default='0')
    ap.add_argument('--n2zero', type=int, default=0)
    ap.add_argument('--tag', default='q')
    A = ap.parse_args()
    t0 = time.time()
    E = QEng(A.L, A.h0, A.g0, A.s0, n2zero=bool(A.n2zero))
    print('qexp: L=%d h0=%s g0=%s s0=%s n2zero=%d; %d ring variables' % (A.L, A.h0, A.g0, A.s0, A.n2zero, E.nv), flush=True)
    for w in range(5, A.L + 1):
        E.solve_stage(w)
    print('conditions: %d; (stage, terms, degree): %s' % (len(E.conditions), [(st, len(f), f.total_degree()) for st, lab, f in E.conditions]), flush=True)
    path = os.path.join(RUNS, '%s_L%d.json' % (A.tag, A.L))
    vs = E.dump(path, extra=dict(h0=A.h0, g0=A.g0, s0=A.s0, n2zero=A.n2zero))
    print('EXPORTED', os.path.relpath(path, os.path.join(HERE, '..', '..')), 'variables', len(vs), vs, '(%.1fs)' % (time.time() - t0), flush=True)
