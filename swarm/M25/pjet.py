"""M25: pointwise jet engine on the symmetry line (mod p), real line functions (k, h, a, g; gamma_5, gamma_7, ...).

Line functions (see realvars.py):  lambda = k + i h,  u_c on l = (1 - i a)/c_1,  W = 2 k g,
    24 gamma_3 = (-5k^2 - 3h^2 + 3k' - 2ga) + i (2g - 6kh + h'),   c_m = gamma_m c_1^((m+1)/2) cbar_1^((1-m)/2),  c_1' = lambda c_1.
i is a square root of -1 in F_p (p = 1 mod 4); a complex function and its conjugate are carried as two independent
functions (gamma_m: jets G<m>_j, conjugate: K<m>_j), so no conjugation is ever applied to ring elements.

A jet has a value in the ring Rc = F_p[all jet names]: a number (specialised), its own generator (core variable or
unknown), or a polynomial in the core variables (solved).  solve_stage(w) computes Th = iT and Dn = D to total degree
w - 4 in (x, w, wbar), takes the coefficients of total degree w - 4 (linear in the stage-w jets), solves for the
stage-w jets with CONSTANT pivots, and returns the remaining equations (conditions on lower jets).
"""
import sys, time, random
from math import factorial
from fractions import Fraction
from flint import nmod_mpoly_ctx, Ordering


def sqrtm1(p):
    assert p % 4 == 1
    for a in range(2, 1000):
        r = pow(a, (p - 1) // 4, p)
        if r * r % p == p - 1:
            return r
    raise ValueError


def jet_stage(name):
    b = name[0]
    if b in 'kh':
        return int(name[1:]) + 2
    if b in 'ag':
        return int(name[1:]) + 3
    m, j = name[1:].split('_')
    return int(m) + int(j)


class Eng:
    def __init__(self, p, Lmax, numeric, core, extra_vars=(), verbose=False):
        """numeric: dict jet name -> int (specialised);  core: list of jet names kept as variables."""
        self.p, self.L = p, Lmax
        self.I = sqrtm1(p)
        names = []
        for j in range(Lmax - 1):
            names += ['k%d' % j, 'h%d' % j]
        for j in range(Lmax - 2):
            names += ['a%d' % j, 'g%d' % j]
        for m in range(5, Lmax + 1, 2):
            for j in range(Lmax - m + 1):
                names += ['G%d_%d' % (m, j), 'K%d_%d' % (m, j)]
        names += list(extra_vars)
        self.names = names
        self.ctx = nmod_mpoly_ctx.get(names, p, Ordering.degrevlex)
        self.gen = dict(zip(names, self.ctx.gens()))
        self.ix = {n: i for i, n in enumerate(names)}
        self.zero = self.ctx.from_dict({})
        self.one = self.c(1)
        self.val = {}
        for n, v in numeric.items():
            self.val[n] = self.c(v)
        for n in core:
            self.val[n] = self.gen[n]
        self.core = list(core)
        self.pending = []
        self.conditions = []        # (stage, poly)
        self.verbose = verbose
        self.inv = {}
        self.max_level = 10**6      # use only the normal levels p + q <= max_level of T and D
        self.strain_zero = False    # if True: a(x) is the solution of 2k a' = -2k'a - 4kh + 4(k^2+h^2)a + (1+a^2)g  (s = 0 on l)

    def c(self, v):
        return self.ctx.from_dict({tuple([0] * len(self.names)): int(v) % self.p})

    def frac(self, fr):
        fr = Fraction(fr)
        return fr.numerator * pow(fr.denominator, -1, self.p) % self.p

    # ---------------- x-series (lists of Taylor coefficients) ----------------
    def xs_mul(self, a, b, n):
        out = []
        for d in range(n + 1):
            s = self.zero
            for i in range(d + 1):
                if i < len(a) and d - i < len(b):
                    s = s + a[i] * b[d - i]
            out.append(s)
        return out

    def xs_add(self, a, b):
        n = max(len(a), len(b))
        return [(a[i] if i < len(a) else self.zero) + (b[i] if i < len(b) else self.zero) for i in range(n)]

    def xs_scale(self, a, s):
        s = int(s) % self.p
        return [x * s for x in a]

    def xs_der(self, a):
        return [a[i] * i for i in range(1, len(a))]

    def xs_exp_int(self, lam, n):
        """c with c' = lam c, c(0) = 1, to order n"""
        c = [self.one]
        for m in range(n):
            s = self.zero
            for j in range(m + 1):
                if j < len(lam):
                    s = s + lam[j] * c[m - j]
            c.append(s * pow(m + 1, -1, self.p))
        return c

    def xs_inv(self, a, n):
        """1/a, a[0] = 1"""
        b = [self.one]
        for m in range(1, n + 1):
            s = self.zero
            for j in range(1, m + 1):
                if j < len(a):
                    s = s + a[j] * b[m - j]
            b.append(-s)
        return b

    def taylor(self, base, n):
        """Taylor coefficients f_j = val(base_j)/j! for j = 0..n (jets not yet valued must be among the unknowns)"""
        out = []
        for j in range(n + 1):
            out.append(self.val[base % j] * pow(factorial(j), -1, self.p))
        return out

    # ---------------- series in (x, w, wbar): dict {(i,p,q): poly}, cap N ----------------
    def s_mul(self, A, B):
        (a, Na), (b, Nb) = A, B
        N = min(Na, Nb)
        out = {}
        bl = list(b.items())
        for (i1, p1, q1), v1 in a.items():
            d1 = i1 + p1 + q1
            for (i2, p2, q2), v2 in bl:
                if d1 + i2 + p2 + q2 <= N:
                    k = (i1 + i2, p1 + p2, q1 + q2)
                    t = v1 * v2
                    if k in out:
                        out[k] = out[k] + t
                    else:
                        out[k] = t
        return ({k: v for k, v in out.items() if not v.is_zero()}, N)

    def s_add(self, A, B, sb=1):
        (a, Na), (b, Nb) = A, B
        N = min(Na, Nb)
        out = dict((k, v) for k, v in a.items() if sum(k) <= N)
        sb = int(sb) % self.p
        for k, v in b.items():
            if sum(k) > N:
                continue
            t = v * sb
            if k in out:
                out[k] = out[k] + t
            else:
                out[k] = t
        return ({k: v for k, v in out.items() if not v.is_zero()}, N)

    def s_scale(self, A, s):
        s = int(s) % self.p
        return ({k: v * s for k, v in A[0].items()}, A[1])

    def s_dx(self, A):
        return ({(i - 1, p, q): v * i for (i, p, q), v in A[0].items() if i >= 1}, A[1] - 1)

    def s_dw(self, A):
        return ({(i, p - 1, q): v * p for (i, p, q), v in A[0].items() if p >= 1}, A[1] - 1)

    def s_dwb(self, A):
        return ({(i, p, q - 1): v * q for (i, p, q), v in A[0].items() if q >= 1}, A[1] - 1)

    def a_series_zero_strain(self, kx, hx, gx, n):
        """Taylor coefficients of a(x) to order n from a(0) = val(a0) and 2k a' = -2k'a - 4kh + 4(k^2+h^2)a + (1+a^2)g"""
        p = self.p
        k0 = self.cval(kx[0]); assert kx[0].is_constant() and k0 != 0
        kinv = self.xs_inv([c * pow(k0, -1, p) for c in kx], n)
        kinv = [c * pow(k0, -1, p) for c in kinv]
        kd = self.xs_der(kx)
        a = [self.val['a0']]
        for m in range(n):
            # N = -2k'a - 4kh + 4(k^2+h^2)a + (1+a^2)g to order m
            aa = self.xs_mul(a, a, m)
            kk = self.xs_mul(kx, kx, m); hh = self.xs_mul(hx, hx, m)
            N = self.xs_scale(self.xs_mul(kd, a, m), -2)
            N = self.xs_add(N, self.xs_scale(self.xs_mul(kx, hx, m), -4))
            N = self.xs_add(N, self.xs_scale(self.xs_mul(self.xs_add(kk, hh), a, m), 4))
            N = self.xs_add(N, self.xs_mul(self.xs_add([self.one], aa), gx, m))
            rhs = self.xs_mul(N, kinv, m)
            a.append(rhs[m] * pow(2 * (m + 1), -1, p))
        return a

    # ---------------- chi and the two determinants ----------------
    def chi(self, w):
        """chi to total degree w from the current jet values"""
        p, I = self.p, self.I
        kx = self.taylor('k%d', w - 2); hx = self.taylor('h%d', w - 2)
        lam = [kx[j] + hx[j] * I for j in range(w - 1)]
        lamb = [kx[j] - hx[j] * I for j in range(w - 1)]
        c1 = self.xs_exp_int(lam, w - 1); c1b = self.xs_exp_int(lamb, w - 1)
        cm = {1: c1}; cmb = {1: c1b}
        if w >= 3:
            n3 = w - 3
            gx = self.taylor('g%d', n3)
            ax = self.a_series_zero_strain(kx, hx, gx, n3) if self.strain_zero else self.taylor('a%d', n3)
            k2 = self.xs_mul(kx, kx, n3); h2 = self.xs_mul(hx, hx, n3); kh = self.xs_mul(kx, hx, n3)
            ga = self.xs_mul(gx, ax, n3)
            kd = self.xs_der(kx)[:n3 + 1]; hd = self.xs_der(hx)[:n3 + 1]
            re = self.xs_add(self.xs_add(self.xs_scale(k2, -5), self.xs_scale(h2, -3)), self.xs_add(self.xs_scale(kd, 3), self.xs_scale(ga, -2)))
            im = self.xs_add(self.xs_add(self.xs_scale(gx, 2), self.xs_scale(kh, -6)), hd)
            i24 = pow(24, -1, p)
            g3 = [(re[j] + im[j] * I) * i24 for j in range(n3 + 1)]
            g3b = [(re[j] - im[j] * I) * i24 for j in range(n3 + 1)]
            c1i = self.xs_inv(c1, n3); c1bi = self.xs_inv(c1b, n3)
            gam = {3: g3}; gamb = {3: g3b}
            for m in range(5, w + 1, 2):
                gam[m] = self.taylor('G%d' % m + '_%d', w - m)
                gamb[m] = self.taylor('K%d' % m + '_%d', w - m)
            for m in range(3, w + 1, 2):
                n = w - m
                # c_m = gamma_m c_1^((m+1)/2) (1/cbar_1)^((m-1)/2);  conj: gammabar_m cbar_1^((m+1)/2) (1/c_1)^((m-1)/2)
                t = gam[m][:n + 1]; tb = gamb[m][:n + 1]
                for _ in range((m + 1) // 2):
                    t = self.xs_mul(t, c1, n); tb = self.xs_mul(tb, c1b, n)
                for _ in range((m - 1) // 2):
                    t = self.xs_mul(t, c1bi, n); tb = self.xs_mul(tb, c1i, n)
                cm[m] = t; cmb[m] = tb
        out = {}
        half = pow(2, -1, p)
        for m in range(1, w + 1, 2):
            for j in range(0, (w - m) // 2 + 1):
                a = Fraction((-1) ** j * factorial(m), 4 ** j * factorial(j) * factorial(j + m))
                af = self.frac(a) * half % p
                # d_x^{2j} c_m : coefficient of x^i is (i+2j)!/i! c_{m,i+2j}
                for i in range(0, w - m - 2 * j + 1):
                    f = factorial(i + 2 * j) // factorial(i) % p * af % p
                    v = cm[m][i + 2 * j] * f
                    vb = cmb[m][i + 2 * j] * f
                    if not v.is_zero():
                        out[(i, m + j, j)] = v
                    if not vb.is_zero():
                        out[(i, j, m + j)] = vb
        return (out, w)

    def fields(self, w, want=('Th', 'Dn')):
        chi = self.chi(w)
        mul, add, sc = self.s_mul, self.s_add, self.s_scale
        cx, cw, cwb = self.s_dx(chi), self.s_dw(chi), self.s_dwb(chi)
        F = add(mul(cx, cx), sc(mul(cw, cwb), 4))
        Fx, Fw, Fwb = self.s_dx(F), self.s_dw(F), self.s_dwb(F)
        G = add(mul(cx, Fx), sc(add(mul(cwb, Fw), mul(cw, Fwb)), 2))
        Gx, Gw, Gwb = self.s_dx(G), self.s_dw(G), self.s_dwb(G)
        H = add(mul(cx, Gx), sc(add(mul(cwb, Gw), mul(cw, Gwb)), 2))
        J = sc(add(mul(Fw, Gwb), mul(Fwb, Gw), -1), 2)
        V = sc(add(mul(Fx, Gwb), mul(Gx, Fwb), -1), 2)
        Vb = sc(add(mul(Fx, Gw), mul(Gx, Fw), -1), 2)

        def Lam(f):
            return add(add(mul(self.s_dx(f), J), mul(self.s_dw(f), V), -1), mul(self.s_dwb(f), Vb))
        Om = Lam(chi)
        res = dict(chi=chi, F=F, G=G, H=H, J=J, V=V, Vb=Vb, Om=Om)
        if 'Th' in want:
            res['Th'] = Lam(H)
        if 'Dn' in want:
            res['Dn'] = sc(Lam(Om), -1)
        return res

    # ---------------- stage solving ----------------
    def stage_unknowns(self, w):
        u = []
        # priority: gamma's (they have constant pivots in the top harmonic components), then a, g, k, h
        for nm in [pre + '%d_%d' % (m, w - m) for m in range(w if w % 2 else w - 1, 4, -2) for pre in 'GK'] + \
                  ['a%d' % (w - 3), 'g%d' % (w - 3), 'k%d' % (w - 2), 'h%d' % (w - 2)]:
            if self.strain_zero and nm[0] == 'a':
                continue
            if nm in self.ix and nm not in self.val:
                u.append(nm)
        return u

    def equations(self, w):
        """coefficients of total degree w-4 of Th and Dn (after the current values); list of (label, poly)"""
        res = self.fields(w)
        eqs = []
        for nm in ('Th', 'Dn'):
            ser, N = res[nm]
            assert N == w - 4, (N, w)
            for (i, p, q), v in sorted(ser.items()):
                if i + p + q == w - 4 and p + q <= self.max_level:
                    eqs.append(('%s[%d,%d,%d]' % (nm, i, p, q), v))
        return eqs, res

    def is_const(self, f):
        return f.is_constant()

    def cval(self, f):
        return 0 if f.is_zero() else int(f.coefficient(0))

    def subs_everywhere(self, name, expr):
        """replace generator `name` by expr in all stored values and conditions"""
        imgs = list(self.ctx.gens())
        imgs[self.ix[name]] = expr
        ii = self.ix[name]
        for n, v in list(self.val.items()):
            if not v.is_zero() and v.degrees()[ii] > 0:
                self.val[n] = v.compose(*imgs)
        newc = []
        for st, f in self.conditions:
            if not f.is_zero() and f.degrees()[ii] > 0:
                f = f.compose(*imgs)
            if not f.is_zero():
                newc.append((st, f))
        self.conditions = newc
        self.val[name] = expr

    def linear_solve(self, eqs, unknowns):
        """Gaussian elimination with constant pivots.  eqs: list of polys linear in the unknown generators.
        Returns (solved dict name->expr, leftover equations, undetermined unknowns)."""
        p = self.p
        eqs = [f for f in eqs if not f.is_zero()]
        solved = {}
        remaining = list(unknowns)
        progress = True
        while progress and remaining:
            progress = False
            for u in list(remaining):
                if progress:
                    break               # restart from the first remaining unknown (priority order)
                iu = self.ix[u]
                best = None
                for r, f in enumerate(eqs):
                    if f.is_zero():
                        continue
                    cf = f.derivative(iu)
                    if cf.is_zero():
                        continue
                    if self.is_const(cf):
                        if best is None or len(f) < len(eqs[best[0]]):
                            best = (r, self.cval(cf))
                if best is None:
                    continue
                r, cv = best
                f = eqs[r]
                expr = (f - self.gen[u] * cv) * (p - pow(cv, -1, p))     # u = -(f - c u)/c
                imgs = list(self.ctx.gens()); imgs[iu] = expr
                neweqs = []
                for r2, f2 in enumerate(eqs):
                    if r2 == r or f2.is_zero():
                        continue
                    if f2.degrees()[iu] > 0:
                        f2 = f2.compose(*imgs)
                    if not f2.is_zero():
                        neweqs.append(f2)
                eqs = neweqs
                for n2 in list(solved):
                    if solved[n2].degrees()[iu] > 0:
                        solved[n2] = solved[n2].compose(*imgs)
                solved[u] = expr
                remaining.remove(u)
                progress = True
        return solved, eqs, remaining

    def solve_stage(self, w, try_pending=True):
        t0 = time.time()
        unknowns = self.stage_unknowns(w)
        for u in unknowns:
            self.val[u] = self.gen[u]
        eqs, res = self.equations(w)
        for u in unknowns:
            del self.val[u]
        polys = [f for lab, f in eqs]
        solved, left, undet = self.linear_solve(polys, unknowns + list(self.pending))
        for n, e in solved.items():
            if n in self.pending:
                self.pending.remove(n)
                self.subs_everywhere(n, e)
            else:
                self.val[n] = e
        for n in undet:
            if n not in self.pending:
                self.pending.append(n)
                self.val[n] = self.gen[n]
        for f in left:
            self.conditions.append((w, f))
        if self.verbose:
            print('stage %d: %d equations, unknowns %s -> solved %s, pending %s, %d new conditions (%.1fs)'
                  % (w, len(polys), unknowns, sorted(solved), self.pending, len(left), time.time() - t0), flush=True)
        return res

    def solve_core_linear(self, allowed=None):
        """use conditions that are linear with constant coefficient in a core/pending variable to eliminate it"""
        changed = True
        elim = []
        while changed:
            changed = False
            for st, f in self.conditions:
                if f.is_zero():
                    continue
                dg = f.degrees()
                for n in list(self.pending) + list(self.core):
                    if allowed is not None and n not in allowed:
                        continue
                    iu = self.ix[n]
                    if dg[iu] == 1:
                        cf = f.derivative(iu)
                        if self.is_const(cf) and not cf.is_zero():
                            cv = self.cval(cf)
                            expr = (f - self.gen[n] * cv) * (self.p - pow(cv, -1, self.p))
                            if n in self.pending:
                                self.pending.remove(n)
                            if n in self.core:
                                self.core.remove(n)
                            self.subs_everywhere(n, expr)
                            elim.append(n)
                            changed = True
                            break
                if changed:
                    break
        return elim
