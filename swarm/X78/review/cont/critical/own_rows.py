"""Referee's own critical-scale rows (bounded centre, E = tD), built only from the raw rows
swarm/X64/lane/polys/C3.txt and swarm/X73/brief/res_L45.json.  No lane code is imported.

Frenet dictionary (first referee, REVIEW.md 'Evidence terms'): K0=Kb0=t^(-1/2), u0=ub0=t^(1/2),
g0=(x+b t) t^(-1/2), gb0=(x-b t) t^(-1/2), Q0=c, Qb0=d, Q_{j+1}=(D+2(bt-c+d))Q_j, Qb_{j+1}=(D-2(bt-c+d))Qb_j,
Dt=2t(c+d-x), Dx=hF-x^2+2bt(c-d)-b^2t^2.  With E=tD and q_j=t^j Q_j:
  q_{j+1} = E q_j - 2 j t (c+d-x) q_j +- 2 t (b t - c + d) q_j.
Normalized row = t^(top/2) * row, top = max over collected monomials of (kappa weight + 2 * jet index sum).

Phase 1: jet ring (c_k=E^k c, d_k=E^k d independent).  Solve C3 for d_2 and the trace row L4_W11 (after
d_2, d_3=E d_2) for c_3 as Taylor polynomials in t (through t^TMAX).
Phase 2: free ring (t,x,b,params,c,C=1/c,d,D=1/d,U,V,Z) with the induced derivation; every row = p + t q + t^2 h.
"""
import json
from collections import defaultdict
from fractions import Fraction
from math import comb
from pathlib import Path
import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx

ROOT = Path(__import__('os').environ.get('REPO', '.') + '')
TMAX = 2
JM = 8


def load_raw():
    rows = {}
    expr = sp.sympify((ROOT / 'swarm/X64/lane/polys/C3.txt').read_text().replace('^', '**'))
    poly = sp.Poly(sp.expand(expr))
    gens = [str(g) for g in poly.gens]
    rows['C3'] = [(Fraction(int(sp.Rational(c).p), int(sp.Rational(c).q)), {gens[i]: e for i, e in enumerate(m) if e})
                  for m, c in poly.terms()]
    for name, tl in json.loads((ROOT / 'swarm/X73/brief/res_L45.json').read_text()).items():
        rows[name] = [(Fraction(n, d), dict(f)) for n, d, f in tl]
    return rows


RAW = load_raw()
FRAME = {'K0', 'Kb0', 'u0', 'ub0', 'g0', 'gb0', 'I'}
PARAMS = sorted({v for tl in RAW.values() for _, m in tl for v in m
                 if v not in FRAME and not (v.startswith('Q'))})


def pol(n, j, v):
    """coefficient of s^v in (1+s)^j (1-s)^(n-j)"""
    s = sp.Symbol('s')
    return int(sp.Poly(sp.expand((1 + s)**j * (1 - s)**(n - j)), s).coeff_monomial(s**v))


def combo(name):
    """list of (factor, raw row) for my named rows"""
    if name in ('C3', 'L4_W11'):
        return [(1, name)]
    typ, n, v = name[0], int(name[1]), int(name[2])
    level = n + (2 if typ == 'W' else 1)
    js = range(1, n) if typ == 'W' else range(n + 1)
    return [(pol(n, j, v), f'L{level}_{typ}{j}{n-j}') for j in js]


def collected(name):
    """dict key=(weight, xpow, bpow, jets tuple, params tuple) -> Fraction; I stripped (asserted power)."""
    out = defaultdict(Fraction)
    ipows = set()
    for fac, rn in combo(name):
        if fac == 0:
            continue
        for c, m in RAW[rn]:
            m = dict(m)
            ipows.add(m.pop('I', 0))
            ng, ngb = m.pop('g0', 0), m.pop('gb0', 0)
            kw = m.pop('K0', 0) + m.pop('Kb0', 0) - m.pop('u0', 0) - m.pop('ub0', 0) + ng + ngb
            jets = tuple(sorted((k, e) for k, e in m.items() if k.startswith('Q')))
            pars = tuple(sorted((k, e) for k, e in m.items() if not k.startswith('Q')))
            jw = 2 * sum(int(k.lstrip('Qb')) * e for k, e in jets)
            # (x+bt)^ng (x-bt)^ngb = sum_{l,j} C(ng,l)C(ngb,j)(-1)^j x^(ng+ngb-l-j) (bt)^(l+j)
            for l in range(ng + 1):
                for j in range(ngb + 1):
                    p = l + j
                    out[kw - 2 * p + jw, ng + ngb - p, p, jets, pars] += fac * c * comb(ng, l) * comb(ngb, j) * (-1)**j
    assert len(ipows) == 1, (name, ipows)
    out = {k: v for k, v in out.items() if v}
    return out, ipows.pop()


class Engine:
    def __init__(self):
        jn = [f'c{k}' for k in range(JM)] + [f'd{k}' for k in range(JM)]
        self.names = ['t', 'x', 'b'] + PARAMS + jn + ['ic', 'id']
        self.R = fmpq_mpoly_ctx.get(tuple(self.names))
        self.G = dict(zip(self.names, self.R.gens()))
        self.ix = {n: i for i, n in enumerate(self.names)}
        G = self.G
        self.zero, self.one = self.R.constant(0), self.R.constant(1)
        t, x, b = G['t'], G['x'], G['b']
        self.Et = 2 * t**2 * (G['c0'] + G['d0'] - x)
        self.Ex = t * (G['hF'] - x**2) + 2 * b * t**2 * (G['c0'] - G['d0']) - b**2 * t**3
        # jet-ring derivation
        self.jfield = {'t': self.Et, 'x': self.Ex, 'ic': -G['ic']**2 * G['c1'], 'id': -G['id']**2 * G['d1']}
        for k in range(JM - 1):
            self.jfield[f'c{k}'] = G[f'c{k+1}']
            self.jfield[f'd{k}'] = G[f'd{k+1}']

    def red(self, f):
        """truncate t-degree > TMAX and cancel c0*ic, d0*id"""
        it, ic0, iic, id0, iid = (self.ix[k] for k in ('t', 'c0', 'ic', 'd0', 'id'))
        st = defaultdict(lambda: fmpq(0))
        for e, co in f.terms():
            if e[it] > TMAX:
                continue
            v = list(e)
            for a, bb in ((ic0, iic), (id0, iid)):
                n = min(v[a], v[bb]); v[a] -= n; v[bb] -= n
            st[tuple(v)] += co
        return self.R.from_dict({e: c for e, c in st.items() if c})

    def apply(self, f, field):
        out = self.zero
        for k, v in field.items():
            df = f.derivative(self.ix[k])
            if df != 0:
                out += df * v
        return self.red(out)

    def jets(self, field, jmax):
        G = self.G
        t, x, b = G['t'], G['x'], G['b']
        q, qb = {0: G['c0']}, {0: G['d0']}
        tw = 2 * t * (b * t - G['c0'] + G['d0'])
        for j in range(jmax):
            base = -2 * j * t * (G['c0'] + G['d0'] - x)
            q[j + 1] = self.red(self.apply(q[j], field) + (base + tw) * q[j])
            qb[j + 1] = self.red(self.apply(qb[j], field) + (base - tw) * qb[j])
        return q, qb

    def row(self, name, q, qb):
        coll, ipow = collected(name)
        top = max(k[0] for k in coll)
        G = self.G
        out = self.zero
        cache = {}
        for (w, xp, bp, jets, pars), c in coll.items():
            gap = top - w
            assert gap % 2 == 0 and gap >= 0
            if gap // 2 > TMAX:
                continue
            if jets not in cache:
                f = self.one
                for k, e in jets:
                    j = int(k.lstrip('Qb'))
                    f = self.red(f * (qb[j] if k.startswith('Qb') else q[j])**e)
                cache[jets] = f
            mono = fmpq(c.numerator, c.denominator) * G['t']**(gap // 2) * G['x']**xp * G['b']**bp
            for k, e in pars:
                mono *= G[k]**e
            out += self.red(mono * cache[jets])
        return self.red(out), top, ipow

    def solve_linear(self, f, var):
        """f = alpha*var + beta (asserted linear); return -beta/alpha as Taylor poly in t, with alpha_0 = k*c0 or k*d0."""
        i = self.ix[var]
        alpha = f.derivative(i)
        assert alpha.derivative(i) == 0, var
        beta = self.red(f - alpha * self.G[var])
        # alpha = a0 + t a1 + t^2 a2
        it = self.ix['t']
        parts = defaultdict(lambda: self.zero)
        for e, co in alpha.terms():
            v = list(e); k = v[it]; v[it] = 0
            parts[k] += self.R.from_dict({tuple(v): co})
        a0 = parts[0]
        terms = list(a0.terms())
        assert len(terms) == 1, ('pivot not a monomial', a0)
        (e0, k0), = terms
        nz = [self.names[j] for j, n in enumerate(e0) if n]
        assert nz in (['c0'], ['d0']) and e0[self.ix[nz[0]]] == 1, (nz, e0)
        inv0 = self.G['i' + nz[0][0]] / k0
        # 1/alpha = inv0 * sum_k (-(alpha-a0)*inv0)^k
        delta = self.red((alpha - a0) * inv0)
        inv = self.one; pw = self.one
        for _ in range(TMAX):
            pw = self.red(-pw * delta)
            inv += pw
        inv = self.red(inv * inv0)
        return self.red(-beta * inv), k0, nz[0]

    def build(self):
        G = self.G
        q, qb = self.jets(self.jfield, 3)
        C3, _, _ = self.row('C3', q, qb)
        used = {n for n in self.names if C3.derivative(self.ix[n]) != 0}
        assert not used & {'c3', 'd3', 'c4', 'd4'}, used
        d2s, k1, v1 = self.solve_linear(C3, 'd2')
        assert not d2s.derivative(self.ix['d2'])
        W11, _, _ = self.row('L4_W11', q, qb)

        def sub_d2(f):
            gens = list(self.R.gens()); gens[self.ix['d2']] = d2s
            return self.red(f.compose(*gens))
        d3s = sub_d2(self.apply(d2s, self.jfield))
        gens = list(self.R.gens()); gens[self.ix['d2']] = d2s; gens[self.ix['d3']] = d3s
        W11s = self.red(W11.compose(*gens))
        used = {n for n in self.names if W11s.derivative(self.ix[n]) != 0}
        assert not used & {'d2', 'd3', 'c4', 'd4'}, used
        c3s, k2, v2 = self.solve_linear(W11s, 'c3')
        self.pivots = ((k1, v1), (k2, v2))
        # free-ring derivation
        self.ffield = {'t': self.Et, 'x': self.Ex, 'ic': -G['ic']**2 * G['c1'], 'id': -G['id']**2 * G['d1'],
                       'c0': G['c1'], 'd0': G['d1'], 'c1': G['c2'], 'd1': d2s, 'c2': c3s}
        for v in ('c3', 'd2', 'd3'):
            assert all(f.derivative(self.ix[v]) == 0 for f in self.ffield.values())
        self.fq, self.fqb = self.jets(self.ffield, 6)
        # consistency: C3 and W11 vanish in the free ring through t^TMAX
        for nm in ('C3', 'L4_W11'):
            f, _, _ = self.row(nm, self.fq, self.fqb)
            assert f == 0, nm
        return self

    def free_row(self, name):
        f, top, ip = self.row(name, self.fq, self.fqb)
        return f, top, ip

    def layers(self, f):
        """split p + t q + t^2 h"""
        it = self.ix['t']
        parts = [defaultdict(fmpq) for _ in range(TMAX + 1)]
        for e, co in f.terms():
            v = list(e); k = v[it]; v[it] = 0
            parts[k][tuple(v)] += co
        return [self.R.from_dict(dict(p)) for p in parts]


if __name__ == '__main__':
    import time
    t0 = time.time()
    E = Engine().build()
    print('params', PARAMS)
    print('pivots', E.pivots, 'build', round(time.time() - t0, 1), 's', flush=True)
    for nm in ('H30', 'H31', 'H32', 'H33', 'W30', 'W31', 'H40', 'H41', 'H42', 'H43', 'H44'):
        f, top, ip = E.free_row(nm)
        p, q, h = E.layers(f)
        print(nm, 'top', top, 'I^', ip, 'terms', len(p), len(q), len(h), flush=True)
    print('time', round(time.time() - t0, 1))
