"""M42 helpers: load the symbolic stage-9 core (runs/coresym_L9.json), specialise, supports, faces, msolve I/O."""
import os, json
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, 'runs')
X = ['s1v', 's2v', 'nr2', 'nr3', 'ni2']
PARS = ['h0', 'g0', 's0']
P0 = (Fraction(1), Fraction(-2), Fraction(3, 2))


def load_sym(path=None, stage=9):
    """-> list of dicts {(a,b,c): {e(5-tuple): Fraction}} : coefficient polynomial in (h0,g0,s0) of each x-monomial"""
    path = path or os.path.join(RUNS, 'coresym_L9.json')
    if not os.path.exists(path) and os.path.exists(path + '.gz'):
        import gzip
        d = json.load(gzip.open(path + '.gz', 'rt'))
    else:
        d = json.load(open(path))     # regenerate with: swarm/sw run M42 swarm/M42/core_sym.py 9  (8 s)
    names = d['names']
    ip = [names.index(n) for n in PARS]
    ix = [names.index(n) for n in X]
    out = []
    for P in d['stage%d' % stage]['polys']:
        q = {}
        for mon, c in P:
            e = tuple(mon[i] for i in ix)
            a = tuple(mon[i] for i in ip)
            q.setdefault(e, {})[a] = Fraction(c)
        out.append(q)
    return out


def load_slice(path, stage=9):
    """core_slice.py dump -> list of dicts {e: Fraction} over X (checks the variable order)"""
    d = json.load(open(path))['stage%d' % stage]
    assert d['vars'] == X, d['vars']
    return [{tuple(e): Fraction(c) for e, c in P} for P in d['polys']]


def peval(cp, p):
    """evaluate a parameter polynomial {(a,b,c): Fraction} at p = (h0, g0, s0)"""
    s = Fraction(0)
    for (a, b, c), v in cp.items():
        s += v * p[0] ** a * p[1] ** b * p[2] ** c
    return s


def specialise(sym, p):
    out = []
    for q in sym:
        r = {}
        for e, cp in q.items():
            v = peval(cp, p)
            if v:
                r[e] = v
        out.append(r)
    return out


def dot(w, e):
    return sum(a * b for a, b in zip(w, e))


def face(q, w):
    """terms of q (dict over e) with maximal w.e"""
    m = max(dot(w, e) for e in q)
    return {e: c for e, c in q.items() if dot(w, e) == m}, m


def to_str(q, names=X, p=None):
    """strict msolve term string; p: reduce mod p (int) or None for integers (caller clears denominators)"""
    ts = []
    for e, c in sorted(q.items(), reverse=True):
        if p:
            c = (c.numerator % p) * pow(c.denominator % p, -1, p) % p
            if c == 0:
                continue
        else:
            assert c.denominator == 1
            c = c.numerator
        mono = '*'.join('%s^%d' % (n, k) if k > 1 else n for n, k in zip(names, e) if k)
        ts.append(('%+d' % c) + ('*' + mono if mono else ''))
    s = ''.join(ts)
    return s[1:] if s.startswith('+') else s


def clear(q):
    """multiply a dict over Q by the lcm of denominators / gcd of numerators -> primitive integer dict"""
    from math import gcd
    den = 1
    for c in q.values():
        den = den * c.denominator // gcd(den, c.denominator)
    num = 0
    for c in q.values():
        num = gcd(num, (c * den).numerator)
    return {e: c * den / num for e, c in q.items()}
