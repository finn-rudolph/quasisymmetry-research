# Last updated 2026-11-26 00:05 by the referee of M86 (Claude Opus 5.5)
"""Referee of M86: an own chart transform (not swarm/M83/work/chartlib.py, not swarm/M86/work/lib86.py).
Rows: the exact rows over Q[t] (swarm/M83/scratch/g6_N10_Q.json, sha256 248c1ead32914174; the inverse row dropped).
A chart is given by its spec string of swarm/M83/work/units.sh (vars, bd, the images of a2v, a3v, s1v, nr2, nr3).
Every row goes to the Laurent monomials of the chart; per row each boundary variable is shifted by its minimal
exponent over the row's support OVER Q (so the chart ideal is the reduction of the integral one). Output: Singular
polynomial strings modulo q in the variables (chart vars, zg, t)."""
import json, hashlib
from fractions import Fraction

QROWS = 'swarm/M83/scratch/g6_N10_Q.json'


def exact_rows():
    raw = open(QROWS, 'rb').read()
    h = hashlib.sha256(raw).hexdigest()[:16]
    E = json.loads(raw)
    rows = []
    for p_ in E['polys']:
        if p_['label'] == 'inv':
            continue
        d = {}
        for k, e, c in p_['terms']:
            key = (int(k), tuple(int(x) for x in e[:5]))
            d[key] = d.get(key, Fraction(0)) + Fraction(c)
        rows.append({a: v for a, v in d.items() if v})
    return rows, h


def parse_spec(spec):
    sp = dict(x.split('=', 1) for x in spec.split(';'))
    V = sp['vars'].split(',')
    bd = sp['bd'].split(',')
    img = []
    for n in ('a2v', 'a3v', 's1v', 'nr2', 'nr3'):
        e = [0] * len(V)
        for f in sp[n].split('*'):
            b, _, a = f.partition('^')
            e[V.index(b)] += int(a) if a else 1
        img.append(e)
    return V, bd, img


def chart_rows(spec, q, drop_div=None):
    """rows in chart form modulo q as Singular strings; drop_div = (var, k): drop the terms divisible by var^k
    (allowed only when var^k is added to the ideal)."""
    rows, h = exact_rows()
    V, bd, img = parse_spec(spec)
    out = []
    for r in rows:
        tr = {}
        for (k, e), c in r.items():
            u = tuple(sum(img[i][j] * e[i] for i in range(5)) for j in range(len(V)))
            tr[(k, u)] = tr.get((k, u), Fraction(0)) + c
        tr = {a: c for a, c in tr.items() if c}
        sh = []
        for j, v in enumerate(V):
            mn = min(u[j] for (_, u) in tr)
            if v in bd:
                sh.append(mn)
            else:
                assert mn >= 0, (v, mn)
                sh.append(0)
        terms = {}
        for (k, u), c in tr.items():
            uu = tuple(u[j] - sh[j] for j in range(len(V)))
            if drop_div is not None and uu[V.index(drop_div[0])] >= drop_div[1]:
                continue
            assert c.denominator % q != 0
            val = c.numerator * pow(c.denominator, -1, q) % q
            if not val:
                continue
            m = ''.join('*%s^%d' % (n, a) for n, a in zip(V, uu) if a) + ('*t^%d' % k if k else '')
            terms[m] = (terms.get(m, 0) + val) % q
        s = '+'.join('%d%s' % (v, m) for m, v in terms.items() if v)
        if s:
            out.append(s)
    return V, bd, out, h


GUARD = 'zg*(8*t^2+6*t)-1'
SPEC = {
    'utT': 'vars=T,U,V,R,Q;bd=T,U;a2v=T^-2;a3v=V*T^-4;s1v=T^-1*U^-1;nr2=R*U*T^-1;nr3=Q*T^-2*U^-1',
    'vtT': 'vars=T,W,Up,R,Q;bd=T,W;a2v=Up*T^-2;a3v=T^-4;s1v=T^-1*W^-1;nr2=R*W*T^-1;nr3=Q*T^-2*W^-1',
    'nr2wt': 'vars=tau,y2,y3,ys,yn3;bd=tau;a2v=y2*tau^-2;a3v=y3*tau^-4;s1v=ys*tau^-1;nr2=tau^-1;nr3=yn3*tau^-2',
    'nr3wt': 'vars=tau,y2,y3,ys,yn2;bd=tau;a2v=y2*tau^-2;a3v=y3*tau^-4;s1v=ys*tau^-1;nr2=yn2*tau^-1;nr3=tau^-2',
    'a3vwt': 'vars=tau,y2,ys,yn2,yn3;bd=tau;a2v=y2*tau^-2;a3v=tau^-4;s1v=ys*tau^-1;nr2=yn2*tau^-1;nr3=yn3*tau^-2',
    'Bs': 'vars=a2,a3,sig,n,m;bd=n;a2v=a2;a3v=a3;s1v=n^-1;nr2=sig*n;nr3=m*n^-1',
}


def chart_rows_Q_at(spec, t0, drop_div=None):
    """rows in chart form over Q at the rational value t = t0 (Fraction), as Singular strings with integer
    coefficients (each row multiplied by the lcm of its denominators)."""
    from math import lcm
    rows, h = exact_rows()
    V, bd, img = parse_spec(spec)
    out = []
    for r in rows:
        tr = {}
        for (k, e), c in r.items():
            u = tuple(sum(img[i][j] * e[i] for i in range(5)) for j in range(len(V)))
            tr[(k, u)] = tr.get((k, u), Fraction(0)) + c
        tr = {a: c for a, c in tr.items() if c}
        sh = [min(u[j] for (_, u) in tr) if v in bd else 0 for j, v in enumerate(V)]
        terms = {}
        for (k, u), c in tr.items():
            uu = tuple(u[j] - sh[j] for j in range(len(V)))
            if drop_div is not None and uu[V.index(drop_div[0])] >= drop_div[1]:
                continue
            m = ''.join('*%s^%d' % (n, a) for n, a in zip(V, uu) if a)
            terms[m] = terms.get(m, Fraction(0)) + c * Fraction(t0) ** k
        terms = {m: c for m, c in terms.items() if c}
        if not terms:
            continue
        L = lcm(*[c.denominator for c in terms.values()])
        out.append('+'.join('(%d)%s' % (c * L, m) for m, c in terms.items()))
    return V, bd, out, h
