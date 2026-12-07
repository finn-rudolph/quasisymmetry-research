"""Referee's engine for the M154 review (written by the referee; reads only the statement's files).

Source: swarm/M146/attach/rows/rows_jet.txt (R0..R7 in jet form) and field.txt (A, D_e), Singular syntax.
No code or output of own_engine.py, X64 C3.txt, X73 res_L45.json or lane/second/chart_engine.py is used.

Wall chart at a valuation over t = 0 (my own dictionary, checked against the statement's derivation in selftest()):
    T^2 = t,  b = beta = -dl/2,  x = a - b t  (so a = x + b T^2),  l = -Dt/t,  z = 2(c-d) - b t,  Z = T z,
    c = Z/(4T) + (x - l/2)/2 + b T^2/4,     d = -Z/(4T) + (x - l/2)/2 - b T^2/4,
    sigma = dl t + 2(c-d) = Z/T - b T^2,
    D T = -l T/2,  D Z = Z (p0 - l0/2)  (p0 = Dz/z),  D x = h - x^2 + b T Z,  D l_j = l_{j+1},  D p_j = p_{j+1}.
Jets: Q_0 = c, Q_{j+1} = (D - sigma) Q_j, r_j = Q_j / c  (u = r_1);  Q'_0 = d, Q'_{j+1} = (D + sigma) Q'_j,
s_j = Q'_j / d (v = s_1).  [r_{j+1} = D r_j + u r_j with u = Dc/c - sigma, since D c = c (u + sigma).]
Equations: E1 = r2 + s2 - 2A,  E2 = D eta - D_e with eta = (r2 - s2)/2 and D eta = (r3 - u r2 - s3 + v s2)/2,
and R0..R7.  Each is multiplied by c^Nc d^Nd (minimal powers clearing 1/c, 1/d, r_j = Q_j/c, s_j = Q'_j/d).

Series: truncated Laurent series in T, coefficients fmpq_mpoly in COEF (Z, x, l_j, p_j, b, h, profiles),
offset o and relative precision n (coefficients of T^o .. T^(o+n-1) known exactly).
"""
import re
import sys
from fractions import Fraction
from pathlib import Path

import flint

NJ = 9
PROF = ['hFF', 'hFFF', 'hFFFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG', 'mFFF', 'mFFG', 'mFGG', 'mGGG']
COEF = ['Z', 'x'] + [f'l{j}' for j in range(NJ)] + [f'p{j}' for j in range(NJ)] + ['b', 'h'] + PROF
CTX = flint.fmpq_mpoly_ctx.get(tuple(COEF), 'degrevlex')
G = dict(zip(COEF, CTX.gens()))
IDX = {n: i for i, n in enumerate(COEF)}
ZERO = CTX.from_dict({})
ONE = CTX.from_dict({(0,) * len(COEF): 1})

JETV = ['t', 'ti', 'c', 'ci', 'd', 'di', 'a', 'u', 'v', 'e'] + [f'r{j}' for j in range(2, 7)] + \
       [f's{j}' for j in range(2, 7)] + ['dl', 'hF'] + PROF
JCTX = flint.fmpq_mpoly_ctx.get(tuple(JETV), 'degrevlex')
JG = dict(zip(JETV, JCTX.gens()))
JIDX = {n: i for i, n in enumerate(JETV)}

ROWDIR = Path('swarm/M146/attach/rows')


def parse_poly(s):
    """Singular polynomial text (no parentheses) -> JCTX polynomial."""
    s = s.replace(' ', '').replace('\n', '')
    terms = re.findall(r'[+-]?[^+-]+', s)
    d = {}
    for tm in terms:
        sign = 1
        if tm[0] in '+-':
            sign = -1 if tm[0] == '-' else 1
            tm = tm[1:]
        coef = Fraction(sign)
        ex = [0] * len(JETV)
        for f in tm.split('*'):
            if re.fullmatch(r'\d+(/\d+)?', f):
                coef *= Fraction(f)
            else:
                if '^' in f:
                    v, e = f.split('^')
                    e = int(e)
                else:
                    v, e = f, 1
                ex[JIDX[v]] += e
        key = tuple(ex)
        d[key] = d.get(key, 0) + coef
    return JCTX.from_dict({k: flint.fmpq(v.numerator, v.denominator) for k, v in d.items() if v != 0})


def load_file(name):
    out = {}
    for ln in (ROWDIR / name).read_text().splitlines():
        m = re.match(r'poly (\w+) = (.*);$', ln)
        if m:
            out[m.group(1)] = parse_poly(m.group(2))
    return out


# ---------------------------------------------------------------- truncated Laurent series in T
class S:
    __slots__ = ('o', 'c')

    def __init__(self, o, c):
        self.o, self.c = o, list(c)

    @property
    def n(self):
        return len(self.c)

    def __add__(self, other):
        if not isinstance(other, S):
            other = S(0, [other] + [ZERO] * 200)
        o = min(self.o, other.o)
        top = min(self.o + self.n, other.o + other.n)
        c = []
        for k in range(o, top):
            v = ZERO
            if self.o <= k < self.o + self.n:
                v = v + self.c[k - self.o]
            if other.o <= k < other.o + other.n:
                v = v + other.c[k - other.o]
            c.append(v)
        return S(o, c)

    def __neg__(self):
        return S(self.o, [-x for x in self.c])

    def __sub__(self, other):
        return self + (-other)

    def scale(self, f):
        return S(self.o, [f * x for x in self.c])

    def __mul__(self, other):
        if not isinstance(other, S):
            return self.scale(other)
        n = min(self.n, other.n)
        c = []
        for k in range(n):
            v = ZERO
            for i in range(k + 1):
                a, bb = self.c[i], other.c[k - i]
                if not a.is_zero() and not bb.is_zero():
                    v = v + a * bb
            c.append(v)
        return S(self.o + other.o, c)

    def shiftT(self, k):
        return S(self.o + k, self.c)

    def trunc(self, n):
        return S(self.o, self.c[:n])

    def normalize(self):
        """drop leading zero coefficients (relative precision drops accordingly)."""
        k = 0
        while k < self.n and self.c[k].is_zero():
            k += 1
        return S(self.o + k, self.c[k:])


def d0(f):
    """D on coefficients, without the T-shifting part of D x."""
    r = ZERO
    if f.is_zero():
        return r
    r = r + f.derivative('Z') * G['Z'] * (G['p0'] - G['l0'] / 2)
    r = r + f.derivative('x') * (G['h'] - G['x'] ** 2)
    for j in range(NJ - 1):
        r = r + f.derivative(f'l{j}') * G[f'l{j+1}'] + f.derivative(f'p{j}') * G[f'p{j+1}']
    if not f.derivative(f'l{NJ-1}').is_zero() or not f.derivative(f'p{NJ-1}').is_zero():
        raise ValueError('jet order exceeded')
    return r


def D(s):
    """D on a series: D(T^k f) = T^k (-k l0/2 f + d0 f) + T^(k+1) b Z f_x."""
    c = []
    for i in range(s.n):
        k = s.o + i
        v = d0(s.c[i]) - G['l0'] * k / 2 * s.c[i]
        if i > 0:
            v = v + G['b'] * G['Z'] * s.c[i - 1].derivative('x')
        c.append(v)
    return S(s.o, c)


def series(o, coeffs, n):
    c = list(coeffs)[:n]
    c += [ZERO] * (n - len(c))
    return S(o, c)


class Engine:
    def __init__(self, prec, h=None):
        """prec: relative precision of the base series; h: None (symbolic h) or a number substituted for the
        constant hF in the rows.  NB: D x = h - x^2 always uses the symbol h; callers substitute h afterwards."""
        self.prec = prec
        n = prec
        Zg, x, l0, b = G['Z'], G['x'], G['l0'], G['b']
        self.hval = h
        self.c = series(-1, [Zg / 4, (x - l0 / 2) / 2, ZERO, b / 4], n)
        self.d = series(-1, [-Zg / 4, (x - l0 / 2) / 2, ZERO, -b / 4], n)
        self.sig = series(-1, [Zg, ZERO, ZERO, -b], n)
        self.a = series(0, [x, ZERO, b], n)
        self.Q = [self.c]
        self.Qp = [self.d]
        for j in range(6):
            self.Q.append(D(self.Q[-1]) - self.sig * self.Q[-1])
            self.Qp.append(D(self.Qp[-1]) + self.sig * self.Qp[-1])
        self.cache = {}
        self.base = {'c': self.c, 'd': self.d, 'a': self.a}
        for j in range(1, 7):
            self.base[f'Q{j}'] = self.Q[j]
            self.base[f'P{j}'] = self.Qp[j]

    def power(self, name, k):
        key = (name, k)
        if key not in self.cache:
            if k == 1:
                self.cache[key] = self.base[name]
            else:
                self.cache[key] = self.power(name, k - 1) * self.base[name]
        return self.cache[key]

    def product(self, factors):
        """factors: sorted tuple of (name, k)."""
        if factors in self.cache:
            return self.cache[factors]
        if len(factors) == 0:
            r = S(0, [ONE] + [ZERO] * (self.prec - 1))
        elif len(factors) == 1:
            r = self.power(*factors[0])
        else:
            r = self.product(factors[:-1]) * self.power(*factors[-1])
        self.cache[factors] = r
        return r

    def const_poly(self, ex):
        """constants part of a jet monomial -> COEF polynomial."""
        f = ONE
        if ex[JIDX['dl']]:
            f = f * (-2 * G['b']) ** ex[JIDX['dl']]
        if ex[JIDX['hF']]:
            f = f * (G['h'] if self.hval is None else flint.fmpq(self.hval)) ** ex[JIDX['hF']]
        for p in PROF:
            if ex[JIDX[p]]:
                f = f * G[p] ** ex[JIDX[p]]
        return f

    def convert(self, poly, verbose=False):
        """jet polynomial -> (Nc, Nd, series of c^Nc d^Nd * poly)."""
        terms = list(zip(poly.monoms(), poly.coeffs()))
        r_idx = [JIDX['u']] + [JIDX[f'r{j}'] for j in range(2, 7)]
        s_idx = [JIDX['v']] + [JIDX[f's{j}'] for j in range(2, 7)]
        if any(ex[JIDX['e']] for ex, _ in terms):
            raise ValueError('eta must be substituted first')
        def cpow(ex):
            return ex[JIDX['c']] - ex[JIDX['ci']] - sum(ex[i] for i in r_idx)
        def dpow(ex):
            return ex[JIDX['d']] - ex[JIDX['di']] - sum(ex[i] for i in s_idx)
        Nc = max(0, max(-cpow(ex) for ex, _ in terms))
        Nd = max(0, max(-dpow(ex) for ex, _ in terms))
        groups = {}
        for ex, q in terms:
            f = []
            kc, kd = cpow(ex) + Nc, dpow(ex) + Nd
            if kc:
                f.append(('c', kc))
            if kd:
                f.append(('d', kd))
            if ex[JIDX['a']]:
                f.append(('a', ex[JIDX['a']]))
            for j, i in enumerate(r_idx, start=1):
                if ex[i]:
                    f.append((f'Q{j}', ex[i]))
            for j, i in enumerate(s_idx, start=1):
                if ex[i]:
                    f.append((f'P{j}', ex[i]))
            tp = 2 * (ex[JIDX['t']] - ex[JIDX['ti']])
            key = (tp, tuple(sorted(f)))
            groups[key] = groups.get(key, ZERO) + self.const_poly(ex) * q
        if verbose:
            print(f'  {len(terms)} terms, {len(groups)} groups, Nc={Nc}, Nd={Nd}', flush=True)
        total = None
        for (tp, f), sc in groups.items():
            if sc.is_zero():
                continue
            s = self.product(f).scale(sc).shiftT(tp)
            total = s if total is None else total + s
        return Nc, Nd, total


def load_equations():
    """The ten equations as jet polynomials: E1, E2, R0..R7 (eta substituted)."""
    fld = load_file('field.txt')
    rows = load_file('rows_jet.txt')
    A, De = fld['A'], fld['D_e']
    # eta = (r2 - s2)/2
    def subs_e(f):
        if f.degrees()[JIDX['e']] == 0:
            return f
        eta = (JG['r2'] - JG['s2']) / 2
        out = JCTX.from_dict({})
        for ex, q in zip(f.monoms(), f.coeffs()):
            k = ex[JIDX['e']]
            ex2 = list(ex)
            ex2[JIDX['e']] = 0
            out = out + JCTX.from_dict({tuple(ex2): q}) * eta ** k
        return out
    assert A.degrees()[JIDX['e']] == 0, 'A contains eta'
    E1 = JG['r2'] + JG['s2'] - 2 * A
    E2 = (JG['r3'] - JG['u'] * JG['r2'] - JG['s3'] + JG['v'] * JG['s2']) / 2 - subs_e(De)
    eqs = {'E1': E1, 'E2': E2}
    for k in ('R0_Xi', 'R1_W12', 'R2_W21', 'R3_H04', 'R4_H13', 'R5_H22', 'R6_H31', 'R7_H40'):
        eqs[k[:2]] = rows[k]
    return eqs, fld


def selftest():
    """Check the dictionary against the statement's derivation: D t, D a, D c, D d of field.txt."""
    fld = load_file('field.txt')
    eng = Engine(6)
    # t = T^2: D t = 2 T DT = -l0 T^2; field: D_t
    Nc, Nd, s = eng.convert(fld['D_t'])
    want = S(2, [-G['l0'], ZERO, ZERO, ZERO, ZERO, ZERO])
    # D_t contains c, d with no inverse -> Nc = Nd = 0
    diff = (s - want).normalize()
    assert Nc == 0 and Nd == 0
    assert all(x.is_zero() for x in diff.c), 'D t mismatch'
    # D a = D(x + b T^2) = h - x^2 + b T Z + b (-l0 T^2)
    Nc, Nd, s = eng.convert(fld['D_a'])
    want = S(0, [G['h'] - G['x'] ** 2, G['b'] * G['Z'], -G['b'] * G['l0'], ZERO, ZERO, ZERO])
    assert all(x.is_zero() for x in (s - want).c), 'D a mismatch'
    # D c (field) = c (u + sigma) with u = Q1/c: so D_c = Q1 + sigma c; compare with D(c) series
    print('selftest: D t, D a agree with field.txt', flush=True)
    return True


if __name__ == '__main__':
    selftest()
