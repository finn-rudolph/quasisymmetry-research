"""Referee's own chart library for the X84 continuation (5 Dec). No lane code imported.

Rows: the referee engine review/eng.py (raw X64 / X73 rows, own Frenet dictionary; first review).
Everything here (truncated ring, charts, scaled jets, normal solves) is written for this review.

A chart at a fixed valuation: t = q^N, x = X q^(-M), D = q^(-K) E with E a derivation of the valuation ring.
Scaled jets J_k(f) = q^(K k) D^k f satisfy J_{k+1} = E J_k - K k lam J_k with lam = E q / q.
A raw monomial t^i x^a with total jet order j carries q^(N i - M a - K j); each row is divided by its least power.
Units are symbols with inverse symbols (u * iu = 1 is reduced); small symbols carry positive weights and every
product is truncated above `order` in the weighted degree.
"""
import sys
from collections import defaultdict
from pathlib import Path
from flint import fmpq, fmpq_mpoly_ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import eng  # noqa: E402

PROFILES = ["b"] + eng.PROF
JETNAMES = [f"c{k}" for k in range(eng.JM)] + [f"d{k}" for k in range(eng.JM)]
ROWNAMES = ["C3", "W11", "W30", "W31", "H30", "H31", "H32", "H33", "H40", "H41", "H42", "H43", "H44"]
_ROWS = {}


def raw_table(name):
    """[(i, a, j, jet monomial, profile monomial, coefficient)] of the referee-engine row"""
    if not _ROWS:
        _ROWS.update({k: p for k, (p, top) in eng.rows().items()})
    out = []
    for ex, co in _ROWS[name].terms():
        dd = dict(zip(eng.NAMES, ex))
        jm = tuple((v, dd[v]) for v in JETNAMES if dd[v])
        j = sum(int(v[1:]) * e for v, e in jm)
        pm = tuple((v, dd[v]) for v in PROFILES if dd[v])
        out.append((dd["t"], dd["x"], j, jm, pm, co))
    return out


class TR:
    def __init__(self, units, small, params, order):
        names = []
        for u in units:
            names += [u, "i" + u]
        names += list(small) + list(params)
        self.names = names
        self.ctx = fmpq_mpoly_ctx.get(tuple(names))
        self.g = dict(zip(names, self.ctx.gens()))
        self.units = list(units)
        self.small = dict(small)
        self.pairs = [(names.index(u), names.index("i" + u)) for u in units]
        self.wix = [(names.index(s), w) for s, w in small.items()]
        self.order = order
        self.zero = self.ctx.constant(0)
        self.one = self.ctx.constant(1)

    def weight(self, e):
        return sum(e[i] * w for i, w in self.wix)

    def red(self, f, order=None):
        order = self.order if order is None else order
        acc = defaultdict(lambda: fmpq(0))
        for e, c in f.terms():
            if self.weight(e) > order:
                continue
            m = list(e)
            for i, j in self.pairs:
                k = min(m[i], m[j])
                m[i] -= k
                m[j] -= k
            acc[tuple(m)] += c
        return self.ctx.from_dict({k: v for k, v in acc.items() if v != 0})

    def mul(self, a, b):
        return self.red(a * b)

    def part(self, f, w):
        """weighted-homogeneous part of degree w"""
        return self.ctx.from_dict({e: c for e, c in f.terms() if self.weight(e) == w})

    def low(self, f):
        """least weight present and its part (None if f = 0)"""
        ws = sorted({self.weight(e) for e, c in f.terms()})
        return (ws[0], self.part(f, ws[0])) if ws else (None, None)

    def inv_monomial(self, f):
        """inverse of a single unit monomial"""
        f = self.red(f)
        terms = list(f.terms())
        assert len(terms) == 1, ("not a monomial", f)
        e, c = terms[0]
        m = [0] * len(self.names)
        for i, j in self.pairs:
            m[i], m[j] = e[j], e[i]
        for k, n in enumerate(self.names):
            if n not in self.units and not (n.startswith("i") and n[1:] in self.units):
                assert e[k] == 0, ("non-unit factor", n, f)
        return self.ctx.from_dict({tuple(m): 1 / c})

    def subs(self, f, repl):
        """substitute truncated polynomials for some variables (small ones, or anything)"""
        idx = [(self.names.index(k), v) for k, v in repl.items()]
        groups = defaultdict(dict)
        for e, c in f.terms():
            key = tuple(e[i] for i, _ in idx)
            m = list(e)
            for i, _ in idx:
                m[i] = 0
            groups[key][tuple(m)] = c
        powcache = {}

        def pw(k, n):
            if (k, n) not in powcache:
                powcache[(k, n)] = self.one if n == 0 else self.mul(pw(k, n - 1), idx[k][1])
            return powcache[(k, n)]
        out = self.zero
        for key, d in groups.items():
            term = self.ctx.from_dict(d)
            for k, n in enumerate(key):
                if n:
                    term = self.mul(term, pw(k, n))
            out += term
        return self.red(out)

    def coeff(self, f, var, k):
        i = self.names.index(var)
        return self.ctx.from_dict({tuple(0 if n == i else x for n, x in enumerate(e)): c
                                   for e, c in f.terms() if e[i] == k})


class Chart:
    """Fixed-valuation chart. field: name -> E(name) (filled by the caller; inverses added here)."""

    def __init__(self, ring, N, M, K, prof):
        self.r, self.N, self.M, self.K, self.prof = ring, N, M, K, prof
        self.field = {}
        self.jets = None

    def put(self, name, val):
        r = self.r
        self.field[name] = r.red(val)
        if name in r.units:
            self.field["i" + name] = r.red(-self.field[name] * r.g["i" + name] ** 2)

    def E(self, f):
        r = self.r
        out = r.zero
        for v, val in self.field.items():
            if val == 0:
                continue
            df = f.derivative(v)
            if df != 0:
                out += r.red(df * val)
        return r.red(out)

    def build_jets(self, c, d, lam, kmax=6):
        """scaled jets of c and d; lam = E q / q"""
        r = self.r
        jets = {}
        for name, f in (("c", c), ("d", d)):
            cur = f
            for k in range(kmax + 1):
                jets[f"{name}{k}"] = cur
                cur = r.red(self.E(cur) - self.K * k * lam * cur)
        self.jets = jets
        return jets

    def row(self, name, order=None):
        r = self.r
        order = r.order if order is None else order
        tab = raw_table(name)
        pw = [self.N * i - self.M * a - self.K * j for i, a, j, jm, pm, co in tab]
        s0 = min(pw)
        q, X = r.g["q"], r.g["X"]
        qw = r.small["q"]
        out = r.zero
        cache = {}
        for (i, a, j, jm, pm, co), s in zip(tab, pw):
            if (s - s0) * qw > order:
                continue
            key = jm
            if key not in cache:
                val = r.one
                for v, e in jm:
                    for _ in range(e):
                        val = r.mul(val, self.jets[v])
                cache[key] = val
            pv = r.one
            for v, e in pm:
                pv = r.red(pv * self.prof[v] ** e)
            out += r.red(co * q ** (s - s0) * X ** a * pv * cache[key])
        return r.red(out)


def solve_linear(r, f, Y):
    """f linear in the symbol Y with a unit weight-0 leading coefficient; returns the truncated root"""
    i = r.names.index(Y)
    assert all(e[i] <= 1 for e, c in f.terms()), ("not linear", Y)
    a = r.coeff(f, Y, 1)
    b = r.coeff(f, Y, 0)
    a0 = r.part(a, 0)
    ia0 = r.inv_monomial(a0)
    eps = r.red((a - a0) * ia0)
    geo, term = r.one, r.one
    for _ in range(r.order + 1):
        term = r.red(-term * eps)
        if term == 0:
            break
        geo += term
    return r.red(-b * ia0 * geo), a0


def solve_normals(r, rows, unknowns):
    """rows(f_1..f_k) = 0 for small unknowns with an invertible weight-0 Jacobian whose determinant is a unit
    monomial; returns {unknown: truncated series in the remaining variables}"""
    k = len(unknowns)
    origin = {u: r.zero for u in unknowns}
    J = [[r.part(r.subs(f.derivative(u), origin), 0) for u in unknowns] for f in rows]
    assert k == 2
    det = r.red(J[0][0] * J[1][1] - J[0][1] * J[1][0])
    idet = r.inv_monomial(det)
    inv = [[r.red(J[1][1] * idet), r.red(-J[0][1] * idet)], [r.red(-J[1][0] * idet), r.red(J[0][0] * idet)]]
    sol = {u: r.zero for u in unknowns}
    for it in range(r.order + 1):
        res = [r.subs(f, sol) for f in rows]
        if all(x == 0 for x in res):
            break
        w = min(r.low(x)[0] for x in res if x != 0)
        parts = [r.part(x, w) for x in res]
        for a, u in enumerate(unknowns):
            sol[u] = r.red(sol[u] - sum((inv[a][b] * parts[b] for b in range(k)), r.zero))
    res = [r.subs(f, sol) for f in rows]
    assert all(x == 0 for x in res)
    return sol, det
