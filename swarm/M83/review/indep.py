# Last updated 2026-11-24 11:12 by the referee of M83 (Claude Opus 5.5)
"""Referee of M83: an independent chart transform (not chartlib.toric_transform) from the EXACT rows over Q[t]
(chart72Q.py JSON), and Singular input for (T1)/corner checks. Charts given by the inverse map: each jet unknown
x_i = prod_j V_j^A[i][j]; rows are multiplied by the boundary-variable monomial that makes them polynomials without
a monomial factor in the boundary variables (shifts from the support over Q[t])."""
import json, sys
from fractions import Fraction
JET = ['a2v', 'a3v', 's1v', 'nr2', 'nr3']
def load(path):
    E = json.load(open(path)); rows = []; guard = {}
    for p_ in E['polys']:
        d = {}
        for k, e, c in p_['terms']:
            key = (int(k), tuple(e[:5])); d[key] = d.get(key, 0) + Fraction(c)
        if p_['label'] == 'inv':
            guard = {k: c for (k, e), c in d.items() if any(e)}   # zt*nr2*g(t): coefficient by t-power
            continue
        rows.append({a: v for a, v in d.items() if v})
    return rows, guard
def parse_chart(s):
    # 'V=T,U,Y,W,V2;bd=T,U,Y;a2v=W*T^-2;...'
    d = dict(x.split('=', 1) for x in s.split(';'))
    V = d['V'].split(','); bd = d['bd'].split(',')
    A = []
    for n in JET:
        e = [0] * len(V)
        for f in d[n].split('*'):
            if f in ('1', ''): continue
            b, _, a = f.partition('^'); e[V.index(b)] += int(a) if a else 1
        A.append(e)
    return V, bd, A
def transform(rows, V, bd, A):
    out = []
    for r in rows:
        tr = {}
        for (k, e), c in r.items():
            u = [sum(A[i][j] * e[i] for i in range(5)) for j in range(len(V))]
            tr[(k, tuple(u))] = c
        sh = [min(u[j] for (_, u) in tr) if V[j] in bd else 0 for j in range(len(V))]
        res = {}
        for (k, u), c in tr.items():
            uu = tuple(u[j] - sh[j] for j in range(len(V)))
            assert min(uu) >= 0, ('negative exponent', V, uu)
            res[(k, uu)] = c
        out.append(res)
    return out
def modp(c, P):
    return c.numerator * pow(c.denominator, -1, P) % P
def sing_poly(r, V, P=None, drop=lambda u: False):
    terms = []
    for (k, u), c in r.items():
        if drop(u): continue
        cs = str(modp(c, P)) if P else '(%s)' % c
        m = ''.join('*%s^%d' % (n, a) for n, a in zip(V, u) if a) + ('*t^%d' % k if k else '')
        terms.append(cs + m)
    return '+'.join(terms) if terms else '0'
def guard_poly(guard, P=None):
    return '+'.join(('%d' % modp(c, P) if P else '(%s)' % c) + ('*t^%d' % k if k else '') for k, c in guard.items())
