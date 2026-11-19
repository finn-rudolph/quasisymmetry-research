"""M46 helpers: the symbolic stage-10 core of (AX)(i) (cluster CORE10), its B-layers, charts, specialisation, and
text for Singular.  Polynomials are dicts {e: {a: int}} with e = exponents of x = (s1v, s2v, nr2, nr3, ni2) and
a = exponents of p = (h0, g0, s0); coefficients are Python ints (the core is primitive over Z; checked on load).
The 19 polynomials are numbered 0..18 in the order of the 'stage10' list of the cluster file (0..4 = stage-9 core)."""
import os, json, gzip, pickle, hashlib
from fractions import Fraction
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
RUNS = os.path.join(HERE, 'runs')
CORE = os.path.join(ROOT, 'rounds', 'R8', 'cluster_out', 'M43_CORE10', 'coresym_L10.json.gz')
CACHE = os.path.join(RUNS, 'core10_compact.pkl.out')      # *.out is not committed; rebuilt from CORE (60 s)
X = ['s1v', 's2v', 'nr2', 'nr3', 'ni2']
PARS = ['h0', 'g0', 's0']
B = (2, 4, 1, 3, 2)
P0 = (Fraction(1), Fraction(-2), Fraction(3, 2))


CORE_SHA256 = '6760dd27f98399b3f26b4f9214f85a58dd462213735fbdfc1db3661bd7461063'   # coresym_L10.json.gz (cluster CORE10)


def _sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def load_core(stage='stage10'):
    """-> list of dicts {e5: {a3: int}} (19 polynomials for stage10, 5 for stage9).
    The cache records the sha256 of the cluster file it was built from; a cache without it or with another hash is
    rebuilt, and the cluster file itself must have the pinned hash CORE_SHA256."""
    src = _sha256(CORE)
    if src != CORE_SHA256:
        raise RuntimeError('CORE10 file %s has sha256 %s, expected %s' % (CORE, src, CORE_SHA256))
    d = None
    if os.path.exists(CACHE):
        d = pickle.load(open(CACHE, 'rb'))
        if not isinstance(d, dict) or d.get('_src_sha256') != src:
            d = None                                       # stale or unversioned cache: rebuild
    if d is None:
        raw = json.load(gzip.open(CORE, 'rt'))
        names = raw['names']
        ix = [names.index(n) for n in X]
        ip = [names.index(n) for n in PARS]
        other = [i for i in range(len(names)) if i not in ix + ip]
        d = {}
        for st in ('stage9', 'stage10'):
            out = []
            for P in raw[st]['polys']:
                q = {}
                for mon, c in P:
                    assert all(mon[i] == 0 for i in other)
                    c = Fraction(c)
                    assert c.denominator == 1
                    q.setdefault(tuple(mon[i] for i in ix), {})[tuple(mon[i] for i in ip)] = int(c)
                out.append(q)
            d[st] = out
        del raw
        d['_src_sha256'] = src
        os.makedirs(RUNS, exist_ok=True)
        pickle.dump(d, open(CACHE, 'wb'), protocol=4)
    return d[stage]


def bdeg(e, w=B):
    return sum(a * b for a, b in zip(w, e))


def layers(q, w=B):
    """-> (d, {k: {e: cp}}): d = max w-degree; layer k = terms of w-degree d - k"""
    d = max(bdeg(e, w) for e in q)
    lay = {}
    for e, cp in q.items():
        lay.setdefault(d - bdeg(e, w), {})[e] = cp
    return d, lay


def peval(cp, p):
    s = Fraction(0)
    for (a, b, c), v in cp.items():
        s += v * p[0] ** a * p[1] ** b * p[2] ** c
    return s


def specialise(q, p):
    """{e: {a: int}} at a rational p -> {e: Fraction} (zero coefficients dropped)"""
    r = {}
    for e, cp in q.items():
        v = peval(cp, p)
        if v:
            r[e] = v
    return r


def clear(q):
    """dict over Q -> primitive integer dict (same zero set)"""
    den = 1
    for c in q.values():
        den = den * c.denominator // gcd(den, c.denominator)
    num = 0
    for c in q.values():
        num = gcd(num, int(c * den))
    return {e: int(c * den) // num for e, c in q.items()}


def chart_nr2(q, p=None):
    """chart nr2 = 1 of P(1, B): sigma = 1/nr2, S1 = s1/nr2^2, S2 = s2/nr2^4, N3 = nr3/nr2^3, I2 = ni2/nr2^2.
    Phi = sigma^d f = sum_k sigma^k L_k(S).  -> {(k, e1, e2, e4, e5): coefficient}; coefficient = {a: int} (p None)
    or Fraction (p rational)."""
    d, lay = layers(q)
    out = {}
    for k, L in lay.items():
        for e, cp in L.items():
            v = cp if p is None else peval(cp, p)
            if p is None or v:
                key = (k, e[0], e[1], e[3], e[4])
                assert key not in out
                out[key] = v
    return out


def chart_ni2(q, p=None):
    """mu_2-cover of the chart ni2 != 0: ni2 = 1/tau^2, Y1 = s1/ni2, Y2 = s2/ni2^2, Y3 = nr2 tau, Y4 = nr3 tau^3.
    Phi = tau^d f = sum_k tau^k L_k(Y).  -> {(k, e1, e2, e3, e4): coefficient}"""
    d, lay = layers(q)
    out = {}
    for k, L in lay.items():
        for e, cp in L.items():
            v = cp if p is None else peval(cp, p)
            if p is None or v:
                key = (k, e[0], e[1], e[2], e[3])
                assert key not in out
                out[key] = v
    return out


def chart_s2(q, p=None):
    """mu_4-cover of the chart s2 != 0: s2 = 1/tau^4, Y1 = s1 tau^2, Y3 = nr2 tau, Y4 = nr3 tau^3, Y5 = ni2 tau^2.
    -> {(k, e1, e3, e4, e5): coefficient}"""
    d, lay = layers(q)
    out = {}
    for k, L in lay.items():
        for e, cp in L.items():
            v = cp if p is None else peval(cp, p)
            if p is None or v:
                key = (k, e[0], e[2], e[3], e[4])
                assert key not in out
                out[key] = v
    return out


def sing_poly(d, names):
    """dict {exponents: Fraction or int} -> Singular text with integer coefficients (denominators cleared)"""
    if not d:
        return '0'
    d = clear({e: Fraction(c) for e, c in d.items()})
    ts = []
    for e, c in d.items():
        mono = '*'.join('%s^%d' % (n, k) if k > 1 else n for n, k in zip(names, e) if k)
        ts.append('(%d)%s' % (c, '*' + mono if mono else ''))
    return '+'.join(ts)


def to_flint(q, ctx, names=PARS + X):
    """{e5: {a3: int}} -> fmpz_mpoly / fmpq_mpoly in a context whose generators include names (h0,g0,s0,x...)"""
    gn = list(ctx.names())
    idx = [gn.index(n) for n in names]
    n = len(gn)
    dd = {}
    for e, cp in q.items():
        for a, c in cp.items():
            m = [0] * n
            for i, v in zip(idx, tuple(a) + tuple(e)):
                m[i] = v
            dd[tuple(m)] = c
    return ctx.from_dict(dd)
