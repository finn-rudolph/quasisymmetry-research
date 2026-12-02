#!/usr/bin/env python3
"""Second referee of M132: an independent near-axis engine for families with a circular-helix axis.

Written from the definitions only (M126 result.md Sections 1 and 4.1: QS germ, F, G, H, W, level n), sharing no code
with M126, X64, the lane or the first referee. The formalism differs from theirs on purpose:

* real Frenet tube coordinates (s, y1, y2) of a helix with curvature 1 and torsion tau (y1 along N, y2 along B),
  with the metric pulled back from the embedding (checked in tube_geometry_check.py):
      grad f . grad k = Df Dk / h^2 + f_y1 k_y1 + f_y2 k_y2,     h Lap f = D(Df/h) + d_y1(h f_y1) + d_y2(h f_y2),
      W = det of the frame components (Df/h, f_y1, f_y2) of grad F, grad G, grad chi,
  h = 1 - y1, D = d/ds + tau (y2 d_y1 - y1 d_y2). The coefficients do not depend on s: the helix tube is
  homogeneous along s.
* chi = s + chi_2 + ... + chi_5, chi_n homogeneous of degree n in (y1, y2). Laplace's equation at degree n - 2 gives
  chi_n up to a harmonic part a Re(xi^n) + b Im(xi^n), xi = y1 + i y2; (a, b) is solved from the top-harmonic part
  of the degree-(n-2) component of W - w(F, G) (the coefficient must be a nonzero rational; checked).
* every s-dependent quantity is a polynomial in one function x(s) with x' = Dx (a polynomial in x), with exact
  coefficients in Q or in Q(t), t a root of an irreducible polynomial m (reduction mod m after every product).
* every series carries its exact range of validity (valuation v, precision p): a component is used only if it is
  determined by the data supplied (chi known to degree 5 => F to 5, G and H to 4, W to 3); truncation cannot enter
  silently.

Level n (M126 Sec. 4.1): H - h(F, G) vanishes to degree n - 1 and W - w(F, G) to degree n - 2 along the axis, with
h, w Taylor polynomials at (F, G) = (1, 0); h_ij (j >= 1) from div B = 0 (divfree_relations.py), w = w0 exp(L).
"""
import time
from math import factorial

import flint
import sympy as sp
from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx

from divfree_relations import relations

BIG = 10**6
MARKERS = ['a', 'da', 'dda', 'ddda', 'b', 'db', 'ddb', 'dddb']
CONSTS = ['h10', 'h20', 'h30', 'h40', 'h31', 'h22', 'h13', 'h04',
          'l10', 'l01', 'l20', 'l11', 'l02', 'l30', 'l21', 'l12', 'l03']
_REL = relations(4)


class Ser:
    """A series in (y1, y2): homogeneous components c[k] for v <= k <= p; zero below v, unknown above p."""
    __slots__ = ('c', 'v', 'p')

    def __init__(self, c, v, p):
        self.c, self.v, self.p = c, v, p


class Engine:
    def __init__(self, minpoly=None, ncap=6, extra=()):
        """minpoly: list of rational coefficients (low to high) of m(t), or None (no t). extra: more symbols."""
        self.names = ['t', 'x', 'y1', 'y2'] + MARKERS + CONSTS + list(extra)
        self.ctx = fmpq_mpoly_ctx.get(tuple(self.names), 'lex')
        self.V = dict(zip(self.names, self.ctx.gens()))
        self.Z = self.ctx.constant(0)
        self.ONE = self.ctx.constant(1)
        t = self.V['t']
        self.m = None
        self.mq = None
        if minpoly is not None:
            self.m = sum((fmpq(c) * t**i for i, c in enumerate(minpoly)), self.Z)
            self.mq = fmpq_poly([fmpq(c) for c in minpoly])
        self.ncap = ncap
        self.der = {}          # name -> D(name)
        self.nred = 0

    # ---------------------------------------------------------------- polynomials
    def red(self, p):
        if self.m is None or p.is_zero():
            return p
        self.nred += 1
        return divmod(p, self.m)[1]

    def const(self, q):
        return self.ctx.constant(fmpq(q))

    def from_tpoly(self, fp):
        """fmpq_poly in t -> mpoly."""
        t = self.V['t']
        return sum((fmpq(c) * t**i for i, c in enumerate(fp.coeffs())), self.Z)

    def Dpoly(self, p):
        out = self.Z
        for name, dv in self.der.items():
            dp = p.derivative(name)
            if not dp.is_zero():
                out += dp * dv
        return self.red(out)

    # ---------------------------------------------------------------- series
    def ser(self, comps, v=None, p=BIG):
        c = {k: q for k, q in comps.items() if not q.is_zero()}
        if v is None:
            v = min(c) if c else 0
        return Ser(c, v, p)

    def get(self, A, k):
        assert k <= A.p, (k, A.p)
        return A.c.get(k, self.Z)

    def add(self, *As, signs=None):
        signs = signs or [1] * len(As)
        p = min(A.p for A in As)
        v = min(A.v for A in As)
        c = {}
        for A, sg in zip(As, signs):
            for k, q in A.c.items():
                if k <= p:
                    c[k] = c.get(k, self.Z) + (q if sg == 1 else -q)
        return Ser({k: q for k, q in c.items() if not q.is_zero()}, v, p)

    def sub(self, A, B):
        return self.add(A, B, signs=[1, -1])

    def scale(self, A, q):
        return Ser({k: self.red(c * q) for k, c in A.c.items()}, A.v, A.p)

    def mul(self, A, B):
        p = min(A.p + B.v, B.p + A.v, self.ncap)
        v = A.v + B.v
        c = {}
        for k in range(v, p + 1):
            acc = self.Z
            for i in range(max(A.v, k - B.p), min(A.p, k - B.v) + 1):
                a = A.c.get(i)
                b = B.c.get(k - i)
                if a is not None and b is not None:
                    acc += a * b
            acc = self.red(acc)
            if not acc.is_zero():
                c[k] = acc
        return Ser(c, v, p)

    def D(self, A):
        return Ser({k: q for k, q in ((k, self.Dpoly(c)) for k, c in A.c.items()) if not q.is_zero()}, A.v, A.p)

    def dy(self, A, name):
        c = {}
        for k, q in A.c.items():
            if k - 1 <= A.p - 1:
                d = q.derivative(name)
                if not d.is_zero():
                    c[k - 1] = d
        return Ser(c, max(A.v - 1, 0), A.p - 1)

    # ---------------------------------------------------------------- homogeneous polynomials in (y1, y2)
    def ycoeffs(self, q, deg):
        """{j: coefficient of y1^j y2^(deg-j)} (coefficients are mpolys free of y1, y2)."""
        iy1, iy2 = self.names.index('y1'), self.names.index('y2')
        out = {}
        for exps, cf in q.terms():
            e = list(exps)
            j, k = e[iy1], e[iy2]
            assert j + k == deg, (j, k, deg)
            e[iy1] = e[iy2] = 0
            out[j] = out.get(j, self.Z) + self.ctx.from_dict({tuple(e): cf})
        return out

    def harm(self, n):
        """Re(xi^n), Im(xi^n), xi = y1 + i y2."""
        y1, y2 = self.V['y1'], self.V['y2']
        re, im = self.Z, self.Z
        for k in range(n + 1):               # binom(n,k) y1^(n-k) (i y2)^k
            cf = fmpq(int(sp.binomial(n, k)))
            term = cf * y1**(n - k) * y2**k
            r = k % 4
            if r == 0:
                re += term
            elif r == 1:
                im += term
            elif r == 2:
                re -= term
            else:
                im -= term
        return re, im

    def top_harmonic(self, q, deg):
        """(alpha, beta) with q = alpha Re(xi^deg) + beta Im(xi^deg) + (y1^2 + y2^2) * (...).
        The xi^deg coefficient of q (in xi, xibar) is p_deg = sum_j c_j 2^-deg i^-(deg-j); alpha - i beta = 2 p_deg."""
        cs = self.ycoeffs(q, deg)
        re, im = self.Z, self.Z
        for j, c in cs.items():
            k = deg - j                       # i^-k
            r = k % 4
            w = c * fmpq(1, 2**deg)
            if r == 0:
                re += w
            elif r == 1:
                im -= w
            elif r == 2:
                re -= w
            else:
                im += w
        return 2 * re, -2 * im              # alpha = 2 Re p, beta = -2 Im p

    def lap_inverse(self, R, n):
        """particular P (degree n) with Lap_perp P = R (degree n-2), coefficients of y1^n, y1^(n-1) y2 zero."""
        y1, y2 = self.V['y1'], self.V['y2']
        r = self.ycoeffs(R, n - 2) if not R.is_zero() else {}
        p = {n: self.Z, n - 1: self.Z}
        for j in range(n - 2, -1, -1):
            # e_j: (n-j)(n-j-1) p_j + (j+2)(j+1) p_{j+2} = r_j
            rhs = r.get(j, self.Z) - fmpq((j + 2) * (j + 1)) * p[j + 2]
            p[j] = rhs * fmpq(1, (n - j) * (n - j - 1))
        P = sum((p[j] * y1**j * y2**(n - j) for j in range(n + 1)), self.Z)
        # check
        chk = P.derivative('y1').derivative('y1') + P.derivative('y2').derivative('y2') - R
        assert chk.is_zero()
        return P

    # ---------------------------------------------------------------- fields
    def fields(self, chi):
        """chi: Ser of chi - s (v = 2). Returns F, G, H, W as Ser with exact precision bookkeeping."""
        one = Ser({0: self.ONE}, 0, BIG)
        y1 = self.V['y1']
        invh = Ser({k: y1**k for k in range(self.ncap + 1)}, 0, self.ncap)
        Dchi = self.add(one, self.D(chi))
        chiT = self.mul(Dchi, invh)
        chiN = self.dy(chi, 'y1')
        chiB = self.dy(chi, 'y2')

        def comps(f):
            return self.mul(self.D(f), invh), self.dy(f, 'y1'), self.dy(f, 'y2')

        def bdot(f):
            fT, fN, fB = comps(f)
            return self.add(self.mul(chiT, fT), self.mul(chiN, fN), self.mul(chiB, fB))

        F = self.add(self.mul(chiT, chiT), self.mul(chiN, chiN), self.mul(chiB, chiB))
        G = bdot(F)
        H = bdot(G)
        FT, FN, FB = comps(F)
        GT, GN, GB = comps(G)
        m = self.mul
        W = self.add(m(FT, self.sub(m(GN, chiB), m(GB, chiN))),
                     m(FN, self.sub(m(GT, chiB), m(GB, chiT))),
                     m(FB, self.sub(m(GT, chiN), m(GN, chiT))), signs=[1, -1, 1])
        return F, G, H, W

    def laplace_residual(self, chi):
        """h Lap(s + chi) as a series."""
        one = Ser({0: self.ONE}, 0, BIG)
        y1 = self.V['y1']
        invh = Ser({k: y1**k for k in range(self.ncap + 1)}, 0, self.ncap)
        hser = Ser({0: self.ONE, 1: -y1}, 0, BIG)
        Dchi = self.add(one, self.D(chi))
        t1 = self.D(self.mul(Dchi, invh))
        t2 = self.dy(self.mul(hser, self.dy(chi, 'y1')), 'y1')
        t3 = self.dy(self.mul(hser, self.dy(chi, 'y2')), 'y2')
        return self.add(t1, t2, t3)

    def hw_series(self, F, G, consts, w0, free_order4=False):
        """h(F, G) and w(F, G) as series; consts: name -> mpoly (h_i0, l_ij); h_ij (j >= 1) from div B = 0."""
        f = self.sub(F, Ser({0: self.ONE}, 0, BIG))
        assert self.get(f, 0).is_zero() and self.get(G, 0).is_zero()
        f.v, G = 1, Ser(dict(G.c), 1, G.p)
        f.c.pop(0, None)
        G.c.pop(0, None)
        hval = {}
        for i in range(1, 5):
            hval[(i, 0)] = consts[f'h{i}0']
        for sym, expr in _REL.items():
            i, j = int(sym.name[1]), int(sym.name[2])
            if free_order4 and i + j == 4:
                hval[(i, j)] = consts[sym.name]      # not tied to div B = 0 (weaker hypothesis)
            else:
                hval[(i, j)] = self.sympy_to_mpoly(expr, consts)
        lval = {(int(n[1]), int(n[2])): consts[n] for n in CONSTS if n.startswith('l')}
        assert set(lval) == {(i, j) for i in range(4) for j in range(4) if 1 <= i + j <= 3}
        # powers
        fp = {0: Ser({0: self.ONE}, 0, BIG)}
        Gp = {0: Ser({0: self.ONE}, 0, BIG)}
        for k in range(1, 5):
            fp[k] = self.mul(fp[k - 1], f)
            Gp[k] = self.mul(Gp[k - 1], G)
        hs = []
        for (i, j), val in hval.items():
            if i + j <= 4 and not val.is_zero():
                hs.append(self.scale(self.mul(fp[i], Gp[j]), val * fmpq(1, factorial(i) * factorial(j))))
        hS = self.add(*hs) if hs else Ser({}, 1, BIG)
        Ls = []
        for (i, j), val in lval.items():
            if not val.is_zero():
                Ls.append(self.scale(self.mul(fp[i], Gp[j]), val * fmpq(1, factorial(i) * factorial(j))))
        L = self.add(*Ls) if Ls else Ser({}, 1, BIG)
        expL = Ser({0: self.ONE}, 0, BIG)
        Lk = Ser({0: self.ONE}, 0, BIG)
        for k in range(1, 5):
            Lk = self.mul(Lk, L)
            expL = self.add(expL, self.scale(Lk, self.const(fmpq(1, factorial(k)))))
        wS = self.scale(expL, w0)
        return hS, wS

    def sympy_to_mpoly(self, expr, consts):
        poly = sp.Poly(expr, *sorted(expr.free_symbols, key=lambda s: s.name)) if expr.free_symbols else None
        if poly is None:
            return self.const(fmpq(sp.Rational(expr).p, sp.Rational(expr).q))
        out = self.Z
        for monom, cf in poly.terms():
            term = self.const(fmpq(int(sp.Rational(cf).p), int(sp.Rational(cf).q)))
            for g, e in zip(poly.gens, monom):
                for _ in range(e):
                    term = self.red(term * consts[g.name])
            out += term
        return out

    # ---------------------------------------------------------------- linear algebra over Q or Q(t)
    def fmul(self, a, b):
        r = a * b
        return r % self.mq if self.mq is not None else r

    def finv(self, a):
        if self.mq is None:
            assert a.degree() == 0
            return fmpq_poly([1 / a[0]])
        g, s_, _ = a.xgcd(self.mq)
        assert g.degree() == 0 and not g.is_zero()
        return (s_ * fmpq_poly([1 / g[0]])) % self.mq

    def linear_rows(self, q, unknowns):
        """q is linear in the unknowns (names); returns {monomial in (x,y1,y2): [coef_u1..coef_uk, const]} with
        entries fmpq_poly in t. Asserts that no other symbol (markers, constants) remains."""
        idx = {n: self.names.index(n) for n in self.names}
        allowed = {'t', 'x', 'y1', 'y2'} | set(unknowns)
        rows = {}
        for exps, cf in q.terms():
            for n in self.names:
                if exps[idx[n]] and n not in allowed:
                    raise ValueError(f'unexpected symbol {n}')
            us = [k for k, n in enumerate(unknowns) if exps[idx[n]]]
            assert len(us) <= 1 and (not us or exps[idx[unknowns[us[0]]]] == 1), 'not linear'
            col = us[0] if us else len(unknowns)
            key = (exps[idx['x']], exps[idx['y1']], exps[idx['y2']])
            row = rows.setdefault(key, [fmpq_poly([]) for _ in range(len(unknowns) + 1)])
            tp = [fmpq(0)] * (exps[idx['t']] + 1)
            tp[-1] = cf
            row[col] = row[col] + fmpq_poly(tp)
        return {k: r for k, r in rows.items() if any(not e.is_zero() for e in r)}

    def rank_solve(self, rows, k, free_values=None):
        """Gaussian elimination. rows: list of [a_1..a_k, c] meaning sum a_i u_i + c = 0.
        Returns (rank of A, rank of [A|c], particular solution or None)."""
        M = [list(r) for r in rows]
        piv_cols = []
        r = 0
        ncol = k + 1
        for col in range(ncol):
            pr = next((i for i in range(r, len(M)) if not M[i][col].is_zero()), None)
            if pr is None:
                continue
            M[r], M[pr] = M[pr], M[r]
            iv = self.finv(M[r][col])
            M[r] = [self.fmul(e, iv) for e in M[r]]
            for i in range(len(M)):
                if i != r and not M[i][col].is_zero():
                    fct = M[i][col]
                    M[i] = [e - self.fmul(fct, er) for e, er in zip(M[i], M[r])]
            piv_cols.append(col)
            r += 1
        rankA = sum(1 for c in piv_cols if c < k)
        rankAug = len(piv_cols)
        sol = None
        if rankA == rankAug:
            free_values = free_values or {}
            sol = [None] * k
            pivots = {c: i for i, c in enumerate(piv_cols)}
            for c in range(k):
                if c not in pivots:
                    sol[c] = free_values.get(c, fmpq_poly([0]))
            for c, i in pivots.items():
                val = -M[i][k]
                for c2 in range(k):
                    if c2 != c and c2 not in pivots and not M[i][c2].is_zero():
                        val = val - self.fmul(M[i][c2], sol[c2])
                sol[c] = val
        return rankA, rankAug, sol


def solve_level(E, chi, n, consts, w0, log, unknown_markers=True):
    """Fix chi_n: Laplace at degree n-2, then the harmonic part from the top harmonic of [W - w]_{n-2}.
    chi: Ser with components 2..n-1 known (p = n-1). Returns the new chi (p = n) and the fields."""
    V = E.V
    chi0 = Ser(dict(chi.c), 2, n)                       # chi_n = 0 for the moment
    R = E.get(E.laplace_residual(chi0), n - 2)
    P = E.lap_inverse(-R, n)
    re, im = E.harm(n)
    chin = P + V['a'] * re + V['b'] * im
    chi1 = Ser(dict(chi.c), 2, n)
    chi1.c[n] = chin
    # sanity: Laplace now holds through degree n-2
    lr = E.laplace_residual(chi1)
    for k in range(0, n - 1):
        assert E.get(lr, k).is_zero(), ('Laplace', n, k)
    F, G, H, W = E.fields(chi1)
    hS, wS = E.hw_series(F, G, consts, w0)
    EW = E.sub(W, wS)
    q = E.get(EW, n - 2)
    al, be = E.top_harmonic(q, n - 2)
    # linear in a, b with rational coefficients, no derivative markers
    for expr in (al, be):
        for mk in ('da', 'db', 'dda', 'ddb', 'ddda', 'dddb'):
            assert expr.derivative(mk).is_zero(), ('derivative of c_n in W_{n-2}', mk)
    M = [[expr.derivative('a'), expr.derivative('b')] for expr in (al, be)]
    for row in M:
        for e in row:
            assert e.is_constant(), 'c_n coefficient not constant'
            assert e.derivative('a').is_zero() and e.derivative('b').is_zero()
    rhs = [-(expr - M[i][0] * V['a'] - M[i][1] * V['b']) for i, expr in enumerate((al, be))]
    m11, m12 = [fmpq(e.to_dict().get((0,) * len(E.names), 0)) for e in M[0]]
    m21, m22 = [fmpq(e.to_dict().get((0,) * len(E.names), 0)) for e in M[1]]
    det = m11 * m22 - m12 * m21
    assert det != 0
    sa = (rhs[0] * m22 - rhs[1] * m12) * (1 / det)
    sb = (-rhs[0] * m21 + rhs[1] * m11) * (1 / det)
    log(f'  level {n}: c_{n} coefficient matrix [[{m11}, {m12}], [{m21}, {m22}]] (det {det})')
    chin = P + sa * re + sb * im
    chi2 = Ser(dict(chi.c), 2, n)
    chi2.c[n] = E.red(chin)
    return chi2


def run_levels(E, chi2poly, consts, plan, log, free_order4=False):
    """Level by level. plan: {n: (unknowns, mode)} for n = 3..nmax; mode 'solve' substitutes a particular solution
    (free unknowns set by plan[n][2] if given) and continues; 'stop' records the system and stops.
    Returns dict with W_0, [H - h]_1 and, per level, (rank A, rank [A|c], number of equations, solution)."""
    out = {}
    chi = Ser({2: chi2poly}, 2, 2)
    t0 = time.time()
    F, G, H, W = E.fields(chi)
    w0 = E.get(W, 0)
    out['w0'] = w0
    hS, wS = E.hw_series(F, G, consts, w0, free_order4)
    out['EH1'] = E.get(E.sub(H, hS), 1)
    log(f'  level 2: W_0 = {w0};  [H - h]_1 = {out["EH1"]}')
    for n in sorted(plan):
        unknowns, mode = plan[n][0], plan[n][1]
        free = plan[n][2] if len(plan[n]) > 2 else None
        chin = solve_level(E, chi, n, consts, w0, log)
        F, G, H, W = E.fields(chin)
        hS, wS = E.hw_series(F, G, consts, w0, free_order4)
        EW = E.get(E.sub(W, wS), n - 2)
        EH = E.get(E.sub(H, hS), n - 1)
        rows = E.linear_rows(EW, unknowns)
        rowsH = E.linear_rows(EH, unknowns)
        allrows = [('W',) + k for k in rows] + [('H',) + k for k in rowsH]
        mat = [rows[k] for k in rows] + [rowsH[k] for k in rowsH]
        rA, rAug, sol = E.rank_solve(mat, len(unknowns), free)
        rec = dict(unknowns=unknowns, nW=len(rows), nH=len(rowsH), rankA=rA, rankAug=rAug, sol=sol,
                   rows=mat, keys=allrows, prec=(F.p, G.p, H.p, W.p), EW=EW, EH=EH, chi=chin,
                   rawW=len(E.get(W, n - 2)), rawH=len(E.get(H, n - 1)),
                   rawh=len(E.get(hS, n - 1)), raww=len(E.get(wS, n - 2)),
                   rowsW=[rows[k] for k in rows], rowsH=[rowsH[k] for k in rowsH])
        out[n] = rec
        log(f'  level {n}: precisions F {F.p} G {G.p} H {H.p} W {W.p}; equations: {len(rows)} from [W - w]_{n-2}, '
            f'{len(rowsH)} from [H - h]_{n-1}; unknowns {unknowns}: rank {rA}, augmented rank {rAug}; '
            f'{time.time() - t0:.1f} s')
        if mode == 'stop':
            break
        if rA != rAug:
            log(f'  level {n}: INCONSISTENT, stop')
            break
        for u, val in zip(unknowns, sol):
            consts[u] = E.from_tpoly(val)
        # recompute chi_n with the solved constants (c_n may depend on them)
        chi = solve_level(E, chi, n, consts, w0, lambda *a: None)
    return out
